
import re


def analyze_email(email):

    email = email.strip()

    if not email:
        return {
            "score": 0,
            "risk": "Invalid",
            "reasons": ["Please enter email content."]
        }

    score = 0
    reasons = []
    email_lower = email.lower()

    # Check urgency-related language
    urgency_words = [
        "urgent", "immediately", "act now",
        "account suspended", "limited time",
        "verify now", "action required"
    ]

    found_urgency = [
        word for word in urgency_words
        if word in email_lower
    ]

    if found_urgency:
        score += min(len(found_urgency) * 10, 30)
        reasons.append(
            "Urgency-related language detected: "
            + ", ".join(found_urgency)
        )

    # Check requests for sensitive information
    sensitive_words = [
        "password", "credit card",
        "bank details", "otp",
        "social security"
    ]

    found_sensitive = [
        word for word in sensitive_words
        if word in email_lower
    ]

    if found_sensitive:
        score += min(len(found_sensitive) * 15, 30)
        reasons.append(
            "Sensitive information references detected: "
            + ", ".join(found_sensitive)
        )

    # Check for links
    links = re.findall(r'https?://\S+', email)

    if links:
        score += 15
        reasons.append(
            f"Email contains {len(links)} link(s). Review them carefully."
        )

    # Check suspicious phrases
    suspicious_phrases = [
        "you have won",
        "claim your prize",
        "verify your account",
        "click here"
    ]

    found_phrases = [
        phrase for phrase in suspicious_phrases
        if phrase in email_lower
    ]

    if found_phrases:
        score += min(len(found_phrases) * 10, 25)
        reasons.append(
            "Potentially suspicious phrases detected: "
            + ", ".join(found_phrases)
        )

    # Check sender email address
    sender_match = re.search(
        r'(?im)^from:\s*.*?([A-Z0-9._%+-]+@[A-Z0-9.-]+\.[A-Z]{2,})',
        email
    )

    if sender_match:
        sender = sender_match.group(1).lower()

        # Flag unusual sender formatting
        if ".." in sender or sender.startswith("."):
            score += 15
            reasons.append(
                "Sender address contains unusual formatting."
            )

        # Check for misleading sender display names
        trusted_names = [
            "bank", "paypal", "amazon",
            "microsoft", "google", "apple"
        ]

        sender_line = email_lower.split("from:", 1)[1].split("\n", 1)[0] \
            if "from:" in email_lower else ""

        if any(name in sender_line for name in trusted_names):
            domain = sender.split("@")[-1]

            common_domains = {
                "bank": ["bank.com"],
                "paypal": ["paypal.com"],
                "amazon": ["amazon.com"],
                "microsoft": ["microsoft.com"],
                "google": ["google.com"],
                "apple": ["apple.com"]
            }

            for name, domains in common_domains.items():
                if name in sender_line and not any(
                    domain == trusted_domain
                    or domain.endswith("." + trusted_domain)
                    for trusted_domain in domains
                ):
                    score += 15
                    reasons.append(
                        "Sender display name and email domain may not match."
                    )
                    break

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
            "No suspicious indicators were detected by these checks."
        )

    return {
        "score": score,
        "risk": risk,
        "reasons": reasons
    }
