import streamlit as st
import joblib
import re
from rule_based import rule_based_url_analysis

st.set_page_config(
    page_title="URL Phishing Detection",
    page_icon="🔗",
    layout="centered"
)

@st.cache_resource
def load_pipeline():
    return joblib.load("phishing_pipeline.pkl")

pipeline = load_pipeline()

st.title("🔗 URL Phishing Detection System")
st.write("Paste a URL to check whether it is phishing or legitimate.")

url = st.text_input("🌐 URL")

if st.button("🔍 Analyze URL"):
    if url.strip() == "":
        st.warning("Please enter a URL")
    else:
        rule_score = rule_based_url_analysis(url)
        ml_score = pipeline.predict_proba([url])[0][1]
        final_score = (0.6 * ml_score) + (0.4 * rule_score)

        if final_score >= 0.7:
            st.error("🚨 Phishing URL Detected")
        elif final_score >= 0.50:
            st.warning("⚠️ Suspicious URL")
        else:
            st.success("✅ Legitimate URL")

        st.metric("Final Risk Score", f"{final_score:.2f}")
        st.metric("ML Score", f"{ml_score:.2f}")
        st.metric("Rule Score", f"{rule_score:.2f}")
        st.progress(min(final_score, 1.0))
