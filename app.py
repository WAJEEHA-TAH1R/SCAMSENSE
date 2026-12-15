import re
import joblib
import textwrap
import streamlit as st

# ==================================================
# SCAMSENSE - THREAT INTELLIGENCE SYSTEM
# ==================================================

st.set_page_config(
    page_title="ScamSense | Threat Intelligence",
    page_icon="🛡️",
    layout="wide",
    initial_sidebar_state="collapsed"
)


# ==================================================
# HTML RENDERING
# ==================================================

def render(content):
    # Render HTML directly, bypassing Markdown's code-block parsing.
    cleaned = textwrap.dedent(content).strip()
    st.html(cleaned)


# ==================================================
# SESSION STATE CALLBACKS
# ==================================================

def reset_app():
    st.session_state.msg = ""
    st.session_state.scan_result = None


def set_example(text):
    st.session_state.msg = text
    st.session_state.scan_result = None


if "msg" not in st.session_state:
    st.session_state.msg = ""

if "scan_result" not in st.session_state:
    st.session_state.scan_result = None


# ==================================================
# LOAD ORIGINAL ML MODEL
# ==================================================

@st.cache_resource
def load_model():
    return joblib.load("detector_A3.joblib")


if not hasattr(st, "html"):
    st.error("Your Streamlit version is outdated. Run: pip install --upgrade streamlit")
    st.stop()

vec, clf = load_model()


# ==================================================
# TEXT NORMALIZATION
# ==================================================

def normalize(t):
    t = str(t).lower()

    t = re.sub(
        r'\b[a-z](?:[.\-_*][a-z])+\b',
        lambda m: re.sub(r'[.\-_*]', '', m.group()),
        t
    )

    for _ in range(3):
        t = re.sub(
            r'(?<=[a-z])[10]|[10](?=[a-z])',
            lambda m: 'i' if m.group() == '1' else 'o',
            t
        )

    return t


# ==================================================
# FUTURISTIC DESIGN
# ==================================================

