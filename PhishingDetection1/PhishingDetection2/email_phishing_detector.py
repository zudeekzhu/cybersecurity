import streamlit as st
import joblib
from email_rules import email_rule_score

st.title("📧 Email Phishing Detection")

@st.cache_resource
def load_pipeline():
    return joblib.load("phishing_pipeline.pkl")

pipeline = load_pipeline()

def email_phishing_score(email_text):
    ml_score = pipeline.predict_proba([email_text])[0][1]
    rule_score = email_rule_score(email_text)

    final_score = max(ml_score, rule_score)

    if final_score >= 0.5:
        decision = "🚨 PHISHING EMAIL"
    elif final_score >= 0.4:
        decision = "⚠️ SUSPICIOUS EMAIL"
    else:
        decision = "✅ LEGITIMATE EMAIL"

    return final_score, ml_score, rule_score, decision


email_text = st.text_area("Paste email content here", height=200)

if st.button("Analyze Email"):
    if email_text.strip() == "":
        st.warning("Please enter email content")
    else:
        f, m, r, d = email_phishing_score(email_text)

        st.write(f"ML Score: {m:.2f}")
        st.write(f"Rule Score: {r:.2f}")
        st.write(f"Final Score: {f:.2f}")

        if "PHISHING" in d:
            st.error(d)
        elif "SUSPICIOUS" in d:
            st.warning(d)
        else:
            st.success(d)
