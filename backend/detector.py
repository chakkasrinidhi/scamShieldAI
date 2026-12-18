from __future__ import annotations

import re

from pattern_intelligence import build_pattern_report, normalize_text_for_matching
from safety_guidance import get_safety_steps, normalize_language

MAX_MESSAGE_LENGTH = 5000

SCAM_PATTERNS = {
    "OTP or credential theft": {
        "phrases": [
            # English
            "share otp",
            "send otp",
            "tell me your otp",
            "provide otp",
            "share your password",
            "enter your password",
            "share your upi pin",
            "tell your pin",
            # Hindi
            "ओटीपी बताएं",
            "ओटीपी भेजें",
            "ओटीपी साझा करें",
            "पिन बताएं",
            "यूपीआई पिन",
            "पासवर्ड बताएं",
            "पासवर्ड दर्ज करें",
            # Telugu
            "ఓటీపీ చెప్పండి",
            "ఓటీపీ పంపండి",
            "ఓటీపీ షేర్ చేయండి",
            "పిన్ చెప్పండి",
            "యూపీఐ పిన్",
            "పాస్‌వర్డ్ చెప్పండి",
            "పాస్వర్డ్ నమోదు చేయండి",
        ],
        "weight": 35,
        "labels": {
            "en": "OTP or credential theft",
            "hi": "OTP या गोपनीय जानकारी की चोरी",
            "te": "OTP లేదా రహస్య వివరాల దొంగతనం",
        },
    },
    "Account threat": {
        "phrases": [
            # English
            "account will be blocked",
            "account is blocked",
            "account has been blocked",
            "account blocked",
            "will be blocked",
            "blocked today",
            "account suspended",
            "account has been suspended",
            "account suspension",
            # Hindi
            "खाता बंद हो जाएगा",
            "खाता ब्लॉक",
            "अकाउंट ब्लॉक",
            "खाता निलंबित",
            "आज ही बंद",
            # Telugu
            "ఖాతా బ్లాక్ అవుతుంది",
            "ఖాతా బ్లాక్",
            "అకౌంట్ బ్లాక్",
            "ఖాతా నిలిపివేయబడింది",
            "ఈ రోజే బంద్",
        ],
        "weight": 25,
        "labels": {
            "en": "Account threat",
            "hi": "खाता बंद होने की धमकी",
            "te": "ఖాతా బ్లాక్ అవుతుందనే బెదిరింపు",
        },
    },
    "KYC fraud": {
        "phrases": [
            # English
            "update your kyc",
            "update the kyc",
            "kyc update",
            "complete kyc",
            "verify your account",
            "kyc expired",
            "kyc is expired",
            "kyc has expired",
            # Hindi
            "केवाईसी अपडेट",
            "केवाईसी पूरा करें",
            "खाता सत्यापित करें",
            "केवाईसी समाप्त",
            # Telugu
            "కేవైసీ అప్‌డేట్",
            "కేవైసీ పూర్తి చేయండి",
            "ఖాతా ధృవీకరించండి",
            "కేవైసీ గడువు ముగిసింది",
        ],
        "weight": 25,
        "labels": {
            "en": "KYC fraud",
            "hi": "नकली KYC धोखाधड़ी",
            "te": "నకిలీ KYC మోసం",
        },
    },
    "Prize or lottery scam": {
        "phrases": [
            # English
            "claim your prize",
            "won a lottery",
            "you have won",
            "claim your reward",
            "lottery winner",
            # Hindi
            "इनाम जीत",
            "लॉटरी जीत",
            "पुरस्कार प्राप्त करें",
            "आप जीत गए हैं",
            "लॉटरी विजेता",
            # Telugu
            "బహుమతి గెలుచుకున్నారు",
            "లాటరీ గెలిచారు",
            "మీరు గెలిచారు",
            "బహుమతి పొందండి",
            "లాటరీ విజేత",
        ],
        "weight": 25,
        "labels": {
            "en": "Prize or lottery scam",
            "hi": "इनाम या लॉटरी धोखाधड़ी",
            "te": "బహుమతి లేదా లాటరీ మోసం",
        },
    },
    "Urgent action pressure": {
        "phrases": [
            # English
            "limited time",
            "immediately",
            "urgent",
            "act now",
            "within 24 hours",
            "twenty four hours",
            # Hindi
            "तुरंत",
            "अति आवश्यक",
            "सीमित समय",
            "24 घंटे के भीतर",
            "अभी करें",
            # Telugu
            "తక్షణమే",
            "వెంటనే",
            "అత్యవసరం",
            "పరిమిత సమయం",
            "24 గంటల్లో",
        ],
        "weight": 15,
        "labels": {
            "en": "Urgent action pressure",
            "hi": "तुरंत कार्रवाई का दबाव",
            "te": "వెంటనే స్పందించాలనే ఒత్తిడి",
        },
    },
    "Suspicious payment request": {
        "phrases": [
            # English
            "send money",
            "transfer money",
            "pay processing fee",
            "pay registration fee",
            "upi payment required",
            # Hindi
            "पैसे भेजें",
            "पैसे ट्रांसफर",
            "प्रोसेसिंग शुल्क",
            "रजिस्ट्रेशन शुल्क",
            "शुल्क का भुगतान",
            # Telugu
            "డబ్బు పంపండి",
            "డబ్బు బదిలీ",
            "ప్రాసెసింగ్ ఫీజు",
            "రిజిస్ట్రేషన్ ఫీజు",
            "రుసుము చెల్లించండి",
        ],
        "weight": 30,
        "labels": {
            "en": "Suspicious payment request",
            "hi": "संदिग्ध भुगतान अनुरोध",
            "te": "అనుమానాస్పద చెల్లింపు అభ్యర్థన",
        },
    },
    "Remote access request": {
        "phrases": [
            # English
            "install anydesk",
            "install remote access",
            "download this apk",
            "install this application",
            "share your screen",
            # Hindi
            "एनीडेस्क इंस्टॉल",
            "एपीके डाउनलोड",
            "स्क्रीन शेयर करें",
            "रिमोट एक्सेस ऐप",
            # Telugu
            "ఎనీడెస్క్ ఇన్‌స్టాల్",
            "ఏపీకే డౌన్‌లోడ్",
            "స్క్రీన్ షేర్ చేయండి",
            "రిమోట్ యాక్సెస్ యాప్",
        ],
        "weight": 30,
        "labels": {
            "en": "Remote access request",
            "hi": "रिमोट एक्सेस या अनजान ऐप अनुरोध",
            "te": "రిమోట్ యాక్సెస్ లేదా తెలియని యాప్ అభ్యర్థన",
        },
    },
}

