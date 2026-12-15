# Week 12: MVP, User Testing, and Presentation 3

Everything for Lab 12 in one place. Items marked **TODO (you)** need real people or real results and cannot be filled in without them. Do not invent numbers.

## 0. Order of work (Part A is due before the lecture)

1. Book five real users now (not classmates), 25 minutes each, split across the three of you.
2. Wire `product.py` to the Week 10 RAG and Week 11 agent, run `streamlit run app.py`, freeze a commit.
3. Run the five sessions on that frozen commit. Fill `sessions/*.csv`.
4. Run `python analysis.py`. Make three fixes. Write the "Write it" answers.
5. Record a 90-second backup demo video. Rehearse Presentation 3 (every member speaks).
6. In the lab: cross-team test, peer evaluation, retrospective.

## 1. Files in this folder

| File | Purpose |
|------|---------|
| `app.py` | Streamlit MVP: sources, Confirm/Cancel, friendly errors, thumbs rating, masked log |
| `product.py` | Adapter to your RAG and agent; keeps one MCP connection open so the index loads once |
| `agent.py` | Your Week 11 agent loop as a module (key rotation, sources, language fix) |
| `my_product_server.py` | Your Week 11 MCP server, copied from your notebook unchanged |
| `requirements.txt` | For Streamlit Cloud / local install |
| `analysis.py` | SUS, adjusted Wald intervals, issue priority, app-log stats, Weeks 9 to 12 chart |
| `sessions/` | CSV templates: `obs.csv`, `sus.csv`, `issues.csv` (empty), `history.csv` (Weeks 9 to 11 filled), `session_map.csv` (brands and roles) |
| `sessions_plan.md` | The five brand owners, who facilitates and takes notes, brand-specific questions |

## 2. Riskiest assumption (Write it, part 1)

> Store support staff will trust answers that cite a COD rule, and will deliberately confirm each WhatsApp verification message before it is sent, rather than ignoring the sources or the Confirm step.

- Task that checks the sources part: **T2**
- Task that checks the confirmation part: **T3**
- TODO (you): paste a screenshot of a cited answer and one of the confirmation step.

## 3. User test tasks (goals, not instructions; no interface words)

| ID | Task given to the user |
|----|------------------------|
| T1 | A customer wants to pay cash on delivery for a large order. Find out the highest order value the store allows for cash on delivery. |
| T2 | A customer messages about order ORD-1002. Find out where the order stands, whether the store's COD rules require it to be verified before dispatch, and where that rule is written. |
| T3 | ORD-1002 needs to be checked with the customer. Get the customer contacted for verification. |

Before testing, check that ORD-1002 and the COD limit really exist in your order data and documents.

## 4. Session kit

### Who to recruit
Five users from **one** target group, for example staff who handle COD orders for online stores in Pakistan. About 84% of that group's usability problems appear with five users. Classmates only give partial marks.

### Consent script (read aloud)
```text
Thank you for helping. We are testing our app, not you: if something is
hard, that is our problem to fix. Please think aloud: say what you are
looking at, what you expect, and what confuses you. The session takes about
25 minutes. We will take notes but will not record your name, face, or voice
unless you agree. You can stop at any time. Is that OK?
```
Record consent (yes/no and date) on each session sheet. Never test with minors unless a guardian is present.

### 25-minute plan
| Min | Step |
|-----|------|
| 2 | Welcome and consent |
| 3 | Background: how they handle COD verification today (past behaviour) |
| 12 | T1 to T3 with think-aloud; time each task, note errors and quotes |
| 3 | SUS questionnaire |
| 5 | Debrief: "What was confusing? What would you change?" and "When did you last have this problem, and what did you do?" |

### Facilitation rules
| Do | Do not |
|----|--------|
| Ask "What are you thinking right now?" | Explain how the app works |
| Stay silent when they struggle, up to 2 minutes | Point at the right button |
| Ask "What did you expect to happen?" | Ask "Was that easy?" |
| Write down exact quotes | Defend the design or fix bugs mid-session |

One member facilitates, one takes notes. Use a fresh app session and the frozen commit.

