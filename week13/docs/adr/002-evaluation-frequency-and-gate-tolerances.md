# ADR 002: Run the full evaluation on every code push; gate tolerances
Status: accepted, 2026-12-18

Context: the quality gate is only useful if it runs on every change that can make
answers worse (prompts, code, model, dependencies). Our evaluation has 23
questions (18 answerable, 5 that must be refused). Each question costs one to
three model calls on a rate-limited free tier (Groq), and the model is not
perfectly repeatable even at temperature 0. With 23 questions, one question is
worth 4.3 points of accuracy, so a tolerance below that would turn normal noise
into red builds. Wrongly answering something unanswerable is the worst failure
for a support tool, because a customer may act on an invented policy.

Decision: the workflow runs the full evaluation on every push and pull request
that changes code or data (documentation and notebook changes are skipped).
Tolerances: `accuracy` may fall by at most 0.05 (one question); `refusal_accuracy`
may not fall at all (0.0); `latency_p95_s` may grow by at most 50% plus 0.5 s.
The baseline (`evals/baseline.json`) is regenerated only in its own commit, after
the question set or the model changes on purpose. Evaluation pauses 2 seconds
between questions and can use up to three API keys to stay under rate limits.
MLflow tracking is used for experiments on a laptop or Kaggle, not in CI
(`--no-mlflow`), because the CI machine is thrown away after each run.

Consequences: every change is checked before it merges, and a broken refusal
behaviour always blocks. We pay about the tokens of one evaluation per push
(see README). Costs and rate limits grow with the number of pushes, so if the
quota becomes a problem we run the evaluation only on pull requests and on
`main`, and keep the fast tests on every push. A flaky red run caused by the
provider (a 429 or a timeout) shows as `errors` > 0 in the metrics; re-run it
rather than loosening the gate. With only 23 questions the gate detects large
regressions, not small ones.
