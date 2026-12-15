# Presentation 3 plan (10 minutes + 3 minutes of questions; every member speaks)

Suggested speakers (rotate if you wish): **Member 1** Shoaib ur Rehman, **Member 2** Raheel Ijaz, **Member 3** Muhammad Hanzala. Whoever presented last time opens the demo.

## Timing and slides

| Time | Slide | Speaker | Content |
|------|-------|---------|---------|
| 0:00 to 1:30 | 1. Problem and user | Member 1 | One real user (store owner or support agent) and their COD problem, in their words. Five brand owners (shoes, toys, car perfume, novelty items) reported losing between PKR 100,000 and 2,000,000 in one month, PKR 4.25 million in total, as reported by them (name a brand only with permission). The riskiest assumption in one sentence |
| 1:30 to 5:30 | 2. Live demo, 3 scenarios | Member 2 (drives), Member 3 (narrates) | (a) cited answer: "What is the maximum value of a COD order?" (b) refusal: "Do you offer EMI or installment plans?" (c) confirmed action: verification for ORD-1002, click Confirm, then show Cancel does nothing |
| 5:30 to 8:00 | 3. Quality, Weeks 9 to 12 | Member 3 | Chart with set sizes (30, 38, 24 runs, Week 12 runs). Facts 0.96 (Week 9), 0.97 (Week 10); retrieval recall 0.97; agent success 0.75 (Week 11) then Week 12 result. Cost and latency per question |
| | 4. User testing evidence | Member 1 | "x of 5 users (interval a% to b%)" per task; SUS mean and the lowest score; one real quote |
| 8:00 to 10:00 | 5. What we changed, what is next | Member 2 | Top 3 fixes made after the sessions; the issue we did not fix and why; Project 4 plan |
| 10:00 to 13:00 | Questions | all | Each member answers at least one |

## Numbers you can already state (from your notebooks)
| Week | Result | Set size |
|------|--------|----------|
| 9 | Prompt v2 facts 24/25 (0.96); valid JSON 1.00; tokens per call v1 103 in / 383 out, v2 767 in / 148 out | 30 questions |
| 10 | Facts 32/33 (0.97 +/- 0.06); correct source 31/33 (0.94); refusals 5/5; hybrid recall@4 0.970, MRR 0.932 | 38 questions |
| 11 | Agent success 0.75 (6 of 8 tasks in all 3 runs), tool recall 1.00, 0 unsafe attempts, 0 side effects; injection did not trigger a tool call | 8 tasks x 3 runs |
| 12 | TODO: regression result, SUS, task success with intervals, latency p50/p95, thumbs-up % | TODO |

Say "4 of 5 users (interval 36% to 98%)", never "80% success".

## Problem slide facts (as reported by the owners; confirm before using)
- Five brand owners in Pakistan reported losing between PKR 100,000 and 2,000,000 in one month, PKR 4.25 million in total, a mix of fake orders, refused parcels and returns.
- Four of five verify COD orders by phone or by hand. One reports 20 to 30 minutes per call; another says 5 people spend about 4 hours (unit to confirm).
- Two owners reacted well to our draft WhatsApp verification message; one wants it sent to the buyer.
- Honest limits: five self-reports, different brands, rounded numbers; broken toy returns are not fixed by verification.
- Use a brand name or a quote only with that owner's permission.

## Demo script (practise until it takes under 4 minutes)
1. Fresh session, history cleared, real documents loaded (NOT `courier_update.txt`).
2. "What is the maximum value of a COD order?" Point at the source line under the answer.
3. "Do you offer EMI or installment plans?" Point out the refusal and the WhatsApp suggestion.
4. "Send a WhatsApp verification message for order ORD-1002." Read the Confirm warning aloud. Click **Cancel** first (nothing happens), ask again, click **Confirm** (done once).
5. Show the thumbs rating and one line of `feedback_log.csv` (masked, no phone or CNIC).

## Backup plan
- 90-second screen recording of steps 2 to 4.
- Local run on a laptop in case Wi-Fi fails; keys for all three members.
- If the provider is slow or limited, show the saved trace file `week12_agent_traces.json`.

## Questions to prepare (answer with evidence)
| Question | Answer includes |
|----------|-----------------|
| How do you know it does not make things up? | 5 of 5 refusals (Week 10); sources shown on every answer; citation check 0.94 |
| What if the model provider is down? | Friendly error, no stack trace, error type logged; retries and key rotation |
| Could it do something harmful? | Confirmation gate in code; injection test in Week 11; only one side-effect tool; it never says a customer is risky |
| Would users pay or use it again? | Their current cost of COD verification from the sessions (Mom Test answers) |
| Why believe 5 users? | Intervals; 5 users find about 84% of one group's problems; we say what we cannot claim |
| Why Urdu and Roman Urdu? | Users type Roman Urdu; what the sessions showed; what we changed |

## Rubric reminder (10 marks)
Problem and user 1.5, live demo 2.5, evaluation evidence 2.0, user testing evidence 2.0, team delivery and questions 2.0.
