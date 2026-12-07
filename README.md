## Arda Yolcu

3rd-year Computer Engineering student at İnönü University, aiming to become an AI engineer.

[![LinkedIn](https://img.shields.io/badge/LinkedIn-0A66C2?style=for-the-badge)](https://www.linkedin.com/in/ardayolcu/)

I work on retrieval and RAG. I like measuring things before believing them: held-out test sets, confidence intervals, stated limitations.

<p>
  <img alt="Python, PyTorch, Java" src="https://skillicons.dev/icons?i=py,pytorch,java">
</p>

## Projects

### [lecture-slide-search](https://github.com/yolcuarda/Lecture-Slide-Search)

Ask a question about your course slides and get the 5 most relevant pages, plus the slide sentences that best answer it. No LLM writes the answer, so nothing is made up.

- **Hybrid search + reranker:** semantic similarity and BM25 find 30 candidates, a cross-encoder re-ranks them.
- **Knows when to stay silent:** low-scoring results are hidden or flagged.
- **Handles Turkish typed without Turkish characters.**

| Held-out test, 45 questions | Hit@1 | Hit@5 | MRR |
|---|---|---|---|
| Score (95% CI) | 0.73 (0.59–0.84) | 0.93 (0.82–0.98) | 0.83 (0.74–0.91) |

<sub>Questions were collected from classmates and never used for tuning. The set is small, so hit rates may be optimistic.</sub>

<details>
<summary>How it works</summary>

```mermaid
flowchart TD
    Q[Question] --> S["Semantic search<br/>multilingual-e5-base, 65%"]
    Q --> B["Keyword search<br/>BM25, 35%"]
    S --> C[Top 30 pages]
    B --> C
    C --> R["Reranker<br/>bge-reranker-v2-m3"]
    R -->|score high enough| A[Pages and best sentences]
    R -->|score too low| N[No answer]
```

</details>

## Currently exploring

- Learned sparse retrieval (SPLADE, UniCoil) compared with BM25
- Retrieval evaluation: how unjudged documents affect nDCG

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/yolcuarda/yolcuarda/main/goblin-dark.svg">
  <img alt="A pixel goblin walking across my contribution graph, stealing the green squares and gold coins into its sack" src="https://raw.githubusercontent.com/yolcuarda/yolcuarda/main/goblin.svg">
</picture>
