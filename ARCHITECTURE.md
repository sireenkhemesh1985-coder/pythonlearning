# System Architecture: Python Marketing Academy

## 1. High-Level Architecture
```
+-------------------------------------------------------------------+
|                   React + TypeScript + Vite UI                    |
|  - Collapsible Sidebar (13 workspaces)                            |
|  - Monaco Editor + Resizable Multi-Panel Workspace                |
|  - Pyodide Web Worker (Browser Python + sys.settrace Debugger)    |
|  - Plotly.js / Matplotlib PNG Renderer / DataFrame Table Viewer   |
+---------------------------------+---------------------------------+
                                  | HTTP/REST (JSON)
                                  v
+-------------------------------------------------------------------+
|                      FastAPI Backend (Python 3.13)                |
|  - /api/lessons, /api/progress, /api/assessment                   |
|  - /api/libraries (PyPI JSON API + importlib.metadata + cache)    |
|  - /api/datasets (CSV/Excel/JSON parser + 10 synthetic datasets)  |
|  - /api/notebook (CRUD + .py / .ipynb / .md export)               |
|  - /api/tutor (Gemini google-genai / OpenAI proxy, no key leak)   |
|  - /api/execute (Isolated Docker container or sandboxed runner)   |
|  - APScheduler (Daily PyPI metadata refresh job)                  |
+---------------------------------+---------------------------------+
                                  | SQLAlchemy 2.x (SQLite -> PG)
                                  v
+-------------------------------------------------------------------+
|              SQLite Database (PostgreSQL-ready via URL)           |
|  - learner_profiles, lesson_progress, quiz_attempts               |
|  - notebook_entries, library_cache, upgrade_proposals, datasets   |
+-------------------------------------------------------------------+
```

## 2. Frontend Stack
- **React 19 + TypeScript + Vite 8**: Fast SPA with strict typing.
- **Tailwind CSS v4**: Restrained navy, blue, and purple palette with dark/light theme support.
- **Monaco Editor (`@monaco-editor/react`)**: Full Python syntax highlighting, line decorations for active debug line, selection reading for `Run Selected Code` and `Explain Selected Line`.
- **Pyodide Web Worker (`v0.29.5`)**: Runs Python 3.12+ in-browser with `numpy`, `pandas`, `matplotlib`, `micropip` without blocking the UI thread. Supports `Stop Execution` via worker termination & re-initialization.
- **Visual Execution Engine**: Python `sys.settrace` tracer captures per-line snapshots (line number, locals with types & JSON-safe values, call stack, stdout delta, DataFrame summaries, exceptions) and streams/returns them to the UI for step-by-step replay (`Debug`, `Execute Next Line`).

## 3. Backend Stack
- **FastAPI + Uvicorn + Pydantic v2**: Typed REST API with OpenAPI docs.
- **SQLAlchemy 2.x**: Models compatible with SQLite (`sqlite:///./academy.db`) and PostgreSQL (`DATABASE_URL` env var).
- **APScheduler**: Daily background check of PyPI JSON API for tracked packages.
- **AI Provider Abstraction**: Uses `google-genai` SDK (`GEMINI_API_KEY`) by default, with optional `openai` SDK (`OPENAI_API_KEY`) fallback/selection, plus deterministic offline/heuristic fallback when no API key is configured.
- **Execution Isolation**: Docker runner (`docker run --rm --user 1000:1000 --network none --cpus=0.5 --memory=256m --read-only ...`) when Docker is available, or a restricted temporary-directory subprocess runner with stripped environment variables and strict timeout for local development.
