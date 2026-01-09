import re

def email_rule_score(email_text):
    email_text = email_text.lower()
    score = 0.0

    # ---------------- STRONG PHISHING INDICATORS ----------------
    strong_phrases = [
        "account suspended",
        "account locked",
        "verify immediately",
        "urgent action required",
        "security alert",
        "unauthorized login",
        "confirm your identity",
        "your account will be closed",
        "limited time",
        "act now"
    ]

    # ---------------- MEDIUM PHISHING INDICATORS ----------------
    medium_phrases = [
        "verify",
        "update",
        "confirm",
        "login",
        "password",
        "billing",
        "payment",
        "bank",
        "credit card"
    ]

    # ---------------- IMPERSONATION BRANDS ----------------
    brand_names = [
        "paypal",
        "amazon",
        "google",
        "microsoft",
        "apple",
        "facebook",
        "instagram",
        "bank"
    ]

    # ---------------- CHECKS ----------------

    # 1️⃣ Strong phishing phrases (high impact)
    if any(phrase in email_text for phrase in strong_phrases):
        score += 0.6

    # 2️⃣ Medium phishing phrases (moderate impact)
    if any(word in email_text for word in medium_phrases):
        score += 0.3

    # 3️⃣ Brand impersonation
    if any(brand in email_text for brand in brand_names):
        score += 0.2

    # 4️⃣ Suspicious links
    if re.search(r"http[s]?://", email_text) or "www." in email_text:
        score += 0.2

    # 5️⃣ IP address instead of domain
    if re.search(r"\d{1,3}(\.\d{1,3}){3}", email_text):
        score += 0.3

    # 6️⃣ Excessive urgency symbols
    if email_text.count("!") >= 3:
        score += 0.1

    # 7️⃣ ALL CAPS subject/body (basic heuristic)
    if sum(1 for c in email_text if c.isupper()) > 30:
        score += 0.1

    # ---------------- FINAL NORMALIZATION ----------------
    return round(min(score, 1.0), 2)
