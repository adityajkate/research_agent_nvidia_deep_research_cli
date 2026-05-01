# Research Agent

A terminal-only Python deep research agent that uses NVIDIA-hosted NIM/OpenAI-compatible APIs for planning, adaptive orchestration, evidence auditing, reflection, and report writing. It runs as a single-process CLI with pip-installed dependencies only: no local model server, GPU, Docker, or vector database required.

## What it does

- Plans research questions into sub-questions and search terms.
- Uses an adaptive research graph: the orchestrator decides whether to search, deep-dive a URL, verify claims, reflect, or write.
- Routes searches by strategy: factual, comparative, temporal, technical, or opinion.
- Searches the web with Tavily, SerpAPI, or DuckDuckGo HTML fallback.
- Fetches and cleans HTML, PDF, Markdown, TXT, and local files.
- Tracks full source provenance from query -> search result -> fetched source -> chunk -> citation in `provenance.jsonl`.
- Scores evidence confidence per claim and adds an evidence confidence heat map to the final report.
- Stores analytics in `analytics.json` and exposes a `research-agent stats` dashboard.
- Stores all run artifacts locally for reproducibility and resume.
- Retrieves relevant chunks with a dependency-light lexical ranker.
- Writes a cited Markdown report plus source, chunk, provenance, confidence, and analytics manifests.

## Install

```bash
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate
pip install -e .
```

## Configure

```bash
cp .env.example .env
export NVIDIA_API_KEY="nvapi-..."
# Optional, for better search than DuckDuckGo HTML fallback:
export TAVILY_API_KEY="tvly-..."
# or
export SERPAPI_API_KEY="..."
```

NVIDIA defaults are configured in `config.example.yaml` and can be overridden with environment variables or CLI flags. Optional token-cost estimates can be enabled with `NVIDIA_INPUT_COST_PER_1K` and `NVIDIA_OUTPUT_COST_PER_1K`.

## Run

```bash
research-agent run \
  --query "Assess the 2026 open-source agent framework landscape" \
  --depth deep \
  --max-sources 20 \
  --out report.md
```

Other commands:

```bash
research-agent plan --query "What are the risks of agentic browsers?"
research-agent ingest ./docs --run <run_id>
research-agent search --run <run_id>
research-agent report --run <run_id> --out report.md
research-agent resume --run <run_id>
research-agent stats --run <run_id>
research-agent config show
```

## Run artifacts

All run state is saved under `runs/<run_id>/`:

- `manifest.json` - run metadata and configuration snapshot.
- `plan.json` - strict JSON plan with search strategies.
- `sources.json` - source manifest with status, quality score, query, and strategy metadata.
- `chunks.jsonl` - extracted evidence chunks with provenance IDs.
- `provenance.jsonl` - auditable source chain-of-custody.
- `claim_confidence.json` - per-claim support/contradiction analysis and confidence heat map.
- `analytics.json` - token usage, estimated cost, stage timings, coverage history, fetch rates, and claim counts.
- `notes.jsonl` - orchestrator actions, reflection, and operational notes.
- `report.md` - final cited report.

## Adaptive research graph

The v0.2 pipeline is controlled by `AdaptiveResearchOrchestrator`. On each step it receives the current state and selects one action:

| Action | Purpose |
| --- | --- |
| `search` | Run strategy-routed searches for planned or gap-fill queries. |
| `deep_dive_url` | Fetch a specific high-value URL. |
| `verify_claims` | Score claim support, contradictions, agreement, and confidence. |
| `reflect` | Critique coverage and identify missing evidence. |
| `write` | Produce the final report. |

If the orchestration LLM fails, a deterministic fallback controller keeps the run moving safely.

## Search providers

| Provider | Required env var | Notes |
| --- | --- | --- |
| `tavily` | `TAVILY_API_KEY` or `SEARCH_API_KEY` | Best default for research workflows. |
| `serpapi` | `SERPAPI_API_KEY` or `SEARCH_API_KEY` | Google-backed results via SerpAPI. |
| `duckduckgo` | none | HTML fallback; may be rate-limited by DuckDuckGo. |

## Safety and compliance

- API keys are read from environment variables or `.env` and never written to run manifests.
- HTML is parsed as text; scripts are not executed.
- Domain allow/block lists are supported in config.
- Reports include limitations, references, and an evidence confidence section.
- `--source-required` can force the run to avoid unsupported final answers.

## Development

```bash
pip install -e '.[dev]'
pytest
ruff check .
```
