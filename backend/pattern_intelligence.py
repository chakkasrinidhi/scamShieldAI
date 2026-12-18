"""Rule-based Scam Pattern Intelligence: category and manipulation tactic analysis."""

from __future__ import annotations

import re
from typing import Any

from safety_guidance import get_safety_steps, normalize_language

_LINK_RE = re.compile(r"https?://|www\.", re.IGNORECASE)
_CODE_DIGITS_RE = re.compile(r"\b\d{4,8}\b")
_ACRONYM_NORMALIZERS: tuple[tuple[re.Pattern[str], str], ...] = (
    (
        re.compile(
            r"(?<![a-z0-9])k(?:\s*[.-]\s*|\s+)y(?:\s*[.-]\s*|\s+)c\.?(?![a-z0-9])",
            re.IGNORECASE,
        ),
        "kyc",
    ),
    (
        re.compile(
            r"(?<![a-z0-9])o(?:\s*[.-]\s*|\s+)t(?:\s*[.-]\s*|\s+)p\.?(?![a-z0-9])",
            re.IGNORECASE,
        ),
        "otp",
    ),
    (
        re.compile(
            r"(?<![a-z0-9])u(?:\s*[.-]\s*|\s+)p(?:\s*[.-]\s*|\s+)i\.?(?![a-z0-9])",
            re.IGNORECASE,
        ),
        "upi",
    ),
)
_PUNCTUATION_SEPARATOR_RE = re.compile(r"[.,\-–—!?:;\"'()\[\]{}।/]+")


def normalize_text_for_matching(text: str) -> str:
    """Normalize spaced/dotted acronyms and punctuation while keeping Unicode scripts intact."""
    normalized = text.lower()
    for pattern, replacement in _ACRONYM_NORMALIZERS:
        normalized = pattern.sub(replacement, normalized)
    normalized = _PUNCTUATION_SEPARATOR_RE.sub(" ", normalized)
    return re.sub(r"\s+", " ", normalized).strip()


def _t(en: str, hi: str, te: str) -> dict[str, str]:
    return {"en": en, "hi": hi, "te": te}