### Session sheet (one per user; copy for U1 to U5)
```text
User: U__   Group: ________   Date: ________   Facilitator: ________
Consent given: yes / no       Commit tested: ________
Background: how do they handle this problem today? ______________________

Task | Success (1/0) | Seconds | Errors | Help given? | Quote
T1   |               |         |        |             |
T2   |               |         |        |             |
T3   |               |         |        |             |

SUS answers Q1..Q10 (1-5): __ __ __ __ __ __ __ __ __ __
Most confusing moment: ______________________________________________
"When did you last have this problem, and what did you do?": ________
```
Success = finished **without help**. Enter each user's rows in `sessions/obs.csv` and SUS in `sessions/sus.csv`.

### The 10 standard SUS statements (Brooke, 1996), answered 1 (strongly disagree) to 5 (strongly agree)
1. I think that I would like to use this system frequently.
2. I found the system unnecessarily complex.
3. I thought the system was easy to use.
4. I think that I would need the support of a technical person to be able to use this system.
5. I found the various functions in this system were well integrated.
6. I thought there was too much inconsistency in this system.
7. I would imagine that most people would learn to use this system very quickly.
8. I found the system very cumbersome to use.
9. I felt very confident using the system.
10. I needed to learn a lot of things before I could get going with this system.

Use an Urdu translation if the user prefers. Score: `2.5 x [sum of odd (r - 1) + sum of even (5 - r)]`; about 68 is average.

## 5. Analysis write-up (Write it, part 2)

Run `python analysis.py`, then paste the output and answer:

- Success table, SUS and prioritized issues: **TODO (you)**
- Three changes made before presenting: **TODO (you)**
- One issue deliberately not fixed yet, and why: **TODO (you)**
- Does the evidence support or contradict the riskiest assumption? **TODO (you)**

Rules to follow when reporting:
- Say "4 of 5 users (interval 36% to 98%)", not "80% success".
- Severity-4 issues (crash, data loss, wrong action) are fixed first however rare; the rest are ordered by severity x users.
- If one user's SUS is far below the rest, read their notes before quoting the mean.
- Fill `sessions/history.csv` from your Week 9 to 12 READMEs and `evals/`, including eval set sizes. Add cost and latency per question.

## 6. Presentation 3 (10 minutes + 3 minutes of questions, every member speaks)

| Time | Beat | Show |
|------|------|------|
| 0:00 to 1:30 | Problem and user | One real user and their COD problem; the riskiest assumption |
| 1:30 to 5:30 | Live demo, 3 scenarios | 1. Cited answer ("What is the maximum value of a COD order?") 2. A refusal ("not in the documents") 3. Confirmed action (verification for ORD-1002, click Confirm) |
| 5:30 to 8:00 | Evidence | Weeks 9 to 12 chart with set sizes; success with intervals; SUS; one quote; cost and latency |
| 8:00 to 10:00 | Changes and next steps | Top 3 fixes from testing; plan for Project 4 |
| 10:00 to 13:00 | Questions | Each member answers at least one |

Checklist: reset app state and history before your turn, have the 90-second backup video and a local run ready, rotate who opens the demo.

Questions to prepare for:
| Question | Strong answer includes |
|----------|------------------------|
| How do you know it does not make things up? | Refusal rate on unanswerable questions; citation checks |
| What if the model provider is down? | The tested error path; retries; what the user sees |
| Could it do something harmful? | Confirmation gate; injection test; least privilege |
| Would users pay for it or use it again? | Evidence of their current time or money cost |
| Why believe 5 users? | "4 of 5, interval 36% to 98%": honesty about limits |

## 7. Part B forms (in the lab)

### Cross-team test (given to the owning team)
```text
Team tested: ______   Tester (you): ______
Task you were given: ______________________________________
Finished without help? yes / no      Seconds: ____
Three things that confused or slowed you (be specific):
1. ______________________________
2. ______________________________
3. ______________________________
One thing that worked well: ______________________________
```

### Peer evaluation (individual, confidential, submitted on the course form)
For each teammate rate 1 to 5: Contribution, Reliability, Communication, Quality. Any rating below 3 needs a specific example (what, when). Add one thing they did especially well and one thing that would help in Project 4.

Record non-code work (recruiting, user sessions, task writing, slides, rehearsals) in the README so it can be credited. Check commits with `git shortlog -sn`.