_MESSAGES = {
    "en": {
        "link_reason": "Contains a web link. Verify it before opening.",
        "code_reason": "Contains a possible verification code.",
        "HIGH": (
            "High scam risk! Do not click links, transfer money, "
            "install unknown apps, or share OTP, UPI PIN, passwords, "
            "or banking details. Verify through official channels."
        ),
        "MEDIUM": (
            "Suspicious message. Do not rush or reply immediately. "
            "Verify the sender through official bank or company "
            "apps/websites before taking action."
        ),
        "LOW": (
            "No strong scam indicators detected. "
            "This does not guarantee the message is safe. "
            "Be careful with unexpected links, payments, or personal data requests."
        ),
    },
    "hi": {
        "link_reason": "संदेश में वेब लिंक शामिल है। खोलने से पहले जांच लें।",
        "code_reason": "इसमें संभावित सत्यापन कोड (OTP) शामिल है।",
        "HIGH": (
            "उच्च धोखाधड़ी जोखिम! किसी लिंक पर क्लिक न करें, पैसे न भेजें, "
            "अनजान ऐप इंस्टॉल न करें और OTP, UPI PIN, पासवर्ड या बैंकिंग जानकारी साझा न करें। "
            "आधिकारिक माध्यम से जांच करें।"
        ),
        "MEDIUM": (
            "संदिग्ध संदेश। जल्दबाज़ी न करें और तुरंत जवाब न दें। "
            "कोई भी कदम उठाने से पहले बैंक या कंपनी के आधिकारिक ऐप/वेबसाइट से पुष्टि करें।"
        ),
        "LOW": (
            "मजबूत धोखाधड़ी संकेत नहीं मिले। "
            "फिर भी यह संदेश के सुरक्षित होने की गारंटी नहीं है। "
            "अप्रत्याशित लिंक, भुगतान या निजी जानकारी की मांग से सावधान रहें।"
        ),
    },
    "te": {
        "link_reason": "ఈ సందేశంలో వెబ్ లింక్ ఉంది. తెరిచే ముందు జాగ్రత్తగా పరిశీలించండి.",
        "code_reason": "ఇందులో ధృవీకరణ కోడ్ (OTP) ఉండే అవకాశం ఉంది.",
        "HIGH": (
            "అధిక మోసం ప్రమాదం! లింక్‌లపై క్లిక్ చేయవద్దు, డబ్బు పంపవద్దు, "
            "తెలియని యాప్‌లు ఇన్‌స్టాల్ చేయవద్దు మరియు OTP, UPI PIN, పాస్‌వర్డ్‌లు లేదా "
            "బ్యాంకింగ్ వివరాలు పంచుకోవద్దు. అధికారిక మార్గాల్లో ధృవీకరించండి."
        ),
        "MEDIUM": (
            "అనుమానాస్పద సందేశం. తొందరపడకండి మరియు వెంటనే స్పందించకండి. "
            "చర్య తీసుకునే ముందు సంబంధిత బ్యాంక్ లేదా సంస్థ అధికారిక యాప్/వెబ్‌సైట్ ద్వారా నిర్ధారించుకోండి."
        ),
        "LOW": (
            "బలమైన మోసపూరిత సంకేతాలు కనిపించలేదు. "
            "అయితే ఇది సందేశం పూర్తిగా సురక్షితమని హామీ ఇవ్వదు. "
            "అనుకోని లింక్‌లు, చెల్లింపులు లేదా వ్యక్తిగత వివరాల అభ్యర్థనలతో జాగ్రత్తగా ఉండండి."
        ),
    },
}