render("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Orbitron:wght@400;500;600;700;800&family=Inter:wght@400;500;600;700&display=swap');

:root {
    --cyan: #00e5ff;
    --green: #00e6a0;
    --red: #ff365e;
}

html, body, [data-testid="stAppViewContainer"] {
    background:
        radial-gradient(ellipse at 10% 0%, rgba(0,150,255,.14), transparent 40%),
        radial-gradient(ellipse at 90% 10%, rgba(120,50,255,.12), transparent 35%),
        #050914 !important;
    color: #eaf5ff;
    font-family: 'Inter', sans-serif;
}

[data-testid="stHeader"] {
    background: transparent;
}

.block-container {
    max-width: 1250px;
    padding-top: 2rem;
    padding-bottom: 3rem;
}

[data-testid="stAppViewContainer"]::before {
    content: "";
    position: fixed;
    inset: 0;
    pointer-events: none;
    opacity: .09;
    background-image:
        linear-gradient(rgba(0,229,255,.12) 1px, transparent 1px),
        linear-gradient(90deg, rgba(0,229,255,.12) 1px, transparent 1px);
    background-size: 45px 45px;
    z-index: 0;
}

/* Prevent overflow in any remaining native text elements */
[data-testid="stAppViewContainer"] .stMarkdown,
[data-testid="stAppViewContainer"] .stMarkdown p,
[data-testid="stAppViewContainer"] .stMarkdown div,
[data-testid="stAppViewContainer"] .stMarkdown span {
    white-space: normal !important;
    overflow-wrap: anywhere !important;
    word-break: normal !important;
}
[data-testid="stAppViewContainer"] pre,
[data-testid="stAppViewContainer"] code {
    white-space: pre-wrap !important;
    overflow-wrap: anywhere !important;
    word-break: break-word !important;
}

.brand {
    display: flex;
    align-items: center;
    gap: 13px;
}

.brand-icon {
    width: 49px;
    height: 49px;
    display: grid;
    place-items: center;
    border-radius: 14px;
    background: rgba(0,229,255,.10);
    border: 1px solid rgba(0,229,255,.5);
    box-shadow: 0 0 25px rgba(0,229,255,.15);
    font-size: 26px;
}

.brand-title {
    font-family: 'Orbitron', sans-serif;
    font-weight: 700;
    font-size: 1.35rem;
    letter-spacing: 1px;
    color: white;
}

.brand-subtitle {
    font-size: .65rem;
    color: var(--cyan);
    letter-spacing: 2px;
    margin-top: 4px;
}

.status-pill {
    text-align: center;
    border: 1px solid rgba(0,230,160,.35);
    background: rgba(0,230,160,.07);
    color: var(--green);
    border-radius: 30px;
    padding: 10px;
    font-family: 'Orbitron', sans-serif;
    font-size: .65rem;
}

.status-dot {
    display: inline-block;
    width: 7px;
    height: 7px;
    background: var(--green);
    border-radius: 50%;
    box-shadow: 0 0 10px var(--green);
    margin-right: 7px;
}

.hero {
    position: relative;
    overflow: hidden;
    padding: 38px;
    margin: 28px 0;
    border-radius: 20px;
    border: 1px solid rgba(0,229,255,.28);
    background: linear-gradient(115deg,#102c50,#09152e 75%);
    box-shadow: 0 15px 55px rgba(0,0,0,.3);
}

.hero:after {
    content: "";
    position: absolute;
    width: 280px;
    height: 280px;
    right: -80px;
    top: -150px;
    border: 1px solid rgba(0,229,255,.25);
    border-radius: 50%;
    box-shadow: 0 0 0 35px rgba(0,229,255,.03),
                0 0 0 75px rgba(0,229,255,.02);
}

.hero-tag {
    color: var(--cyan);
    font-family: 'Orbitron', sans-serif;
    font-size: .7rem;
    letter-spacing: 3px;
    margin-bottom: 16px;
}

.hero h1 {
    font-family: 'Orbitron', sans-serif;
    font-size: clamp(1.8rem,4vw,3rem);
    color: white;
    line-height: 1.3;
    margin: 0;
}

.hero h1 span {
    color: var(--cyan);
    text-shadow: 0 0 20px rgba(0,229,255,.4);
}

.hero p {
    color: #afc5df;
    max-width: 650px;
    font-size: .95rem;
    line-height: 1.8;
    margin-top: 15px;
}

.section-title {
    font-family: 'Orbitron', sans-serif;
    font-size: .76rem;
    letter-spacing: 2px;
    color: var(--cyan);
    margin: 25px 0 13px;
}

.section-line {
    height: 1px;
    background: linear-gradient(90deg,var(--cyan),transparent);
    opacity: .4;
    margin-bottom: 18px;
}

.panel {
    background: linear-gradient(145deg,#11213a,#091426);
    border: 1px solid rgba(0,229,255,.20);
    border-radius: 15px;
    padding: 20px;
    margin-bottom: 15px;
    box-shadow: 0 10px 30px rgba(0,0,0,.18);
}

.panel-label {
    color: #8ba4c4;
    font-family: 'Orbitron', sans-serif;
    font-size: .63rem;
    letter-spacing: 1.5px;
}

.panel-value {
    color: white;
    font-family: 'Orbitron', sans-serif;
    font-size: 1.3rem;
    font-weight: 700;
    margin-top: 10px;
}

.panel-desc {
    color: #8ba1bd;
    font-size: .76rem;
    margin-top: 7px;
}

/* RADAR */

.radar-wrap {
    display: flex;
    justify-content: center;
    padding: 20px 0;
}

.radar {
    width: 185px;
    height: 185px;
    border-radius: 50%;
    position: relative;
    overflow: hidden;
    border: 1px solid rgba(0,229,255,.65);
    background:
        radial-gradient(circle, transparent 19%,rgba(0,229,255,.16) 20%,transparent 21%),
        radial-gradient(circle, transparent 39%,rgba(0,229,255,.16) 40%,transparent 41%),
        radial-gradient(circle, transparent 59%,rgba(0,229,255,.16) 60%,transparent 61%),
        radial-gradient(circle, transparent 79%,rgba(0,229,255,.2) 80%,transparent 81%),
        rgba(0,229,255,.04);
    box-shadow: 0 0 30px rgba(0,229,255,.15);
}

.radar:before {
    content: "";
    position: absolute;
    width: 50%;
    height: 50%;
    top: 0;
    left: 50%;
    transform-origin: bottom left;
    background: conic-gradient(
        from 0deg,
        transparent 0deg,
        rgba(0,229,255,.04) 230deg,
        rgba(0,229,255,.55) 360deg
    );
    animation: radar-spin 4s linear infinite;
}

.radar:after {
    content: "";
    position: absolute;
    top: 50%;
    left: 0;
    width: 100%;
    height: 1px;
    background: rgba(0,229,255,.3);
}

.radar-center {
    position: absolute;
    width: 9px;
    height: 9px;
    border-radius: 50%;
    background: var(--cyan);
    top: 50%;
    left: 50%;
    transform: translate(-50%,-50%);
    box-shadow: 0 0 15px var(--cyan);
    z-index: 2;
}

@keyframes radar-spin {
    to { transform: rotate(360deg); }
}

/* SAFE STATUS RADAR */

.radar.safe {
    border-color: var(--green);
    background:
        radial-gradient(circle, transparent 19%,rgba(0,230,160,.2) 20%,transparent 21%),
        radial-gradient(circle, transparent 39%,rgba(0,230,160,.2) 40%,transparent 41%),
        radial-gradient(circle, transparent 59%,rgba(0,230,160,.2) 60%,transparent 61%),
        radial-gradient(circle, transparent 79%,rgba(0,230,160,.25) 80%,transparent 81%),
        rgba(0,230,160,.07);
    box-shadow: 0 0 30px rgba(0,230,160,.18);
}

.radar.safe:before {
    background: conic-gradient(
        from 0deg,
        transparent 0deg,
        rgba(0,230,160,.06) 230deg,
        rgba(0,230,160,.8) 360deg
    );
}

.radar.safe:after {
    background: rgba(0,230,160,.5);
}

.radar.safe .radar-center {
    background: var(--green);
    box-shadow: 0 0 20px var(--green);
}

.radar-caption.safe-text {
    color: var(--green);
    text-shadow: 0 0 10px rgba(0,230,160,.45);
}

/* RED ALERT RADAR */

.radar.alert {
    border-color: var(--red);
    background:
        radial-gradient(circle, transparent 19%,rgba(255,54,94,.2) 20%,transparent 21%),
        radial-gradient(circle, transparent 39%,rgba(255,54,94,.2) 40%,transparent 41%),
        radial-gradient(circle, transparent 59%,rgba(255,54,94,.2) 60%,transparent 61%),
        radial-gradient(circle, transparent 79%,rgba(255,54,94,.25) 80%,transparent 81%),
        rgba(255,54,94,.07);
    animation: alert-pulse 1.2s ease-in-out infinite alternate;
}

.radar.alert:before {
    background: conic-gradient(
        from 0deg,
        transparent 0deg,
        rgba(255,54,94,.06) 230deg,
        rgba(255,54,94,.8) 360deg
    );
}

.radar.alert:after {
    background: rgba(255,54,94,.5);
}

.radar.alert .radar-center {
    background: var(--red);
    box-shadow: 0 0 20px var(--red);
    animation: alert-pulse 0.7s infinite alternate;
}

@keyframes alert-pulse {
    from { box-shadow: 0 0 10px rgba(255,54,94,.4); }
    to { box-shadow: 0 0 30px rgba(255,54,94,.9); }
}

.radar-caption {
    text-align: center;
    font-family: 'Orbitron', sans-serif;
    font-size: .65rem;
    color: var(--cyan);
    letter-spacing: 2px;
}

.radar-caption.alert-text {
    color: var(--red);
    animation: alert-pulse 1s infinite alternate;
}

.telemetry {
    background: rgba(5,13,27,.8);
    border: 1px solid rgba(0,229,255,.18);
    border-radius: 12px;
    padding: 15px;
    color: #9cb0ca;
    font-size: .84rem;
    line-height: 2;
}

.telemetry span {
    color: var(--cyan);
}

.telemetry .red {
    color: var(--red);
}

.telemetry .safe-green {
    color: var(--green);
}

/* INPUT */

div[data-testid="stTextArea"] textarea {
    background: #080f1e !important;
    color: #e7f5ff !important;
    border: 1px solid rgba(0,229,255,.35) !important;
    border-radius: 13px !important;
    padding: 17px !important;
    font-size: 1rem !important;
    line-height: 1.7 !important;
    min-height: 145px;
}

div[data-testid="stTextArea"] textarea:focus {
    border-color: var(--cyan) !important;
    box-shadow: 0 0 18px rgba(0,229,255,.15) !important;
}

div[data-testid="stTextArea"] label {
    color: #b5c9e4 !important;
}

div.stButton > button {
    background: #101d34;
    color: #c4dcf2;
    border: 1px solid rgba(0,229,255,.25);
    border-radius: 10px;
    min-height: 43px;
    font-weight: 600;
    transition: .2s;
}

div.stButton > button:hover {
    border-color: var(--cyan);
    color: white;
    background: #142944;
    box-shadow: 0 0 15px rgba(0,229,255,.12);
}

div.stButton > button[kind="primary"] {
    background: linear-gradient(100deg,#087eaa,#3459bb);
    color: white;
    border: 1px solid rgba(0,229,255,.6);
    min-height: 52px;
    font-family: 'Orbitron',sans-serif;
    font-size: .75rem;
    letter-spacing: 1px;
    box-shadow: 0 0 24px rgba(0,150,255,.2);
}

/* RESULTS */

.result {
    border-radius: 16px;
    padding: 25px;
    margin: 18px 0;
    border: 1px solid;
}

.result.scam {
    background: linear-gradient(120deg,rgba(90,17,43,.65),#111629);
    border-color: rgba(255,69,103,.6);
    box-shadow: 0 0 28px rgba(255,69,103,.1);
}

.result.safe {
    background: linear-gradient(120deg,rgba(0,91,76,.45),#101a2a);
    border-color: rgba(0,230,160,.5);
}

.result-status {
    font-family: 'Orbitron',sans-serif;
    font-size: .68rem;
    letter-spacing: 2px;
    margin-bottom: 12px;
}

.result h2 {
    color: white;
    font-family: 'Orbitron',sans-serif;
    font-size: 1.6rem;
    margin: 0;
}

.result p {
    color: #b3c5d9;
    font-size: .88rem;
    line-height: 1.7;
    margin-top: 12px;
}

.prob-track {
    height: 10px;
    width: 100%;
    background: rgba(255,255,255,.10);
    border-radius: 20px;
    margin-top: 17px;
    overflow: hidden;
}

.prob-fill {
    height: 100%;
    border-radius: 20px;
}

.prob-scam {
    background: linear-gradient(90deg,#ff4567,#ff9670);
    box-shadow: 0 0 12px #ff4567;
}

.prob-safe {
    background: linear-gradient(90deg,#00b987,#00e6a0);
    box-shadow: 0 0 12px #00e6a0;
}

.footer {
    text-align: center;
    color: #7288a5;
    font-size: .76rem;
    line-height: 1.9;
    border-top: 1px solid rgba(0,229,255,.15);
    padding-top: 22px;
    margin-top: 35px;
}

div[data-testid="stExpander"] {
    background: #0b1628;
    border: 1px solid rgba(0,229,255,.22);
    border-radius: 12px;
}

div[data-testid="stExpander"] summary {
    color: #b9d9ef;
}

@media(max-width:700px) {
    .hero { padding: 24px; }
    .hero h1 { font-size: 1.8rem; }
    .radar { width: 150px; height: 150px; }
}
</style>
""")


# ==================================================
# HEADER
# ==================================================

header_left, header_right = st.columns([3, 1])

with header_left:
    render("""
    <div class="brand">
        <div class="brand-icon">🛡️</div>
        <div>
            <div class="brand-title">SCAMSENSE</div>
            <div class="brand-subtitle">
                AI-POWERED THREAT INTELLIGENCE
            </div>
        </div>
    </div>
    """)

with header_right:
    render("""
    <div class="status-pill">
        <span class="status-dot"></span>SYSTEM ONLINE
    </div>
    """)


# ==================================================
# HERO
# ==================================================

render("""
<div class="hero">
    <div class="hero-tag">
        ◈ DIGITAL MESSAGE SECURITY SYSTEM
    </div>
    <h1>DETECT THREATS.<br>
    <span>PROTECT TRUST.</span></h1>
    <p>
        An intelligent Roman Urdu message detection system.
        Analyse suspicious messages, identify scam patterns,
        and make safer digital decisions.
    </p>
</div>
""")


# ==================================================
# SYSTEM OVERVIEW
# ==================================================

render("""
<div class="section-title">◈ SYSTEM OVERVIEW</div>
<div class="section-line"></div>
""")

a, b, c, d = st.columns(4)

metrics = [
    ("ENGINE", "TF-IDF", "Character features"),
    ("CLASSIFIER", "LR", "Logistic Regression"),
    ("LANGUAGE", "ROM-UR", "Roman Urdu messages"),
    ("STATUS", "ACTIVE", "Model loaded")
]

for col, (label, value, desc) in zip([a,b,c,d], metrics):
    with col:
        color = "#00e6a0" if label == "STATUS" else "white"
        render(f"""
        <div class="panel">
            <div class="panel-label">{label}</div>
            <div class="panel-value" style="color:{color}">
                {value}
            </div>
            <div class="panel-desc">{desc}</div>
        </div>
        """)


# ==================================================
# THREAT ANALYSIS TERMINAL
# ==================================================

render("""
<div class="section-title">◈ THREAT ANALYSIS TERMINAL</div>
<div class="section-line"></div>
""")

left, right = st.columns([1.65, 1], gap="large")


# Only TWO examples - Friend Message removed

EXAMPLES = {
    "🎁 Prize message":
        "Mubarak ho! Aap ka 50000 ka inaam nikla hai. Apna PIN bhejein.",

    "🏦 Bank alert":
        "Aap ke account se Rs. 2,500 minus hue hain. Baqaya balance Rs. 14,320 hai."
}


# ==================================================
# INPUT SECTION
# ==================================================

with left:

    render("""
    <div class="section-title">01 / INPUT MESSAGE</div>
    """)

    st.caption(
        "Select a sample or enter your own Roman Urdu message."
    )

    cols = st.columns(2)

    for col, (label, example) in zip(cols, EXAMPLES.items()):
        with col:
            st.button(
                label,
                on_click=set_example,
                args=(example,),
                use_container_width=True
            )

    msg = st.text_area(
        "Message",
        key="msg",
        height=165,
        max_chars=1000,
        placeholder=">> Paste your Roman Urdu message here...",
        label_visibility="collapsed"
    )

    st.caption(
        "INPUT: ROMAN URDU  |  MAX LENGTH: 1000 CHARACTERS"
    )

    scan_col, clear_col = st.columns([3, 1])

    with scan_col:
        scan_clicked = st.button(
            "◈ INITIATE THREAT SCAN",
            type="primary",
            use_container_width=True
        )

    with clear_col:
        st.button(
            "RESET",
            on_click=reset_app,
            use_container_width=True
        )

    if scan_clicked:

        if not msg.strip():
            st.warning("Please enter a message before scanning.")

        else:
            p = float(
                clf.predict_proba(
                    vec.transform([normalize(msg)])
                )[0][1]
            )

            st.session_state.scan_result = {
                "probability": p,
                "is_scam": p >= 0.5
            }


# ==================================================
# RADAR - DYNAMIC THREAT STATUS
# ==================================================

result = st.session_state.scan_result

if result is not None and result["is_scam"]:
    radar_class = "alert"
    radar_status = "⚠ THREAT DETECTED"
    radar_text_class = "alert-text"
    telemetry_color = "red"
elif result is not None and not result["is_scam"]:
    radar_class = "safe"
    radar_status = "✓ SAFE TEXT"
    radar_text_class = "safe-text"
    telemetry_color = "safe-green"
else:
    radar_class = ""
    radar_status = "SCANNING ENVIRONMENT"
    radar_text_class = ""
    telemetry_color = ""


with right:

    render("""
    <div class="section-title">02 / LIVE RADAR</div>
    """)

    render(f"""
    <div class="panel">

        <div class="radar-wrap">
            <div class="radar {radar_class}">
                <div class="radar-center"></div>
            </div>
        </div>

        <div class="radar-caption {radar_text_class}">
            {radar_status}
        </div>

        <br>

        <div class="telemetry">
            <span class="{telemetry_color}">●</span>
            Detection engine : READY<br>

            <span class="{telemetry_color}">●</span>
            Text processor : ACTIVE<br>

            <span class="{telemetry_color}">●</span>
            Classification : ENABLED<br>

            <span class="{telemetry_color}">●</span>
            Threat monitoring : ACTIVE
        </div>

    </div>
    """)


# ==================================================
# RESULTS DASHBOARD
# ==================================================

if result is not None:

    p = result["probability"]
    is_scam = result["is_scam"]

    render("""
    <div class="section-title">
        ◈ 03 / THREAT INTELLIGENCE REPORT
    </div>
    <div class="section-line"></div>
    """)

    result_left, result_right = st.columns([1.3, 1])

    with result_left:

        if is_scam:

            render(f"""
            <div class="result scam">

                <div class="result-status"
                style="color:#ff718b">
                    ⚠ THREAT DETECTED
                </div>

                <h2>SCAM MESSAGE</h2>

                <p>
                    The classification model identified this
                    message as a potential scam. Exercise caution
                    and do not share sensitive information.
                </p>

                <div class="prob-track">
                    <div class="prob-fill prob-scam"
                    style="width:{p*100:.1f}%">
                    </div>
                </div>

            </div>
            """)

        else:

            render(f"""
            <div class="result safe">

                <div class="result-status"
                style="color:#00e6a0">
                    ✓ NO SCAM PATTERN DETECTED
                </div>

                <h2>LOOKS SAFE</h2>

                <p>
                    The classification model identified this
                    message as likely safe. Always verify
                    unexpected requests independently.
                </p>

                <div class="prob-track">
                    <div class="prob-fill prob-safe"
                    style="width:{p*100:.1f}%">
                    </div>
                </div>

            </div>
            """)

    with result_right:

        color = "#ff6380" if is_scam else "#00e6a0"

        render(f"""
        <div class="panel">

            <div class="panel-label">
                MODEL SCAM PROBABILITY
            </div>

            <div class="panel-value"
            style="font-size:2.3rem;color:{color}">
                {p*100:.1f}%
            </div>

            <div class="panel-desc">
                Estimated probability of scam classification
            </div>

            <br>

            <div class="panel-label">
                CLASSIFICATION THRESHOLD
            </div>

            <div class="panel-value">0.50</div>

            <div class="panel-desc">
                Scores at or above 0.50 are classified as SCAM.
            </div>

        </div>
        """)

    if 0.35 <= p <= 0.65:
        st.warning(
            "BORDERLINE RESULT: The model is uncertain around "
            "the classification threshold. Review carefully."
        )

    render("""
    <div class="telemetry">
        <span>REPORT STATUS:</span> ANALYSIS COMPLETE<br>
        <span>MODEL:</span> TF-IDF + LOGISTIC REGRESSION<br>
        <span>OUTPUT:</span> BINARY CLASSIFICATION
    </div>
    """)


# ==================================================
# HOW IT WORKS
# ==================================================

with st.expander("◈ HOW SCAMSENSE WORKS"):

    st.markdown("""
    **01 — Text normalization**

    The message is cleaned to handle selected obfuscation
    patterns. For example, 1naam becomes inaam and
    i.n.a.a.m becomes inaam.

    **02 — Feature extraction**

    Character patterns are converted into numerical features
    using the TF-IDF vectorizer.

    **03 — Machine learning classification**

    Logistic Regression estimates the probability that the
    message belongs to the scam class.

    **04 — Threat assessment**

    The estimated probability is compared against the 0.50 threshold.

    **05 — Final report**

    ScamSense displays SCAM or SAFE alongside the estimated score.

    In our small tests it caught about 3 in 4 scams,
    so it can be wrong.
    """)


# ==================================================
# FOOTER
# ==================================================

render("""
<div class="footer">

    <div style="
        font-family:Orbitron;
        font-size:.9rem;
        color:#00e5ff;
        letter-spacing:3px;
        margin-bottom:8px;
    ">
        SCAMSENSE
    </div>

    AI-POWERED ROMAN URDU SCAM DETECTION

    <br>
    A UNIVERSITY INFORMATION SECURITY PROJECT

    <br><br>

    Messages are not intentionally stored by this interface.
    ScamSense is a student project and can make mistakes.
    Always verify sensitive requests independently.

    <br>
    © 2026 SCAMSENSE | DIGITAL SAFETY INITIATIVE

</div>
""")
