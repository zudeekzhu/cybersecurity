import streamlit as st
import easyocr
import numpy as np
import plotly.graph_objects as go
from PIL import Image
from email_rules import email_rule_score

# ---------------- PAGE CONFIG ----------------
st.set_page_config(
    page_title="Screenshot Detection - CyberShield",
    page_icon="🖼",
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

/* ---------- UPLOAD SECTION ---------- */
.upload-container {
    background: linear-gradient(145deg, rgba(10, 15, 40, 0.9), rgba(5, 10, 30, 0.95));
    border-radius: 15px;
    border: 1px solid rgba(0, 255, 136, 0.2);
    padding: 40px;
    margin-bottom: 30px;
    box-shadow: 
        0 10px 30px rgba(0, 0, 0, 0.5),
        0 0 0 1px rgba(0, 255, 136, 0.1),
        inset 0 0 20px rgba(0, 255, 136, 0.05);
    text-align: center;
}

.upload-label {
    font-family: 'Orbitron', monospace;
    font-size: 1.2rem;
    color: #00ff88;
    margin-bottom: 20px;
    display: flex;
    align-items: center;
    justify-content: center;
    gap: 10px;
}

/* ---------- UPLOAD BUTTON STYLING ---------- */
.stFileUploader > div > div {
    border: 2px dashed rgba(0, 255, 136, 0.3) !important;
    background: rgba(0, 0, 0, 0.5) !important;
    border-radius: 15px !important;
    padding: 40px 20px !important;
}

.stFileUploader > div > div:hover {
    border-color: #00ff88 !important;
    background: rgba(0, 0, 0, 0.7) !important;
}

.stFileUploader > div > div > small {
    color: #00c8ff !important;
    font-family: 'Share Tech Mono', monospace !important;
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

/* ---------- PREVIEW CONTAINER ---------- */
.preview-container {
    background: linear-gradient(145deg, rgba(10, 15, 40, 0.9), rgba(5, 10, 30, 0.95));
    border-radius: 15px;
    border: 1px solid rgba(0, 255, 136, 0.2);
    padding: 30px;
    margin: 30px 0;
    box-shadow: 
        0 10px 30px rgba(0, 0, 0, 0.5),
        0 0 0 1px rgba(0, 255, 136, 0.1),
        inset 0 0 20px rgba(0, 255, 136, 0.05);
}

.preview-title {
    font-family: 'Orbitron', monospace;
    font-size: 1.3rem;
    color: #00ff88;
    margin-bottom: 20px;
    text-transform: uppercase;
    letter-spacing: 1px;
    display: flex;
    align-items: center;
    gap: 10px;
}

/* ---------- IMAGE PREVIEW ---------- */
.image-preview {
    border-radius: 10px;
    border: 1px solid rgba(0, 255, 136, 0.3);
    overflow: hidden;
    box-shadow: 0 10px 20px rgba(0, 0, 0, 0.3);
}

/* ---------- EXTRACTED TEXT CONTAINER ---------- */
.text-container {
    background: linear-gradient(145deg, rgba(10, 15, 40, 0.9), rgba(5, 10, 30, 0.95));
    border-radius: 15px;
    border: 1px solid rgba(0, 255, 136, 0.2);
    padding: 30px;
    margin: 30px 0;
    box-shadow: 
        0 10px 30px rgba(0, 0, 0, 0.5),
        0 0 0 1px rgba(0, 255, 136, 0.1),
        inset 0 0 20px rgba(0, 255, 136, 0.05);
}

.text-title {
    font-family: 'Orbitron', monospace;
    font-size: 1.3rem;
    color: #00ff88;
    margin-bottom: 20px;
    text-transform: uppercase;
    letter-spacing: 1px;
    display: flex;
    align-items: center;
    gap: 10px;
}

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

/* ---------- SCORE CARD ---------- */
.score-card {
    background: rgba(0, 0, 0, 0.5);
    border-radius: 12px;
    padding: 25px;
    border: 1px solid rgba(0, 255, 136, 0.15);
    text-align: center;
    margin: 20px auto;
    max-width: 300px;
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
    margin-bottom: 15px;
    text-transform: uppercase;
    letter-spacing: 1px;
}

.score-value {
    font-family: 'Orbitron', monospace;
    font-size: 2.5rem;
    font-weight: 700;
    color: #00ff88;
}

/* ---------- RESULT CARD ---------- */
.result-card {
    background: rgba(0, 0, 0, 0.5);
    border-radius: 12px;
    padding: 30px;
    border: 1px solid rgba(0, 255, 136, 0.15);
    margin-top: 30px;
    text-align: center;
}

.result-text {
    font-family: 'Orbitron', monospace;
    font-size: 1.4rem;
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

/* ---------- PROGRESS BAR ---------- */
.progress-container {
    background: rgba(0, 0, 0, 0.3);
    border-radius: 10px;
    padding: 5px;
    margin: 20px 0;
    border: 1px solid rgba(0, 255, 136, 0.2);
}

.stProgress > div > div > div {
    background: linear-gradient(90deg, #00ff88, #00c8ff) !important;
}
</style>
""", unsafe_allow_html=True)

# ---------------- HEADER ----------------
st.markdown("""
<div class="main-header">
    <div class="header-glow"></div>
    <div class="header-title">🖼 SCREENSHOT PHISHING DETECTION</div>
    <div class="header-subtitle">Visual Content Security Analysis System</div>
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

# ---------------- LOAD OCR READER ----------------
@st.cache_resource
def load_ocr():
    return easyocr.Reader(['en'])

reader = load_ocr()

# ---------------- OCR FUNCTION ----------------
def extract_text_from_image(image):
    image_np = np.array(image)
    results = reader.readtext(image_np, detail=0)
    extracted_text = " ".join(results)
    return extracted_text

# ---------------- UPLOAD SECTION ----------------
st.markdown('<div class="upload-container">', unsafe_allow_html=True)
st.markdown('<div class="upload-label">📤 UPLOAD SCREENSHOT IMAGE</div>', unsafe_allow_html=True)

uploaded_file = st.file_uploader(
    "",
    type=["png", "jpg", "jpeg"],
    label_visibility="collapsed"
)

st.markdown('</div>', unsafe_allow_html=True)

# ---------------- ANALYSIS LOGIC ----------------
if uploaded_file is not None:
    # Load and display image
    image = Image.open(uploaded_file)
    
    # Preview Container
    st.markdown('<div class="preview-container">', unsafe_allow_html=True)
    st.markdown('<div class="preview-title">🖼 UPLOADED SCREENSHOT PREVIEW</div>', unsafe_allow_html=True)
    st.markdown('<div class="image-preview">', unsafe_allow_html=True)
    st.image(image, use_column_width=True)
    st.markdown('</div>', unsafe_allow_html=True)
    st.markdown('</div>', unsafe_allow_html=True)  # Close preview-container
    
    # Analyze Button
    if st.button("🔍 ANALYZE SCREENSHOT FOR THREATS"):
        # Extract text using OCR
        with st.spinner("🔄 Extracting text from image..."):
            extracted_text = extract_text_from_image(image)
        
        # Check if text was extracted
        if extracted_text.strip() == "":
            st.markdown('<div class="results-container">', unsafe_allow_html=True)
            st.markdown('<div class="results-title">⚠️ NO TEXT DETECTED</div>', unsafe_allow_html=True)
            st.markdown('<p style="text-align: center; color: #ffaa00;">No readable text was found in the uploaded image.</p>', unsafe_allow_html=True)
            st.markdown('</div>', unsafe_allow_html=True)
        else:
            # Display extracted text
            st.markdown('<div class="text-container">', unsafe_allow_html=True)
            st.markdown('<div class="text-title">📝 EXTRACTED TEXT FROM IMAGE</div>', unsafe_allow_html=True)
            st.text_area("", extracted_text, height=200, label_visibility="collapsed")
            st.markdown('</div>', unsafe_allow_html=True)
            
            # Phishing Analysis
            with st.spinner("🔄 Analyzing for phishing threats..."):
                rule_score = email_rule_score(extracted_text)
                final_score = rule_score
            
            # Show Risk Gauge
            show_risk_gauge(final_score)
            
            # Results Container
            st.markdown('<div class="results-container">', unsafe_allow_html=True)
            st.markdown('<div class="results-title">📊 PHISHING ANALYSIS RESULTS</div>', unsafe_allow_html=True)
            
            # Score Card
            st.markdown('<div class="score-card">', unsafe_allow_html=True)
            st.markdown('<div class="score-label">RISK SCORE</div>', unsafe_allow_html=True)
            st.markdown(f'<div class="score-value">{final_score:.2f}</div>', unsafe_allow_html=True)
            st.markdown('</div>', unsafe_allow_html=True)
            
            # Progress Bar
            st.markdown('<div class="progress-container">', unsafe_allow_html=True)
            st.progress(final_score)
            st.markdown('</div>', unsafe_allow_html=True)
            
            # Result Decision
            if final_score >= 0.56:
                decision = "🚨 PHISHING CONTENT DETECTED"
                result_class = "result-phishing"
            elif final_score >= 0.40:
                decision = "⚠️ SUSPICIOUS CONTENT DETECTED"
                result_class = "result-suspicious"
            else:
                decision = "✅ LEGITIMATE CONTENT"
                result_class = "result-legitimate"
            
            # Result Card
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