# Week 10 standup (RAG)
- Done: loaded 27 pages (11 files), chunked at 800, built dense / BM25 / hybrid + ChromaDB, cited JSON answers, 38-question eval.
- Numbers: recall@4 dense 0.939 / BM25 0.970 / hybrid 0.970; facts 0.970 +/- 0.058; source cited 0.939 +/- 0.081; refusals 5 of 5; valid JSON 38 of 38.
- Worst failures: new-customer question (retrieval, fixed by k = 6); wallets question (cited a different file with the same fact, labelling issue).
- Risks: free-tier rate limits (spread across members' keys); documents are illustrative until the merchant's real policies replace them.
- Next (Week 11): list 3 actions for tools/MCP (look up order status, calculate refund, send a reminder), mark which need human confirmation; grow eval to 40 questions incl. action questions.
