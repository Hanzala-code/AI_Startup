# Week 13 (MLOps): AI Revenue Protection for Pakistani e-commerce

Support assistant for online stores: it answers staff questions from policy
documents (with sources), checks COD rules, looks up orders, and proposes a
WhatsApp verification message that a human must confirm.
Team: Shoaib ur Rehman, Raheel Ijaz, Muhammad Hanzala.
This is the `week13/` folder of the team repository https://github.com/Hanzala-code/AI_Startup
(Weeks 9 to 12 live in the other folders). It is the **production-ready copy** of
the Week 12 app (`week12/` stays untouched): same product, now reproducible,
evaluated on every change, containerised, monitored. The CI workflow is at
`.github/workflows/week13-ci.yml` in the repository root.

## Week 13: MLOps

- Reproducible: pinned requirements (runtime/dev); clean-env install verified on [Kaggle / laptop: PASTE which]
- Tracking: [PASTE n] MLflow runs; baseline accuracy [PASTE x], refusal accuracy [PASTE x]
- Container: helpdesk:1.0, image size [PASTE MB], healthy in [PASTE s]
- CI: tests + evaluation + quality gate; failing run [PASTE LINK], passing run [PASTE LINK]
- Monitoring: JSON logs; drift report [PASTE stable/watch/alert] on [PASTE feature]
- Architecture: diagram below; ADRs in [docs/adr/](docs/adr/)

### Repository layout

| Path | What it is |
|---|---|
| `app.py` | Streamlit page for support staff (Week 12, unchanged) |
| `product.py` | `answer()` and `execute_action()`: the one door the app, tests and evaluation use; writes JSON logs |
| `agent.py` | Model loop (ReAct, 6 steps, 8 tool calls); timeouts, retries, key rotation |
| `my_product_server.py` | MCP server with 4 tools: `search_documents`, `cod_order_check`, `get_order_status`, `send_verification_message` |
| `data/documents/` | The policy documents (PDF, TXT, MD) the assistant may quote |
| `evals/questions.csv` | Frozen evaluation set: 18 answerable, 5 that must be refused |
| `evals/baseline.json` | Frozen metrics the quality gate compares against |
| `scripts/` | `run_eval.py` (MLflow), `check_regression.py` (gate), `drift_report.py` |
| `monitoring/` | `logs.py` (JSON logs, no personal data), `drift.py` (PSI and KS) |
| `tests/` | Fast tests, no API key needed (a scripted fake model) |
| `Dockerfile`, `.dockerignore`, `healthcheck.py` | The container |
| `notebooks/week13_mlops_kaggle.ipynb` | Same pipeline on Kaggle (no Docker there) |

### Run it (from inside the `week13` folder)

```bash
cd week13
python -m venv .venv && .venv\Scripts\activate          # Windows
pip install -r requirements-dev.txt
copy .env.example .env     # then put your key in .env (never commit it); the scripts read it
pytest -q                                              # fast tests, no key
python scripts/run_eval.py --out evals/metrics.json --pause 2
python scripts/check_regression.py evals/metrics.json evals/baseline.json
mlflow ui --backend-store-uri sqlite:///mlflow.db      # http://localhost:5000
docker build -t helpdesk:1.0 .
docker run -d -p 8501:8501 --env-file .env --name helpdesk helpdesk:1.0
```

Where configuration lives: code and pinned versions in Git; non-secret settings
(`LLM_MODEL`, `LLM_BASE_URL`, `LLM_TIMEOUT_S`, `USE_DENSE`) in `.env` locally and in
the workflow file in CI; **secrets** (`LLM_API_KEY`, `_2`, `_3`) only in `.env`
(git-ignored, excluded from the image by `.dockerignore`) and in GitHub
repository secrets.

## Architecture and failure handling

```mermaid
flowchart LR
  U["Support staff (browser)"] -->|"HTTP + websocket :8501"| APP["app.py (Streamlit)"]
  APP -->|"function call, 120 s limit per answer"| PROD["product.py answer() / execute_action()"]
  PROD --> AG["agent.py (max 6 steps, 8 tool calls)"]
  PROD -->|"JSON lines on stdout"| LOGS["docker logs, drift_report.py"]
  APP -->|"masked rows"| FB[("feedback_log.csv in container")]
  AG -->|"stdio (MCP), start 600 s"| MCP["my_product_server.py (MCP server process)"]
  MCP --> DOCS[("data/documents + BM25 index in RAM")]
  AG -->|"HTTPS, 30 s timeout"| LLM["Groq API: gpt-oss-120b"]
  HC["healthcheck.py (Docker)"] -->|"HTTP /_stcore/health, 4 s"| APP
  GH["GitHub Actions"] -->|"pytest, run_eval.py, gate"| PROD
```

