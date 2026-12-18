import re

SCAM_KEYWORDS = {
    "account blocked": 25,
    "will be blocked": 35,
    "blocked today": 25,
    "verify your account": 25,
    "update your kyc": 30,
    "kyc update": 25,
    "click here": 15,
    "click this link": 20,
    "claim your prize": 25,
    "won a lottery": 30,
    "send otp": 35,
    "share otp": 35,
    "update kyc": 25,
    "bank account": 10,
    "suspended": 20,
    "suspension": 20,
    "limited time": 15,
    "immediately": 15,
    "urgent": 15,
    "upi pin": 35,
    "password": 15,
    "verify immediately": 25,
    "account will be blocked": 35,
}

def analyze_message(message: str):
    text = message.lower()
    score = 0
    reasons = []

    for keyword, weight in SCAM_KEYWORDS.items():
        if keyword in text:
            score += weight
            reasons.append(
                f"Suspicious phrase detected: {keyword}"
            )

    if re.search(r'https?://|www\.', text):
        score += 20
        reasons.append("Contains a suspicious web link.")

    if re.search(r'\b\d{4,6}\b', text) and any(
        word in text for word in ["otp", "code", "verify"]
    ):
        score += 25
        reasons.append("Possible verification code request.")

    score = min(score, 100)

    if score >= 60:
        risk = "HIGH"
    elif score >= 30:
        risk = "MEDIUM"
    else:
        risk = "LOW"

    if risk == "HIGH":
        recommendation = (
            "High scam risk! Do not click links or share "
            "OTP, PIN or passwords. Verify through official channels."
        )
    elif risk == "MEDIUM":
        recommendation = (
            "Suspicious message. Verify the sender before taking action."
        )
    else:
        recommendation = (
            "No strong scam indicators detected. "
            "Still verify unexpected messages."
        )

    return {
        "risk_score": score,
        "risk_level": risk,
        "reasons": reasons,
        "recommendation": recommendation
    }