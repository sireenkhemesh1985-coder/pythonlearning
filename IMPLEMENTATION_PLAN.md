# Implementation Plan: Python Marketing Academy

## Phase 1: Core Workspace, Execution Engine & Initial Curriculum
- Initialize FastAPI backend (`backend/`) with SQLAlchemy + SQLite (`academy.db`) and Pydantic v2 models.
- Initialize React 19 + TypeScript + Vite 8 + Tailwind CSS v4 frontend (`frontend/`) with collapsible 13-item sidebar, dark/light theme, and resizable multi-panel layout.
- Implement Pyodide Web Worker (`pyodide.worker.ts`) for real in-browser Python execution (`Run Code`, `Run Selected Code`, `Stop Execution`, `Reset`), stdout/stderr capture, DataFrame JSON extraction, and Matplotlib PNG + Plotly JSON rendering.
- Build the first 10 complete, runnable beginner lessons with `test_code` verification (`Check Answer`), hints (`Get Hint`), quizzes, and progress persistence.

## Phase 2: Library Explorer, PyPI Intelligence, Visual Debugger & Dataset Lab
- Populate `LIBRARY_REGISTRY.json` covering all 15 categories (40+ libraries), built-in vs third-party vs external framework distinctions.
- Implement `/api/libraries` with live PyPI JSON API checks, `importlib.metadata` installed version detection, APScheduler daily refresh, caching, and upgrade proposal workflow.
- Implement `sys.settrace` Visual Execution Engine for step-by-step line highlighting, variable diffs, call stack, loop/branch tracking, and `Execute Next Line` / `Debug`.
- Build Dataset Laboratory with CSV/Excel/JSON upload and 10 synthetic marketing datasets, missing-value analysis, filtering, and privacy guard.

## Phase 3: AI Tutor, Isolated Server Execution, Marketing Labs & Projects
- Implement `/api/tutor` with `google-genai` (Gemini) and optional `openai` provider support + deterministic educational fallback when offline/unconfigured.
- Implement `/api/execute` with Docker isolation runner and safe local subprocess fallback.
- Build 7 interactive Marketing Laboratories (B2B, B2C, Social Media, CRM, Dashboard, International Market Intelligence, AI Marketing Automation).
- Build 10 guided Projects with task checklists and fill-in-the-missing-code verification.

## Phase 4: Full 90-Day Curriculum, Notebook, Assessment, Updates & QA
- Complete all 90 daily lessons (Beginner Days 1–30, Intermediate Days 31–60, Advanced Days 61–90) with executable tests.
- Build Personal Code Notebook (`.py`, `.ipynb`, `.md` export, tags, folders, favorites, search).
- Build Skill Assessment (placement test + executable coding verification) and Python Updates dashboard.
- Write and run Pytest backend tests and Playwright E2E tests, verify production Vite build, and finalize documentation.