# Ten transparent rule-based scam categories. Where detector.SCAM_PATTERNS shares
# phrases, `detector_groups` pulls them dynamically so rules are not duplicated.
CATEGORY_RULES: list[dict[str, Any]] = [
    {
        "id": "fake_kyc_suspension",
        "detector_groups": ("KYC fraud", "Account threat"),
        "extra_phrases": (
            "pan update",
            "kyc verification",
            "sim blocked",
            "re-kyc",
            "केवाईसी सत्यापन",
            "सिम बंद",
            "కేవైసీ ధృవీకరణ",
            "సిమ్ బ్లాక్",
        ),
        "names": _t(
            "Fake KYC / Bank Account Suspension",
            "नकली KYC / बैंक खाता निलंबन",
            "నకిలీ KYC / బ్యాంక్ ఖాతా నిలిపివేత",
        ),
        "explanation": _t(
            "Messages in this category claim your KYC has expired or threaten sudden account or SIM suspension to push you into clicking an unverified link.",
            "इस श्रेणी के संदेश दावा करते हैं कि आपका KYC समाप्त हो गया है या खाता/सिम तुरंत बंद होने की धमकी देकर अनजान लिंक पर क्लिक कराते हैं।",
            "ఈ వర్గంలోని సందేశాలు మీ KYC గడువు ముగిసిందని లేదా ఖాతా/సిమ్ బ్లాక్ అవుతుందని భయపెట్టి నకిలీ లింక్‌పై క్లిక్ చేయిస్తాయి.",
        ),
        "precautions": _t(
            "Verify KYC status directly inside your official bank or telecom app—never via SMS or WhatsApp links.",
            "KYC स्थिति की जांच केवल आधिकारिक बैंक या टेलीकॉम ऐप में करें—SMS या WhatsApp लिंक से नहीं।",
            "KYC స్థితిని మీ బ్యాంక్ లేదా టెలికాం అధికారిక యాప్‌లో మాత్రమే తనిఖీ చేయండి—SMS లింక్‌ల ద్వారా కాదు.",
        ),
    },
    {
        "id": "otp_theft",
        "detector_groups": ("OTP or credential theft",),
        "extra_phrases": (
            "otp",
            "verification code",
            "ओटीपी",
            "सत्यापन कोड",
            "ఓటీపీ",
            "ధృవీకరణ కోడ్",
        ),
        "check_code_pair": True,
        "names": _t(
            "OTP Theft",
            "OTP चोरी",
            "OTP దొంగతనం",
        ),
        "explanation": _t(
            "The message references a one-time password, PIN, or verification code—scammers use excuses to obtain codes that authorize payments or logins.",
            "संदेश में OTP, PIN या सत्यापन कोड का उल्लेख है—ठग भुगतान या लॉगिन की अनुमति लेने के लिए कोड मांगते हैं।",
            "సందేశంలో OTP, PIN లేదా ధృవీకరణ కోడ్ ప్రస్తావన ఉంది—చెల్లింపులు లేదా లాగిన్‌లను ఆమోదించడానికి మోసగాళ్లు వీటిని అడుగుతారు.",
        ),
        "precautions": _t(
            "Never share any OTP, PIN, or verification code with callers or messages, even if they claim it was sent by mistake.",
            "किसी भी कॉलर या संदेश को OTP, PIN या सत्यापन कोड कभी न बताएं, चाहे वे गलती से आने का बहाना करें।",
            "పొరపాటున వచ్చిందని చెప్పినా సరే ఎవరితోనూ OTP, PIN లేదా ధృవీకరణ కోడ్ పంచుకోవద్దు.",
        ),
    },
    {
        "id": "phishing_fake_login",
        "detector_groups": (),
        "extra_phrases": (
            "share your password",
            "enter your password",
            "login here",
            "sign in to verify",
            "reset your password",
            "पासवर्ड बताएं",
            "पासवर्ड दर्ज करें",
            "लॉगिन करें",
            "పాస్‌వర్డ్ చెప్పండి",
            "పాస్వర్డ్ నమోదు చేయండి",
            "లాగిన్ చేయండి",
        ),
        "check_link": True,
        "names": _t(
            "Phishing / Fake Login",
            "फ़िशिंग / नकली लॉगिन",
            "ఫిషింగ్ / నకిలీ లాగిన్",
        ),
        "explanation": _t(
            "Contains login/password prompts or embedded web links commonly used to direct users to lookalike credential-harvesting pages.",
            "इसमें लॉगिन/पासवर्ड मांग या वेब लिंक शामिल है, जिनका उपयोग अक्सर नकली वेबसाइट पर पासवर्ड चुराने के लिए किया जाता है।",
            "ఇందులో లాగిన్/పాస్‌వర్డ్ అభ్యర్థన లేదా వెబ్ లింక్ ఉంది; నకిలీ వెబ్‌సైట్‌కు తీసుకెళ్లి వివరాలు దొంగిలించడానికి వీటిని వాడతారు.",
        ),
        "precautions": _t(
            "Inspect the full domain independently and navigate using your own saved bookmark or official app instead of clicking links.",
            "लिंक पर क्लिक करने के बजाय आधिकारिक ऐप खोलें या स्वयं सही वेबसाइट पता टाइप करें।",
            "లింక్‌లపై క్లిక్ చేయకుండా అధికారిక యాప్ లేదా మీరే టైప్ చేసిన అధికారిక వెబ్‌సైట్ చిరునామాను ఉపయోగించండి.",
        ),
    },
    {
        "id": "lottery_prize",
        "detector_groups": ("Prize or lottery scam",),
        "extra_phrases": (
            "lucky draw",
            "cash prize",
            "gift hamper",
            "लकी ड्रॉ",
            "नकद इनाम",
            "లక్కీ డ్రా",
            "నగదు బహుమతి",
        ),
        "names": _t(
            "Lottery / Prize Scams",
            "लॉटरी / इनाम धोखाधड़ी",
            "లాటరీ / బహుమతి మోసాలు",
        ),
        "explanation": _t(
            "Promises unexpected lottery winnings, cash prizes, or rewards—often followed by demands for taxes or processing fees.",
            "अनपेक्षित लॉटरी या नकद इनाम जीतने का दावा करता है—जिसके बाद अक्सर टैक्स या प्रोसेसिंग शुल्क मांगा जाता है।",
            "మీరు పాల్గొనని లాటరీ లేదా నగదు బహుమతి గెలిచారని చెబుతుంది—తర్వాత పన్నులు లేదా ప్రాసెసింగ్ ఫీజు అడుగుతారు.",
        ),
        "precautions": _t(
            "You cannot win a contest you never entered; never pay fees or taxes to claim a prize.",
            "जिस प्रतियोगिता में आपने भाग नहीं लिया उसे जीत नहीं सकते; इनाम के नाम पर कोई शुल्क न भेजें।",
            "మీరు పాల్గొనని పోటీని గెలవలేరు; బహుమతి కోసం ఎప్పుడూ ఫీజులు చెల్లించవద్దు.",
        ),
    },
    {
        "id": "fake_job",
        "detector_groups": (),
        "extra_phrases": (
            "work from home",
            "part-time job",
            "part time job",
            "daily income",
            "like youtube videos",
            "pay registration fee",
            "घर बैठे काम",
            "पार्ट टाइम जॉब",
            "रजिस्ट्रेशन शुल्क",
            "ఇంటి నుండి పని",
            "పార్ట్ టైమ్ ఉద్యోగం",
            "రిజిస్ట్రేషన్ ఫీజు",
        ),
        "names": _t(
            "Fake Job / Employment Scams",
            "नकली नौकरी / रोज़गार धोखाधड़ी",
            "నకిలీ ఉద్యోగం / ఉపాధి మోసాలు",
        ),
        "explanation": _t(
            "Offers easy work-from-home tasks or high daily pay while asking for registration fees or deposits.",
            "आसान घर बैठे काम या अधिक दैनिक कमाई का लालच देकर रजिस्ट्रेशन शुल्क या डिपॉज़िट मांगता है।",
            "సులభమైన వర్క్-ఫ్రమ్-హోమ్ పనులు లేదా అధిక రోజువారీ ఆదాయం ఆశచూపి రిజిస్ట్రేషన్ ఫీజు అడుగుతుంది.",
        ),
        "precautions": _t(
            "Legitimate employers never charge registration, training, or task-activation fees.",
            "असली नियोक्ता कभी भी नौकरी या टास्क शुरू करने के लिए रजिस्ट्रेशन शुल्क नहीं लेते।",
            "నిజమైన సంస్థలు ఉద్యోగం లేదా టాస్క్ ప్రారంభం కోసం ఎప్పుడూ రిజిస్ట్రేషన్ ఫీజు వసూలు చేయవు.",
        ),
    },
    {
        "id": "impersonation",
        "detector_groups": (),
        "extra_phrases": (
            "dear customer",
            "customer care",
            "bank manager",
            "income tax",
            "customs officer",
            "cyber cell",
            "rbi",
            "प्रिय ग्राहक",
            "ग्राहक सेवा",
            "बैंक अधिकारी",
            "ప్రియమైన కస్టమర్",
            "కస్టమర్ కేర్",
            "బ్యాంక్ అధికారి",
        ),
        "names": _t(
            "Impersonation Scams",
            "पहचान प्रतिरूपण (Impersonation) धोखाधड़ी",
            "అధికారి/సంస్థ వేషధారణ మోసాలు",
        ),
        "explanation": _t(
            "Uses authority or official-sounding titles (bank staff, customer care, tax/cyber officials) to build false trust or fear.",
            "भरोसा या डर पैदा करने के लिए बैंक अधिकारी, कस्टमर केयर या सरकारी विभाग के नाम का उपयोग करता है।",
            "నమ్మకం లేదా భయం కలిగించడానికి బ్యాంక్ అధికారి, కస్టమర్ కేర్ లేదా ప్రభుత్వ విభాగాల పేర్లను వాడుతుంది.",
        ),
        "precautions": _t(
            "Independently verify any caller or message by contacting the organization via its official website or card number.",
            "किसी भी कॉल या संदेश की पुष्टि उस संस्था की आधिकारिक वेबसाइट या कार्ड नंबर से स्वयं करें।",
            "సంస్థ అధికారిక వెబ్‌సైట్ లేదా కార్డ్ నంబర్ ద్వారా కాల్ చేసి సందేశం నిజమో కాదో స్వయంగా నిర్ధారించుకోండి.",
        ),
    },
    {
        "id": "upi_payment",
        "detector_groups": ("Suspicious payment request",),
        "extra_phrases": (
            "share your upi pin",
            "scan qr",
            "scan this qr",
            "upi collect",
            "cashback",
            "यूपीआई पिन",
            "क्यूआर कोड",
            "यूपीआई",
            "యూపీఐ పిన్",
            "క్యూఆర్ కోడ్",
            "యూపీఐ",
        ),
        "names": _t(
            "UPI / Payment Scams",
            "UPI / भुगतान धोखाधड़ी",
            "UPI / చెల్లింపు మోసాలు",
        ),
        "explanation": _t(
            "Asks you to transfer money, scan a QR code, approve a collect request, or enter a UPI PIN under false pretenses.",
            "पैसे भेजने, QR कोड स्कैन करने, कलेक्ट अनुरोध स्वीकार करने या UPI PIN डालने के लिए प्रेरित करता है।",
            "డబ్బు పంపమని, QR కోడ్ స్కాన్ చేయమని, కలెక్ట్ రిక్వెస్ట్ ఆమోదించమని లేదా UPI PIN వేయమని కోరుతుంది.",
        ),
        "precautions": _t(
            "Receiving money on UPI never requires scanning a QR code or entering your UPI PIN.",
            "UPI पर पैसे प्राप्त करने के लिए कभी भी QR कोड स्कैन करने या UPI PIN डालने की ज़रूरत नहीं होती।",
            "UPI ద్వారా డబ్బు పొందడానికి ఎప్పుడూ QR కోడ్ స్కాన్ చేయడం లేదా UPI PIN నమోదు చేయడం అవసరం లేదు.",
        ),
    },
    {
        "id": "loan_scam",
        "detector_groups": (),
        "extra_phrases": (
            "instant loan",
            "pre-approved loan",
            "loan approved",
            "low interest loan",
            "loan processing fee",
            "तुरंत लोन",
            "प्री-अप्रूव्ड लोन",
            "लोन मंजूर",
            "తక్షణ లోన్",
            "లోన్ మంజూరు",
            "రుణం ఆమోదం",
        ),
        "names": _t(
            "Loan Scams",
            "नकली लोन धोखाधड़ी",
            "నకిలీ లోన్ మోసాలు",
        ),
        "explanation": _t(
            "Advertises pre-approved or instant loans without proper verification, often to collect upfront fees or harvest KYC/contacts via rogue apps.",
            "बिना उचित जांच के तुरंत या प्री-अप्रूव्ड लोन का लालच देकर पहले फीस या संदिग्ध ऐप से डेटा लेता है।",
            "సరైన ధృవీకరణ లేకుండా తక్షణ లేదా ప్రీ-అప్రూవ్డ్ లోన్ ఇస్తామని చెప్పి ముందస్తు ఫీజులు లేదా యాప్ డేటా సేకరిస్తుంది.",
        ),
        "precautions": _t(
            "Check whether a lender is RBI-regulated and never pay upfront fees before loan disbursement.",
            "जांचें कि ऋणदाता RBI-पंजीकृत है या नहीं, और लोन मिलने से पहले कभी अग्रिम शुल्क न दें।",
            "రుణ సంస్థ RBI నియంత్రితమా కాదా తనిఖీ చేయండి; లోన్ రాకముందే ముందస్తు ఫీజులు చెల్లించవద్దు.",
        ),
    },
    {
        "id": "delivery_parcel",
        "detector_groups": (),
        "extra_phrases": (
            "parcel held",
            "courier parcel",
            "package delivery",
            "customs clearance",
            "delivery failed",
            "पार्सल",
            "कूरियर",
            "పార్శిల్",
            "కొరియర్",
        ),
        "names": _t(
            "Delivery / Parcel Scams",
            "डिलीवरी / पार्सल धोखाधड़ी",
            "డెలివరీ / పార్శిల్ మోసాలు",
        ),
        "explanation": _t(
            "Claims a parcel is stuck at a warehouse or customs and asks for a small fee, OTP, or link click to reschedule delivery.",
            "दावा करता है कि आपका पार्सल गोदाम या कस्टम में रुका है और डिलीवरी के लिए शुल्क, OTP या लिंक पर क्लिक मांगता है।",
            "మీ పార్శిల్ వేర్‌హౌస్ లేదా కస్టమ్స్ వద్ద ఆగిపోయిందని చెప్పి ఫీజు, OTP లేదా లింక్ క్లిక్ చేయమని అడుగుతుంది.",
        ),
        "precautions": _t(
            "Track orders only inside the shopping app or official courier website—never pay surprise customs or redelivery fees via SMS links.",
            "ऑर्डर केवल शॉपिंग ऐप या आधिकारिक कूरियर वेबसाइट से ट्रैक करें—SMS लिंक से अनजान शुल्क न भरें।",
            "ఆర్డర్‌లను కేవలం షాపింగ్ యాప్ లేదా అధికారిక కొరియర్ సైట్‌లో మాత్రమే ట్రాక్ చేయండి—SMS లింక్‌లతో డబ్బు చెల్లించవద్దు.",
        ),
    },
    {
        "id": "urgency_fear",
        "detector_groups": ("Urgent action pressure", "Account threat"),
        "extra_phrases": (
            "final warning",
            "legal action",
            "arrest warrant",
            "अंतिम चेतावनी",
            "कानूनी कार्रवाई",
            "చివరి హెచ్చరిక",
            "చట్టపరమైన చర్య",
        ),
        "names": _t(
            "Urgency and Fear Manipulation",
            "जल्दबाज़ी और डर का दबाव",
            "తొందరపాటు మరియు భయపెట్టే తంత్రం",
        ),
        "explanation": _t(
            "Uses artificial deadlines or threats of penalties/suspension to stop you from pausing to verify.",
            "आपको सोचने या पुष्टि करने से रोकने के लिए कृत्रिम समय-सीमा या दंड/ब्लॉक होने की धमकी देता है।",
            "మీరు ఆలోచించి ధృవీకరించుకోకుండా ఆపడానికి కృత్రిమ గడువు లేదా జరిమానా/బ్లాక్ బెదిరింపులను ఉపయోగిస్తుంది.",
        ),
        "precautions": _t(
            "Pause before acting whenever a message demands instant action; real institutions allow verification through official channels.",
            "जब भी कोई संदेश तुरंत कार्रवाई का दबाव डाले तो रुकें और आधिकारिक चैनल से पुष्टि करें।",
            "తక్షణ చర్య తీసుకోవాలని ఏ సందేశమైనా ఒత్తిడి చేస్తే ఆగి, అధికారిక మార్గాల్లో ధృవీకరించండి.",
        ),
    },
]