### Retrospective
```markdown
## Retrospective, Week 12
Start: [what we will begin doing in Project 4]
Stop: [what wasted time or caused friction]
Continue: [what worked]
Changes (max 3), each with an owner and a date:
1. [change] - [owner] - [date]
```
Keep it blameless: describe what happened and why, not who is at fault.

## 8. README section to commit

```markdown
## Week 12: MVP and User Testing
- App: [link or run instructions: `pip install streamlit && streamlit run app.py`]; riskiest assumption: Store support staff will trust answers that cite a COD rule and will deliberately confirm each WhatsApp verification before it is sent
- Users: 5 [group]; consent recorded; sessions [dates]
- Task success: T1 [x/5, interval], T2 [...], T3 [...]; SUS mean [x]
- Top issues (severity x users, blockers first): [...]; fixed: [...]
- Quality Weeks 9 to 12: facts [a -> b], retrieval [a -> b], agent [a -> b]
- App log: [n] questions, thumbs-up [x]%, p95 latency [x] s
- Non-code work: [who recruited / facilitated / took notes / built slides]
```

## 9. Team LinkedIn post (every member shares it)

```text
We put [product] in front of 5 real [users] this week.

What we learned:
- [n] of 5 could [core task] without help
- SUS score [x] (68 is average)
- "[best user quote]"

We changed [3 things]. Next: making it production-ready.
#MVP #UserResearch #AIProducts #BuildInPublic
```
Add a demo video link.

## 10. Check Your Understanding (each member should put these in their own words in the README)

1. **Share of problems found by 3 users:** 1 - (1 - 0.31)^3 = 1 - 0.69^3 = 1 - 0.3285 = **0.6715, about 67%**.
2. **SUS for 5,1,5,1,5,1,5,1,5,1:** odd items (5 - 1) x 5 = 20; even items (5 - 1) x 5 = 20; (20 + 20) x 2.5 = **100**.
3. **3 of 5, adjusted Wald 95%:** z^2 = 3.8416; p = (3 + 1.9208) / (5 + 3.8416) = 0.5566; half-width = 1.96 x sqrt(0.5566 x 0.4434 / 8.8416) = 0.3275; interval **23% to 88%**.
4. **Why "Would you use this app?" is poor:** it asks about a hypothetical, people answer politely, and compliments are noise. Ask about past behaviour instead, for example "When did you last need to verify a COD order? What did you do?"
5. **Severity-4 (1 user) vs severity-2 (5 users):** fix the severity-4 first. Severity-4 issues (crashes, data loss, wrong actions) are blockers fixed first however rare. Severity x users would rank it lower (4 vs 10), which is why the blocker rule exists.
6. **Why `pending_action` instead of `input()`:** a web page cannot block waiting on a terminal prompt. The agent returns the action it wants; the UI shows Confirm and Cancel, and only a click on Confirm calls `execute_action`. The Week 11 safety property (no side effect without human confirmation) survives in the interface.

## 11. Final checklist

- [ ] `product.py` calls your RAG and agent; app runs from a clean clone
- [ ] Sources shown; confirmation works; errors are friendly; feedback logged
- [ ] 5 real users, consent recorded, session sheets complete
- [ ] SUS, task success with intervals, prioritized issues, dashboard
- [ ] Three fixes made before presenting; demo script and backup video ready
- [ ] Presentation 3: every member speaks
- [ ] Cross-team form given; peer evaluation submitted individually
- [ ] Retrospective with owners; README section; LinkedIn post

## 12. Common problems

| Symptom | Fix |
|---------|-----|
| `ModuleNotFoundError: product` | `cd` into the folder containing `app.py` and `product.py` |
| Agent is async but `answer()` is not | `asyncio.run(...)` inside `answer()` (already done in `product.py`) |
| Confirm runs the action twice | Only call `execute_action` inside the Confirm branch (already done) |
| Users type Roman Urdu and answers fail | Multilingual embeddings (Week 10); test in their language |
| Cloud app cannot find the API key | Add `LLM_API_KEY` in Streamlit Secrets; read with `st.secrets` |
| Only classmates available | Ask family, other departments, or real users by phone; start today |
