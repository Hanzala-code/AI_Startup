# ADR 001: Ship BM25-only retrieval in the container (dense embeddings optional)
Status: accepted, 2026-12-18

Context: Week 10 and Week 12 used hybrid retrieval (MiniLM embeddings + BM25).
The embedding model needs `sentence-transformers`, which pulls in PyTorch. That
makes the Docker image about 2 GB or more, slows every CI build, and downloads a
model at first start. Our own Week 10 measurement on 33 answerable questions
showed recall@4 of 0.970 for BM25 and 0.970 for hybrid (dense alone 0.939), and
MRR 0.955 for BM25 against 0.932 for hybrid. Our index is 27 chunks, held in
memory, rebuilt in under a second when the server starts. Deadline pressure and
free-tier CI minutes argue for a small image.

Decision: the container and CI use BM25 only. Dense retrieval stays in the code
behind `USE_DENSE=1` (install `sentence-transformers` yourself); the default is
off. The MLflow run records the choice as the parameter `retrieval`
(`bm25` or `hybrid`). The index lives in the memory of the MCP server process
and is rebuilt on start; there is no external vector database.

Consequences: a much smaller and faster image, and no model download. Paraphrased
or multilingual questions that share no words with the document (for example a
Roman Urdu question) may now be missed more often; the Week 10 gap was one
question. We must watch `answerable_accuracy` in MLflow, and if the document
collection grows or Roman Urdu questions fail, switch `USE_DENSE=1` and
accept the larger image. The index must be rebuilt on every container start.
