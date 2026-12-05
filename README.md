![A silver accretion disk bends around a black hole in a field of halftone stars.](assets/banner.png)

# Mohana Krishna

AI engineer building agent runtimes and developer tools in TypeScript, Rust and Python.

[Download my résumé (PDF)](latex-resume.pdf) · [Editable résumé (Word)](latex-resume.docx)

## Spectra

I built Spectra for the part of a coding session where you want to see exactly what the agent changed. The terminal UI streams the response, shows the file diff and lets you return to an earlier session. Underneath it, the TypeScript and Rust SDKs handle model streaming and schema-validated tools.

In the terminal renderer, I batch incoming updates and render the visible messages so a long conversation takes less work to redraw.

[![Source](assets/source.svg)](https://github.com/codex-mohan/spectra) [![TUI branch](assets/branch.svg)](https://github.com/codex-mohan/spectra/tree/feat/new-beginning)

## Tech stack

<picture>
  <source media="(max-width: 600px)" srcset="assets/stack-3.svg">
  <img src="assets/stack-7.svg" width="100%" alt="TypeScript, Rust, Python, Go, SQL, PyTorch, Hugging Face, Mastra, MCP, Ollama, FastAPI, PostgreSQL, Redis, Docker, React, Next.js, OpenTUI, Tauri, Bun">
</picture>

<details>
<summary>Read the stack by area</summary>

| Area | Tools |
| --- | --- |
| Languages | TypeScript, Rust, Python, Go, SQL |
| AI and agents | PyTorch, Hugging Face, Mastra, MCP, Ollama |
| Backend and data | FastAPI, PostgreSQL, Redis, Docker |
| Interfaces and runtime | React, Next.js, OpenTUI, Tauri, Bun |

</details>

## Selected projects

**[Branchcut](https://github.com/codex-mohan/branchcut)** · Rust filesystem query engine. It compiles glob patterns together and prunes directories that cannot contain a match. On a synthetic 16,000-file Windows workload, median warm queries took **22.1 ms**, compared with **37.5 ms** for fast-glob.

**[TalentLens](https://github.com/codex-mohan/TalentLens)** · A CPU retrieval pipeline for **100,000 candidate profiles**. Lexical and semantic retrieval narrow the pool before a cross-encoder reranks the top 1,000. With features and embeddings precomputed, the offline ranking run took 120.9 seconds.

**[Rivet](https://github.com/codex-mohan/rivet)** · A Go standard-library process supervisor. It starts dependent services when their TCP or HTTP readiness checks pass and cleans up their process trees on exit.

## GitHub activity

![Year-to-date contribution calendar and activity statistics](assets/activity.svg)

Active days count any GitHub contribution. Commit days count dates with at least one GitHub-counted commit. Streaks use consecutive active days through the last complete UTC day. A dash means the metric is awaiting its first authenticated refresh.

## Experience

**ReasonateAI · AI/ML Engineer Intern**  
Built checkpoint recovery and conversation branching for an AI coding workspace. Docker workers restored files from Git checkpoints, while persisted events let the browser replay an interrupted run.

**Kliky.ai · Backend Developer & ML Programmer**  
Built an image-generation backend, trained a mixture-of-experts diffusion model and used an aesthetics classifier to curate training images. I also curated an exhibition of the team’s generated work at Al-Hamra Tower in Kuwait.

**Third prize · Gnani.ai / Inya.ai Buildathon**  
Built a financial voice assistant as a solo entrant, including interruption handling and escalation to a human.

[![LinkedIn](assets/linkedin.svg)](https://www.linkedin.com/in/codex-mohan/) · [Email](mailto:codexmohan@gmail.com)
