import streamlit as st

# ---------------- PAGE CONFIG ----------------
st.set_page_config(
    page_title="CyberShield - Phishing Detection",
    page_icon="🛡️",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# ---------------- IMAGE URLs ----------------
EMAIL_IMAGE = "https://images.unsplash.com/photo-1499209974431-9dddcece7f88?auto=format&fit=crop&w=1200&q=80"
URL_IMAGE = "https://images.unsplash.com/photo-1611224923853-80b023f02d71?auto=format&fit=crop&w=1200&q=80"
SCREENSHOT_IMAGE = "https://images.unsplash.com/photo-1555949963-aa79dcee981c?auto=format&fit=crop&w=1200&q=80"

# ---------------- INLINE CSS ----------------
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Orbitron:wght@400;500;600;700;800;900&display=swap');
@import url('https://fonts.googleapis.com/css2?family=Share+Tech+Mono&display=swap');
@import url('https://fonts.googleapis.com/css2?family=Rajdhani:wght@300;400;500;600;700&display=swap');

* {
    margin: 0;
    padding: 0;
    box-sizing: border-box;
}

html, body, [class*="css"] {
    font-family: 'Rajdhani', sans-serif;
    background-color: #000000;
    color: #ffffff;
    overflow-x: hidden;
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

/* ---------- MATRIX BACKGROUND ---------- */
.matrix-bg {
    position: fixed;
    top: 0;
    left: 0;
    width: 100%;
    height: 100%;
    background: 
        repeating-linear-gradient(0deg, transparent, transparent 2px, rgba(0, 255, 136, 0.05) 2px, rgba(0, 255, 136, 0.05) 4px),
        repeating-linear-gradient(90deg, transparent, transparent 2px, rgba(0, 200, 255, 0.05) 2px, rgba(0, 200, 255, 0.05) 4px);
    background-size: 100px 100px;
    z-index: -2;
    opacity: 0.3;
}

/* ---------- HEADER ---------- */
.main-header {
    text-align: center;
    padding: 40px 20px 30px 20px;
    background: rgba(0, 0, 0, 0.7);
    backdrop-filter: blur(10px);
    border-bottom: 1px solid rgba(0, 255, 136, 0.3);
    margin-bottom: 40px;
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

.logo-container {
    display: flex;
    align-items: center;
    justify-content: center;
    gap: 20px;
    margin-bottom: 15px;
}

.logo-icon {
    font-size: 48px;
    background: linear-gradient(45deg, #00ff88, #00c8ff, #ff00ff);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    filter: drop-shadow(0 0 20px rgba(0, 255, 136, 0.5));
}

.main-title {
    font-family: 'Orbitron', monospace;
    font-size: 3.5rem;
    font-weight: 900;
    letter-spacing: 3px;
    background: linear-gradient(90deg, #00ff88, #00c8ff, #ff00ff);
    -webkit-background-clip: text;
    background-clip: text;
    color: transparent;
    margin: 0;
    text-transform: uppercase;
    text-shadow: 0 0 30px rgba(0, 255, 136, 0.3);
}

.subtitle {
    font-family: 'Share Tech Mono', monospace;
    font-size: 1.2rem;
    color: #00ff88;
    margin-top: 10px;
    letter-spacing: 2px;
}

/* ---------- MODULE CONTAINER ---------- */
.module-wrapper {
    background: linear-gradient(145deg, rgba(10, 15, 40, 0.9), rgba(5, 10, 30, 0.95));
    border-radius: 20px;
    border: 1px solid rgba(0, 255, 136, 0.2);
    margin: 30px auto;
    padding: 40px;
    box-shadow: 
        0 10px 30px rgba(0, 0, 0, 0.5),
        0 0 0 1px rgba(0, 255, 136, 0.1),
        inset 0 0 20px rgba(0, 255, 136, 0.05);
    transition: all 0.3s ease;
    position: relative;
    overflow: hidden;
}

.module-wrapper::before {
    content: '';
    position: absolute;
    top: 0;
    left: 0;
    right: 0;
    height: 2px;
    background: linear-gradient(90deg, transparent, #00ff88, transparent);
}

.module-wrapper:hover {
    transform: translateY(-5px);
    border-color: #00ff88;
    box-shadow: 
        0 20px 40px rgba(0, 0, 0, 0.7),
        0 0 30px rgba(0, 255, 136, 0.2),
        inset 0 0 20px rgba(0, 255, 136, 0.1);
}

/* ---------- MODULE HEADER ---------- */
.module-header {
    display: flex;
    align-items: center;
    gap: 20px;
    margin-bottom: 25px;
}

.module-icon-large {
    font-size: 56px;
    background: linear-gradient(45deg, #00ff88, #00c8ff);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    min-width: 70px;
    text-align: center;
    filter: drop-shadow(0 0 15px rgba(0, 255, 136, 0.5));
}

.module-title-text {
    font-family: 'Orbitron', monospace;
    font-size: 2.5rem;
    font-weight: 700;
    color: #00ff88;
    margin: 0;
    text-transform: uppercase;
    letter-spacing: 2px;
    text-shadow: 0 0 20px rgba(0, 255, 136, 0.3);
}

.module-subtitle-text {
    font-family: 'Share Tech Mono', monospace;
    font-size: 1.1rem;
    color: #00c8ff;
    margin-top: 5px;
    letter-spacing: 1px;
}

/* ---------- MODULE CONTENT ---------- */
.module-content-grid {
    display: grid;
    grid-template-columns: 1fr 1fr;
    gap: 50px;
    align-items: start;
}

@media (max-width: 1100px) {
    .module-content-grid {
        grid-template-columns: 1fr;
        gap: 30px;
    }
}

/* ---------- MODULE TEXT CONTENT ---------- */
.module-description-text {
    font-size: 1.15rem;
    color: #ffffff;
    line-height: 1.7;
    margin-bottom: 25px;
    padding-right: 20px;
}

.features-title-text {
    font-family: 'Orbitron', monospace;
    font-size: 1.4rem;
    color: #00c8ff;
    margin-bottom: 20px;
    text-transform: uppercase;
    letter-spacing: 1px;
}

.feature-item {
    color: #ffffff;
    font-size: 1.05rem;
    padding: 10px 0;
    padding-left: 30px;
    position: relative;
    border-bottom: 1px solid rgba(0, 255, 136, 0.1);
    transition: all 0.3s ease;
}

.feature-item:hover {
    color: #00ff88;
    transform: translateX(5px);
}

.feature-item::before {
    content: '⟫';
    position: absolute;
    left: 0;
    color: #00ff88;
    font-weight: bold;
    font-size: 1.3rem;
}

/* ---------- MODULE IMAGE ---------- */
.module-image-container {
    position: relative;
    border-radius: 15px;
    overflow: hidden;
    border: 1px solid rgba(0, 255, 136, 0.3);
    box-shadow: 0 10px 30px rgba(0, 0, 0, 0.5);
}

.module-image {
    width: 100%;
    height: 320px;
    object-fit: cover;
    display: block;
    transition: transform 0.3s ease;
}

.module-image-container:hover .module-image {
    transform: scale(1.05);
}

.image-label {
    position: absolute;
    bottom: 0;
    left: 0;
    right: 0;
    background: linear-gradient(transparent, rgba(0, 0, 0, 0.9));
    padding: 20px;
    color: white;
}

.image-label-title {
    font-family: 'Orbitron', monospace;
    font-size: 1.2rem;
    color: #00ff88;
    margin-bottom: 5px;
}

.image-label-desc {
    font-size: 0.95rem;
    color: #ffffff;
    opacity: 0.9;
}

/* ---------- BUTTON ---------- */
.action-button-container {
    text-align: center;
    margin-top: 30px;
}

.stButton > button {
    width: 100%;
    max-width: 350px;
    height: 65px;
    border-radius: 12px;
    font-family: 'Orbitron', monospace;
    font-weight: 700;
    font-size: 1.2rem;
    color: #000000;
    background: linear-gradient(90deg, #00ff88, #00c8ff, #00ff88);
    background-size: 200% 200%;
    border: none;
    transition: all 0.4s ease;
    position: relative;
    overflow: hidden;
    text-transform: uppercase;
    letter-spacing: 2px;
    cursor: pointer;
    box-shadow: 0 5px 20px rgba(0, 255, 136, 0.3);
}

.stButton > button::before {
    content: '';
    position: absolute;
    top: 0;
    left: -100%;
    width: 100%;
    height: 100%;
    background: linear-gradient(90deg, transparent, rgba(255, 255, 255, 0.4), transparent);
    transition: left 0.7s ease;
}

.stButton > button:hover::before {
    left: 100%;
}

.stButton > button:hover {
    background-position: 100% 0;
    transform: translateY(-5px);
    box-shadow: 
        0 15px 35px rgba(0, 255, 136, 0.5),
        0 0 40px rgba(0, 255, 136, 0.2);
}

/* ---------- FOOTER ---------- */
.cyber-footer {
    text-align: center;
    padding: 40px 20px;
    margin-top: 60px;
    background: rgba(0, 0, 0, 0.9);
    border-top: 1px solid rgba(0, 255, 136, 0.3);
    position: relative;
    overflow: hidden;
    border: 1px solid rgba(0, 255, 136, 0.3);
    animation: borderGlow 3s infinite;
}

@keyframes borderGlow {
    0%, 100% { border-color: rgba(0, 255, 136, 0.3); }
    50% { border-color: rgba(0, 200, 255, 0.5); }
}

.footer-title {
    font-family: 'Orbitron', monospace;
    font-size: 1.5rem;
    color: #00ff88;
    margin-bottom: 20px;
    letter-spacing: 3px;
    text-shadow: 0 0 20px rgba(0, 255, 136, 0.3);
}

.system-status {
    display: flex;
    align-items: center;
    justify-content: center;
    gap: 15px;
    margin-bottom: 20px;
}

.status-indicator {
    width: 14px;
    height: 14px;
    background: linear-gradient(45deg, #00ff00, #00ff88);
    border-radius: 50%;
    animation: statusPulse 1.5s infinite;
    box-shadow: 0 0 20px #00ff00;
    position: relative;
}

@keyframes statusPulse {
    0%, 100% { transform: scale(1); opacity: 1; }
    50% { transform: scale(1.3); opacity: 0.8; }
}

.status-text {
    font-family: 'Share Tech Mono', monospace;
    font-size: 1.1rem;
    color: #00c8ff;
    text-shadow: 0 0 10px rgba(0,200,255,0.3);
}

.footer-stats {
    font-family: 'Share Tech Mono', monospace;
    font-size: 1rem;
    color: #00c8ff;
    margin-top: 15px;
    line-height: 1.6;
    text-shadow: 0 0 10px rgba(0,200,255,0.3);
}

/* ---------- RESPONSIVE ---------- */
@media (max-width: 768px) {
    .main-title {
        font-size: 2.5rem;
    }
    
    .module-header {
        flex-direction: column;
        text-align: center;
        gap: 15px;
    }
    
    .module-title-text {
        font-size: 2rem;
    }
    
    .module-content-grid {
        gap: 30px;
    }
}
</style>
""", unsafe_allow_html=True)

# ---------------- BACKGROUND ----------------
st.markdown('<div class="matrix-bg"></div>', unsafe_allow_html=True)

# ---------------- HEADER ----------------
st.markdown("""
<div class="main-header">
    <div class="header-glow"></div>
    <div class="logo-container">
        <div class="logo-icon">🛡️</div>
        <h1 class="main-title">CYBER SHIELD</h1>
    </div>
    <p class="subtitle">ADVANCED PHISHING DETECTION & THREAT ANALYSIS SYSTEM</p>
</div>
""", unsafe_allow_html=True)

# =============== EMAIL DETECTION MODULE ===============
st.markdown('<div class="module-wrapper">', unsafe_allow_html=True)

col1, col2 = st.columns([1, 1])

with col1:
    # Header
    st.markdown("""
    <div class="module-header">
        <div class="module-icon-large">📧</div>
        <div>
            <h2 class="module-title-text">EMAIL DETECTION</h2>
            <p class="module-subtitle-text">AI-Powered Email Security Analysis</p>
        </div>
    </div>
    """, unsafe_allow_html=True)
    
    # Description
    st.markdown('<p class="module-description-text">Advanced email security system using machine learning to detect phishing attempts, spoofed headers, malicious attachments, and social engineering attacks in real-time.</p>', unsafe_allow_html=True)
    
    # Features Title
    st.markdown('<h3 class="features-title-text">KEY FEATURES</h3>', unsafe_allow_html=True)
    
    # Features List using Streamlit components
    st.markdown('<div class="feature-item">Header Analysis & SPF/DKIM/DMARC Validation</div>', unsafe_allow_html=True)
    st.markdown('<div class="feature-item">Content Pattern Recognition using NLP</div>', unsafe_allow_html=True)
    st.markdown('<div class="feature-item">Attachment Malware Scanning</div>', unsafe_allow_html=True)
    st.markdown('<div class="feature-item">Sender Reputation Scoring</div>', unsafe_allow_html=True)
    st.markdown('<div class="feature-item">Real-time Threat Intelligence Integration</div>', unsafe_allow_html=True)
    st.markdown('<div class="feature-item">Behavioral Analysis of Email Content</div>', unsafe_allow_html=True)

with col2:
    # Image
    st.markdown(f"""
    <div class="module-image-container">
        <img src="{EMAIL_IMAGE}" alt="Email Detection Preview" class="module-image">
        <div class="image-label">
            <div class="image-label-title">EMAIL THREAT ANALYSIS</div>
            <div class="image-label-desc">Detecting phishing patterns in email content and headers</div>
        </div>
    </div>
    """, unsafe_allow_html=True)

st.markdown('</div>', unsafe_allow_html=True)  # Close module-wrapper

# Button
st.markdown('<div class="action-button-container">', unsafe_allow_html=True)
col1, col2, col3 = st.columns([1, 2, 1])
with col2:
    if st.button(" LAUNCH EMAIL SCANNER", key="email_launch"):
        st.switch_page("pages/1_Email_Detection.py")
st.markdown('</div>', unsafe_allow_html=True)

# =============== URL DETECTION MODULE ===============
st.markdown('<div class="module-wrapper">', unsafe_allow_html=True)

col1, col2 = st.columns([1, 1])

with col1:
    # Header
    st.markdown("""
    <div class="module-header">
        <div class="module-icon-large">🔗</div>
        <div>
            <h2 class="module-title-text">URL DETECTION</h2>
            <p class="module-subtitle-text">Real-time URL Threat Analysis</p>
        </div>
    </div>
    """, unsafe_allow_html=True)
    
    # Description
    st.markdown('<p class="module-description-text">Comprehensive URL scanning system that analyzes links for phishing attempts, malware distribution, and suspicious patterns using multiple detection engines.</p>', unsafe_allow_html=True)
    
    # Features Title
    st.markdown('<h3 class="features-title-text">KEY FEATURES</h3>', unsafe_allow_html=True)
    
    # Features List using Streamlit components
    st.markdown('<div class="feature-item">Domain Age & Registration Analysis</div>', unsafe_allow_html=True)
    st.markdown('<div class="feature-item">SSL Certificate Validation</div>', unsafe_allow_html=True)
    st.markdown('<div class="feature-item">Real-time Blacklist Checking</div>', unsafe_allow_html=True)
    st.markdown('<div class="feature-item">Pattern Matching with 10M+ Known Threats</div>', unsafe_allow_html=True)
    st.markdown('<div class="feature-item">Machine Learning Classification</div>', unsafe_allow_html=True)
    st.markdown('<div class="feature-item">Geolocation & Hosting Analysis</div>', unsafe_allow_html=True)

with col2:
    # Image
    st.markdown(f"""
    <div class="module-image-container">
        <img src="{URL_IMAGE}" alt="URL Detection Preview" class="module-image">
        <div class="image-label">
            <div class="image-label-title">URL THREAT ANALYSIS</div>
            <div class="image-label-desc">Analyzing suspicious links and domains in real-time</div>
        </div>
    </div>
    """, unsafe_allow_html=True)

st.markdown('</div>', unsafe_allow_html=True)  # Close module-wrapper

# Button
st.markdown('<div class="action-button-container">', unsafe_allow_html=True)
col1, col2, col3 = st.columns([1, 2, 1])
with col2:
    if st.button(" LAUNCH URL SCANNER", key="url_launch"):
        st.switch_page("pages/2_URL_Detection.py")
st.markdown('</div>', unsafe_allow_html=True)

# =============== SCREENSHOT DETECTION MODULE ===============
st.markdown('<div class="module-wrapper">', unsafe_allow_html=True)

col1, col2 = st.columns([1, 1])

with col1:
    # Header
    st.markdown("""
    <div class="module-header">
        <div class="module-icon-large">🖼</div>
        <div>
            <h2 class="module-title-text">SCREENSHOT DETECTION</h2>
            <p class="module-subtitle-text">Visual Content Security Analysis</p>
        </div>
    </div>
    """, unsafe_allow_html=True)
    
    # Description
    st.markdown('<p class="module-description-text">Advanced OCR and image analysis system that detects phishing content, suspicious interfaces, and fake login pages within screenshots and images.</p>', unsafe_allow_html=True)
    
    # Features Title
    st.markdown('<h3 class="features-title-text">KEY FEATURES</h3>', unsafe_allow_html=True)
    
    # Features List using Streamlit components
    st.markdown('<div class="feature-item">Multi-language OCR Processing</div>', unsafe_allow_html=True)
    st.markdown('<div class="feature-item">Image Metadata Analysis</div>', unsafe_allow_html=True)
    st.markdown('<div class="feature-item">Brand Logo & Interface Detection</div>', unsafe_allow_html=True)
    st.markdown('<div class="feature-item">Visual Pattern Recognition</div>', unsafe_allow_html=True)
    st.markdown('<div class="feature-item">Deep Learning Image Classification</div>', unsafe_allow_html=True)
    st.markdown('<div class="feature-item">Phishing Template Identification</div>', unsafe_allow_html=True)

with col2:
    # Image
    st.markdown(f"""
    <div class="module-image-container">
        <img src="{SCREENSHOT_IMAGE}" alt="Screenshot Detection Preview" class="module-image">
        <div class="image-label">
            <div class="image-label-title">VISUAL THREAT ANALYSIS</div>
            <div class="image-label-desc">Detecting phishing content in images and screenshots</div>
        </div>
    </div>
    """, unsafe_allow_html=True)

st.markdown('</div>', unsafe_allow_html=True)  # Close module-wrapper

# Button
st.markdown('<div class="action-button-container">', unsafe_allow_html=True)
col1, col2, col3 = st.columns([1, 2, 1])
with col2:
    if st.button(" LAUNCH SCREENSHOT SCANNER", key="screenshot_launch"):
        st.switch_page("pages/3_Screenshot_Detection.py")
st.markdown('</div>', unsafe_allow_html=True)

# ---------------- FOOTER ----------------
st.markdown("""
<div class="cyber-footer">
    <div class="footer-content">
        <h3 class="footer-title">CYBER SHIELD SECURITY PLATFORM</h3>
        
        <div class="system-status">
            <div class="status-indicator"></div>
            <div class="status-text">SYSTEM STATUS: OPERATIONAL • THREAT LEVEL: LOW</div>
        </div>
        
        <div class="footer-stats">
            VERSION 3.1.0 | THREATS DETECTED: 1,347,892 | LAST UPDATE: REAL-TIME<br>
            © 2024 CYBER SHIELD SECURITY • ALL RIGHTS RESERVED
        </div>
    </div>
</div>
""", unsafe_allow_html=True)