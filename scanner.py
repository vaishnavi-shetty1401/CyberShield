import validators
from urllib.parse import urlparse


def scan_url(url):

    if not validators.url(url):
        return {
            "risk": 0,
            "status": "INVALID URL",
            "messages": ["Invalid URL"]
        }

    risk = 0
    messages = []

    parsed = urlparse(url)
    domain = parsed.netloc

    # HTTPS Check
    if not url.startswith("https://"):
        risk += 30
        messages.append("No HTTPS detected")

    # Suspicious Keywords
    suspicious_words = [
        "login",
        "verify",
        "bank",
        "free",
        "update",
        "password",
        "secure",
        "account"
    ]

    for word in suspicious_words:
        if word in url.lower():
            risk += 10
            messages.append(f"Suspicious keyword detected: {word}")

    # Long URL
    if len(url) > 50:
        risk += 20
        messages.append("Long URL detected")

    # Multiple Subdomains
    if domain.count(".") > 3:
        risk += 15
        messages.append("Too many subdomains detected")

    # @ Symbol Check
    if "@" in url:
        risk += 20
        messages.append("Suspicious @ symbol detected")

    # Double Slash Check
    if url.count("//") > 1:
        risk += 15
        messages.append("Multiple // detected")

    # IP Address Check
    if domain.replace(".", "").isdigit():
        risk += 25
        messages.append("IP address used instead of domain")

    # Final Status
    if risk < 30:
        status = "LOW RISK"
    elif risk < 60:
        status = "MEDIUM RISK"
    else:
        status = "HIGH RISK"

    return {
        "risk": risk,
        "status": status,
        "messages": messages
    }