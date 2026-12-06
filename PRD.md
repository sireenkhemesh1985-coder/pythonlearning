# Product Requirements Document: Python Marketing Academy

## 1. Vision & Objective
**Python Marketing Academy** is an interactive, personalized Python learning platform and marketing intelligence workbench. It teaches Python from foundational syntax to advanced machine learning and AI automation through real-world applications in B2B/B2C marketing, CRM development, sales analytics, business intelligence, social media analytics, competitor intelligence, international market entry, and risk-adjusted decision support.

## 2. Target Users
- Marketing analysts, growth engineers, CRM managers, and commercial strategists learning Python.
- Data-curious business professionals who want to understand *why* Python code works, *what* happens internally during execution, and *how* to apply it to business decisions.

## 3. Core Functional Pillars
1. **Interactive Python Learning Workspace**: Multi-panel IDE with lesson explanation, Monaco Editor, line-by-line code explanation, real Python execution (Pyodide Web Worker + isolated backend execution), variable inspector, DataFrame viewer, Plotly/Matplotlib chart renderer, AI tutor, exercise instructions, and progress tracking. Every control (`Run Code`, `Run Selected Code`, `Execute Next Line`, `Stop Execution`, `Reset`, `Explain Code`, `Explain Selected Line`, `Debug`, `Show Variables`, `Show DataFrame`, `Compare Code`, `Get Hint`, `Check Answer`, `Save to Notebook`) performs its real intended function.
2. **Visual Execution Engine**: Step-by-step educational debugger powered by Python `sys.settrace` showing current line, variable creation/mutation, data types, function calls/returns, loop iterations, conditional branches, call stack, exceptions, DataFrame transformations, and visual diffs.
3. **Personalized 90-Day Curriculum**: Beginner (Days 1–30), Intermediate (Days 31–60), Advanced (Days 61–90), with placement assessment, configurable daily duration (15, 30, 45, 60 min), adaptive difficulty, spaced repetition, skill mastery tracking, and independent track selection.
4. **Python Library Explorer & Automatic Library Intelligence**: Searchable catalog of 40+ libraries across 15 domains, distinguishing built-in modules from third-party packages and external APIs/frameworks. Live PyPI JSON API (`https://pypi.org/pypi/{package}/json`) integration, `importlib.metadata` local inspection, caching, security/vulnerability notes, and upgrade proposal workflow.
5. **Marketing Laboratories**: 7 dedicated labs (B2B Marketing, B2C Marketing, Social Media Analytics, CRM Development, Dashboard Development, International Market Intelligence, AI Marketing Automation) backed by realistic synthetic datasets and executable Python templates.
6. **AI Python Tutor**: Context-aware tutor (Gemini API via `google-genai`, optional OpenAI provider) running strictly on the FastAPI backend so API keys are never exposed to the browser.
7. **Personal Code Notebook**: Save snippets, functions, notes, and completed exercises with tags, folders, favorites, search, and export to `.py`, `.ipynb`, and `.md`.
8. **Project-Based Learning**: 10 progressive guided projects with task breakdowns, fill-in-the-missing-code mode, and executable verification tests.
9. **Dataset Laboratory**: Upload CSV, Excel, and JSON files or explore 10 built-in synthetic marketing datasets with schema inspection, missing-value analysis, filtering, and transformation history. Privacy guard prevents sending uploaded data to external AI services without explicit user opt-in.
10. **Security & Isolation**: Browser-first Pyodide Web Worker execution; server-side execution isolated in non-root Docker containers (with resource-limited subprocess sandbox fallback for local development without Docker).
