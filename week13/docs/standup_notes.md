# Week 13 standup notes

| Member | Done since the last standup | Doing next | Blocked by |
|---|---|---|---|
| Shoaib ur Rehman | Tests (18 passed); evaluation set and frozen baseline (23 of 23); MLflow comparison 120b against 20b; drift report; fixed the missing-key, scoring-format and rate-limit problems; GitHub Actions evidence (quality gate passed, Docker build 44 s, healthy after 35 s) | Green CI run link in the README; Week 9 and Week 12 data items | Earlier: missing API key in the window, no Docker on the laptop (solved by building on GitHub Actions) |
| Raheel Ijaz | Team documents dataset (the knowledge base); pushed the Week 13 commits to `week13-mlops`, opened pull request #1, created `break-the-gate` and pull request #2 (red CI run) | Check the expected answers against the documents; add Urdu and Roman Urdu questions | Own update at the next standup |
| Muhammad Hanzala | Hosts the team repository and the CI secrets | Own update at the next standup | Own update at the next standup |

## Decisions this week
1. Retrieval in the container is BM25 only (ADR 001): recall@4 was 0.970 for both BM25 and hybrid in Week 10, and the image stays small.
2. The full evaluation runs on every code push; accuracy may fall by one question, refusal accuracy may not fall at all, p95 latency may grow by 50% plus 0.5 s (ADR 002).
3. `gpt-oss-120b` stays the baseline model: 23/23 against 22/23 for `gpt-oss-20b` is within noise, and the one miss was a scoring artefact.
4. Scoring ignores formatting (spaces, thousands separators, percent) and accepts alternative wordings such as "3" or "three".
5. Docker evidence is produced on GitHub Actions, because Docker was not available on our laptops.
