# Architecture

The project is a single-process CLI pipeline:

1. **CLI** loads config and starts/resumes a session.
2. **Planner** calls NVIDIA-hosted chat completions to produce strict JSON.
3. **Search manager** queries Tavily, SerpAPI, or DuckDuckGo.
4. **Fetcher/extractor** downloads sources, sanitizes HTML, parses PDF/text, and chunks evidence.
5. **Session store** checkpoints plan, sources, chunks, notes, and report to flat files.
6. **Retriever** ranks evidence chunks with BM25-style lexical retrieval.
7. **Reflector** critiques evidence coverage and suggests additional queries.
8. **Writer** synthesizes the final cited Markdown report from selected evidence only.

NVIDIA integration is isolated in `research_agent/llm/`, so model IDs, base URLs, and embedding models can be swapped without changing the research pipeline.
