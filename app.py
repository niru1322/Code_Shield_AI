"""ColdShield AI — Streamlit interface for Python complexity classification."""
from pathlib import Path
import joblib
import pandas as pd
import streamlit as st
from analyzer import analyze_source, FEATURES

st.set_page_config(page_title="ColdShield AI | Code Intelligence", page_icon="🛡️",
                   layout="wide", initial_sidebar_state="collapsed")

st.markdown(r"""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&family=Space+Grotesk:wght@500;600;700&display=swap');
:root { --bg:#050b1b; --panel:rgba(10,22,45,.78); --line:rgba(74,150,255,.20); --blue:#3994ff; --cyan:#39d9ff; }
.stApp { background: radial-gradient(ellipse at 50% -10%, #15376b 0%, #08142b 34%, #050b1b 72%); color:#eaf2ff; font-family:Inter,sans-serif; }
[data-testid="stHeader"] { background:transparent; }
.block-container { max-width:1180px; padding-top:2.2rem; padding-bottom:3rem; }
.hero { text-align:center; padding:2.5rem 1rem 1.7rem; }
.eyebrow { color:#67caff; letter-spacing:3px; font-size:.75rem; font-weight:700; text-transform:uppercase; }
.hero h1 { font-family:'Space Grotesk',sans-serif; font-size:clamp(2.4rem,5vw,4.5rem); font-weight:700; letter-spacing:-2px; margin:.45rem 0; color:#f5f9ff; }
.hero h1 span { color:#49a6ff; text-shadow:0 0 35px rgba(57,148,255,.4); }
.hero p { color:#9bb0d0; font-size:1.05rem; max-width:700px; margin:.6rem auto 0; }
.section-label { color:#dceaff; font-family:'Space Grotesk',sans-serif; font-size:1.15rem; font-weight:700; margin:1.6rem 0 .8rem; }
.upload-panel { border:1px solid var(--line); background:linear-gradient(135deg,rgba(13,32,64,.88),rgba(8,17,36,.9)); border-radius:20px; padding:1.2rem; box-shadow:0 18px 60px rgba(0,0,0,.22); }
div[data-testid="stFileUploader"] { background:rgba(7,16,34,.65); border:1px dashed rgba(70,157,255,.5); border-radius:14px; padding:1rem; }
div[data-testid="stFileUploader"] section { border:0; }
.result-panel { border:1px solid var(--line); background:linear-gradient(135deg,rgba(13,31,61,.96),rgba(8,17,36,.94)); border-radius:20px; padding:1.5rem 1.7rem; margin:1.2rem 0; box-shadow:0 18px 50px rgba(0,0,0,.2); }
.level { font-family:'Space Grotesk',sans-serif; font-size:2.7rem; font-weight:700; line-height:1.15; margin:.4rem 0; }
.level-low { color:#42e6b4; } .level-medium { color:#ffbd59; } .level-high { color:#ff647c; }
.subtle { color:#9db1d0; font-size:.92rem; line-height:1.65; }
.metric-card { border:1px solid rgba(82,148,231,.18); background:rgba(10,22,44,.72); border-radius:14px; padding:1rem 1.1rem; min-height:92px; margin-bottom:.65rem; }
.metric-name { color:#8fa8cc; font-size:.77rem; font-weight:600; letter-spacing:.3px; }
.metric-value { color:#edf5ff; font-family:'Space Grotesk',sans-serif; font-size:1.65rem; font-weight:700; margin-top:.22rem; }
.stButton>button, .stDownloadButton>button { border-radius:10px; border:1px solid rgba(78,165,255,.35); background:linear-gradient(90deg,#2879e8,#269de9); color:white; font-weight:700; }
.stButton>button:hover, .stDownloadButton>button:hover { border-color:#65caff; color:white; }
footer { visibility:hidden; }
</style>
""", unsafe_allow_html=True)

st.markdown("""
<div class="hero">
  <div class="eyebrow">AI-powered code intelligence</div>
  <h1>🛡️ ColdShield <span>AI</span></h1>
  <p>Understand the structure of your Python code. Upload a source file and get an ML-powered complexity assessment with clear, actionable context.</p>
</div>
""", unsafe_allow_html=True)

model_path, encoder_path = Path("complexity_model.pkl"), Path("complexity_label_encoder.pkl")
if not model_path.exists() or not encoder_path.exists():
    st.warning("The trained model files are not present yet. Run the setup commands in README.md to generate them.")
    st.stop()

model = joblib.load(model_path)
encoder = joblib.load(encoder_path)