TACTIC_RULES: list[dict[str, Any]] = [
    {
        "id": "creating_urgency",
        "detector_groups": ("Urgent action pressure",),
        "extra_phrases": (
            "final warning",
            "legal action",
            "अंतिम चेतावनी",
            "कानूनी कार्रवाई",
            "చివరి హెచ్చరిక",
            "చట్టపరమైన చర్య",
        ),
        "names": _t(
            "Creating urgency or panic",
            "जल्दबाज़ी या घबराहट पैदा करना",
            "తొందరపాటు లేదా భయాందోళన సృష్టించడం",
        ),
        "why_used": _t(
            "Time pressure pushes victims to react emotionally before noticing domain typos or verifying with family or banks.",
            "समय का दबाव पीड़ित को बिना सोचे-समझे और बिना बैंक से जांच किए तुरंत कदम उठाने के लिए मजबूर करता है।",
            "సమయ ఒత్తిడి వల్ల బాధితులు డొమైన్ తప్పులు గమనించకుండా లేదా బ్యాంక్‌తో ధృవీకరించకుండా వెంటనే స్పందిస్తారు.",
        ),
        "how_to_recognize": _t(
            "Watch for countdowns like 'within 24 hours', 'today only', 'immediately', or threats of sudden penalties.",
            "'24 घंटे के भीतर', 'आज ही', 'तुरंत' या अचानक कानूनी कार्रवाई जैसी समय-सीमाओं पर सतर्क हो जाएं।",
            "'24 గంటల్లో', 'ఈ రోజే', 'వెంటనే' లేదా హఠాత్తుగా జరిమానా వేస్తామనే బెదిరింపులను గమనించండి.",
        ),
    },
    {
        "id": "account_suspension_threat",
        "detector_groups": ("Account threat", "KYC fraud"),
        "extra_phrases": ("sim blocked", "सिम बंद", "సిమ్ బ్లాక్"),
        "names": _t(
            "Threatening account suspension",
            "खाता बंद या निलंबित करने की धमकी",
            "ఖాతా నిలిపివేత బెదిరింపు",
        ),
        "why_used": _t(
            "Fear of losing bank, SIM, or payment access makes users comply quickly with fake verification steps.",
            "बैंक खाता, सिम या वॉलेट बंद होने का डर लोगों को नकली सत्यापन करने पर मजबूर कर देता है।",
            "బ్యాంక్ ఖాతా లేదా సిమ్ బంద్ అవుతుందనే భయంతో వినియోగదారులు నకిలీ ధృవీకరణకు ఒప్పుకుంటారు.",
        ),
        "how_to_recognize": _t(
            "Banks and telecom providers notify KYC updates inside their official apps and never threaten instant closure via random links.",
            "बैंक और टेलीकॉम कंपनियाँ आधिकारिक ऐप में सूचना देती हैं और अनजान लिंक से तुरंत खाता बंद करने की धमकी नहीं देतीं।",
            "బ్యాంకులు మరియు టెలికాం సంస్థలు అధికారిక యాప్‌లోనే సమాచారం ఇస్తాయి; అనుకోని లింక్‌లతో ఖాతా బ్లాక్ బెదిరింపులు చేయవు.",
        ),
    },
    {
        "id": "asking_otp_confidential",
        "detector_groups": ("OTP or credential theft",),
        "extra_phrases": (),
        "check_code_pair": True,
        "names": _t(
            "Asking for OTP or confidential information",
            "OTP या गोपनीय जानकारी मांगना",
            "OTP లేదా రహస్య వివరాలు అడగడం",
        ),
        "why_used": _t(
            "OTPs, PINs, and passwords bypass the final security barrier protecting bank transfers and logins.",
            "OTP, PIN और पासवर्ड आपके बैंक खाते और लॉगिन की आखिरी सुरक्षा दीवार को तोड़ देते हैं।",
            "OTP లు, PIN లు మరియు పాస్‌వర్డ్‌లు బ్యాంక్ బదిలీలు మరియు ఖాతాలను రక్షించే చివరి భద్రతా కవచాన్ని దాటుతాయి.",
        ),
        "how_to_recognize": _t(
            "Any request asking you to share, send, read aloud, or enter an OTP, UPI PIN, or password is a major red flag.",
            "OTP, UPI PIN या पासवर्ड बताने, भेजने या दर्ज करने की कोई भी मांग एक बड़ा खतरा है।",
            "OTP, UPI PIN లేదా పాస్‌వర్డ్ పంపమని, చెప్పమని లేదా నమోదు చేయమని అడిగే ఏ వినతి అయినా పెద్ద హెచ్చరిక సంకేతం.",
        ),
    },
    {
        "id": "unrealistic_rewards",
        "detector_groups": ("Prize or lottery scam",),
        "extra_phrases": (
            "daily income",
            "instant loan",
            "pre-approved loan",
            "तुरंत लोन",
            "प्री-अप्रूव्ड लोन",
            "తక్షణ లోన్",
        ),
        "names": _t(
            "Offering unrealistic rewards",
            "अवास्तविक इनाम या लाभ का लालच देना",
            "అవాస్తవ బహుమతులు లేదా లాభాల ఆశ చూపడం",
        ),
        "why_used": _t(
            "Sudden prize money, effortless daily wages, or instant pre-approved loans lower skepticism.",
            "अचानक बड़ा इनाम, आसान दैनिक कमाई या तुरंत लोन का लालच संदेह को कम कर देता है।",
            "అనుకోని నగదు బహుమతి, సులభమైన రోజువారీ జీతం లేదా తక్షణ లోన్ ఆశ సందేహాన్ని తగ్గిస్తుంది.",
        ),
        "how_to_recognize": _t(
            "Be skeptical of unexpected winnings, guaranteed high pay for simple clicks, or loans requiring upfront fees.",
            "बिना भाग लिए मिले इनाम, आसान क्लिक पर भारी कमाई या अग्रिम शुल्क वाले लोन से सावधान रहें।",
            "పాల్గొనని బహుమతులు, చిన్న పనులకు భారీ జీతం లేదా ముందస్తు ఫీజు అడిగే లోన్లను నమ్మవద్దు.",
        ),
    },
    {
        "id": "impersonating_orgs",
        "detector_groups": (),
        "extra_phrases": (
            "dear customer",
            "customer care",
            "bank manager",
            "income tax",
            "customs officer",
            "cyber cell",
            "rbi",
            "courier parcel",
            "प्रिय ग्राहक",
            "ग्राहक सेवा",
            "बैंक अधिकारी",
            "पार्सल",
            "ప్రియమైన కస్టమర్",
            "కస్టమర్ కేర్",
            "బ్యాంక్ అధికారి",
            "పార్శిల్",
        ),
        "names": _t(
            "Impersonating trusted organizations",
            "विश्वसनीय संस्थाओं का रूप धारण करना",
            "నమ్మకమైన సంస్థల పేరుతో నటించడం",
        ),
        "why_used": _t(
            "Borrowing the authority of banks, couriers, or government agencies convinces targets that requests are routine.",
            "बैंक, कूरियर या सरकारी एजेंसी के नाम का उपयोग पीड़ित को यह विश्वास दिलाता है कि अनुरोध असली है।",
            "బ్యాంక్, కొరియర్ లేదా ప్రభుత్వ సంస్థల పేరు వాడితే బాధితులు అది నిజమైన వినతి అని నమ్ముతారు.",
        ),
        "how_to_recognize": _t(
            "Check the sender address and contact the organization using its official website or app—not the contact inside the message.",
            "प्रेषक की जांच करें और संदेश में दिए नंबर के बजाय संस्था के आधिकारिक ऐप/वेबसाइट से संपर्क करें।",
            "సందేశంలోని నంబర్ కాకుండా సంస్థ అధికారిక యాప్ లేదా వెబ్‌సైట్ ద్వారా స్వతంత్రంగా సంప్రదించండి.",
        ),
    },
    {
        "id": "link_payment_pressure",
        "detector_groups": ("Suspicious payment request",),
        "extra_phrases": ("scan qr", "scan this qr", "क्यूआर कोड", "క్యూఆర్ కోడ్"),
        "check_link": True,
        "names": _t(
            "Pressuring users to click links or transfer money",
            "लिंक पर क्लिक करने या पैसे भेजने का दबाव डालना",
            "లింక్‌లపై క్లిక్ చేయమని లేదా డబ్బు పంపమని ఒత్తిడి చేయడం",
        ),
        "why_used": _t(
            "Redirects users off safe platforms to phishing pages, fake QR codes, or irreversible UPI transfers.",
            "यह उपयोगकर्ता को सुरक्षित प्लेटफॉर्म से हटाकर फ़िशिंग पेज, नकली QR या UPI ट्रांसफर तक ले जाता है।",
            "సురక్షిత యాప్‌ల నుండి బయటకు తీసుకెళ్లి ఫిషింగ్ సైట్లు, నకిలీ QR కోడ్‌లు లేదా UPI బదిలీలకు దారితీస్తుంది.",
        ),
        "how_to_recognize": _t(
            "Watch for shortened/unfamiliar links paired with payment demands, registration charges, or processing fees.",
            "अज्ञात लिंक के साथ भुगतान, रजिस्ट्रेशन शुल्क या प्रोसेसिंग फीस की मांग पर तुरंत सतर्क हो जाएं।",
            "తెలియని లింక్‌లతో పాటు చెల్లింపు, రిజిస్ట్రేషన్ ఫీజు లేదా ప్రాసెసింగ్ ఛార్జీలు అడిగితే జాగ్రత్త వహించండి.",
        ),
    },
    {
        "id": "remote_access_pressure",
        "detector_groups": ("Remote access request",),
        "extra_phrases": (),
        "names": _t(
            "Requesting remote access or unknown app installation",
            "रिमोट एक्सेस या अनजान ऐप इंस्टॉल करने को कहना",
            "రిమోట్ యాక్సెస్ లేదా తెలియని యాప్ ఇన్‌స్టాల్ చేయమని కోరడం",
        ),
        "why_used": _t(
            "Screen-sharing tools and unverified APKs let scammers read OTPs and watch banking sessions live.",
            "स्क्रीन-शेयरिंग और अनजान APK ऐप ठगों को आपके OTP और बैंकिंग स्क्रीन लाइव देखने देते हैं।",
            "స్క్రీన్-షేరింగ్ మరియు తెలియని APK యాప్‌ల ద్వారా మోసగాళ్లు మీ OTP లు మరియు బ్యాంకింగ్ సెషన్లను చూడగలరు.",
        ),
        "how_to_recognize": _t(
            "No legitimate bank or support team asks you to install AnyDesk, APK files, or screen-sharing apps.",
            "कोई भी असली बैंक या सहायता टीम AnyDesk, APK फ़ाइल या स्क्रीन-शेयरिंग ऐप इंस्टॉल करने को नहीं कहती।",
            "ఏ నిజమైన బ్యాంక్ లేదా కస్టమర్ కేర్ AnyDesk, APK ఫైల్‌లు లేదా స్క్రీన్-షేరింగ్ యాప్‌లు ఇన్‌స్టాల్ చేయమని అడగదు.",
        ),
    },
]

