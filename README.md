## Arda Yolcu

3rd-year Computer Engineering student at İnönü University, aiming to become an AI engineer.

[![LinkedIn](https://img.shields.io/badge/LinkedIn-0A66C2?style=for-the-badge)](https://www.linkedin.com/in/ardayolcu/)

I work on retrieval and RAG. I like measuring things before believing them: held-out test sets, confidence intervals, stated limitations.

<p>
  <img alt="Python, PyTorch, Java" src="https://skillicons.dev/icons?i=py,pytorch,java">
</p>

## Projects

**[lecture-slide-search](https://github.com/yolcuarda/Lecture-Slide-Search)**: question-based search over course slides. BM25 and semantic retrieval with a cross-encoder reranker, and it can say "no answer". Hit@5 0.93 on a small held-out set of 45 questions.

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

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/yolcuarda/yolcuarda/main/goblin-dark.svg">
  <img alt="A pixel goblin walking across my contribution graph, stealing the green squares into its sack" src="https://raw.githubusercontent.com/yolcuarda/yolcuarda/main/goblin.svg">
</picture>