_OTP_CODE_TERMS_RE = re.compile(
    r"\botp\b|\bverification code\b|ओटीपी|सत्यापन कोड|ఓటీపీ|ధృవీకరణ కోడ్",
    re.IGNORECASE,
)


def analyze_message(message: str, language: str = "en"):
    if not isinstance(message, str):
        raise ValueError("Message must be a string.")

    cleaned = message.strip()
    if not cleaned:
        raise ValueError("Message cannot be empty.")
    if len(cleaned) > MAX_MESSAGE_LENGTH:
        raise ValueError(
            f"Message must not exceed {MAX_MESSAGE_LENGTH} characters."
        )

    lang = normalize_language(language)
    localized = _MESSAGES[lang]
    raw_lower = re.sub(r"\s+", " ", cleaned.lower()).strip()
    text = normalize_text_for_matching(cleaned)

    score = 0
    reasons = []

    for details in SCAM_PATTERNS.values():
        matched_phrases = list(
            dict.fromkeys(
                phrase for phrase in details["phrases"] if phrase in text
            )
        )

        if matched_phrases:
            score += details["weight"]
            label = details["labels"][lang]
            reasons.append(f"{label}: {', '.join(matched_phrases)}")

    if re.search(r"https?://|www\.", raw_lower):
        score += 20
        reasons.append(localized["link_reason"])

    if re.search(r"\b\d{4,8}\b", text) and _OTP_CODE_TERMS_RE.search(text):
        score += 15
        reasons.append(localized["code_reason"])

    score = min(score, 100)

    if score >= 60:
        risk = "HIGH"
    elif score >= 30:
        risk = "MEDIUM"
    else:
        risk = "LOW"

    return {
        "risk_score": score,
        "risk_level": risk,
        "reasons": reasons,
        "recommendation": localized[risk],
        "safety_steps": get_safety_steps(risk, lang),
        "pattern_report": build_pattern_report(
            cleaned,
            language=lang,
            base_patterns=SCAM_PATTERNS,
            otp_regex=_OTP_CODE_TERMS_RE,
        ),
    }
