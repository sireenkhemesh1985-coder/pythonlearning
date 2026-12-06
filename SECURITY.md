# Security Architecture: Python Marketing Academy

## 1. Execution Isolation
- **Primary Client-Side Sandbox (Pyodide Web Worker)**:
  - Runs Python compiled to WebAssembly inside a dedicated browser Web Worker.
  - Zero access to host filesystem, backend secrets, or OS processes.
  - Infinite loops can be halted immediately via `worker.terminate()` and worker re-creation.
- **Server-Side Execution Sandbox (`/api/execute`)**:
  - Unrestricted learner code is **never** executed inside the main FastAPI process.
  - **Docker Mode (Recommended for Production)**: Executes learner scripts in an ephemeral non-root container (`--user 1000:1000 --network none --cpus=0.5 --memory=256m --pids-limit=64 --read-only --tmpfs /tmp:rw,noexec,nosuid,size=64m`) with automatic `--rm` cleanup and a strict 10-second wall-clock timeout.
  - **Restricted Local Fallback (When Docker daemon is unavailable)**: Runs in a fresh temporary directory with a minimal sanitized environment (`PYTHONNOUSERSITE=1`, `PYTHONDONTWRITEBYTECODE=1`, no `GEMINI_API_KEY`, `OPENAI_API_KEY`, or DB credentials), enforced 10-second timeout, output truncation (100 KB), and immediate temp-dir deletion.

## 2. API Key & Secret Protection
- `GEMINI_API_KEY` and `OPENAI_API_KEY` are read exclusively by the FastAPI backend from environment variables or `.env` (gitignored).
- Frontend code never receives, stores, or transmits provider API keys.
- All AI tutor requests go through `POST /api/tutor`.

## 3. Uploaded Dataset Privacy
- Uploaded CSV, Excel, and JSON datasets are stored locally in the user's workspace/SQLite database.
- Dataset contents are **never** transmitted to external AI services unless the user explicitly toggles `Allow AI to inspect dataset sample` in the Dataset Laboratory or AI Tutor settings.

## 4. Dependency & Supply-Chain Hygiene
- PyPI metadata is fetched from the official `https://pypi.org/pypi/{package_name}/json` endpoint and cached locally.
- Automatic production upgrades are disabled; the system generates tested upgrade proposals requiring explicit user approval.
- Dependency versions are pinned in `backend/requirements.txt` and `frontend/package.json`.
