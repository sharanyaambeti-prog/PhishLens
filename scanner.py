
from urllib.parse import urlparse
import ipaddress


def analyze_url(url):

    url = url.strip()

    if not url:
        return {
            "score": 0,
            "risk": "Invalid",
            "reasons": ["Please enter a URL."]
        }

    if "://" not in url:
        url = "https://" + url

    parsed = urlparse(url)
    hostname = parsed.hostname

    if not hostname:
        return {
            "score": 0,
            "risk": "Invalid",
            "reasons": ["The URL format is invalid."]
        }

    score = 0
    reasons = []

    # Check HTTPS
    if parsed.scheme != "https":
        score += 15
        reasons.append("URL does not use HTTPS.")

    # Check IP address
    try:
        ipaddress.ip_address(hostname)
        score += 25
        reasons.append(
            "URL uses an IP address instead of a domain name."
        )
    except ValueError:
        pass

    # Check URL length
    if len(url) > 100:
        score += 10
        reasons.append("URL is unusually long.")

    # Check suspicious characters
    if "@" in url:
        score += 20
        reasons.append("URL contains an @ symbol.")

    # Check URL shorteners
    shorteners = [
        "bit.ly",
        "tinyurl.com",
        "t.co",
        "is.gd",
        "cutt.ly"
    ]

    if hostname.lower() in shorteners:
        score += 15
        reasons.append(
            "URL uses a link-shortening service."
        )

    # Check suspicious domain patterns
    suspicious_patterns = [
        "secure-login",
        "account-verify",
        "verify-account",
        "login-confirm"
    ]

    if any(
        pattern in hostname.lower()
        for pattern in suspicious_patterns
    ):
        score += 15
        reasons.append(
            "Suspicious pattern found in domain name."
        )

    # Check suspicious keywords
    keywords = [
        "login", "verify", "account",
        "secure", "update", "password",
        "banking", "confirm"
    ]

    found_keywords = [
        word for word in keywords
        if word in url.lower()
    ]

    if found_keywords:
        score += min(len(found_keywords) * 5, 20)
        reasons.append(
            "Contains potentially suspicious keywords: "
            + ", ".join(found_keywords)
        )

    # Keep score within 100
    score = min(score, 100)

    # Determine risk level
    if score >= 50:
        risk = "High Risk"
    elif score >= 25:
        risk = "Medium Risk"
    else:
        risk = "Low Risk"

    if not reasons:
        reasons.append(
            "No suspicious characteristics were detected by these checks."
        )

    return {
        "score": score,
        "risk": risk,
        "reasons": reasons
    }
