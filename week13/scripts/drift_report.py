"""Drift report from the product's JSON logs (one JSON object per line).

Usage:
  docker logs helpdesk > logs/all.jsonl
  python scripts/drift_report.py --logs logs/all.jsonl --split 2026-12-21
      (events before the date = reference, on/after = current)
  python scripts/drift_report.py --reference logs/week1.jsonl --current logs/week2.jsonl
  python scripts/drift_report.py --demo        # simulated data, as in the lab
"""
import argparse
import json
import os
import sys
import numpy as np
import pandas as pd
sys.path.insert(0, os.getcwd())
from monitoring.drift import drift_report

FEATURES = {'question_len': 'question_length_chars', 'latency_ms': 'latency_ms',
            'tokens_in': 'tokens_in', 'tokens_out': 'tokens_out'}


def read_logs(path):
    rows = []
    for line in open(path, encoding='utf-8', errors='ignore'):
        line = line.strip()
        if not line.startswith('{'):
            continue                      # skip Streamlit lines, tracebacks
        try:
            r = json.loads(line)
        except json.JSONDecodeError:
            continue
        if r.get('event') == 'answer':
            rows.append(r)
    return pd.DataFrame(rows)


def report(ref, cur, min_events=30):
    out = []
    for col, name in FEATURES.items():
        if col in ref and col in cur and len(ref) >= min_events and len(cur) >= min_events:
            out.append(drift_report(name, ref[col].dropna(), cur[col].dropna()))
    if not out:
        print(f'Not enough events: need at least {min_events} "answer" lines in both '
              f'periods (reference {len(ref)}, current {len(cur)}).')
        return
    print(pd.DataFrame(out).to_string(index=False))
    if 'refused' in ref and 'refused' in cur:
        print(f"refusal rate: {ref.refused.mean():.3f} -> {cur.refused.mean():.3f}")


def demo():
    rng = np.random.default_rng(0)
    ref_len = rng.lognormal(3.4, 0.4, 3000)
    cur_len = rng.lognormal(3.75, 0.5, 800)
    ref_lat = rng.gamma(4, 0.5, 3000)
    cur_lat = rng.gamma(4, 0.62, 800)
    same = rng.lognormal(3.4, 0.4, 800)
    print(pd.DataFrame([drift_report('question_length (no change)', ref_len, same),
                        drift_report('question_length', ref_len, cur_len),
                        drift_report('latency_s', ref_lat, cur_lat)]
                       ).to_string(index=False))
    print('median length:', round(float(np.median(ref_len))), '->',
          round(float(np.median(cur_len))))


if __name__ == '__main__':
    ap = argparse.ArgumentParser()
    ap.add_argument('--logs')
    ap.add_argument('--split', help='YYYY-MM-DD')
    ap.add_argument('--reference')
    ap.add_argument('--current')
    ap.add_argument('--min-events', type=int, default=30)
    ap.add_argument('--demo', action='store_true')
    a = ap.parse_args()
    if a.demo:
        demo()
    elif a.reference and a.current:
        report(read_logs(a.reference), read_logs(a.current), a.min_events)
    elif a.logs and a.split:
        df = read_logs(a.logs)
        report(df[df.ts < a.split], df[df.ts >= a.split], a.min_events)
    else:
        ap.error('use --demo, or --reference and --current, or --logs and --split')
