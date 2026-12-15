## Week 12: MVP and User Testing

### The MVP
- **Product:** AI Revenue Protection for Pakistani e-commerce: a COD order-support and verification assistant for store support staff.
- **App:** [Streamlit Community Cloud link, or run instructions below]
- **Riskiest assumption:** Store support staff will trust answers that cite a COD rule and will deliberately confirm each WhatsApp verification message before it is sent, rather than ignoring the sources or the Confirm step.
- **How it works:** `app.py` (Streamlit) calls `answer()` and `execute_action()` in `product.py`. `product.py` keeps one connection open to `my_product_server.py` (MCP, 4 tools, hybrid retrieval from Week 10) and runs the Week 11 agent loop in `agent.py`. A side-effect request comes back as a `pending_action`; the app shows **Confirm** and **Cancel**, and only Confirm runs `send_verification_message`.
- **Safety:** one side-effect tool, gated in code; tool results are treated as data; errors show a friendly message and log only the error type; the log masks CNIC, phone and email.

### Run it
```bash
git clone https://github.com/Hanzala-code/AI_Startup.git
cd AI_Startup/week12
pip install -r requirements.txt
# put the Week 10 documents in ./docs (do NOT include the Week 11 test file courier_update.txt)
export LLM_API_KEY=...          # Windows PowerShell: $env:LLM_API_KEY="..."
streamlit run app.py
```
On Streamlit Community Cloud, put `LLM_API_KEY` (and optionally `LLM_API_KEY_2`, `LLM_API_KEY_3`) in the app's Secrets. Never commit keys.

### User testing
- **Users:** 5 brand owners in Pakistan who sell with cash on delivery; consent recorded; sessions [dates].

| ID | Brand type | Reported loss, one month (PKR) | Facilitator | Notes taker |
|----|-----------|--------------------------------|-------------|-------------|
| U1 | Women's shoes | 500,000 | Shoaib ur Rehman | Raheel Ijaz |
| U2 | Magic sticks (novelty) | 650,000 | Raheel Ijaz | Muhammad Hanzala |
| U3 | Car perfume | 100,000 | Muhammad Hanzala | Shoaib ur Rehman |
| U4 | Toys | 1,000,000 | Shoaib ur Rehman | Muhammad Hanzala |
| U5 | Men's shoes | 2,000,000 | Raheel Ijaz | Shoaib ur Rehman |

  Losses are as reported by the owners (currency assumed PKR: confirm) and total PKR 4,250,000 for the five brands in one month. Brand names are used only where the owner agreed: [yes/no per brand].
- **Tasks:** T1 find the highest COD order value; T2 check order ORD-1002 and the COD verification rule and where it is written; T3 get ORD-1002 verified with the customer.
- **Task success (adjusted Wald 95% interval):** T1 [x/5, a% to b%]; T2 [x/5, a% to b%]; T3 [x/5, a% to b%]
- **SUS:** mean [x] (68 is average); lowest [x] from [U?], notes: [...]
- **Top issues (severity x users, blockers first):** [...]
- **Fixed before presenting:** [1] [2] [3]. **Not fixed yet, and why:** [...]
- **Best quote:** "[...]"

### What the owners told us (interviews, as reported, not yet confirmed)
| Brand type | Orders a week | COD orders a week | Reported loss, one month (PKR) | How they verify |
|-----------|---------------|-------------------|--------------------------------|-----------------|
| Women's shoes | 10 to 15 | 5 to 6 | 500,000 | Phone call, 20 to 30 min each |
| Magic sticks (novelty) | 30 to 40 | 20 to 22 | 650,000 | not asked |
| Car perfume | 5 to 10 | 3 to 4 | 100,000 | Calls from PKR 5,000, says it is effective |
| Toys | 50 to 60 | not given | 1,000,000 | Calls 20 to 25 people |
| Men's shoes | 100 to 120 | 70 to 90 | 2,000,000 | 5 people verify by hand, about 4 hours |

- Four of five owners verify by phone or by hand; losses are described as a mix of fake orders, refused parcels and returns; two owners reacted well to our draft WhatsApp verification message (one wants it sent to the buyer).
- Limits: five self-reported, rounded figures from different brands; units and what each loss includes are still being confirmed. Part of the toy loss (broken returns in gifting season) cannot be reduced by COD verification.
- Details: `session_notes/brand_comparison.md`.

### Quality, Weeks 9 to 12
| Week | What was measured | Result | Set size |
|------|-------------------|--------|----------|
| 9 | Prompt v2 facts correct | 0.96 (24/25) | 30 questions |
| 10 | Facts correct / hybrid recall@4 | 0.97 / 0.970 | 38 questions |
| 11 | Agent task success (original checker) | 0.75 (rescored 0.92) | 8 tasks x 3 runs |
| 12 | Agent regression success | [x] | [n] runs |

Cost and latency: [tokens per question], p50 [x] s, p95 [x] s, thumbs-up [x]% of [n] ratings, errors [n], actions confirmed/cancelled [n]/[n].

### Non-code work (so it can be credited)
- Shoaib ur Rehman: [recruited / facilitated U1 and U4 / took notes U3 and U5 / ...]
- Raheel Ijaz: [recruited / facilitated U2 and U5 / took notes U1 / ...]
- Muhammad Hanzala: [recruited / facilitated U3 / took notes U2 and U4 / slides ...]
(Edit to what actually happened.)

### Files
`app.py`, `product.py`, `agent.py`, `my_product_server.py`, `analysis.py`, `requirements.txt`, `sessions/*.csv`, `feedback_log.csv`, `week12_agent_regression.csv`, `week12_agent_traces.json`, `notebooks/week12.ipynb`, `quality_weeks_9_12.png`.

### Retrospective, Week 12
- **Start:** [...]
- **Stop:** [...]
- **Continue:** [...]
- **Changes (max 3):** 1. [change] - [owner] - [date]

### Team LinkedIn post
```text
We put [product] in front of 5 real [users] this week.

What we learned:
- [n] of 5 could [core task] without help
- SUS score [x] (68 is average)
- "[best user quote]"

We changed [3 things]. Next: making it production-ready.
#MVP #UserResearch #AIProducts #BuildInPublic
```
(Add the demo video link; every member shares it.)
