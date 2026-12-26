"""Fast tests: run on every push, no LLM key needed."""
import json
import subprocess
import sys

import numpy as np
import pytest

from product import answer, execute_action, is_refusal
from monitoring.drift import psi
from monitoring.logs import log_event


def test_answer_contract():
    out = answer('How much refund in week 1?', [])
    assert set(out) >= {'answer', 'sources', 'pending_action'}
    assert isinstance(out['sources'], list)


def test_side_effects_are_never_executed_by_answer():
    out = answer('Send a WhatsApp verification message for order ORD-1002', [])
    assert out['pending_action'] is not None           # proposed, not done
    assert 'summary' in out['pending_action']
    assert 'Please confirm' in out['answer']


def test_execute_action_reports_what_it_did():
    act = answer('Send a WhatsApp verification message for order ORD-1002',
                 [])['pending_action']
    assert act['summary'] in execute_action(act)


def test_execute_action_rejects_unknown_tools():
    res = execute_action({'tool': 'delete_everything', 'args': {}, 'summary': 'x'})
    assert 'not allowed' in res


def test_refusal_detector():
    assert is_refusal('I could not find this in the documents. Contact support.')
    assert is_refusal("I couldn\u2019t find that")
    assert not is_refusal('The COD maximum is PKR 50,000.')


def test_psi_is_zero_for_identical_samples():
    x = np.random.default_rng(0).normal(size=2000)
    assert psi(x, x) < 1e-6


def test_psi_detects_a_shift():
    rng = np.random.default_rng(1)
    assert psi(rng.normal(0, 1, 3000), rng.normal(1.5, 1, 800)) > 0.25


def test_logs_are_json_and_have_no_raw_phone(caplog):
    caplog.set_level('INFO', logger='product')
    rec = log_event('answer', question_len=42, latency_ms=812)
    assert json.loads(json.dumps(rec))['event'] == 'answer'
    answer('Mera number 0300-1234567 hai, order ORD-1002 kahan hai?', [])
    lines = [r.getMessage() for r in caplog.records if r.name == 'product']
    printed = '\n'.join(lines)
    assert '0300' not in printed and '1234567' not in printed
    last = json.loads(lines[-1])
    assert last['event'] == 'answer' and 'question_len' in last
    assert 'question' not in last


def _gate(tmp_path, new, base):
    n, b = tmp_path / 'n.json', tmp_path / 'b.json'
    n.write_text(json.dumps(new))
    b.write_text(json.dumps(base))
    return subprocess.run([sys.executable, 'scripts/check_regression.py',
                           str(n), str(b)], capture_output=True, text=True)


BASE = {'accuracy': 1.0, 'refusal_accuracy': 1.0, 'latency_p95_s': 4.0}


def test_gate_passes_on_equal_metrics(tmp_path):
    assert _gate(tmp_path, BASE, BASE).returncode == 0


def test_gate_fails_when_refusals_break(tmp_path):
    r = _gate(tmp_path, {**BASE, 'refusal_accuracy': 0.8, 'accuracy': 0.9}, BASE)
    assert r.returncode == 1 and 'QUALITY GATE FAILED' in r.stdout


def test_gate_tolerates_one_flip_but_not_two(tmp_path):
    one = {**BASE, 'accuracy': 22 / 23}
    two = {**BASE, 'accuracy': 21 / 23}
    assert _gate(tmp_path, one, BASE).returncode == 0
    assert _gate(tmp_path, two, BASE).returncode == 1


def test_gate_fails_when_much_slower(tmp_path):
    assert _gate(tmp_path, {**BASE, 'latency_p95_s': 9.0}, BASE).returncode == 1


@pytest.mark.live
def test_unanswerable_is_refused():
    out = answer('Who is the vice chancellor?', [])
    assert is_refusal(out['answer'])


def test_gate_fails_when_the_run_had_errors(tmp_path):
    r = _gate(tmp_path, {**BASE, 'errors': 3}, BASE)
    assert r.returncode == 1 and 'crashed' in r.stdout


def test_gate_refuses_a_baseline_from_a_broken_run(tmp_path):
    r = _gate(tmp_path, BASE, {**BASE, 'errors': 23})
    assert r.returncode != 0 and 'BASELINE INVALID' in (r.stdout + r.stderr)


def test_dotenv_loader_reads_file_and_never_overrides(tmp_path, monkeypatch):
    f = tmp_path / '.env'
    f.write_bytes('\ufeffDOTENV_A=from_file\nDOTENV_B="quoted"\n# c\nDOTENV_C=x\n'.encode('utf-8'))
    monkeypatch.setenv('DOTENV_C', 'real')
    monkeypatch.delenv('DOTENV_A', raising=False)
    monkeypatch.delenv('DOTENV_B', raising=False)
    import agent, os
    agent._load_dotenv(str(f))
    assert os.environ['DOTENV_A'] == 'from_file'
    assert os.environ['DOTENV_B'] == 'quoted'
    assert os.environ['DOTENV_C'] == 'real'
    for k in ('DOTENV_A', 'DOTENV_B'):
        monkeypatch.delenv(k, raising=False)


def test_normalize_ignores_formatting():
    from monitoring.textnorm import normalize
    assert normalize('PKR 50,000') == normalize('pkr 50000')
    assert normalize('a 5 % discount') == normalize('A 5% discount')
    assert normalize('5 percent') == normalize('5%') == normalize('5 per cent')
    assert normalize('50\u202f000') != normalize('50000')   # not guessing spaces in numbers


def test_questions_file_is_well_formed():
    import csv
    rows = list(csv.DictReader(open('evals/questions.csv', encoding='utf-8')))
    assert len(rows) == 23
    for r in rows:
        assert r['answerable'] in ('0', '1')
        assert (r['must_include'] != '') == (r['answerable'] == '1')
    three = [r for r in rows if r['question'].startswith('How many refused')][0]
    from monitoring.textnorm import normalize
    alts = three['must_include'].split('|')
    assert any(normalize(a) in normalize('Three refused COD orders within 90 days') for a in alts)
