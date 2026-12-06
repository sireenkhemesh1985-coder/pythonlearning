# Python Marketing Academy

An interactive Python learning platform, Jupyter-style coding workbench, visual `sys.settrace` debugger, AI Python tutor, and marketing intelligence laboratory.

Repository: https://github.com/sireenkhemesh1985-coder/pythonlearning

## 1. Deploy to Streamlit Community Cloud
This repository includes a root [`streamlit_app.py`](streamlit_app.py), [`requirements.txt`](requirements.txt), and [`.streamlit/config.toml`](.streamlit/config.toml) ready for one-click Streamlit deployment:

1. Push this project to GitHub (`https://github.com/sireenkhemesh1985-coder/pythonlearning`):
   ```powershell
   git init
   git add .
   git commit -m "Initial commit: Python Marketing Academy"
   git branch -M main
   git remote add origin https://github.com/sireenkhemesh1985-coder/pythonlearning.git
   git push -u origin main
   ```
2. Go to [share.streamlit.io](https://share.streamlit.io/) and click **New app**.
3. Select:
   - **Repository:** `sireenkhemesh1985-coder/pythonlearning`
   - **Branch:** `main`
   - **Main file path:** `streamlit_app.py`
4. *(Optional)* In Streamlit **App Settings → Secrets**, add:
   ```toml
   GEMINI_API_KEY = "your_gemini_api_key_here"
   OPENAI_API_KEY = "your_openai_api_key_here"
   ```
5. Click **Deploy!**

### Run Streamlit Locally
```powershell
pip install -r requirements.txt
streamlit run streamlit_app.py
```

---

## 2. Full-Stack Local Development (React + FastAPI + Pyodide)

### Backend (FastAPI + SQLite)
```powershell
cd backend
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
uvicorn app.main:app --reload --port 8001
```

### Frontend (React + Vite + Pyodide)
```powershell
cd frontend
npm install
npm run dev
```
Open `http://localhost:5173` in your browser.

### Running Tests
```powershell
cd backend
pytest -v
```
