from __future__ import annotations

import re
from urllib.parse import urlparse

from safety_guidance import get_safety_steps, normalize_language

MAX_URL_LENGTH = 2048
_DOMAIN_LABEL_RE = re.compile(r"^[a-z0-9](?:[a-z0-9-]{0,61}[a-z0-9])?$", re.IGNORECASE)

_URL_TEXTS = {
    "en": {
        "invalid_format": "Invalid URL format.",
        "empty_url": "The URL cannot be empty.",
        "too_long": f"The URL must not exceed {MAX_URL_LENGTH} characters.",
        "invalid_domain": "The URL does not contain a valid domain.",
        "invalid_rec": (
            "Invalid website link. Check the URL spelling and include "
            "a valid domain (for example, https://example.com) before analyzing."
        ),
        "no_https": "The link does not use HTTPS encryption.",
        "ip_host": "The link uses an IP address instead of a domain name.",
        "at_symbol": "The URL contains an unusual @ symbol.",
        "punycode": "The domain contains encoded characters.",
        "long_domain": "The domain name is unusually long.",
        "many_subdomains": "The domain contains many subdomains.",
        "shortener": "The link uses a URL shortening service.",
        "sensitive_words": "The domain contains sensitive keywords: ",
        "HIGH": (
            "High risk link! Multiple suspicious indicators were detected. "
            "Do not open it, install unknown apps, or enter OTP, UPI PIN, "
            "passwords, or banking details."
        ),
        "MEDIUM": (
            "Suspicious link. Be careful and verify the website using its "
            "official app or by typing the official website address yourself."
        ),
        "LOW": (
            "No major suspicious URL indicators were detected. "
            "This does not guarantee the link is safe. "
            "Always confirm the domain before entering sensitive details."
        ),
    },
    "hi": {
        "invalid_format": "अमान्य URL प्रारूप।",
        "empty_url": "URL खाली नहीं हो सकता।",
        "too_long": f"URL {MAX_URL_LENGTH} अक्षरों से अधिक नहीं हो सकता।",
        "invalid_domain": "URL में मान्य डोमेन नाम नहीं है।",
        "invalid_rec": (
            "अमान्य वेबसाइट लिंक। विश्लेषण से पहले URL की वर्तनी जांचें और "
            "एक मान्य डोमेन (जैसे https://example.com) दर्ज करें।"
        ),
        "no_https": "इस लिंक में HTTPS एन्क्रिप्शन नहीं है।",
        "ip_host": "लिंक डोमेन नाम के बजाय IP पते का उपयोग करता है।",
        "at_symbol": "URL में संदिग्ध @ चिह्न मौजूद है।",
        "punycode": "डोमेन में एन्कोडेड अक्षर (punycode) शामिल हैं।",
        "long_domain": "डोमेन नाम असामान्य रूप से लंबा है।",
        "many_subdomains": "डोमेन में बहुत अधिक सबडोमेन हैं।",
        "shortener": "लिंक URL शॉर्टनर सेवा का उपयोग करता है।",
        "sensitive_words": "डोमेन में संवेदनशील शब्द शामिल हैं: ",
        "HIGH": (
            "उच्च जोखिम वाला लिंक! कई संदिग्ध संकेत मिले हैं। "
            "इसे न खोलें, अनजान ऐप इंस्टॉल न करें और OTP, UPI PIN, "
            "पासवर्ड या बैंकिंग विवरण दर्ज न करें।"
        ),
        "MEDIUM": (
            "संदिग्ध लिंक। सावधान रहें और आधिकारिक ऐप का उपयोग करके या "
            "आधिकारिक वेबसाइट का पता स्वयं टाइप करके पुष्टि करें।"
        ),
        "LOW": (
            "URL में कोई बड़ा संदिग्ध संकेत नहीं मिला। "
            "यह लिंक के सुरक्षित होने की गारंटी नहीं है। "
            "संवेदनशील जानकारी दर्ज करने से पहले डोमेन की पुष्टि अवश्य करें।"
        ),
    },
    "te": {
        "invalid_format": "చెల్లని URL ఫార్మాట్.",
        "empty_url": "URL ఖాళీగా ఉండకూడదు.",
        "too_long": f"URL {MAX_URL_LENGTH} అక్షరాలకు మించకూడదు.",
        "invalid_domain": "URL లో సరైన డొమైన్ పేరు లేదు.",
        "invalid_rec": (
            "చెల్లని వెబ్‌సైట్ లింక్. విశ్లేషించే ముందు URL అక్షరక్రమం తనిఖీ చేసి "
            "సరైన డొమైన్ (ఉదాహరణకు https://example.com) నమోదు చేయండి."
        ),
        "no_https": "ఈ లింక్‌లో HTTPS ఎన్‌క్రిప్షన్ లేదు.",
        "ip_host": "ఈ లింక్ డొమైన్ పేరుకు బదులుగా IP చిరునామాను ఉపయోగిస్తోంది.",
        "at_symbol": "URL లో అనుమానాస్పద @ గుర్తు ఉంది.",
        "punycode": "డొమైన్‌లో ఎన్‌కోడ్ చేసిన అక్షరాలు (punycode) ఉన్నాయి.",
        "long_domain": "డొమైన్ పేరు అసాధారణంగా పొడవుగా ఉంది.",
        "many_subdomains": "డొమైన్‌లో అనేక సబ్‌డొమైన్‌లు ఉన్నాయి.",
        "shortener": "ఈ లింక్ URL షార్ట్‌నర్ సేవను ఉపయోగిస్తోంది.",
        "sensitive_words": "డొమైన్‌లో సున్నితమైన పదాలు ఉన్నాయి: ",
        "HIGH": (
            "అధిక ప్రమాద లింక్! అనేక అనుమానాస్పద సంకేతాలు గుర్తించబడ్డాయి. "
            "దీనిని తెరవవద్దు, తెలియని యాప్‌లు ఇన్‌స్టాల్ చేయవద్దు మరియు OTP, UPI PIN, "
            "పాస్‌వర్డ్‌లు లేదా బ్యాంకింగ్ వివరాలు నమోదు చేయవద్దు."
        ),
        "MEDIUM": (
            "అనుమానాస్పద లింక్. జాగ్రత్తగా ఉండండి మరియు అధికారిక యాప్ ద్వారా లేదా "
            "అధికారిక వెబ్‌సైట్ చిరునామాను స్వయంగా టైప్ చేసి ధృవీకరించండి."
        ),
        "LOW": (
            "URL లో పెద్ద అనుమానాస్పద సంకేతాలు కనిపించలేదు. "
            "ఇది లింక్ సురక్షితమని హామీ ఇవ్వదు. "
            "సున్నితమైన వివరాలు నమోదు చేసే ముందు డొమైన్‌ను ఎల్లప్పుడూ నిర్ధారించుకోండి."
        ),
    },
}