_INDICATOR_LABELS = {
    "link": _t("Embedded web link", "संदेश में वेब लिंक", "సందేశంలో వెబ్ లింక్"),
    "code": _t(
        "Verification code with OTP terms",
        "OTP शब्दों के साथ सत्यापन कोड",
        "OTP పదాలతో కూడిన ధృవీకరణ కోడ్",
    ),
}

_SUMMARY_TEXT = {
    "en": {
        "matched_intro": (
            "Rule-based pattern matching detected indicators associated with {categories}. "
            "Detected patterns highlight common scam tactics, though automated rules alone cannot prove fraud."
        ),
        "no_match": (
            "No known scam category phrases or manipulation tactics from the current rule set were matched. "
            "This does not guarantee the message is safe—always verify unexpected requests independently."
        ),
        "disclaimer": (
            "Rule-based Pattern Intelligence only: This feature matches known phrases and indicators; "
            "it does not use machine learning, does not train itself, and cannot prove whether a message is fraudulent."
        ),
    },
    "hi": {
        "matched_intro": (
            "नियम-आधारित पैटर्न मिलान में {categories} से जुड़े संकेत मिले हैं। "
            "ये पैटर्न सामान्य धोखाधड़ी तरीकों को दर्शाते हैं, हालांकि केवल स्वचालित नियम धोखाधड़ी साबित नहीं करते।"
        ),
        "no_match": (
            "वर्तमान नियम सेट से कोई ज्ञात धोखाधड़ी श्रेणी या हेरफेर रणनीति नहीं मिली। "
            "यह संदेश के सुरक्षित होने की गारंटी नहीं है—अप्रत्याशित अनुरोधों की हमेशा स्वतंत्र रूप से पुष्टि करें।"
        ),
        "disclaimer": (
            "केवल नियम-आधारित पैटर्न इंटेलिजेंस: यह सुविधा ज्ञात वाक्यांशों और संकेतों का मिलान करती है; "
            "यह मशीन लर्निंग का उपयोग नहीं करती, स्वयं प्रशिक्षित नहीं होती और धोखाधड़ी साबित नहीं कर सकती।"
        ),
    },
    "te": {
        "matched_intro": (
            "నియమ-ఆధారిత ప్యాటర్న్ సరిపోలికలో {categories} కు సంబంధించిన సంకేతాలు గుర్తించబడ్డాయి. "
            "ఇవి సాధారణ మోసపూరిత పద్ధతులను చూపిస్తాయి, అయితే స్వయంచాలక నియమాలు మాత్రమే మోసాన్ని నిర్ధారించలేవు."
        ),
        "no_match": (
            "ప్రస్తుత నియమ సమితిలో తెలిసిన స్కామ్ వర్గాలు లేదా మానసిక ఒత్తిడి తంత్రాలు ఏవీ సరిపోలలేదు. "
            "ఇది సందేశం పూర్తిగా సురక్షితమని హామీ ఇవ్వదు—అనుకోని అభ్యర్థనలను ఎప్పుడూ స్వతంత్రంగా ధృవీకరించండి."
        ),
        "disclaimer": (
            "కేవలం నియమ-ఆధారిత ప్యాటర్న్ ఇంటెలిజెన్స్: ఈ ఫీచర్ తెలిసిన పదాలు మరియు సంకేతాలను సరిపోల్చుతుంది; "
            "ఇది మెషిన్ లెర్నింగ్ ఉపయోగించదు, స్వయంగా శిక్షణ పొందదు మరియు మోసాన్ని ఖచ్చితంగా నిరూపించలేదు."
        ),
    },
}


