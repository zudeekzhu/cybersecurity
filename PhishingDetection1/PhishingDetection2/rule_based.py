import re
from urllib.parse import urlparse

def rule_based_url_analysis(url):
    risk_score = 0.0

    parsed = urlparse(url)
    domain = parsed.netloc.lower()

    # 1. Long URL
    if len(url) > 75:
        risk_score += 0.15

    # 2. IP-based URL
    if re.search(r"(http|https)://\d+\.\d+\.\d+\.\d+", url):
        risk_score += 0.25

    # 3. Too many subdomains
    if len(domain.split(".")) > 4:
        risk_score += 0.20

    # 4. Special characters in URL
    if any(char in url for char in ["@", "_"]):
        risk_score += 0.10

    # 5. Multiple hyphens in domain
    if domain.count("-") >= 2:
        risk_score += 0.15

    # 6. Suspicious keywords
    suspicious_words = [
        "login", "verify", "update", "secure",
        "account", "bank", "confirm", "password",
        "signin", "wallet", "support", "service"
    ]
    if any(word in url.lower() for word in suspicious_words):
        risk_score += 0.20
    # 7. No HTTPS
    if not url.startswith("https"):
        risk_score += 0.20

    # 8. URL shorteners
    shorteners = ["bit.ly", "tinyurl", "goo.gl", "t.co", "ow.ly"]
    if any(short in url for short in shorteners):
        risk_score += 0.25

    # 9. Suspicious TLDs (cheap/free domains)
    suspicious_tlds = [".tk", ".ml", ".ga", ".cf", ".gq"]
    if any(domain.endswith(tld) for tld in suspicious_tlds):
        risk_score += 0.20

    # 10. Excessive digits in domain
    if len(re.findall(r"\d", domain)) > 5:
        risk_score += 0.15

    # 11. Repeated sensitive words
    if url.lower().count("login") > 1 or url.lower().count("secure") > 1:
        risk_score += 0.10

    # 12. Suspicious port numbers
    if parsed.port and parsed.port not in [80, 443]:
        risk_score += 0.10

    # Normalize and round
    return round(min(risk_score, 1.0), 2)
