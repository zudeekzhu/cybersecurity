import streamlit as st
import plotly.graph_objects as go
import joblib
from email_rules import email_rule_score

# ---------------- PAGE CONFIG ----------------
st.set_page_config(
    page_title="Email Detection - CyberShield",
    page_icon="📧",
    layout="wide"
)

# ---------------- INLINE CSS (Match Homepage Theme) ----------------
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Orbitron:wght@400;500;600;700;800;900&display=swap');
@import url('https://fonts.googleapis.com/css2?family=Share+Tech+Mono&display=swap');
@import url('https://fonts.googleapis.com/css2?family=Rajdhani:wght@300;400;500;600;700&display=swap');

html, body, [class*="css"] {
    font-family: 'Rajdhani', sans-serif;
    background-color: #000000;
    color: #ffffff;
}

.stApp {
    background: 
        radial-gradient(circle at 0% 0%, rgba(0, 255, 136, 0.1) 0%, transparent 50%),
        radial-gradient(circle at 100% 0%, rgba(0, 200, 255, 0.1) 0%, transparent 50%),
        radial-gradient(circle at 100% 100%, rgba(255, 0, 255, 0.1) 0%, transparent 50%),
        radial-gradient(circle at 0% 100%, rgba(255, 100, 0, 0.1) 0%, transparent 50%),
        linear-gradient(180deg, #000000 0%, #0a0a2a 50%, #000000 100%);
    min-height: 100vh;
}

/* ---------- HEADER ---------- */
.main-header {
    text-align: center;
    padding: 30px 20px;
    background: rgba(0, 0, 0, 0.7);
    backdrop-filter: blur(10px);
    border-bottom: 1px solid rgba(0, 255, 136, 0.3);
    margin-bottom: 30px;
    position: relative;
    overflow: hidden;
}

.header-glow {
    position: absolute;
    top: 0;
    left: 0;
    right: 0;
    height: 2px;
    background: linear-gradient(90deg, transparent, #00ff88, #00c8ff, #ff00ff, transparent);
    animation: glowMove 3s linear infinite;
}

@keyframes glowMove {
    0% { transform: translateX(-100%); }
    100% { transform: translateX(100%); }
}

.header-title {
    font-family: 'Orbitron', monospace;
    font-size: 2.8rem;
    font-weight: 900;
    letter-spacing: 2px;
    background: linear-gradient(90deg, #00ff88, #00c8ff, #ff00ff);
    -webkit-background-clip: text;
    background-clip: text;
    color: transparent;
    margin: 0;
    text-transform: uppercase;
    text-shadow: 0 0 20px rgba(0, 255, 136, 0.3);
}

.header-subtitle {
    font-family: 'Share Tech Mono', monospace;
    font-size: 1rem;
    color: #00ff88;
    margin-top: 10px;
    letter-spacing: 1px;
}

/* ---------- CONTAINER ---------- */
.main-container {
    max-width: 1200px;
    margin: 0 auto;
    padding: 0 20px;
}

/* ---------- INPUT SECTION ---------- */
.input-container {
    background: linear-gradient(145deg, rgba(10, 15, 40, 0.9), rgba(5, 10, 30, 0.95));
    border-radius: 15px;
    border: 1px solid rgba(0, 255, 136, 0.2);
    padding: 30px;
    margin-bottom: 30px;
    box-shadow: 
        0 10px 30px rgba(0, 0, 0, 0.5),
        0 0 0 1px rgba(0, 255, 136, 0.1),
        inset 0 0 20px rgba(0, 255, 136, 0.05);
}

.input-label {
    font-family: 'Orbitron', monospace;
    font-size: 1.2rem;
    color: #00ff88;
    margin-bottom: 15px;
    display: flex;
    align-items: center;
    gap: 10px;
}

/* ---------- TEXTAREA STYLING ---------- */
.stTextArea textarea {
    background: rgba(0, 0, 0, 0.7) !important;
    border: 1px solid rgba(0, 255, 136, 0.3) !important;
    border-radius: 10px !important;
    color: #ffffff !important;
    font-family: 'Rajdhani', sans-serif !important;
    font-size: 1rem !important;
    padding: 15px !important;
}

.stTextArea textarea:focus {
    border-color: #00ff88 !important;
    box-shadow: 0 0 15px rgba(0, 255, 136, 0.3) !important;
    outline: none !important;
}

/* ---------- BUTTON STYLING ---------- */
.stButton > button {
    width: 100%;
    height: 55px;
    border-radius: 12px;
    font-family: 'Orbitron', monospace;
    font-weight: 700;
    font-size: 1.1rem;
    color: #000000;
    background: linear-gradient(90deg, #00ff88, #00c8ff);
    background-size: 200% 200%;
    border: none;
    transition: all 0.3s ease;
    position: relative;
    overflow: hidden;
    text-transform: uppercase;
    letter-spacing: 2px;
    cursor: pointer;
    margin-top: 20px;
}

.stButton > button::before {
    content: '';
    position: absolute;
    top: 0;
    left: -100%;
    width: 100%;
    height: 100%;
    background: linear-gradient(90deg, transparent, rgba(255, 255, 255, 0.3), transparent);
    transition: left 0.5s ease;
}

.stButton > button:hover::before {
    left: 100%;
}

.stButton > button:hover {
    background-position: 100% 0;
    transform: translateY(-3px);
    box-shadow: 
        0 10px 25px rgba(0, 255, 136, 0.4),
        0 0 30px rgba(0, 255, 136, 0.2);
}

/* ---------- RESULTS CONTAINER ---------- */
.results-container {
    background: linear-gradient(145deg, rgba(10, 15, 40, 0.9), rgba(5, 10, 30, 0.95));
    border-radius: 15px;
    border: 1px solid rgba(0, 255, 136, 0.2);
    padding: 30px;
    margin-top: 30px;
    box-shadow: 
        0 10px 30px rgba(0, 0, 0, 0.5),
        0 0 0 1px rgba(0, 255, 136, 0.1),
        inset 0 0 20px rgba(0, 255, 136, 0.05);
}

.results-title {
    font-family: 'Orbitron', monospace;
    font-size: 1.5rem;
    color: #00ff88;
    margin-bottom: 25px;
    text-transform: uppercase;
    letter-spacing: 1px;
    display: flex;
    align-items: center;
    gap: 10px;
}

/* ---------- SCORE CARDS ---------- */
.scores-grid {
    display: grid;
    grid-template-columns: repeat(3, 1fr);
    gap: 20px;
    margin: 30px 0;
}

@media (max-width: 768px) {
    .scores-grid {
        grid-template-columns: 1fr;
    }
}

.score-card {
    background: rgba(0, 0, 0, 0.5);
    border-radius: 12px;
    padding: 20px;
    border: 1px solid rgba(0, 255, 136, 0.15);
    text-align: center;
    transition: all 0.3s ease;
}

.score-card:hover {
    border-color: #00ff88;
    transform: translateY(-5px);
    box-shadow: 0 10px 20px rgba(0, 255, 136, 0.1);
}

.score-label {
    font-family: 'Share Tech Mono', monospace;
    font-size: 0.9rem;
    color: #00c8ff;
    margin-bottom: 10px;
    text-transform: uppercase;
    letter-spacing: 1px;
}

.score-value {
    font-family: 'Orbitron', monospace;
    font-size: 2rem;
    font-weight: 700;
    color: #00ff88;
}

/* ---------- RESULT CARD ---------- */
.result-card {
    background: rgba(0, 0, 0, 0.5);
    border-radius: 12px;
    padding: 25px;
    border: 1px solid rgba(0, 255, 136, 0.15);
    margin-top: 20px;
    text-align: center;
}

.result-text {
    font-family: 'Orbitron', monospace;
    font-size: 1.3rem;
    font-weight: 700;
    letter-spacing: 1px;
}

.result-phishing {
    color: #ff4444;
    text-shadow: 0 0 10px rgba(255, 68, 68, 0.5);
}

.result-suspicious {
    color: #ffaa00;
    text-shadow: 0 0 10px rgba(255, 170, 0, 0.5);
}

.result-legitimate {
    color: #00ff88;
    text-shadow: 0 0 10px rgba(0, 255, 136, 0.5);
}

/* ---------- GAUGE CONTAINER ---------- */
.gauge-container {
    background: rgba(0, 0, 0, 0.5);
    border-radius: 12px;
    padding: 20px;
    border: 1px solid rgba(0, 255, 136, 0.15);
    margin: 20px 0;
}

/* ---------- BACK BUTTON ---------- */
.back-button {
    text-align: center;
    margin-top: 40px;
}

.back-button .stButton > button {
    max-width: 250px;
    background: linear-gradient(90deg, #666666, #888888);
}

.back-button .stButton > button:hover {
    background: linear-gradient(90deg, #888888, #aaaaaa);
}
</style>
""", unsafe_allow_html=True)

# ---------------- HEADER ----------------
st.markdown("""
<div class="main-header">
    <div class="header-glow"></div>
    <div class="header-title">📧 EMAIL PHISHING DETECTION</div>
    <div class="header-subtitle">AI-Powered Email Security Analysis System</div>
</div>
""", unsafe_allow_html=True)

# ---------------- MAIN CONTAINER ----------------
st.markdown('<div class="main-container">', unsafe_allow_html=True)

# ---------------- RISK GAUGE (UI ONLY) ----------------
def show_risk_gauge(score):
    fig = go.Figure(go.Indicator(
        mode="gauge+number",
        value=score * 100,
        number={"suffix": "%", "font": {"color": "white", "size": 28}},
        gauge={
            "axis": {"range": [0, 100], "tickcolor": "white", "tickfont": {"color": "white"}},
            "bar": {
                "color": (
                    "#ef4444" if score >= 0.56
                    else "#facc15" if score >= 0.40
                    else "#22c55e"
                )
            },
            "steps": [
                {"range": [0, 40], "color": "#16a34a"},
                {"range": [40, 56], "color": "#eab308"},
                {"range": [56, 100], "color": "#dc2626"},
            ],
            "borderwidth": 2,
            "bordercolor": "#00ff88",
        }
    ))

    fig.update_layout(
        height=280,
        margin=dict(l=30, r=30, t=40, b=30),
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        font=dict(color="white", size=14, family="Rajdhani"),
    )

    # Wrap in container
    st.markdown('<div class="gauge-container">', unsafe_allow_html=True)
    st.plotly_chart(fig, use_container_width=True, config={'displayModeBar': False})
    st.markdown('</div>', unsafe_allow_html=True)

# ---------------- LOAD MODEL ----------------
@st.cache_resource
def load_pipeline():
    return joblib.load("phishing_pipeline.pkl")

pipeline = load_pipeline()

# ---------------- SCORING FUNCTION ----------------
def email_phishing_score(email_text):
    ml_score = pipeline.predict_proba([email_text])[0][1]
    rule_score = email_rule_score(email_text)

    # Keep your existing logic
    final_score = max(ml_score, rule_score)

    if final_score >= 0.56:
        decision = "🚨 PHISHING EMAIL DETECTED"
    elif final_score >= 0.50:
        decision = "⚠️ SUSPICIOUS EMAIL DETECTED"
    else:
        decision = "✅ LEGITIMATE EMAIL"

    return final_score, ml_score, rule_score, decision

# ---------------- INPUT SECTION ----------------
st.markdown('<div class="input-container">', unsafe_allow_html=True)
st.markdown('<div class="input-label">📋 PASTE EMAIL CONTENT BELOW</div>', unsafe_allow_html=True)
email_text = st.text_area("", placeholder="Paste the email content here for analysis...", height=200, label_visibility="collapsed")
st.markdown('</div>', unsafe_allow_html=True)

# ---------------- ANALYZE BUTTON ----------------
if st.button(" ANALYZE EMAIL CONTENT"):
    if email_text.strip() == "":
        st.warning("⚠️ Please enter email content to analyze")
    else:
        final_score, ml_score, rule_score, decision = email_phishing_score(email_text)
        
        # Show Risk Gauge
        show_risk_gauge(final_score)
        
        # Results Container
        st.markdown('<div class="results-container">', unsafe_allow_html=True)
        
        # Results Title
        st.markdown('<div class="results-title">📊 ANALYSIS RESULTS</div>', unsafe_allow_html=True)
        
        # Scores Grid
        st.markdown('<div class="scores-grid">', unsafe_allow_html=True)
        
        # ML Score Card
        st.markdown(f"""
        <div class="score-card">
            <div class="score-label">ML SCORE</div>
            <div class="score-value">{ml_score:.2f}</div>
        </div>
        """, unsafe_allow_html=True)
        
        # Rule Score Card
        st.markdown(f"""
        <div class="score-card">
            <div class="score-label">RULE SCORE</div>
            <div class="score-value">{rule_score:.2f}</div>
        </div>
        """, unsafe_allow_html=True)
        
        # Final Score Card
        st.markdown(f"""
        <div class="score-card">
            <div class="score-label">FINAL SCORE</div>
            <div class="score-value">{final_score:.2f}</div>
        </div>
        """, unsafe_allow_html=True)
        
        st.markdown('</div>', unsafe_allow_html=True)  # Close scores-grid
        
        # Result Card with conditional styling
        if "PHISHING" in decision:
            result_class = "result-phishing"
        elif "SUSPICIOUS" in decision:
            result_class = "result-suspicious"
        else:
            result_class = "result-legitimate"
        
        st.markdown(f"""
        <div class="result-card">
            <div class="result-text {result_class}">{decision}</div>
        </div>
        """, unsafe_allow_html=True)
        
        st.markdown('</div>', unsafe_allow_html=True)  # Close results-container

# ---------------- BACK BUTTON ----------------
st.markdown('<div class="back-button">', unsafe_allow_html=True)
if st.button("← BACK TO DASHBOARD"):
    st.switch_page("app.py")
st.markdown('</div>', unsafe_allow_html=True)

st.markdown('</div>', unsafe_allow_html=True)  # Close main-container