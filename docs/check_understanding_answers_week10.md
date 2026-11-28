# Week 10 Check Your Understanding: Shoaib ur Rehman
(Raheel and Hanzala: write your own answers in your own words under your own names. Do not copy these.)

1. **Why RAG beats pasting all documents into the system prompt.** A real store has far more policy text than fits in a prompt, and every call would pay for all of it (cost, latency, and the model gets distracted by irrelevant text). RAG sends only the 4 most relevant passages, so calls are cheaper and faster, the documents can grow without changing the prompt, an update means re-indexing one file, and every answer can cite the page it came from.
2. **Memory for 50,000 chunks x 384 dimensions, float32.** 50,000 x 384 x 4 bytes = 76,800,000 bytes = **76.8 MB**.
3. **BM25 IDF for a term in 1 of 1,000 chunks.** IDF = ln((N - n + 0.5)/(n + 0.5) + 1) = ln((1000 - 1 + 0.5)/(1 + 0.5) + 1) = ln(666.33 + 1) = ln(667.33) = **about 6.50**.
4. **Ranks 2, 1, not retrieved, 4, 1.** Recall@3: ranks 2, 1 and 1 are inside the top 3, so 3 of 5 = **0.60**. MRR = (1/2 + 1/1 + 0 + 1/4 + 1/1) / 5 = 2.75 / 5 = **0.55**.
5. **Wrong answer but gold passage ranked first.** Fix **generation**: retrieval did its job, so change the prompt (copy numbers exactly, cite the passage that holds them), the model, or the output checks.
6. **Why enforce permissions by filtering the search.** A prompt instruction is only a request; the model can be tricked by a prompt injection or simply make a mistake, and once a restricted passage is in the context it can leak. If the search filters by metadata (for example role or merchant id) the forbidden text never reaches the model, so it cannot be revealed.
