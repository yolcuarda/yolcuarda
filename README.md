## Arda Yolcu

Computer Engineering student at İnönü University, aiming to become an AI engineer.

[![LinkedIn](https://img.shields.io/badge/LinkedIn-0A66C2?style=for-the-badge)](https://www.linkedin.com/in/ardayolcu/)

I work on retrieval and RAG. I like measuring things before believing them: held-out test sets, confidence intervals, stated limitations.

<p>
  <img alt="Python, PyTorch, Java" src="https://skillicons.dev/icons?i=py,pytorch,java">
</p>

##  Projects

##  [lecture-slide-search](https://github.com/yolcuarda/Lecture-Slide-Search)

Ask a question about your course slides and get the 5 most relevant pages, plus the slide sentences that best answer it. Answers are quoted from the slides, not generated.

- **Hybrid search + reranker:** semantic similarity and BM25 find 30 candidates, a cross-encoder re-ranks them.
- **Knows when to stay silent:** low-scoring results are hidden or flagged.
- **Handles Turkish typed without Turkish characters.**

###  Results on 45 held-out questions

![Hit@1 0.73](https://img.shields.io/badge/Hit%401-0.73-1f6feb?style=for-the-badge) ![Hit@5 0.93](https://img.shields.io/badge/Hit%405-0.93-2ea44f?style=for-the-badge) ![MRR 0.83](https://img.shields.io/badge/MRR-0.83-8957e5?style=for-the-badge)

95% CI: Hit@1 0.59–0.84, Hit@5 0.82–0.98, MRR 0.74–0.91. Questions were collected from classmates and never used for tuning. The set is small, so hit rates may be optimistic.

<details>
<summary><h3>⚙️ How it works (click to open)</h3></summary>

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

##  [turkish-task-extraction-eval](https://github.com/yolcuarda/turkish-task-extraction-eval)

Paste a free-form Turkish brain dump and get a prioritized task list. An LLM extracts the tasks; plain Python resolves deadlines and ranks them.

- **Golden set:** 25 synthetic Turkish dumps with 134 hand-corrected tasks.
- **Model comparison:** gemma3:4b and qwen2.5:7b on an 8 GB laptop GPU vs. gpt-oss-120b via API, 3 runs each.
- **LLM judge checked against human labels** before its scores were used.

###  Dates correct end to end

![gpt-oss-120b 87.9%](https://img.shields.io/badge/gpt--oss--120b-87.9%25-2ea44f?style=for-the-badge) ![qwen2.5:7b 76.6%](https://img.shields.io/badge/qwen2.5%3A7b-76.6%25-1f6feb?style=for-the-badge) ![gemma3:4b 63.8%](https://img.shields.io/badge/gemma3%3A4b-63.8%25-8957e5?style=for-the-badge)

One small synthetic set labeled by one person, so these numbers compare models on this task only.

<details>
<summary><h3>⚙️ How it works (click to open)</h3></summary>

```mermaid
flowchart TD
    D[Turkish brain dump] --> E["LLM extracts tasks<br/>JSON: title, deadline phrase, dependencies"]
    E --> R["Python resolves deadlines<br/>'perşembe', 'haftaya' → dates"]
    R --> K["Deterministic ranking<br/>deadline, effort, importance"]
    K --> L[A/B/C task list]
    L -->|on request| G[LLM step-by-step guide]
    E -.-> M["Eval: match to golden tasks<br/>multilingual-e5, cosine ≥ 0.895"]
    M -.-> S[Coverage, date accuracy, Kendall tau]
    G -.-> J["LLM judge, checked against<br/>human labels (kappa)"]
```

</details>

##  Currently exploring

- Learned sparse retrieval (SPLADE, UniCoil) compared with BM25
- Retrieval evaluation: how unjudged documents affect nDCG

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/yolcuarda/yolcuarda/main/goblin-dark.svg">
  <img alt="A pixel goblin walking across my contribution graph, stealing the green squares and gold coins into its sack" src="https://raw.githubusercontent.com/yolcuarda/yolcuarda/main/goblin.svg">
</picture>