st.markdown('<div class="section-label">01 / Analyze a Python file</div>', unsafe_allow_html=True)
st.markdown('<div class="upload-panel">', unsafe_allow_html=True)
uploaded = st.file_uploader("Choose a Python source file", type=["py"],
                            help="Upload one .py file. The code is analyzed locally by this Streamlit app.")
st.markdown('</div>', unsafe_allow_html=True)

if uploaded is None:
    st.info("Select a .py file above to begin your complexity analysis.")
    st.markdown('<div class="section-label">Complexity scale</div>', unsafe_allow_html=True)
    cols = st.columns(3)
    descriptions = [
        ("LOW", "Simpler control flow. Usually easier to follow, test and maintain.", "level-low"),
        ("MEDIUM", "Moderate branching or structure. Review functions that are becoming difficult to follow.", "level-medium"),
        ("HIGH", "Many decision paths or structural complexity. Consider simplifying or splitting complex functions.", "level-high"),
    ]
    for col, (name, desc, css) in zip(cols, descriptions):
        with col:
            st.markdown(f'<div class="metric-card"><div class="level {css}" style="font-size:1.45rem">{name}</div><div class="subtle">{desc}</div></div>', unsafe_allow_html=True)
    st.caption("Complexity is not a vulnerability rating. Security checks are a separate project component.")
else:
    try:
        source = uploaded.getvalue().decode("utf-8", errors="replace")
        metrics = analyze_source(source)
        x = pd.DataFrame([{feature: metrics[feature] for feature in FEATURES}], columns=FEATURES)
        encoded_prediction = model.predict(x)[0]
        level = str(encoder.inverse_transform([encoded_prediction])[0]).upper()
        level_css = {"LOW":"level-low", "MEDIUM":"level-medium", "HIGH":"level-high"}.get(level, "")
        descriptions = {
            "LOW": "Relatively simple control flow and structure. The file is generally easier to understand and maintain.",
            "MEDIUM": "Moderate structural complexity. Review branching and consider simplifying functions where useful.",
            "HIGH": "Higher structural or decision-path complexity. Consider refactoring large or heavily branched logic.",
        }
        st.markdown('<div class="section-label">02 / Complexity assessment</div>', unsafe_allow_html=True)
        st.markdown(f'''<div class="result-panel"><div class="eyebrow">Machine learning classification</div>
        <div style="font-size:1rem;color:#a8bddc;margin-top:.5rem">{uploaded.name}</div>
        <div class="level {level_css}">{level} COMPLEXITY</div>
        <div class="subtle">{descriptions.get(level, 'Predicted complexity level.')}</div>
        </div>''', unsafe_allow_html=True)

        st.markdown('<div class="section-label">03 / Code metrics</div>', unsafe_allow_html=True)
        display_metrics = [
            ("Functions", metrics["functions"]), ("Classes", metrics["classes"]),
            ("Lines of code", metrics["loc"]), ("If statements", metrics["if_statements"]),
            ("Loops", metrics["loops"]), ("Comment lines", metrics["comment_lines"]),
            ("Cyclomatic complexity", metrics["cyclomatic_complexity"]),
            ("Maximum nesting depth", metrics["max_nesting_depth"]),
            ("Comment ratio", f'{metrics["comment_ratio"]:.2f}%'),
        ]
        for start in range(0, len(display_metrics), 3):
            cols = st.columns(3)
            for col, (name, value) in zip(cols, display_metrics[start:start+3]):
                with col:
                    st.markdown(f'<div class="metric-card"><div class="metric-name">{name}</div><div class="metric-value">{value}</div></div>', unsafe_allow_html=True)

        report = [f"ColdShield AI — Code Complexity Report", f"File: {uploaded.name}", f"Predicted complexity: {level}", "", "Metrics:"]
        report += [f"{name}: {value}" for name, value in display_metrics]
        st.download_button("Download analysis report", data="\n".join(report),
                           file_name=f"{Path(uploaded.name).stem}_complexity_report.txt",
                           mime="text/plain")
        st.caption("This ML classification describes code complexity only. It does not determine whether the code is secure or vulnerable.")
    except SyntaxError as exc:
        st.error(f"Could not parse this Python file. Syntax error at line {exc.lineno}: {exc.msg}")
    except Exception as exc:
        st.error(f"Analysis failed: {exc}")

st.markdown('<div style="text-align:center;color:#647b9e;margin-top:3rem;font-size:.8rem">COLDSHIELD AI · Python Code Complexity Analyzer</div>', unsafe_allow_html=True)
