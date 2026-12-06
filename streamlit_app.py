import io
import os
import sys
import json
import contextlib
import traceback
from pathlib import Path
import pandas as pd
import streamlit as st

# Allow importing backend services directly when deployed to Streamlit Cloud
ROOT_DIR = Path(__file__).resolve().parent
BACKEND_DIR = ROOT_DIR / "backend"
if str(BACKEND_DIR) not in sys.path:
    sys.path.insert(0, str(BACKEND_DIR))

from app.services.curriculum_service import CURRICULUM_90, get_lesson_by_day
from app.services.dataset_service import SYNTHETIC_DATASETS
from app.services.labs_projects_service import GUIDED_PROJECTS, MARKETING_LABS, PLACEMENT_QUESTIONS
from app.services.library_service import get_installed_version, load_registry
from app.services.tutor_service import generate_tutor_response

st.set_page_config(
    page_title="Python Marketing Academy",
    page_icon=str(ROOT_DIR / "frontend" / "public" / "logo.png"),
    layout="wide",
)

# Bridge Streamlit Secrets to environment variables for AI Tutor
for key_name in ("GEMINI_API_KEY", "OPENAI_API_KEY"):
    if key_name in st.secrets and not os.getenv(key_name):
        os.environ[key_name] = st.secrets[key_name]

if "completed_days" not in st.session_state:
    st.session_state.completed_days = set()


def run_user_python(code: str, test_code: str = "") -> dict:
    full_code = f"{code}\n\n{test_code}" if test_code else code
    stdout_buf = io.StringIO()
    stderr_buf = io.StringIO()
    images = []
    dfs = {}
    ns = {"__name__": "__main__"}
    success = True

    try:
        import matplotlib
        matplotlib.use("Agg")
        import matplotlib.pyplot as plt
        plt.close("all")

        def _capture_show(*args, **kwargs):
            for num in plt.get_fignums():
                fig = plt.figure(num)
                buf = io.BytesIO()
                fig.savefig(buf, format="png", bbox_inches="tight", dpi=130)
                buf.seek(0)
                images.append(buf.getvalue())
            plt.close("all")

        plt.show = _capture_show
    except Exception:
        plt = None

    with contextlib.redirect_stdout(stdout_buf), contextlib.redirect_stderr(stderr_buf):
        try:
            exec(compile(full_code, "<academy_code>", "exec"), ns, ns)
        except Exception:
            success = False
            traceback.print_exc()

    if plt is not None and plt.get_fignums():
        for num in plt.get_fignums():
            fig = plt.figure(num)
            buf = io.BytesIO()
            fig.savefig(buf, format="png", bbox_inches="tight", dpi=130)
            buf.seek(0)
            images.append(buf.getvalue())
        plt.close("all")

    for k, v in ns.items():
        if not k.startswith("_") and isinstance(v, pd.DataFrame):
            dfs[k] = v

    return {
        "success": success,
        "stdout": stdout_buf.getvalue(),
        "stderr": stderr_buf.getvalue(),
        "images": images,
        "dataframes": dfs,
    }


def render_code_runner(key_prefix: str, starter_code: str, test_code: str = "", lesson_day: int | None = None):
    code = st.text_area("Python Code Editor", value=starter_code, height=260, key=f"{key_prefix}_editor")
    c1, c2, c3 = st.columns([1, 1, 2])
    run_clicked = c1.button("▶ Run Code", key=f"{key_prefix}_run", type="primary")
    check_clicked = c2.button("✅ Check Answer", key=f"{key_prefix}_check") if test_code else False

    if run_clicked or check_clicked:
        res = run_user_python(code, test_code if check_clicked else "")
        if res["stdout"]:
            st.code(res["stdout"], language="text")
        if res["stderr"]:
            st.error(res["stderr"])
        for img_bytes in res["images"]:
            st.image(img_bytes)
        for df_name, df_val in res["dataframes"].items():
            st.caption(f"DataFrame: `{df_name}` ({df_val.shape[0]} × {df_val.shape[1]})")
            st.dataframe(df_val, use_container_width=True)
        if check_clicked and res["success"] and ("ALL_TESTS_PASSED" in res["stdout"] or "PROJECT_TESTS_PASSED" in res["stdout"]):
            st.success("All verification tests passed!")
            if lesson_day:
                st.session_state.completed_days.add(lesson_day)


# Sidebar Navigation
logo_path = ROOT_DIR / "frontend" / "public" / "logo.png"
if logo_path.exists():
    st.sidebar.image(str(logo_path), use_container_width=True)

st.sidebar.title("Python Marketing Academy")
st.sidebar.caption(f"Completed: {len(st.session_state.completed_days)} / 90 days")

page = st.sidebar.radio(
    "Workspace",
    [
        "Today's Lesson",
        "90-Day Roadmap",
        "Python Playground",
        "Marketing Labs",
        "Dataset Laboratory",
        "Library Explorer",
        "Guided Projects",
        "AI Python Tutor",
        "Skill Assessment",
    ],
)