def _collect_matches(
    rule: dict[str, Any],
    normalized_text: str,
    base_patterns: dict[str, dict[str, Any]],
    has_link: bool,
    has_code_pair: bool,
    lang: str,
) -> list[str]:
    phrases: list[str] = []
    for group_name in rule.get("detector_groups", ()):
        group = base_patterns.get(group_name)
        if group:
            phrases.extend(group["phrases"])
    phrases.extend(rule.get("extra_phrases", ()))

    seen: set[str] = set()
    matched: list[str] = []
    for phrase in phrases:
        normalized_phrase = normalize_text_for_matching(phrase)
        if normalized_phrase and normalized_phrase in normalized_text and phrase not in seen:
            seen.add(phrase)
            matched.append(phrase)

    if rule.get("check_link") and has_link:
        matched.append(_INDICATOR_LABELS["link"][lang])
    if rule.get("check_code_pair") and has_code_pair:
        matched.append(_INDICATOR_LABELS["code"][lang])

    return matched


def build_pattern_report(
    message: str,
    language: str = "en",
    base_patterns: dict[str, dict[str, Any]] | None = None,
    otp_regex: re.Pattern[str] | None = None,
) -> dict[str, Any]:
    """Build an evidence-only explainable pattern report for a message."""
    if not isinstance(message, str) or not message.strip():
        raise ValueError("Message cannot be empty.")

    lang = normalize_language(language)
    patterns_ref = base_patterns or {}
    raw_lower = re.sub(r"\s+", " ", message.strip().lower())
    normalized_text = normalize_text_for_matching(message)

    has_link = bool(_LINK_RE.search(raw_lower))
    has_code_pair = bool(
        _CODE_DIGITS_RE.search(normalized_text)
        and otp_regex is not None
        and otp_regex.search(normalized_text)
    )

    detected_categories: list[dict[str, Any]] = []
    all_matched_phrases: list[str] = []
    seen_all_phrases: set[str] = set()
    precautions: list[str] = []
    seen_precautions: set[str] = set()

    for rule in CATEGORY_RULES:
        matched = _collect_matches(
            rule, normalized_text, patterns_ref, has_link, has_code_pair, lang
        )
        if not matched:
            continue

        detected_categories.append(
            {
                "id": rule["id"],
                "name": rule["names"][lang],
                "matched_phrases": matched,
                "explanation": rule["explanation"][lang],
                "precaution": rule["precautions"][lang],
            }
        )
        for item in matched:
            if item not in seen_all_phrases:
                seen_all_phrases.add(item)
                all_matched_phrases.append(item)

        precaution_text = rule["precautions"][lang]
        if precaution_text not in seen_precautions:
            seen_precautions.add(precaution_text)
            precautions.append(precaution_text)

    detected_tactics: list[dict[str, Any]] = []
    for tactic in TACTIC_RULES:
        matched = _collect_matches(
            tactic, normalized_text, patterns_ref, has_link, has_code_pair, lang
        )
        if not matched:
            continue

        detected_tactics.append(
            {
                "id": tactic["id"],
                "name": tactic["names"][lang],
                "matched_indicators": matched,
                "why_used": tactic["why_used"][lang],
                "how_to_recognize": tactic["how_to_recognize"][lang],
            }
        )

    has_patterns = bool(detected_categories or detected_tactics)
    if detected_categories:
        cat_names = ", ".join(cat["name"] for cat in detected_categories)
        pattern_explanation = _SUMMARY_TEXT[lang]["matched_intro"].format(
            categories=cat_names
        )
    else:
        pattern_explanation = _SUMMARY_TEXT[lang]["no_match"]

    if not precautions:
        precautions = get_safety_steps("LOW", lang)[:3]

    return {
        "has_patterns": has_patterns,
        "detected_categories": detected_categories,
        "matched_phrases": all_matched_phrases,
        "manipulation_tactics": detected_tactics,
        "pattern_explanation": pattern_explanation,
        "precautions": precautions,
        "disclaimer": _SUMMARY_TEXT[lang]["disclaimer"],
    }