def _invalid_url_response(reason: str, lang: str) -> dict:
    return {
        "risk_level": "INVALID",
        "risk_score": 0,
        "reasons": [reason],
        "recommendation": _URL_TEXTS[lang]["invalid_rec"],
        "safety_steps": get_safety_steps("INVALID", lang),
    }


def _is_valid_domain(domain: str) -> bool:
    if not domain or "." not in domain or any(ch.isspace() for ch in domain):
        return False
    labels = domain.split(".")
    if len(labels) < 2:
        return False
    return all(_DOMAIN_LABEL_RE.match(label) for label in labels)


def analyze_url(url: str, language: str = "en"):
    lang = normalize_language(language)
    texts = _URL_TEXTS[lang]

    if not isinstance(url, str):
        return _invalid_url_response(texts["invalid_format"], lang)

    url = url.strip()
    if not url:
        return _invalid_url_response(texts["empty_url"], lang)
    if len(url) > MAX_URL_LENGTH:
        return _invalid_url_response(texts["too_long"], lang)
    if any(ch.isspace() for ch in url):
        return _invalid_url_response(texts["invalid_format"], lang)

    if not re.match(r"^https?://", url, re.IGNORECASE):
        url = "https://" + url

    try:
        parsed = urlparse(url)
        _ = parsed.port
        domain = parsed.hostname or ""
    except ValueError:
        return _invalid_url_response(texts["invalid_format"], lang)

    if not _is_valid_domain(domain):
        return _invalid_url_response(texts["invalid_domain"], lang)

    reasons = []
    score = 0
    domain = domain.lower()

    if parsed.scheme.lower() != "https":
        score += 10
        reasons.append(texts["no_https"])

    if re.match(r"^\d{1,3}(\.\d{1,3}){3}$", domain):
        score += 30
        reasons.append(texts["ip_host"])

    if (
        parsed.username is not None
        or parsed.password is not None
        or "@" in parsed.netloc
    ):
        score += 30
        reasons.append(texts["at_symbol"])

    if "xn--" in domain:
        score += 25
        reasons.append(texts["punycode"])

    if len(domain) > 40:
        score += 10
        reasons.append(texts["long_domain"])

    if len(domain.split(".")) > 4:
        score += 15
        reasons.append(texts["many_subdomains"])

    shorteners = [
        "bit.ly",
        "tinyurl.com",
        "t.co",
        "is.gd",
        "cutt.ly",
    ]

    if any(domain == item or domain.endswith("." + item) for item in shorteners):
        score += 20
        reasons.append(texts["shortener"])

    suspicious_words = [
        "login",
        "verify",
        "account",
        "update",
        "secure",
        "bank",
        "kyc",
        "password",
        "wallet",
    ]

    matched_words = [word for word in suspicious_words if word in domain]

    if matched_words:
        score += 10
        reasons.append(texts["sensitive_words"] + ", ".join(matched_words))

    score = min(score, 100)

    if score >= 50:
        risk = "HIGH"
    elif score >= 20:
        risk = "MEDIUM"
    else:
        risk = "LOW"

    return {
        "risk_level": risk,
        "risk_score": score,
        "reasons": reasons,
        "recommendation": texts[risk],
        "safety_steps": get_safety_steps(risk, lang),
    }