if page == "Today's Lesson":
    day = st.selectbox("Select Day (1–90)", options=list(range(1, 91)), format_func=lambda d: f"Day {d}: {CURRICULUM_90[d-1]['title']}")
    lesson = get_lesson_by_day(day)
    if lesson:
        st.subheader(f"Day {lesson['day']}: {lesson['title']}")
        st.caption(f"Level: {lesson['level'].title()} • Track: {lesson['track']} • Est: {lesson['estimated_minutes']} min")
        left, right = st.columns([1, 1.2])
        with left:
            st.markdown("### Concept")
            st.write(lesson["concept_explanation"])
            st.markdown("### Marketing Application")
            st.info(lesson["marketing_example"])
            st.markdown("### Business Challenge")
            st.write(lesson["business_challenge"])
            with st.expander("Line-by-Line Breakdown"):
                for item in lesson["line_by_line"]:
                    st.markdown(f"**Line {item['line']}:** `{item['code']}` — {item['explanation']}")
            with st.expander("Quick Quiz"):
                for idx, q in enumerate(lesson["quiz"]):
                    choice = st.radio(q["question"], q["options"], key=f"quiz_{day}_{idx}")
                    if st.button("Verify Quiz", key=f"qbtn_{day}_{idx}"):
                        if q["options"].index(choice) == q["correct_index"]:
                            st.success(f"Correct! {q['explanation']}")
                        else:
                            st.warning(q["explanation"])
        with right:
            render_code_runner(f"lesson_{day}", lesson["starter_code"], lesson["test_code"], lesson_day=day)

elif page == "90-Day Roadmap":
    st.subheader("90-Day Personalized Curriculum")
    lvl = st.selectbox("Filter by Level", ["all", "beginner", "intermediate", "advanced"])
    filtered = [l for l in CURRICULUM_90 if lvl == "all" or l["level"] == lvl]
    df_road = pd.DataFrame([
        {
            "Day": l["day"],
            "Title": l["title"],
            "Level": l["level"].title(),
            "Track": l["track"],
            "Minutes": l["estimated_minutes"],
            "Status": "✅ Completed" if l["day"] in st.session_state.completed_days else "Pending",
        }
        for l in filtered
    ])
    st.dataframe(df_road, use_container_width=True, hide_index=True)

elif page == "Python Playground":
    st.subheader("Python Marketing Playground")
    render_code_runner(
        "playground",
        "import pandas as pd\ndf = pd.DataFrame({'channel': ['Search', 'LinkedIn', 'Email'], 'spend': [4500, 6200, 600], 'revenue': [24800, 36800, 18200]})\ndf['roas'] = round(df['revenue'] / df['spend'], 2)\nprint(df)\n",
    )

elif page == "Marketing Labs":
    st.subheader("Marketing Intelligence Laboratories")
    lab_titles = [l["title"] for l in MARKETING_LABS]
    selected_title = st.selectbox("Choose Laboratory", lab_titles)
    lab = next(l for l in MARKETING_LABS if l["title"] == selected_title)
    st.caption(lab["subtitle"])
    render_code_runner(f"lab_{lab['id']}", lab["starter_code"])

elif page == "Dataset Laboratory":
    st.subheader("Dataset Laboratory")
    uploaded = st.file_uploader("Upload CSV, Excel, or JSON", type=["csv", "xlsx", "json"])
    if uploaded:
        if uploaded.name.endswith(".csv"):
            df = pd.read_csv(uploaded)
        elif uploaded.name.endswith(".xlsx"):
            df = pd.read_excel(uploaded)
        else:
            df = pd.read_json(uploaded)
        st.success(f"Loaded `{uploaded.name}` ({df.shape[0]} rows × {df.shape[1]} cols)")
        st.dataframe(df, use_container_width=True)
    else:
        ds_key = st.selectbox("Synthetic Datasets", list(SYNTHETIC_DATASETS.keys()), format_func=lambda k: SYNTHETIC_DATASETS[k]["name"])
        ds = SYNTHETIC_DATASETS[ds_key]
        st.caption(ds["description"])
        st.dataframe(pd.DataFrame(ds["rows"]), use_container_width=True)

elif page == "Library Explorer":
    st.subheader("Python Library Explorer")
    reg = load_registry()
    cat = st.selectbox("Category", ["All"] + reg["categories"])
    libs = [l for l in reg["libraries"] if cat == "All" or l["category"] == cat]
    for lib in libs:
        with st.expander(f"{lib['name']} ({lib['category']} • {lib['kind']})"):
            st.write(lib["purpose"])
            st.caption(f"Installed: `{get_installed_version(lib['name'], lib['kind'])}` | Install: `{lib['install_command']}`")
            st.code(lib["examples"]["beginner"], language="python")

elif page == "Guided Projects":
    st.subheader("Guided Projects (10)")
    proj = st.selectbox("Select Project", GUIDED_PROJECTS, format_func=lambda p: f"{p['title']} ({p['difficulty']})")
    st.write(proj["description"])
    render_code_runner(f"proj_{proj['id']}", proj["starter_code"], proj["test_code"])

elif page == "AI Python Tutor":
    st.subheader("AI Python Tutor")
    code_ctx = st.text_area("Optional Code Context", height=120)
    prompt = st.text_input("Ask a question about Python or marketing analytics")
    if st.button("Ask Tutor") and prompt.strip():
        res = generate_tutor_response(prompt=prompt, code=code_ctx)
        st.markdown(res["reply"])

elif page == "Skill Assessment":
    st.subheader("Placement Assessment")
    answers = []
    for idx, q in enumerate(PLACEMENT_QUESTIONS):
        choice = st.radio(f"{idx+1}. {q['question']}", q["options"], key=f"place_{idx}")
        answers.append(q["options"].index(choice))
    if st.button("Evaluate Level"):
        score = sum(1 for i, q in enumerate(PLACEMENT_QUESTIONS) if answers[i] == q["correct_index"])
        level = "Advanced (Start Day 61)" if score >= 4 else ("Intermediate (Start Day 31)" if score >= 2 else "Beginner (Start Day 1)")
        st.success(f"Score: {score}/{len(PLACEMENT_QUESTIONS)} → Recommended: **{level}**")
