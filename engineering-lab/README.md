# Engineering lab

Technical experiments, written down so that someone else could repeat them.

No experiment has been completed here yet. This page lists the open questions, and results are added only after they are measured.

## Open tracks

| Track | First question | Status |
| --- | --- | --- |
| LLM evaluation | Which checks catch a wrong answer? | Open |
| RAG retrieval optimization | Which chunks deserve the context window? | Open |
| Vector database comparisons | What does recall cost in milliseconds? | Open |
| Model inference cost | When is the smaller model good enough? | Open |
| Prompt engineering | Does the change survive a fixed test set? | Open |
| Speech-to-text evaluation | What breaks on code-mixed speech? | Open |
| API latency benchmarking | Where do the slow requests spend time? | Open |
| AI reliability and hallucination testing | When should a system refuse to answer? | Open |

## Earlier measurements in project repositories

These were made inside projects, not as lab experiments, but they are where two of the tracks start.

- **Speech to text:** [exploratory Whisper baselines](https://github.com/Sandhya152004/sakshi-call-auditor/blob/main/docs/eval_report.md) on Bengali-English speech, with a diagnosis of why the error rates were so high.
- **AI reliability:** [the semantic cache evaluation](https://github.com/Sandhya152004/LLM-Semantic_Cache/tree/main/my-cache/eval), which tests lookalike questions that must not share an answer.

## Adding an experiment

1. Copy [`experiments/TEMPLATE.md`](experiments/TEMPLATE.md) to `experiments/NNN-short-name/README.md`, counting up from `001`.
2. Fill in the objective, hypothesis and methodology **before** running anything.
3. Keep the code and raw results in the same folder, so every number can be traced.
4. Change the track's status above to *Running*, then to a link once it is finished.

An experiment that disproves its hypothesis is still a result. Keep it.