| Call | Timeout | Retry | Fallback / what the user sees |
|---|---|---|---|
| Browser to Streamlit | Streamlit defaults | The page can be reloaded | Docker health check marks the container unhealthy if `/_stcore/health` stops answering |
| `app.py` to `product.answer()` | 120 s for the whole answer (`rt.call`); note 5 LLM tries of 30 s could exceed it, then the user gets the error | None | The app shows a friendly message, never a stack trace; the error is logged as `error_type` only |
| `agent.py` to the LLM API | 30 s (`LLM_TIMEOUT_S`) | Up to 5 tries, exponential backoff with jitter (max 20 s) on 429, 500, 502, 503, timeouts and connection errors; SDK retries are switched off so they do not stack | Next try uses the **next API key** (`LLM_API_KEY`, `_2`, `_3`); after the last try the error reaches the app. No second provider yet |
| `agent.py` to the MCP server | Inside the 120 s limit of the whole answer; 600 s for the first start | None | Tool errors go back to the model as text; the step limit stops loops |
| Side effect (`send_verification_message`) | n/a | n/a | Never runs inside `answer()`: it is *proposed*, and only `execute_action()` after the human clicks Confirm runs it |
| Container health check | 4 s per check, 5 s Docker limit, 3 retries | Every 30 s | Status `unhealthy`; an orchestrator (or a person) can restart it |
| CI evaluation | 2 s pause between questions | Same retries as above | `errors` in the metrics; a crash counts as a failed question, so the gate goes red |

## Decisions

- [ADR 001: BM25-only retrieval in the container](docs/adr/001-bm25-retrieval-in-the-container.md)
- [ADR 002: evaluation on every code push, gate tolerances](docs/adr/002-evaluation-frequency-and-gate-tolerances.md)

## Lab write-ups

### Part 1: Reproducibility
Library that changed or could change its API: `mcp` (we pin `2.2.0`; the Week 11
server and client code uses its `Client` and `MCPServer` classes) and the
`openai` SDK (timeouts and retries are client arguments). Pinning exact
versions means a rebuild next month installs what we tested.
Runtime requirements (`requirements.txt`) and dev requirements
(`requirements-dev.txt`) are in this repository. Configuration values live in `.env.example`
(names, safe defaults) and the workflow; secrets live only in the local `.env`
and in GitHub Actions secrets.
Clean-environment install: [PASTE result: "new venv, pip install -r requirements-dev.txt, import check OK" and the date].

### Part 2: Tracking
Baseline metrics (`evals/baseline.json`):

```json
[PASTE the contents of evals/baseline.json]
```

Changed setting: [PASTE what you changed, e.g. LLM_MODEL gpt-oss-120b -> gpt-oss-20b].
Run comparison (MLflow UI screenshot: `docs/mlflow_compare.png` if you add one):

| Run | accuracy | refusal_accuracy | latency_p95_s | tokens_in_mean |
|---|---|---|---|---|
| baseline | [PASTE] | [PASTE] | [PASTE] | [PASTE] |
| changed | [PASTE] | [PASTE] | [PASTE] | [PASTE] |

Which is better: [PASTE]. With 23 questions the 95% Wilson interval of an
accuracy is wide (for example 22/23 gives roughly 0.78 to 0.99), so a difference of
one or two questions is **not** larger than the noise.

### Part 3: Container
Image size (`docker images`): [PASTE]. Rebuild after changing only `app.py`: [PASTE s].
After moving `COPY . .` above `pip install` and changing `app.py` again: [PASTE s].
Explanation: Docker caches every layer and reuses it while its inputs are
unchanged. With `requirements.txt` copied first, a change to `app.py` only
invalidates the layers after `COPY . .`, so the slow `pip install` layer is reused.
With `COPY . .` first, any code change invalidates that layer and every layer
below it, so all dependencies are downloaded again.

### Part 4: CI and quality gate
Red run (gate failed on purpose): [PASTE LINK]. Green run: [PASTE LINK].
Tolerances: accuracy may fall by 0.05 (one question of 23), refusal accuracy by
0.0 (inventing policy is the worst failure), p95 latency may grow by 50% plus
0.5 s. Reasons are in ADR 002.
Frequency and cost: the full evaluation runs on every push or pull request that
changes code or data. One evaluation uses about
`n x (tokens_in_mean + tokens_out_mean)` = 23 x [PASTE from MLflow] = [PASTE] tokens.
With about [PASTE, e.g. 15] such runs per week that is [PASTE] tokens per week
(plan until measured: roughly 3,000 input + 300 output tokens per question).

### Part 5: Logs and drift
Logs: one JSON line per answer with `ts`, `event`, `request_id`, `question_len`,
`latency_ms`, `sources`, `refused`, `pending_action`, `steps`, `tokens_in`,
`tokens_out`. The question text, names and phone numbers are never logged
(a test checks this).
Drift report: [PASTE the table from scripts/drift_report.py]
Reading it: [PASTE: which feature is watch/ALERT, what changed in the world, what we will do, e.g. add the new kinds of questions to evals/questions.csv].
Note: our reference and current samples must each contain at least 30 live
`answer` events; evaluation runs alone are only a demonstration.

### Team and process
Standup notes: [docs/standup_notes.md](docs/standup_notes.md).
Non-code work this week (each member lists theirs): [PASTE].
