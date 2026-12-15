# Week 12: MVP, User Testing and Presentation 3

**Project 3: AI Product MVP** | Introduction to Applied AI | Team: Shoaib ur Rehman, Raheel Ijaz, Muhammad Hanzala

**Product:** AI Revenue Protection for Pakistani e-commerce: an assistant for store support staff that answers COD (cash on delivery) policy questions with sources, looks up order status, and prepares a WhatsApp verification message that a person must confirm before anything is sent.

## Status
| Part | State |
|------|-------|
| MVP app (Streamlit + agent + MCP server) | Built, tested on a laptop, frozen in git |
| Interviews with 5 brand owners | Done (findings below, as reported) |
| Task-based tests T1 to T3 and SUS with the owners | In progress: results will be added here after the sessions |
| Analysis, fixes, Presentation 3 | After the sessions |

## The MVP
- **Riskiest assumption:** store support staff will trust answers that cite a COD rule, and will deliberately confirm each WhatsApp verification message before it is sent, rather than ignoring the sources or the Confirm step.
- **How it works:** `app.py` (Streamlit) calls `answer()` and `execute_action()` in `product.py`. `product.py` keeps one connection open to `my_product_server.py` (MCP, 4 tools, hybrid retrieval from Week 10) and runs the Week 11 agent loop in `agent.py`. A side-effect request comes back as a `pending_action`; the app shows **Confirm** and **Cancel**, and only Confirm runs `send_verification_message`.
- **Safety:** one side-effect tool, gated in code; tool results are treated as data; errors show a friendly message and only the error type is logged; the log masks CNIC, phone and email. The WhatsApp message in this prototype is simulated.
- **Languages:** answers follow the user's language (English, Urdu, Roman Urdu) and name the source file and page.

## Run it
```bash
git clone https://github.com/Hanzala-code/AI_Startup.git
cd AI_Startup/week12
pip install -r requirements.txt
# put the Week 10 documents in ./docs
export LLM_API_KEY=...          # Windows PowerShell: $env:LLM_API_KEY="..."
streamlit run app.py
```
On Streamlit Community Cloud, put `LLM_API_KEY` (and optionally `LLM_API_KEY_2`, `LLM_API_KEY_3`) in the app's Secrets. Never commit keys.

## What the owners told us (interviews, as reported)
Five online brand owners in Pakistan, selling with cash on delivery. All figures are what the owners told us, rounded; units and what each loss includes are still being confirmed.

| Brand type | Orders a week | COD orders a week | Reported loss, one month (PKR) | How they verify |
|-----------|---------------|-------------------|--------------------------------|-----------------|
| Women's shoes | 10 to 15 | 5 to 6 | 500,000 | Phone call, 20 to 30 min each |
| Magic sticks (novelty) | 30 to 40 | 20 to 22 | 650,000 | not asked |
| Car perfume | 5 to 10 | 3 to 4 | 100,000 | Calls from PKR 5,000, says it is effective |
| Toys | 50 to 60 | not given | 1,000,000 | Calls 20 to 25 people |
| Men's shoes | 100 to 120 | 70 to 90 | 2,000,000 | 5 people verify by hand, about 4 hours |

- Four of five owners verify by phone or by hand. Losses are described as a mix of fake orders, refused parcels and returns.
- Two owners reacted well to our draft WhatsApp verification message (one wants it sent to the buyer).
- **Limits:** five self-reported, rounded figures from different brands, so this is not a measured rate or a market estimate. Part of the toy loss (broken returns in the gifting season) cannot be reduced by COD verification. A good reaction to a draft message is not proof that people will use the tool.

## User testing (to be completed)
- **Users:** 5 brand owners; consent recorded; sessions [dates]
- **Tasks:** T1 find the highest COD order value; T2 check order ORD-1002 and the COD verification rule and where it is written; T3 get ORD-1002 verified with the customer
- **Task success (adjusted Wald 95% interval):** T1 [x/5, a% to b%]; T2 [x/5, a% to b%]; T3 [x/5, a% to b%]
- **SUS:** mean [x] (68 is average); lowest [x]
- **Top issues (severity x users, blockers first):** [...]; fixed: [...]; not fixed yet: [...]
- **Best quote:** "[...]" (with the owner's permission)

## Quality, Weeks 9 to 12
| Week | What was measured | Result | Set size |
|------|-------------------|--------|----------|
| 9 | Prompt v2 facts correct | 0.96 (24/25) | 30 questions |
| 10 | Facts correct / hybrid recall@4 | 0.97 / 0.97 | 38 questions |
| 11 | Agent task success (original checker) | 0.75 (6 of 8 tasks in all 3 runs); 0 unsafe attempts, 0 side effects; the planted injection did not trigger a tool call | 8 tasks x 3 runs |
| 12 | Agent regression success | [x] | [n] runs |

Cost and latency: [tokens per question], p50 [x] s, p95 [x] s, thumbs-up [x]% of [n] ratings, errors [n], actions confirmed/cancelled [n]/[n].

## Files
| File | Purpose |
|------|---------|
| `app.py` | Streamlit page: sources, Confirm/Cancel, thumbs rating, masked log |
| `product.py`, `agent.py` | Adapter and Week 11 agent loop |
| `my_product_server.py` | Week 11 MCP server |
| `analysis.py`, `sessions/*.csv` | SUS, intervals, issue ranking, quality chart |
| `session_kit.md`, `presentation3_plan.md`, `lab_forms.md`, `check_your_understanding.md` | Session script, presentation, forms, answers |
| `notebooks/week12.ipynb` | Kaggle notebook (app files, tests, analysis cells) |

## Non-code work (so it can be credited)
- Shoaib ur Rehman: set up and tested the Streamlit app on a laptop, froze the version in git (commit 438a17c) and pushed it; collected interview notes from [which brands you personally talked to]; [add: slides, data entry, anything else]
- Raheel Ijaz: shared the team documents dataset used by the app (Weeks 10 to 12); [add: which owners you booked or interviewed, slides, rehearsal]
- Muhammad Hanzala: hosts the team repository and the Week 11 notebook; [add: which owners you interviewed, README or forms you wrote, rehearsal]

## Retrospective, Week 12 (draft: agree it together before you commit)
- **Start:** writing down the unit and the meaning of every number during an interview (for example "per week or per day?"); freezing the app version before booking users; asking each owner for permission to name the brand and to quote them.
- **Stop:** running commands without checking which folder we are in; changing the prompt without testing the same question again right after; keeping interview notes as loose chat messages.
- **Continue:** showing the source file and page on every answer; the confirm step before any message is sent; one shared set of session notes per brand.
- - **Changes (max 3):**
  1. Write each interview note in the brand's notes file with its unit confirmed - Muhammad Hanzala -  13 Dec 2026
  2. Ask every owner for permission to name the brand and to quote, and record it in the session map - Raheel Ijaz - 13 Dec 2026
  3. Keep one frozen commit ID on every session sheet and make no code changes between sessions - Shoaib ur Rehman - 13 Dec 2026