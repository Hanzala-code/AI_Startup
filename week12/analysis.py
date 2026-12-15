"""Week 12 analysis. Reads YOUR session data (no example numbers inside).

Fill these CSVs (templates are in sessions/):
  sessions/obs.csv      user,task,success,seconds,errors      (one row per user x task)
  sessions/sus.csv      user,Q1..Q10                           (answers 1-5)
  sessions/issues.csv   issue,severity_0_to_4,users_affected
  sessions/history.csv  week,facts_correct,retrieval_recall,agent_task_success,eval_questions
  feedback_log.csv      written by app.py

Run: python analysis.py
"""
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt


def sus_score(row):
    odd = sum(row[f'Q{i}'] - 1 for i in (1, 3, 5, 7, 9))   # positive items
    even = sum(5 - row[f'Q{i}'] for i in (2, 4, 6, 8, 10))  # negative items
    return (odd + even) * 2.5


def adjusted_wald(successes, n, z=1.96):
    """95% interval for a success rate from a small sample (Sauro)."""
    p = (successes + z ** 2 / 2) / (n + z ** 2)
    half = z * np.sqrt(p * (1 - p) / (n + z ** 2))
    return max(0, p - half), min(1, p + half)


# ---- SUS ----
sus = pd.read_csv('sessions/sus.csv', index_col='user')
sus['SUS'] = sus.apply(sus_score, axis=1)
print(sus['SUS'].to_string())
print(f"\nMean SUS {sus['SUS'].mean():.1f} (about 68 is average)")
low = sus['SUS'].idxmin()
print(f"Lowest: {low} at {sus['SUS'].min():.1f} - read that person's notes "
      f"before reporting the mean.\n")

# ---- task success with intervals ----
obs = pd.read_csv('sessions/obs.csv')
rows = []
for task, g in obs.groupby('task'):
    lo, hi = adjusted_wald(g.success.sum(), len(g))
    rows.append({'task': task, 'success': f'{g.success.sum()}/{len(g)}',
                 '95% interval': f'{lo:.0%} to {hi:.0%}',
                 'median seconds': int(g.seconds.median()),
                 'mean errors': round(g.errors.mean(), 1)})
print(pd.DataFrame(rows).to_string(index=False))
n_users = obs.user.nunique()
print(f"\nUsers: {n_users}. Problems found by n users (L=0.31): "
      f"{1 - (1 - 0.31) ** n_users:.0%}\n")

# ---- prioritise issues: severity-4 blockers first, then severity x users ----
issues = pd.read_csv('sessions/issues.csv')
issues['priority'] = issues.severity_0_to_4 * issues.users_affected
issues['blocker'] = issues.severity_0_to_4 == 4
print(issues.sort_values(['blocker', 'priority'],
                         ascending=[False, False]).to_string(index=False))

# ---- usage signals from the app log ----
log = pd.read_csv('feedback_log.csv')
answers = log[log.kind == 'answer'].copy()
answers['sec'] = answers.extra.astype(str).str.rstrip('s').astype(float)
ratings = log[log.kind == 'rating']
up = (ratings.extra == 'up').mean() if len(ratings) else float('nan')
print(f"\nQuestions: {len(answers)} | latency p50 {answers.sec.median():.1f}s,"
      f" p95 {answers.sec.quantile(0.95):.1f}s")
print(f"Thumbs up: {up:.0%} of {len(ratings)} ratings | errors: "
      f"{(log.kind == 'error').sum()} | actions confirmed/cancelled: "
      f"{(log.kind == 'action').sum()}/{(log.kind == 'action_cancelled').sum()}")

# ---- quality over Weeks 9 to 12 ----
hist = pd.read_csv('sessions/history.csv')
ax = hist.set_index('week')[['facts_correct', 'retrieval_recall',
                             'agent_task_success']].plot(marker='o')
ax.set_ylim(0, 1)
ax.set_ylabel('share')
ax.set_title('Our product, week by week')
plt.savefig('quality_weeks_9_12.png', dpi=150, bbox_inches='tight')
print('\n' + hist.to_string(index=False))
print('Saved quality_weeks_9_12.png')
