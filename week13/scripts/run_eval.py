"""Run the frozen evaluation set through the product; log to MLflow.
Usage: python scripts/run_eval.py --out evals/metrics.json [--no-mlflow] [--pause 2]"""
import argparse
import hashlib
import json
import os
import subprocess
import sys
import time
import pandas as pd
sys.path.insert(0, os.getcwd())
from product import answer, is_refusal          # the same code users run
from monitoring.textnorm import normalize
import agent


def git_commit():
    try:
        return subprocess.check_output(['git', 'rev-parse', '--short', 'HEAD'],
                                       text=True,
                                       stderr=subprocess.DEVNULL).strip()
    except Exception:
        return 'unknown'


def evaluate(path='evals/questions.csv', pause=0.0):
    qs = pd.read_csv(path, keep_default_na=False)
    rows = []
    for _, r in qs.iterrows():
        t0 = time.perf_counter()
        err = ''
        try:
            out = answer(r.question, [])
        except Exception as e:                  # a crash is a failed question
            out = {'answer': '', 'usage': {}}
            err = type(e).__name__
            print(f'      ERROR {err}: {str(e)[:200]}', flush=True)
        secs = time.perf_counter() - t0
        text = normalize(out['answer'])
        if r.answerable:
            alts = [a for a in r.must_include.split('|') if a.strip()]
            ok = any(normalize(a) in text for a in alts)   # any accepted wording
        else:                                   # must refuse, not invent
            ok = is_refusal(out['answer'])
        u = out.get('usage', {})
        rows.append({'question': r.question, 'ok': ok, 'seconds': secs,
                     'answerable': bool(r.answerable), 'error': err,
                     'tokens_in': u.get('tokens_in', 0),
                     'tokens_out': u.get('tokens_out', 0),
                     'answer': out['answer'][:200]})
        print(f"{'OK  ' if ok else 'FAIL'} {secs:5.1f}s  {r.question[:60]}"
              + (f'  [{err}]' if err else ''), flush=True)
        if pause:
            time.sleep(pause)                   # be gentle with free-tier limits
    df = pd.DataFrame(rows)
    return df, {
        'n': len(df),
        'accuracy': round(df.ok.mean(), 4),
        'answerable_accuracy': round(df[df.answerable].ok.mean(), 4),
        'refusal_accuracy': round(df[~df.answerable].ok.mean(), 4),
        'latency_p95_s': round(df.seconds.quantile(0.95), 3),
        'tokens_in_mean': round(df.tokens_in.mean(), 1),
        'tokens_out_mean': round(df.tokens_out.mean(), 1),
        'errors': int((df.error != '').sum()),
    }


if __name__ == '__main__':
    ap = argparse.ArgumentParser()
    ap.add_argument('--out', default='evals/metrics.json')
    ap.add_argument('--questions', default='evals/questions.csv')
    ap.add_argument('--no-mlflow', action='store_true')
    ap.add_argument('--pause', type=float,
                    default=float(os.getenv('EVAL_PAUSE_S', '0')))
    ap.add_argument('--run-name', default=None,
                    help='MLflow run name (default: the git commit)')
    a = ap.parse_args()
    if not agent._keys():                       # fail fast, before 23 useless calls
        sys.exit('STOP: no LLM_API_KEY found.\n'
                 '  CMD:  set LLM_API_KEY=your_key      (same window, no quotes)\n'
                 '  or put LLM_API_KEY=your_key in week13\\.env')
    df, metrics = evaluate(a.questions, a.pause)
    metrics['commit'] = git_commit()
    with open(a.out, 'w') as f:
        json.dump(metrics, f, indent=2)
    rows_path = a.out.replace('.json', '_rows.csv')
    df.to_csv(rows_path, index=False)
    print(json.dumps(metrics, indent=2))
    if metrics['errors']:
        print(f"\nINVALID RUN: {metrics['errors']} of {metrics['n']} questions crashed "
              "(see the ERROR lines above).\nNot logged to MLflow. Do NOT copy "
              "this file to baseline.json.")
        sys.exit(2)
    if not a.no_mlflow:
        import mlflow
        mlflow.set_tracking_uri('sqlite:///mlflow.db')   # not ./mlruns
        mlflow.set_experiment('product-evals')
        with mlflow.start_run(run_name=a.run_name or metrics['commit']):
            mlflow.log_params({
                'model': agent.MODEL,
                'prompt_version': agent.PROMPT_VERSION,
                'prompt_sha': hashlib.sha256(
                    agent.AGENT_SYSTEM.encode()).hexdigest()[:8],
                'retrieval': 'hybrid' if os.getenv('USE_DENSE') == '1' else 'bm25',
                'n_questions': metrics['n']})
            mlflow.log_metrics({k: v for k, v in metrics.items()
                                if isinstance(v, (int, float))})
            mlflow.log_artifact(rows_path)
