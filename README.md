<h3><picture>
  <source media="(max-width: 600px)" srcset="assets/hero-mobile.svg">
  <img src="assets/hero.svg" width="840" alt="Sandhya Gupta. Software Engineer, AI/ML Engineer, Product Builder. Building intelligent systems that solve problems beyond the notebook.">
</picture></h3>

I build LLM applications, machine-learning pipelines and the backends that put them to work. I am studying Data Science and Applications at IIT Madras and working as a Software Development Intern at Brillianse.ai.

[Portfolio](https://sandhya-portfolio.llm-cache.workers.dev) · [LinkedIn](https://www.linkedin.com/in/sandhya-gupta-a4aa00303) · [Email](mailto:sandhya.gupta.work@gmail.com)

<h3><picture>
  <source media="(max-width: 600px)" srcset="assets/building-mobile.svg">
  <img src="assets/building.svg" width="840" alt="Currently building">
</picture></h3>

<p>
<a href="https://github.com/Sandhya152004/sakshi-call-auditor"><img src="assets/cards/call-auditor.svg" width="417" alt="AI Call Auditor, version 0 in development. Checks loan-recovery calls against RBI guidelines. Speech to text and the calling-hours check are built. Rule search, LLM check and report are planned."></a>
<img src="assets/cards/ad-intelligence.svg" width="417" alt="Ad Intelligence. Planned to connect ad performance with business outcomes. No public code yet.">
<img src="assets/cards/personal-dashboard.svg" width="417" alt="Personal Dashboard. A planned full-stack workspace. No public code yet.">
<img src="assets/cards/home-designer.svg" width="417" alt="AI Home Designer. Planned design recommendations in 3D. No public code yet.">
</p>

<h3><picture>
  <source media="(max-width: 600px)" srcset="https://github.com/Sandhya152004/Sandhya152004/raw/live/dashboard-mobile.svg">
  <img src="https://github.com/Sandhya152004/Sandhya152004/raw/live/dashboard.svg" width="840" alt="Currently in the lab: system status, focus, latest push, public repositories and recent commits, read from GitHub daily">
</picture></h3>

<h3><picture>
  <source media="(max-width: 600px)" srcset="assets/featured-mobile.svg">
  <img src="assets/featured.svg" width="840" alt="Featured projects. Six systems, each with its evidence.">
</picture></h3>

<p>
<a href="https://github.com/Sandhya152004/manufacturing-demand-forecasting"><img src="assets/cards/forecasting.svg" width="417" alt="Spare-Part Forecasting. 38.75% lower MAE than the naive baseline, on synthetic data."></a>
<a href="https://github.com/Sandhya152004/LLM-Semantic_Cache"><img src="assets/cards/semantic-cache.svg" width="417" alt="LLM Semantic Cache. 10 of 10 exact repeats and 9 of 10 paraphrases served from cache, 0 false hits in 10 lookalikes."></a>
<a href="https://github.com/Sandhya152004/task-agent-api"><img src="assets/cards/task-agent.svg" width="417" alt="Task Agent API. A tool-calling agent with 21 tools inside a sandbox."></a>
<a href="https://github.com/Sandhya152004/CampusHire"><img src="assets/cards/campushire.svg" width="417" alt="CampusHire. Campus placements for students, companies and administrators."></a>
<a href="https://github.com/Sandhya152004/Smart-MCQ-Solver-App"><img src="assets/cards/mcq-solver.svg" width="417" alt="Smart MCQ Solver. 0.759 MAP@3, Kaggle rank 237."></a>
<a href="https://github.com/Sandhya152004/Music-Genre-Classificattion"><img src="assets/cards/music-genre.svg" width="417" alt="Music Genre Classifier. Three neural networks stacked with CatBoost across 10 genres."></a>
</p>

Open a case file for the problem, the architecture and the evidence.

<details>
<summary><b>Spare-Part Forecasting</b></summary>
<br>

**Problem.** Spare parts sit at zero demand for long stretches, then are needed all at once. An average-based forecast is wrong on both kinds of day.

**Why it exists.** To carry a forecast all the way to a stocking decision: safety stock, reorder points and a priority for each part.

**Architecture.** Transactions are grouped by part and day, then given 1 to 28 day lag and rolling features. One XGBoost model predicts whether demand occurs and a second predicts how much. Their product feeds the inventory layer.

**Engineering challenge.** Keeping the future out of training. The split is chronological, never random.

**Result.** MAE fell from 1.278 (naive lag-1) to 0.783, which is 38.75% lower. Demand-occurrence ROC-AUC is 0.917. A one-stage XGBoost reaches 0.786, so most of the gain comes from the features and not the second stage. The dataset is synthetic: 219,000 records, 20 parts.

[Repository](https://github.com/Sandhya152004/manufacturing-demand-forecasting)

</details>

<details>
<summary><b>LLM Semantic Cache</b></summary>
<br>

**Problem.** People ask the same question in different words, and each version pays for a new model call.

**Why it exists.** To reuse answers safely. A cache that returns the wrong answer is worse than no cache.

**Architecture.** An exact-match lookup in Cloudflare KV comes first. On a miss, a BGE-small embedding is searched in Vectorize. Guards then check the match, and only an unmatched question reaches the LLM.

**Engineering challenge.** Lookalikes such as the same equation with a different number score as near-identical. Guards compare numbers, operations and comparison pairs, on top of a 0.88 similarity threshold.

**Result.** In the 30-question evaluation stored in the repository: 10 of 10 exact repeats and 9 of 10 paraphrases were served from cache, with 0 false hits on 10 lookalikes. It is a small test set.

[Repository](https://github.com/Sandhya152004/LLM-Semantic_Cache) · [Live demo](https://llm-semantic-cache-ui.pages.dev/) · [Live statistics](https://llm-semantic-cache-ui.pages.dev/stats.html)

</details>

<details>
<summary><b>Task Agent API</b></summary>
<br>

**Problem.** Keyword-matched automation breaks as soon as a task is worded differently.

**Why it exists.** It began as an IIT Madras course project and was rebuilt as a general-purpose agent with a security boundary.

**Architecture.** A FastAPI service runs a function-calling loop. The model chooses from 21 tools, sees each result, and can retry after an error. The response includes a trace of every step.

**Engineering challenge.** Giving a model file and SQL access without giving it the machine. Paths are confined to one folder, symlink and traversal escapes are blocked, and databases open read-only with external access disabled.

**Result.** An automated test suite covers the tools, the sandbox and the API. It runs offline against a fake LLM and in continuous integration.

[Repository](https://github.com/Sandhya152004/task-agent-api)

</details>

<details>
<summary><b>CampusHire</b></summary>
<br>

**Problem.** Campus placements involve students, companies and administrators who each need a different view of the same process.

**Why it exists.** To bring eligibility, applications, shortlisting and interviews into one workflow.

**Architecture.** A Vue.js front end calls a Flask REST API protected with JWT. PostgreSQL holds the records, Redis caches responses, and Celery runs exports, reports and interview reminders in the background.

**Engineering challenge.** Separating three roles on shared data. Access is enforced per route, and a database constraint stops a student applying to the same drive twice.

**Result.** Deployed with a dashboard for each role. No usage figures are claimed.

[Repository](https://github.com/Sandhya152004/CampusHire) · [Live demo](https://campushire-frontend-hvng.onrender.com/) (can take a minute to wake)

</details>

<details>
<summary><b>Smart MCQ Solver</b></summary>
<br>

**Problem.** Rank the options of an academic multiple-choice question so that the right one lands in the top three.

**Why it exists.** To compare fine-tuned language models with a Transformer encoder written from scratch in PyTorch.

**Architecture.** ELECTRA-base and DeBERTa-v3-small were fine-tuned alongside the custom encoder. The final submission blends 80% ELECTRA with 20% of the custom model. A Streamlit app uses the ELECTRA weights.

**Engineering challenge.** Avoiding leakage between folds. ELECTRA was validated with grouped folds and scored 0.673, far below the scores that looser splits gave the other models.

**Result.** 0.75893 MAP@3 on the Kaggle test set, rank 237.

[Repository](https://github.com/Sandhya152004/Smart-MCQ-Solver-App) · [Model weights](https://huggingface.co/Sandhya1528/smart-mcq-solver-app)

</details>

<details>
<summary><b>Music Genre Classifier</b></summary>
<br>

**Problem.** Name the genre of a mashup whose stems come from different songs, with noise on top.

**Why it exists.** Built for the January 2026 DLGenAI "Messy Mashup" challenge.

**Architecture.** Audio becomes log-mel spectrograms. ResNet-50, EfficientNet-B2 and an Audio Spectrogram Transformer each predict a genre, and CatBoost combines their probabilities.

**Engineering challenge.** Training data that resembles the test. The notebook recombines stems, shifts tempo and pitch, adds real environmental noise, and can generate up to 30,000 samples.

**Result.** No score is claimed, because the repository does not record one.

[Repository](https://github.com/Sandhya152004/Music-Genre-Classificattion)

</details>

<h3><a href="https://github.com/Sandhya152004/Sandhya152004/tree/main/engineering-lab"><picture>
  <source media="(max-width: 600px)" srcset="assets/lab-mobile.svg">
  <img src="assets/lab.svg" width="840" alt="Engineering lab. Questions first. Results appear only after they are measured. Eight open tracks: LLM evaluation, RAG retrieval, vector databases, inference cost, prompt engineering, speech to text, API latency and AI reliability.">
</picture></a></h3>

<h3><picture>
  <source media="(max-width: 600px)" srcset="assets/philosophy-mobile.svg">
  <img src="assets/philosophy.svg" width="840" alt="Engineering philosophy. Build before overengineering. Measure before making assumptions. Design systems, not just features. Test AI instead of blindly trusting it. Treat privacy and reliability as engineering requirements.">
</picture></h3>

<h3><picture>
  <source media="(max-width: 600px)" srcset="https://github.com/Sandhya152004/Sandhya152004/raw/live/constellation-mobile.svg">
  <img src="https://github.com/Sandhya152004/Sandhya152004/raw/live/constellation.svg" width="840" alt="Contribution constellation. Each star is a day with public contributions in the last year, read from GitHub daily.">
</picture></h3>

<h3><a href="https://sandhya-portfolio.llm-cache.workers.dev/#ask"><picture>
  <source media="(max-width: 600px)" srcset="assets/ask-mobile.svg">
  <img src="assets/ask.svg" width="840" alt="Ask my engineering lab. An assistant on my portfolio answers questions about my projects and links its sources.">
</picture></a></h3>

The assistant runs on my portfolio, outside GitHub. Its answers can be wrong, so each one links the documents it used.

### Connect

[LinkedIn](https://www.linkedin.com/in/sandhya-gupta-a4aa00303) · [Portfolio](https://sandhya-portfolio.llm-cache.workers.dev) · [sandhya.gupta.work@gmail.com](mailto:sandhya.gupta.work@gmail.com) · [GitHub](https://github.com/Sandhya152004)
