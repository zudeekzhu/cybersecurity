import streamlit as st

def load_global_styles():
    st.markdown("""
    <style>

    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&display=swap');

    html, body, [class*="css"] {
        font-family: 'Inter', sans-serif;
        background-color: #020617;
        color: #f9fafb;
    }

    .stApp {
        background: linear-gradient(135deg, #020617 0%, #020617 40%, #0f172a 100%);
    }

    /* ---------- HEADINGS ---------- */
    h1 {
        font-size: 44px;
        font-weight: 700;
        color: #f8fafc;
    }

    h3 {
        color: #e5e7eb;
        font-weight: 600;
    }

    p {
        color: #cbd5f5;
        font-size: 15px;
    }

    /* ---------- GLASS CARD ---------- */
    .glass {
        background: rgba(255, 255, 255, 0.12);
        border-radius: 20px;
        padding: 26px;
        box-shadow: 0 12px 40px rgba(0,0,0,0.55);
        backdrop-filter: blur(16px);
        -webkit-backdrop-filter: blur(16px);
        border: 1px solid rgba(255,255,255,0.08);
        margin-top: 20px;
    }

    /* ---------- BUTTON ---------- */
    .stButton > button {
        background: linear-gradient(90deg, #3b82f6, #2563eb);
        color: white;
        border-radius: 14px;
        height: 48px;
        font-weight: 600;
        font-size: 15px;
        border: none;
    }

    .stButton > button:hover {
        box-shadow: 0 0 25px rgba(59,130,246,0.5);
        transform: translateY(-2px);
    }

    /* ---------- STATUS COLORS ---------- */
    .good { color: #22c55e; font-weight: 700; }
    .warn { color: #facc15; font-weight: 700; }
    .bad  { color: #ef4444; font-weight: 700; }

    </style>
    """, unsafe_allow_html=True)
