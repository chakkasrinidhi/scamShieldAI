"""Shared cyber safety recommendations and Indian emergency contacts."""

from __future__ import annotations

SUPPORTED_LANGUAGES = {"en", "hi", "te"}

EMERGENCY_HELPLINE_NUMBER = "1930"
EMERGENCY_PORTAL_URL = "https://cybercrime.gov.in/"

SAFETY_STEPS_BY_LANGUAGE: dict[str, list[str]] = {
    "en": [
        "Never share your OTP, UPI PIN, passwords, or banking details with anyone.",
        "Do not click suspicious links or install unknown APK or remote-access apps.",
        "Verify requests independently using your bank or service provider's official app or website.",
        "If you already shared banking details, contact your bank immediately to freeze or secure your account.",
        "For financial cyber fraud in India, call 1930 immediately and report at https://cybercrime.gov.in/.",
    ],
    "hi": [
        "अपना OTP, UPI PIN, पासवर्ड या बैंकिंग जानकारी किसी के साथ साझा न करें।",
        "संदिग्ध लिंक पर क्लिक न करें और अनजान APK या रिमोट-एक्सेस ऐप इंस्टॉल न करें।",
        "किसी भी अनुरोध की पुष्टि अपने बैंक या सेवा प्रदाता के आधिकारिक ऐप या वेबसाइट से करें।",
        "यदि आपने बैंकिंग जानकारी साझा कर दी है, तो तुरंत अपने बैंक से संपर्क करके खाता सुरक्षित करें।",
        "भारत में वित्तीय साइबर धोखाधड़ी के लिए तुरंत 1930 पर कॉल करें और https://cybercrime.gov.in/ पर रिपोर्ट करें।",
    ],
    "te": [
        "మీ OTP, UPI PIN, పాస్‌వర్డ్‌లు లేదా బ్యాంకింగ్ వివరాలను ఎవరితోనూ పంచుకోవద్దు.",
        "అనుమానాస్పద లింక్‌లపై క్లిక్ చేయవద్దు మరియు తెలియని APK లేదా రిమోట్-యాక్సెస్ యాప్‌లను ఇన్‌స్టాల్ చేయవద్దు.",
        "మీ బ్యాంక్ లేదా సర్వీస్ ప్రొవైడర్ అధికారిక యాప్ లేదా వెబ్‌సైట్ ద్వారా స్వతంత్రంగా ధృవీకరించండి.",
        "మీరు ఇప్పటికే బ్యాంకింగ్ వివరాలను పంచుకున్నట్లయితే, వెంటనే మీ బ్యాంక్‌ను సంప్రదించి ఖాతాను భద్రపరచండి.",
        "భారతదేశంలో ఆర్థిక సైబర్ మోసం జరిగితే వెంటనే 1930 కు కాల్ చేసి https://cybercrime.gov.in/ లో ఫిర్యాదు చేయండి.",
    ],
}

EMERGENCY_CONTACTS_BY_LANGUAGE: dict[str, dict[str, str]] = {
    "en": {
        "helpline": EMERGENCY_HELPLINE_NUMBER,
        "portal_url": EMERGENCY_PORTAL_URL,
        "guidance": (
            "For financial cyber fraud in India, call 1930 immediately and file a "
            "report at https://cybercrime.gov.in/. Contact your bank only through "
            "its official app, website, branch, or the number on your bank card."
        ),
    },
    "hi": {
        "helpline": EMERGENCY_HELPLINE_NUMBER,
        "portal_url": EMERGENCY_PORTAL_URL,
        "guidance": (
            "भारत में वित्तीय साइबर धोखाधड़ी के लिए तुरंत 1930 पर कॉल करें और "
            "https://cybercrime.gov.in/ पर शिकायत दर्ज करें। अपने बैंक से केवल "
            "आधिकारिक ऐप, वेबसाइट, शाखा या कार्ड पर दिए गए नंबर के माध्यम से संपर्क करें।"
        ),
    },
    "te": {
        "helpline": EMERGENCY_HELPLINE_NUMBER,
        "portal_url": EMERGENCY_PORTAL_URL,
        "guidance": (
            "భారతదేశంలో ఆర్థిక సైబర్ మోసం జరిగితే వెంటనే 1930 కు కాల్ చేసి "
            "https://cybercrime.gov.in/ లో ఫిర్యాదు చేయండి. మీ బ్యాంక్‌ను కేవలం "
            "అధికారిక యాప్, వెబ్‌సైట్, బ్రాంచ్ లేదా బ్యాంక్ కార్డ్‌పై ఉన్న నంబర్ ద్వారానే సంప్రదించండి."
        ),
    },
}

COMMON_SAFETY_STEPS = SAFETY_STEPS_BY_LANGUAGE["en"]


def normalize_language(language: str | None) -> str:
    code = (language or "en").strip().lower()
    return code if code in SUPPORTED_LANGUAGES else "en"


def get_safety_steps(risk_level: str, language: str = "en") -> list[str]:
    """Return consistent safety guidance in the requested language."""
    if risk_level == "INVALID":
        return []
    lang = normalize_language(language)
    return list(SAFETY_STEPS_BY_LANGUAGE[lang])


def get_emergency_contacts(language: str = "en") -> dict[str, str]:
    """Return standardized Indian cybercrime helpline and reporting portal details."""
    lang = normalize_language(language)
    return dict(EMERGENCY_CONTACTS_BY_LANGUAGE[lang])
