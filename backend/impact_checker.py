"""Rule-based Scam Impact Checker across five risk categories."""

from __future__ import annotations

from emergency_assistant import VALID_INCIDENTS, get_emergency_guidance
from safety_guidance import normalize_language

RISK_LEVEL_ORDER = {"Low": 1, "Medium": 2, "High": 3, "Critical": 4}

_CATEGORY_ORDER = (
    "financial_risk",
    "identity_theft_risk",
    "account_compromise_risk",
    "device_security_risk",
    "personal_data_exposure_risk",
)


def _cat(
    level: str,
    exp_en: str,
    exp_hi: str,
    exp_te: str,
    why_en: str,
    why_hi: str,
    why_te: str,
    act_en: str,
    act_hi: str,
    act_te: str,
) -> dict:
    return {
        "level": level,
        "explanation": {"en": exp_en, "hi": exp_hi, "te": exp_te},
        "why_applies": {"en": why_en, "hi": why_hi, "te": why_te},
        "protective_action": {"en": act_en, "hi": act_hi, "te": act_te},
    }


_IMPACT_MATRIX: dict[str, dict[str, dict]] = {
    "received_message": {
        "financial_risk": _cat(
            "Low",
            "Minimal financial risk if no payment, OTP, or bank details were shared.",
            "यदि कोई भुगतान, OTP या बैंक विवरण साझा नहीं किया गया है तो वित्तीय जोखिम बहुत कम है।",
            "డబ్బు, OTP లేదా బ్యాంక్ వివరాలు పంచుకోకపోతే ఆర్థిక ప్రమాదం చాలా తక్కువ.",
            "Simply receiving a scam message does not allow an attacker to debit funds.",
            "केवल संदेश मिलने से ठग आपके खाते से पैसे नहीं निकाल सकते।",
            "కేవలం సందేశం రావడం వల్ల మోసగాళ్లు మీ ఖాతా నుండి డబ్బు తీయలేరు.",
            "Do not transfer money or approve any unexpected UPI collect requests.",
            "कोई पैसा न भेजें और अनजान UPI कलेक्ट अनुरोध स्वीकार न करें।",
            "డబ్బు పంపవద్దు మరియు తెలియని UPI రిక్వెస్ట్‌లను ఆమోదించవద్దు.",
        ),
        "identity_theft_risk": _cat(
            "Low",
            "No identity documents were handed over by merely receiving the message.",
            "केवल संदेश प्राप्त करने से कोई पहचान दस्तावेज़ साझा नहीं हुआ है।",
            "కేవలం సందేశం రావడం వల్ల మీ గుర్తింపు పత్రాలు ఏవీ బయటపడలేదు.",
            "The sender may have your phone number or email, not your verified KYC documents.",
            "प्रेषक के पास आपका नंबर या ईमेल हो सकता है, लेकिन आपके KYC दस्तावेज़ नहीं।",
            "పంపినవారి వద్ద మీ ఫోన్ నంబర్ లేదా ఇమెయిల్ ఉండవచ్చు, కానీ మీ KYC పత్రాలు లేవు.",
            "Never reply with Aadhaar, PAN, passport, or selfie images.",
            "आधार, PAN, पासपोर्ट या सेल्फी फोटो कभी जवाब में न भेजें।",
            "ఆధార్, PAN, పాస్‌పోర్ట్ లేదా సెల్ఫీ ఫోటోలను ఎప్పుడూ పంపవద్దు.",
        ),
        "account_compromise_risk": _cat(
            "Low",
            "Accounts remain unaffected unless you opened links or shared codes.",
            "जब तक आपने लिंक नहीं खोला या कोड नहीं दिया, खाते सुरक्षित रहते हैं।",
            "మీరు లింక్ తెరవకపోతే లేదా కోడ్ ఇవ్వకపోతే మీ ఖాతాలు సురక్షితంగా ఉంటాయి.",
            "Receiving phishing text alone cannot bypass your password or 2FA.",
            "केवल फ़िशिंग संदेश आपका पासवर्ड या 2FA बायपास नहीं कर सकता।",
            "ఫిషింగ్ సందేశం మాత్రమే మీ పాస్‌వర్డ్ లేదా 2FA ను దాటలేరు.",
            "Delete or block the sender and enable 2FA on key accounts.",
            "प्रेषक को ब्लॉक करें और महत्वपूर्ण खातों पर 2FA चालू रखें।",
            "పంపినవారిని బ్లాక్ చేసి ముఖ్యమైన ఖాతాలలో 2FA ఉంచండి.",
        ),
        "device_security_risk": _cat(
            "Low",
            "No malware or remote access is installed from reading a plain message.",
            "साधारण संदेश पढ़ने से डिवाइस में कोई वायरस या रिमोट ऐप इंस्टॉल नहीं होता।",
            "సాధారణ సందేశం చదవడం వల్ల పరికరంలో మాల్వేర్ ఇన్‌స్టాల్ కాదు.",
            "Device risk only rises if an attachment or unknown APK was opened.",
            "डिवाइस को जोखिम तभी होता है जब कोई अटैचमेंट या अनजान APK खोला जाए।",
            "అనుమానాస్పద ఫైల్ లేదా APK తెరిస్తేనే పరికరానికి ప్రమాదం పెరుగుతుంది.",
            "Avoid tapping links or downloading files from unknown senders.",
            "अनजान प्रेषकों के लिंक या फ़ाइलें डाउनलोड करने से बचें।",
            "తెలియని వారి లింక్‌లు లేదా ఫైళ్లను డౌన్‌లోడ్ చేయవద్దు.",
        ),
        "personal_data_exposure_risk": _cat(
            "Low",
            "Exposure is limited to your contact number or email appearing on a scam list.",
            "जोखिम केवल आपके फ़ोन नंबर या ईमेल के स्पैम सूची में होने तक सीमित है।",
            "మీ ఫోన్ నంబర్ లేదా ఇమెయిల్ స్కామ్ జాబితాలో ఉండటం వరకే పరిమితి.",
            "Bulk scam campaigns frequently message leaked or guessed phone numbers.",
            "ठग अक्सर लीक हुए या अनुमानित नंबरों पर बल्क संदेश भेजते हैं।",
            "మోసగాళ్లు తరచూ లీక్ అయిన లేదా ఊహించిన నంబర్లకు సందేశాలు పంపుతారు.",
            "Report and block the contact; avoid confirming that your number is active.",
            "संपर्क को ब्लॉक/रिपोर्ट करें और जवाब देकर अपना नंबर सक्रिय न दिखाएं।",
            "ఆ నంబర్‌ను బ్లాక్ చేసి రిపోర్ట్ చేయండి; ప్రత్యుత్తరం ఇవ్వవద్దు.",
        ),
    },
    "clicked_link": {
        "financial_risk": _cat(
            "Low",
            "Possible indirect financial risk only if payment details were later entered.",
            "यदि बाद में भुगतान विवरण नहीं डाला गया तो प्रत्यक्ष वित्तीय जोखिम कम है।",
            "పేజీలో చెల్లింపు వివరాలు ఇవ్వకపోతే ప్రత్యక్ష ఆర్థిక ప్రమాదం తక్కువ.",
            "A webpage visit alone cannot debit UPI or bank accounts without authorization.",
            "केवल वेबसाइट खुलने से बिना अनुमति के UPI या बैंक से पैसे नहीं कट सकते।",
            "వెబ్‌పేజీ తెరిచినంత మాత్రాన మీ అనుమతి లేకుండా డబ్బు కట్ కాదు.",
            "Close the page immediately and verify you did not approve any payment prompt.",
            "पेज तुरंत बंद करें और सुनिश्चित करें कि आपने किसी भुगतान को मंजूरी नहीं दी।",
            "పేజీని వెంటనే మూసివేసి, ఏ చెల్లింపుకు ఆమోదం తెలపలేదని నిర్ధారించుకోండి.",
        ),
        "identity_theft_risk": _cat(
            "Medium",
            "Possible phishing forms on the page could seek personal or KYC details.",
            "खोले गए पेज पर नकली KYC या पहचान विवरण मांगने वाले फ़ॉर्म हो सकते हैं।",
            "ఆ పేజీలో వ్యక్తిగత లేదా KYC వివరాలు అడిగే ఫిషింగ్ ఫారాలు ఉండవచ్చు.",
            "Phishing sites often mimic banks or couriers to collect PAN/Aadhaar numbers.",
            "फ़िशिंग साइटें अक्सर PAN/आधार इकट्ठा करने के लिए बैंक या कूरियर की नकल करती हैं।",
            "ఫిషింగ్ సైట్లు PAN/ఆధార్ సేకరించడానికి బ్యాంకుల మాదిరిగా నటిస్తాయి.",
            "Do not submit any form fields on that page; leave it immediately.",
            "उस पेज पर किसी भी फ़ॉर्म में जानकारी न भरें और तुरंत बाहर निकलें।",
            "ఆ పేజీలో ఏ ఫారంలోనూ వివరాలు నింపకండి; వెంటనే బయటకు రండి.",
        ),
        "account_compromise_risk": _cat(
            "Medium",
            "Possible session-stealing redirects or lookalike login prompts.",
            "नकली लॉगिन पेज या सेशन रीडायरेक्ट का संभावित जोखिम हो सकता है।",
            "నకిలీ లాగిన్ పేజీలు లేదా సెషన్ దారి మళ్లింపుల ప్రమాదం ఉండవచ్చు.",
            "Some malicious links probe whether you are signed in or prompt fake logins.",
            "कुछ लिंक जांचते हैं कि आप लॉग-इन हैं या नहीं, या नकली लॉगिन दिखाते हैं।",
            "కొన్ని లింక్‌లు నకిలీ లాగిన్ పేజీలను చూపించే అవకాశం ఉంది.",
            "Clear browser cookies/site data for that link and check active sessions.",
            "उस लिंक के कुकीज़/साइट डेटा साफ़ करें और सक्रिय लॉगिन सत्र जांचें।",
            "ఆ లింక్ కుకీలు/సైట్ డేటా క్లియర్ చేసి యాక్టివ్ సెషన్లను తనిఖీ చేయండి.",
        ),
        "device_security_risk": _cat(
            "Medium",
            "Possible drive-by APK or file download attempt from the webpage.",
            "वेबपेज से अनजान APK या संदिग्ध फ़ाइल डाउनलोड होने का संभावित जोखिम।",
            "వెబ్‌పేజీ నుండి తెలియని APK లేదా ఫైల్ డౌన్‌లోడ్ అయ్యే అవకాశం ఉంది.",
            "Scam links frequently trigger automatic APK downloads on mobile browsers.",
            "स्कैम लिंक अक्सर मोबाइल ब्राउज़र पर अपने आप APK डाउनलोड शुरू कर देते हैं।",
            "స్కామ్ లింక్‌లు మొబైల్ బ్రౌజర్లలో APK డౌన్‌లోడ్‌ను ప్రారంభించవచ్చు.",
            "Check your Downloads folder and delete any unexpected file without opening it.",
            "अपने Downloads फ़ोल्डर की जांच करें और किसी अनजान फ़ाइल को बिना खोले हटा दें।",
            "మీ Downloads ఫోల్డర్ తనిఖీ చేసి తెలియని ఫైల్ ఉంటే తెరవకుండానే తొలగించండి.",
        ),
        "personal_data_exposure_risk": _cat(
            "Medium",
            "Clicking confirms your device/IP reached the scammer's server.",
            "लिंक पर क्लिक करने से आपका IP पता और डिवाइस जानकारी साइट को दिख सकती है।",
            "లింక్ క్లిక్ చేయడం వల్ల మీ IP చిరునామా మరియు బ్రౌజర్ వివరాలు ఆ సైట్‌కు వెళ్ళవచ్చు.",
            "Visiting a URL logs basic browser metadata and confirms an active target.",
            "URL खोलने से ब्राउज़र मेटाडेटा लॉग होता है और नंबर/लिंक सक्रिय होने की पुष्टि होती है।",
            "URL సందర్శించడం వల్ల బ్రౌజర్ మెటాడేటా నమోదు అవుతుంది.",
            "Expect follow-up spam; ignore further messages and keep browser updated.",
            "आगे आने वाले स्पैम संदेशों को अनदेखा करें और ब्राउज़र अपडेट रखें।",
            "తదుపరి వచ్చే స్పామ్ సందేశాలను పట్టించుకోకండి మరియు బ్రౌజర్‌ను అప్‌డేట్ చేయండి.",
        ),
    },
    "entered_password": {
        "financial_risk": _cat(
            "Medium",
            "Financial risk rises if the password belongs to banking, UPI email, or shopping wallets.",
            "यदि पासवर्ड बैंकिंग, ईमेल या पेमेंट वॉलेट का था तो वित्तीय जोखिम बढ़ जाता है।",
            "ఆ పాస్‌వర్డ్ బ్యాంకింగ్, ఇమెయిల్ లేదా వాలెట్ ఖాతాదైతే ఆర్థిక ప్రమాదం పెరుగుతుంది.",
            "Attackers can access saved payment methods or password-reset emails.",
            "हमलावर सेव किए गए भुगतान तरीकों या रीसेट ईमेल तक पहुँच सकते हैं।",
            "మోసగాళ్లు సేవ్ చేసిన చెల్లింపు విధానాలను లేదా రీసెట్ ఇమెయిల్‌ను చూడగలరు.",
            "Check bank/wallet accounts and contact your bank officially if banking login was entered.",
            "बैंक/वॉलेट खाते जांचें और यदि बैंकिंग पासवर्ड डाला था तो बैंक से संपर्क करें।",
            "బ్యాంక్/వాలెట్ ఖాతాలు తనిఖీ చేసి, బ్యాంకింగ్ పాస్‌వర్డ్ అయితే బ్యాంక్‌ను సంప్రదించండి.",
        ),
        "identity_theft_risk": _cat(
            "Medium",
            "Profile details inside the compromised account could be viewed.",
            "प्रभावित खाते में मौजूद आपकी प्रोफ़ाइल और पहचान जानकारी देखी जा सकती है।",
            "ఆ ఖాతాలో నిల్వ ఉన్న మీ ప్రొఫైల్ మరియు గుర్తింపు వివరాలు బహిర్గతం కావచ్చు.",
            "Email, cloud drives, or portal accounts often store PAN, Aadhaar, or address PDFs.",
            "ईमेल या क्लाउड खातों में अक्सर PAN, आधार या पते के दस्तावेज़ सेव रहते हैं।",
            "ఇమెయిల్ లేదా క్లౌడ్ ఖాతాలలో తరచూ PAN, ఆధార్ పత్రాలు నిల్వ ఉంటాయి.",
            "Secure the account immediately and check sent emails/connected apps.",
            "तुरंत खाता सुरक्षित करें और भेजे गए ईमेल व जुड़े हुए ऐप जांचें।",
            "వెంటనే ఖాతాను భద్రపరిచి, పంపిన ఇమెయిల్స్ మరియు కనెక్ట్ అయిన యాప్‌లను చూడండి.",
        ),
        "account_compromise_risk": _cat(
            "High",
            "High likelihood that attackers can test or sign into the entered account and reused accounts.",
            "दर्ज किए गए खाते और समान पासवर्ड वाले अन्य खातों में लॉगिन प्रयास होने का उच्च जोखिम।",
            "నమోదు చేసిన ఖాతా మరియు అదే పాస్‌వర్డ్ ఉన్న ఇతర ఖాతాలలో లాగిన్ జరిగే అధిక ప్రమాదం.",
            "Phishing forms capture entered passwords and attackers often test them on matching accounts.",
            "फ़िशिंग फ़ॉर्म दर्ज किया गया पासवर्ड रिकॉर्ड करते हैं और हमलावर अक्सर उसे आज़माते हैं।",
            "ఫిషింగ్ ఫారాలు నమోదు చేసిన పాస్‌వర్డ్‌ను సేకరించి లాగిన్ ప్రయత్నించవచ్చు.",
            "Change the password immediately on a clean device, sign out all sessions, and enable 2FA.",
            "सुरक्षित डिवाइस से तुरंत पासवर्ड बदलें, सभी सत्र लॉग-आउट करें और 2FA चालू करें।",
            "సురక్షిత పరికరం నుండి వెంటనే పాస్‌వర్డ్ మార్చి, అన్ని సెషన్లను లాగ్-అవుట్ చేసి 2FA ఆన్ చేయండి.",
        ),
        "device_security_risk": _cat(
            "Low",
            "Entering text in a browser form does not usually infect your device hardware/OS.",
            "ब्राउज़र फ़ॉर्म में पासवर्ड लिखने से सामान्यतः डिवाइस में वायरस नहीं आता।",
            "బ్రౌజర్ ఫారంలో పాస్‌వర్డ్ టైప్ చేయడం వల్ల సాధారణంగా పరికరానికి మాల్వేర్ రాదు.",
            "Unless an app was also downloaded, the exposure is at the account layer.",
            "जब तक कोई ऐप डाउनलोड न किया गया हो, जोखिम केवल खाते के स्तर पर रहता है।",
            "మీరు అదనంగా యాప్ డౌన్‌లోడ్ చేయకపోతే ప్రమాదం ఖాతా స్థాయిలోనే ఉంటుంది.",
            "Confirm no unknown browser extensions or downloaded APKs are present.",
            "सुनिश्चित करें कि कोई अनजान ब्राउज़र एक्सटेंशन या APK डाउनलोड नहीं हुआ है।",
            "తెలియని బ్రౌజర్ ఎక్స్‌టెన్షన్లు లేదా APK లు లేవని నిర్ధారించుకోండి.",
        ),
        "personal_data_exposure_risk": _cat(
            "High",
            "Messages, contacts, and saved documents inside the account may be accessed.",
            "खाते के अंदर मौजूद संदेश, संपर्क और दस्तावेज़ उजागर होने का उच्च जोखिम।",
            "ఖాతాలో ఉన్న సందేశాలు, కాంటాక్ట్‌లు మరియు పత్రాలు బయటపడే అధిక ప్రమాదం.",
            "Once logged in, attackers can harvest personal emails, photos, or phone numbers.",
            "लॉगिन मिलने पर हमलावर निजी ईमेल, फ़ोटो या संपर्क जानकारी निकाल सकते हैं।",
            "లాగిన్ అయిన తర్వాత మోసగాళ్లు వ్యక్తిగత ఇమెయిల్స్, ఫోటోలు లేదా వివరాలు చూడవచ్చు.",
            "Rotate passwords on all accounts that shared that password and review recovery settings.",
            "उस पासवर्ड वाले सभी खातों का पासवर्ड बदलें और रिकवरी सेटिंग्स जांचें।",
            "ఆ పాస్‌వర్డ్ వాడిన అన్ని ఖాతాల పాస్‌వర్డ్‌లను మార్చి రికవరీ సెట్టింగ్స్ తనిఖీ చేయండి.",
        ),
    },
    "shared_otp": {
        "financial_risk": _cat(
            "Critical",
            "Critical risk of immediate bank, card, or wallet debit if the OTP was financial.",
            "यदि OTP बैंक, कार्ड या वॉलेट का था तो तुरंत पैसे कटने का गंभीर जोखिम।",
            "ఆ OTP బ్యాంక్, కార్డ్ లేదా వాలెట్‌కు సంబంధించినదైతే వెంటనే డబ్బు పోయే తీవ్ర ప్రమాదం.",
            "Payment OTPs authorize transactions directly without needing further approval.",
            "भुगतान OTP बिना किसी अतिरिक्त पुष्टि के सीधे लेनदेन को मंजूरी दे देते हैं।",
            "చెల్లింపు OTP లు మరే అనుమతి లేకుండానే లావాదేవీని పూర్తి చేస్తాయి.",
            "Check bank/UPI app immediately, contact your bank via official channels, and call 1930 if debited.",
            "तुरंत बैंक/UPI ऐप जांचें, आधिकारिक नंबर से बैंक को सूचित करें और पैसे कटने पर 1930 पर कॉल करें।",
            "వెంటనే బ్యాంక్/UPI యాప్ తనిఖీ చేసి, అధికారిక ఛానెల్ ద్వారా బ్యాంక్‌కు చెప్పి, డబ్బు పోతే 1930 కు కాల్ చేయండి.",
        ),
        "identity_theft_risk": _cat(
            "Medium",
            "Possible Aadhaar/SIM/WhatsApp verification misuse depending on which OTP was shared.",
            "साझा किए गए OTP के प्रकार के आधार पर SIM, WhatsApp या KYC दुरुपयोग का संभावित जोखिम।",
            "మీరు ఇచ్చిన OTP ఆధారంగా SIM, WhatsApp లేదా KYC దుర్వినియోగ ప్రమాదం ఉండవచ్చు.",
            "Some OTPs verify SIM swaps, DigiLocker/e-KYC, or messaging account transfers.",
            "कुछ OTP सिम स्वैप, e-KYC या मैसेजिंग खाता ट्रांसफर को सत्यापित करते हैं।",
            "కొన్ని OTP లు SIM మార్పిడి, e-KYC లేదా మెసేజింగ్ ఖాతా బదిలీని నిర్ధారిస్తాయి.",
            "Check the OTP SMS text to see which service issued it and alert that provider.",
            "OTP SMS पढ़कर देखें कि वह किस सेवा का था और संबंधित प्रदाता को सतर्क करें।",
            "ఆ OTP SMS ఏ సేవ నుండి వచ్చిందో చదివి ఆ సంస్థను అప్రమత్తం చేయండి.",
        ),
        "account_compromise_risk": _cat(
            "Critical",
            "An attacker with your OTP can reset passwords or take over logins immediately.",
            "आपके OTP की मदद से ठग तुरंत पासवर्ड रीसेट या खाता हाईजैक कर सकते हैं।",
            "మీ OTP ఉన్న మోసగాడు వెంటనే పాస్‌వర్డ్ రీసెట్ లేదా ఖాతా ఆక్రమణ చేయవచ్చు.",
            "OTPs are commonly used for login verification and password recovery.",
            "OTP का उपयोग लॉगिन सत्यापन और पासवर्ड रिकवरी के लिए किया जाता है।",
            "లాగిన్ ధృవీకరణ మరియు పాస్‌వర్డ్ రికవరీకి OTP ఉపయోగించబడుతుంది.",
            "Reset passwords, log out unknown devices, and verify recovery phone/email.",
            "पासवर्ड रीसेट करें, अनजान डिवाइस लॉग-आउट करें और रिकवरी नंबर/ईमेल जांचें।",
            "పాస్‌వర్డ్ మార్చి, తెలియని పరికరాలను లాగ్-అవుట్ చేసి రికవరీ వివరాలు తనిఖీ చేయండి.",
        ),
        "device_security_risk": _cat(
            "Low",
            "Sharing an OTP verbally or by text does not install software on your phone.",
            "OTP बताने से आपके फ़ोन में कोई सॉफ्टवेयर इंस्टॉल नहीं होता।",
            "OTP చెప్పడం వల్ల మీ ఫోన్‌లో ఎలాంటి సాఫ్ట్‌వేర్ ఇన్‌స్టాల్ కాదు.",
            "The compromise risk targets accounts or payments, not local device files.",
            "यह जोखिम खातों या भुगतान को प्रभावित करता है, डिवाइस फ़ाइलों को नहीं।",
            "ఈ ప్రమాదం ఖాతాలు లేదా చెల్లింపులను లక్ష్యంగా చేసుకుంటుంది, పరికర ఫైళ్లను కాదు.",
            "Ensure no unknown app was installed during the same call/chat.",
            "सुनिश्चित करें कि उसी कॉल/चैट के दौरान कोई अनजान ऐप इंस्टॉल नहीं किया गया।",
            "అదే కాల్ లేదా చాట్ సమయంలో తెలియని యాప్ ఏదీ ఇన్‌స్టాల్ చేయలేదని నిర్ధారించుకోండి.",
        ),
        "personal_data_exposure_risk": _cat(
            "High",
            "If an account was unlocked with that OTP, stored profile and financial data are exposed.",
            "यदि उस OTP से कोई खाता खुल गया, तो उसमें मौजूद निजी व वित्तीय डेटा उजागर हो सकता है।",
            "ఆ OTP ద్వారా ఏదైనా ఖాతా తెరవబడితే, అందులోని వ్యక్తిగత మరియు ఆర్థిక డేటా బయటపడవచ్చు.",
            "Account takeovers give attackers access to statements, addresses, and contacts.",
            "खाता हाइजैक होने पर हमलावर स्टेटमेंट, पता और संपर्क देख सकते हैं।",
            "ఖాతా ఆక్రమణ జరిగితే స్టేట్‌మెంట్లు, చిరునామా మరియు కాంటాక్ట్‌లు చూడగలరు.",
            "Audit recent activity inside the affected service and report at https://cybercrime.gov.in/ if misused.",
            "प्रभावित सेवा में हालिया गतिविधि जांचें और दुरुपयोग होने पर https://cybercrime.gov.in/ पर रिपोर्ट करें।",
            "ప్రభావిత సేవలో ఇటీవలి కార్యకలాపాలను తనిఖీ చేసి దుర్వినియోగం జరిగితే https://cybercrime.gov.in/ లో నివేదించండి.",
        ),
    },
    "shared_bank_upi": {
        "financial_risk": _cat(
            "Critical",
            "Critical risk of unauthorized card charges, net-banking transfers, or UPI debits.",
            "अनधिकृत कार्ड शुल्क, नेट-बैंकिंग ट्रांसफर या UPI निकासी का गंभीर जोखिम।",
            "అనధికార కార్డ్ ఛార్జీలు, నెట్-బ్యాంకింగ్ లేదా UPI డెబిట్ జరిగే తీవ్ర ప్రమాదం.",
            "Exposed card details, PINs, or banking credentials directly enable unauthorized debits.",
            "उजागर कार्ड नंबर, PIN या बैंकिंग विवरण से सीधे अनधिकृत निकासी हो सकती है।",
            "కార్డ్ వివరాలు, PIN లేదా బ్యాంకింగ్ సమాచారం బయటపడితే నేరుగా డబ్బు కట్ అయ్యే అవకాశం ఉంది.",
            "Contact your bank immediately via official channels to block cards, reset UPI PIN, and freeze net-banking.",
            "कार्ड ब्लॉक करने, UPI PIN बदलने और नेट-बैंकिंग फ्रीज़ करने के लिए तुरंत आधिकारिक माध्यम से बैंक से संपर्क करें।",
            "కార్డులు బ్లాక్ చేసి, UPI PIN మార్చి, నెట్-బ్యాంకింగ్ నిలిపివేయడానికి వెంటనే అధికారిక ఛానెల్ ద్వారా బ్యాంక్‌ను సంప్రదించండి.",
        ),
        "identity_theft_risk": _cat(
            "High",
            "High risk if KYC IDs, bank account numbers, or PAN details were shared alongside.",
            "यदि इसके साथ KYC दस्तावेज़, खाता संख्या या PAN भी साझा हुए हैं तो उच्च जोखिम।",
            "బ్యాంక్ వివరాలతో పాటు KYC పత్రాలు లేదా PAN పంచుకున్నట్లయితే అధిక ప్రమాదం.",
            "Banking scams often bundle KYC/PAN details that can be misused for impersonation.",
            "बैंकिंग ठगी में अक्सर KYC/PAN जानकारी भी ली जाती है जिसका गलत उपयोग हो सकता है।",
            "బ్యాంకింగ్ మోసాలలో తరచూ KYC/PAN వివరాలు కూడా సేకరించి దుర్వినియోగం చేస్తారు.",
            "Notify your bank and monitor credit/account alerts; report fraud at https://cybercrime.gov.in/.",
            "बैंक को सूचित करें, खाता अलर्ट पर नज़र रखें और https://cybercrime.gov.in/ पर रिपोर्ट करें।",
            "బ్యాంక్‌కు తెలియజేసి ఖాతా అలర్ట్‌లను గమనించండి; మోసం జరిగితే https://cybercrime.gov.in/ లో ఫిర్యాదు చేయండి.",
        ),
        "account_compromise_risk": _cat(
            "High",
            "High risk to net-banking, card portal, and linked UPI accounts.",
            "नेट-बैंकिंग, कार्ड पोर्टल और लिंक किए गए UPI खातों के खतरे में पड़ने का उच्च जोखिम।",
            "నెట్-బ్యాంకింగ్, కార్డ్ పోర్టల్ మరియు లింక్ అయిన UPI ఖాతాలకు అధిక ప్రమాదం.",
            "Shared login IDs or UPI PINs allow repeat access until credentials are rotated.",
            "साझा किए गए लॉगिन या UPI PIN बदलने तक दोबारा उपयोग हो सकते हैं।",
            "పంచుకున్న లాగిన్ వివరాలు లేదా UPI PIN మార్చే వరకు మళ్లీ ఉపయోగించబడవచ్చు.",
            "Change net-banking/UPI credentials immediately and cancel unfamiliar UPI AutoPay mandates.",
            "तुरंत नेट-बैंकिंग/UPI क्रेडेंशियल बदलें और अनजान UPI AutoPay रद्द करें।",
            "వెంటనే నెట్-బ్యాంకింగ్/UPI వివరాలు మార్చి, తెలియని UPI AutoPay మాండేట్‌లను రద్దు చేయండి.",
        ),
        "device_security_risk": _cat(
            "Low",
            "Sharing financial details does not compromise your phone unless an unknown app was installed.",
            "जब तक कोई अनजान ऐप इंस्टॉल न किया गया हो, विवरण देने से फ़ोन हैक नहीं होता।",
            "తెలియని యాప్ ఇన్‌స్టాల్ చేయకపోతే కేవలం వివరాలు ఇవ్వడం వల్ల పరికరానికి మాల్వేర్ రాదు.",
            "Risk is concentrated on financial accounts rather than device software.",
            "जोखिम मुख्य रूप से वित्तीय खातों पर है, डिवाइस सॉफ्टवेयर पर नहीं।",
            "ప్రమాదం ప్రధానంగా ఆర్థిక ఖాతాలపై ఉంది, పరికర సాఫ్ట్‌వేర్‌పై కాదు.",
            "Double-check that no remote-access app was installed during the interaction.",
            "जांच लें कि बातचीत के दौरान कोई रिमोट-एक्सेस ऐप तो इंस्टॉल नहीं हुआ।",
            "సంభాషణ సమయంలో ఏ రిమోట్-యాక్సెస్ యాప్ ఇన్‌స్టాల్ కాలేదని నిర్ధారించుకోండి.",
        ),
        "personal_data_exposure_risk": _cat(
            "High",
            "Sensitive financial identifiers (account number, card, or UPI ID) may be exposed based on your report.",
            "आपकी रिपोर्ट के आधार पर संवेदनशील वित्तीय पहचान जानकारी (खाता संख्या, कार्ड या UPI ID) उजागर होने का उच्च जोखिम।",
            "మీ నివేదిక ఆధారంగా సున్నితమైన ఆర్థిక వివరాలు (ఖాతా నంబర్, కార్డ్ లేదా UPI ID) బయటపడే అధిక ప్రమాదం.",
            "Scammers may try to target you again using details shared during the interaction.",
            "ठग बातचीत में साझा की गई जानकारी का हवाला देकर दोबारा संपर्क कर सकते हैं।",
            "సంభాషణలో పంచుకున్న వివరాలను ఉపయోగించి మోసగాళ్లు మళ్లీ సంప్రదించవచ్చు.",
            "Ignore follow-up calls claiming to be bank fraud teams asking for OTPs; call 1930 if loss occurs.",
            "OTP मांगने वाली नकली बैंक कॉल से बचें; नुकसान होने पर तुरंत 1930 पर कॉल करें।",
            "OTP అడిగే నకిలీ బ్యాంక్ కాల్స్‌ను నమ్మవద్దు; నష్టం జరిగితే 1930 కు కాల్ చేయండి.",
        ),
    },
    "transferred_money": {
        "financial_risk": _cat(
            "Critical",
            "Financial loss reported by the user; rapid reporting is critical to limit onward movement. Scam Shield AI cannot independently verify transactions or losses.",
            "उपयोगकर्ता द्वारा वित्तीय नुकसान रिपोर्ट किया गया है; आगे ट्रांसफर रोकने के लिए तुरंत रिपोर्टिंग अत्यंत आवश्यक है। Scam Shield AI लेनदेन या नुकसान की स्वतंत्र पुष्टि नहीं कर सकता।",
            "వినియోగదారు ఆర్థిక నష్టాన్ని నివేదించారు; తదుపరి బదిలీని ఆపడానికి వెంటనే ఫిర్యాదు చేయడం అత్యవసరం. Scam Shield AI లావాదేవీలు లేదా నష్టాలను స్వతంత్రంగా ధృవీకరించలేదు.",
            "Reported transfers can move quickly through recipient accounts; Scam Shield AI cannot verify bank transfers and recovery cannot be guaranteed.",
            "रिपोर्ट किए गए ट्रांसफर तेजी से अन्य खातों में भेजे जा सकते हैं; Scam Shield AI बैंक लेनदेन की पुष्टि नहीं कर सकता और पैसे वापस मिलने की गारंटी नहीं होती।",
            "నివేదించబడిన బదిలీలు వేగంగా ఇతర ఖాతాలకు వెళ్లవచ్చు; Scam Shield AI బ్యాంక్ లావాదేవీలను ధృవీకరించలేదు మరియు రికవరీకి హామీ ఇవ్వలేము.",
            "Call 1930 immediately, report at https://cybercrime.gov.in/ with UTR/transaction ID, and notify your bank officially.",
            "तुरंत 1930 पर कॉल करें, UTR/लेनदेन ID के साथ https://cybercrime.gov.in/ पर रिपोर्ट करें और बैंक को सूचित करें।",
            "వెంటనే 1930 కు కాల్ చేసి, UTR/లావాదేవీ ID తో https://cybercrime.gov.in/ లో ఫిర్యాదు చేసి మీ బ్యాంక్‌కు తెలియజేయండి.",
        ),
        "identity_theft_risk": _cat(
            "Medium",
            "Moderate risk if you also shared PAN/Aadhaar or selfie details during the payment flow.",
            "यदि भुगतान के साथ PAN/आधार या सेल्फी साझा की गई थी तो मध्यम जोखिम।",
            "చెల్లింపు సమయంలో PAN/ఆధార్ లేదా సెల్ఫీ కూడా ఇచ్చి ఉంటే మధ్యస్థ ప్రమాదం.",
            "Some task/loan/prize scams collect ID photos alongside initial transfers.",
            "कुछ लोन या इनाम ठगी पैसों के साथ पहचान फोटो भी मांगती हैं।",
            "కొన్ని లోన్ లేదా బహుమతి మోసాలు డబ్బుతో పాటు గుర్తింపు పత్రాలు కూడా అడుగుతాయి.",
            "Review what documents you sent and keep screenshots for your cybercrime complaint.",
            "जांचें कि आपने कौन-से दस्तावेज़ भेजे थे और शिकायत के लिए स्क्रीनशॉट सुरक्षित रखें।",
            "మీరు ఏ పత్రాలు పంపారో చూసి ఫిర్యాదు కోసం స్క్రీన్‌షాట్‌లను భద్రపరచండి.",
        ),
        "account_compromise_risk": _cat(
            "Medium",
            "Possible risk if you followed links or entered PIN/passwords during the transfer.",
            "यदि ट्रांसफर के दौरान लिंक खोला या पासवर्ड डाला था तो खाते को संभावित जोखिम।",
            "బదిలీ సమయంలో లింక్ తెరిచినా లేదా పాస్‌వర్డ్ నమోదు చేసినా ఖాతాకు ప్రమాదం ఉండవచ్చు.",
            "Direct UPI transfers expose your UPI handle/name; linked credential theft is separate.",
            "सीधे UPI ट्रांसफर से नाम/UPI ID दिखती है; पासवर्ड जोखिम तभी होगा जब आपने लॉगिन डाला हो।",
            "నేరుగా UPI బదిలీలో మీ UPI ID/పేరు కనిపిస్తుంది; లాగిన్ వివరాలు ఇస్తేనే ఖాతాకు ప్రమాదం.",
            "Verify no unauthorized AutoPay mandates remain active and rotate credentials if any were entered.",
            "सुनिश्चित करें कि कोई अनजान AutoPay चालू न हो और यदि कोई पासवर्ड डाला था तो उसे बदलें।",
            "తెలియని AutoPay మాండేట్‌లు లేవని నిర్ధారించుకుని, అవసరమైతే పాస్‌వర్డ్‌లు మార్చండి.",
        ),
        "device_security_risk": _cat(
            "Low",
            "Low device risk unless the scammer also persuaded you to install an app.",
            "जब तक ठग ने कोई ऐप इंस्टॉल न कराया हो, डिवाइस सुरक्षा जोखिम कम है।",
            "మోసగాడు ఏ యాప్ ఇన్‌స్టాల్ చేయించకపోతే పరికర భద్రతా ప్రమాదం తక్కువ.",
            "Sending a payment from your own official UPI/bank app does not infect your phone.",
            "अपने आधिकारिक UPI/बैंक ऐप से भुगतान करने से फ़ोन में वायरस नहीं आता।",
            "మీ అధికారిక UPI/బ్యాంక్ యాప్ నుండి చెల్లించడం వల్ల ఫోన్‌కు మాల్వేర్ రాదు.",
            "Check installed apps only if you followed links or downloaded files from the scammer.",
            "यदि आपने ठग के दिए लिंक से कोई फ़ाइल डाउनलोड की थी, तभी इंस्टॉल किए गए ऐप जांचें।",
            "మోసగాడు పంపిన లింక్ నుండి ఫైల్ డౌన్‌లోడ్ చేసి ఉంటేనే ఇన్‌స్టాల్ చేసిన యాప్‌లు చూడండి.",
        ),
        "personal_data_exposure_risk": _cat(
            "Medium",
            "Your name, phone number, or UPI ID used in the transaction are visible to the recipient.",
            "लेनदेन में प्रयुक्त आपका नाम, फ़ोन नंबर या UPI ID प्राप्तकर्ता को दिखता है।",
            "లావాదేవీలో ఉపయోగించిన మీ పేరు, ఫోన్ నంబర్ లేదా UPI ID గ్రహీతకు కనిపిస్తుంది.",
            "Scammers often re-contact victims posing as 'recovery agents' demanding extra fees.",
            "ठग अक्सर 'पैसे वापस दिलाने वाले एजेंट' बनकर दोबारा पैसे मांगने के लिए संपर्क करते हैं।",
            "మోసగాళ్లు తరచూ 'డబ్బు వెనక్కి ఇప్పించే ఏజెంట్లు'గా మళ్లీ సంప్రదిస్తారు.",
            "Block the scammer, never pay 'recovery fees', and retain UTR/chat evidence for police.",
            "ठग को ब्लॉक करें, 'रिकवरी फीस' कभी न दें और UTR व चैट साक्ष्य संभालें।",
            "మోసగాడిని బ్లాక్ చేసి, 'రికవరీ ఫీజు' కట్టకండి మరియు UTR/చాట్ ఆధారాలు భద్రపరచండి.",
        ),
    },
    "downloaded_app": {
        "financial_risk": _cat(
            "High",
            "High financial risk because malicious APKs or remote-access tools can intercept banking OTPs.",
            "उच्च वित्तीय जोखिम क्योंकि संदिग्ध APK या रिमोट-एक्सेस ऐप बैंकिंग OTP पढ़ सकते हैं।",
            "హానికర APK లేదా రిమోట్-యాక్సెస్ యాప్‌లు బ్యాంకింగ్ OTP లను చదవగలవు కాబట్టి అధిక ఆర్థిక ప్రమాదం.",
            "Screen-sharing or SMS-reading permissions allow attackers to observe or hijack sessions.",
            "स्क्रीन-शेयरिंग या SMS अनुमति से हमलावर आपके लेनदेन और OTP देख सकते हैं।",
            "స్క్రీన్-షేరింగ్ లేదా SMS అనుమతులు మోసగాళ్లకు మీ OTP లు మరియు బ్యాంకింగ్ చూపిస్తాయి.",
            "Disconnect internet immediately, remove the app, and check bank/UPI balances from a separate clean device.",
            "तुरंत इंटरनेट बंद करें, ऐप हटाएं और दूसरे सुरक्षित डिवाइस से बैंक/UPI बैलेंस जांचें।",
            "వెంటనే ఇంటర్నెట్ ఆపి, యాప్ తీసివేసి, వేరే సురక్షిత పరికరం నుండి బ్యాంక్/UPI బ్యాలెన్స్ తనిఖీ చేయండి.",
        ),
        "identity_theft_risk": _cat(
            "High",
            "High risk if the app accessed gallery photos, SMS, or stored ID documents.",
            "यदि ऐप को फ़ोटो, SMS या दस्तावेज़ों की अनुमति मिली थी तो पहचान चोरी का उच्च जोखिम।",
            "యాప్‌కు ఫోటోలు, SMS లేదా పత్రాల యాక్సెస్ దొరికితే గుర్తింపు దొంగతనం జరిగే అధిక ప్రమాదం.",
            "Malicious APKs frequently request broad storage, contacts, and SMS permissions.",
            "संदिग्ध APK अक्सर स्टोरेज, संपर्क और SMS की पूरी अनुमति मांगते हैं।",
            "హానికర APK లు తరచూ స్టోరేజ్, కాంటాక్ట్‌లు మరియు SMS అనుమతులు కోరతాయి.",
            "Revoke all permissions, uninstall the app, and monitor for unfamiliar KYC/loan alerts.",
            "सभी अनुमतियाँ हटाएं, ऐप अनइंस्टॉल करें और अनजान लोन/KYC अलर्ट पर नज़र रखें।",
            "అన్ని అనుమతులను తొలగించి యాప్ అన్‌ఇన్‌స్టాల్ చేయండి; తెలియని KYC/లోన్ అలర్ట్‌లను గమనించండి.",
        ),
        "account_compromise_risk": _cat(
            "High",
            "High risk that logged-in apps or SMS OTPs were observed while the app was active.",
            "ऐप सक्रिय रहते समय लॉग-इन खातों या SMS OTP के उजागर होने का उच्च जोखिम।",
            "ఆ యాప్ యాక్టివ్‌గా ఉన్నప్పుడు లాగిన్ అయిన ఖాతాలు లేదా SMS OTP లు బహిర్గతమయ్యే అధిక ప్రమాదం.",
            "Accessibility or notification-listener permissions can capture 2FA codes and keystrokes.",
            "Accessibility या नोटिफिकेशन अनुमति से 2FA कोड और टाइप की गई जानकारी पढ़ी जा सकती है।",
            "Accessibility లేదా నోటిఫికేషన్ అనుమతులు 2FA కోడ్‌లను మరియు టైపింగ్‌ను చదవగలవు.",
            "From a clean device, rotate passwords on email, banking, and social accounts and sign out sessions.",
            "किसी सुरक्षित डिवाइस से ईमेल, बैंकिंग व सोशल खातों के पासवर्ड बदलें और सभी सत्र लॉग-आउट करें।",
            "సురక్షిత పరికరం నుండి ఇమెయిల్, బ్యాంకింగ్ మరియు సోషల్ ఖాతాల పాస్‌వర్డ్‌లు మార్చి సెషన్లు లాగ్-అవుట్ చేయండి.",
        ),
        "device_security_risk": _cat(
            "Critical",
            "Critical risk to device integrity from unverified APK or remote-control software.",
            "असत्यापित APK या रिमोट-कंट्रोल सॉफ्टवेयर से डिवाइस सुरक्षा को गंभीर जोखिम।",
            "ధృవీకరించని APK లేదా రిమోట్-కంట్రోల్ యాప్ వల్ల పరికర భద్రతకు తీవ్ర ప్రమాదం.",
            "Side-loaded apps bypass app-store checks and can persist with admin privileges.",
            "बाहर से इंस्टॉल किए गए APK ऐप-स्टोर जांच से बचते हैं और एडमिन अधिकार ले सकते हैं।",
            "బయటి నుండి ఇన్‌స్టాల్ చేసిన APK లు యాప్-స్టోర్ తనిఖీలను దాటి అడ్మిన్ హక్కులు తీసుకోవచ్చు.",
            "Enable Airplane Mode, revoke Device Admin/Accessibility, uninstall the app, and run Play Protect/reset if needed.",
            "Airplane Mode चालू करें, Device Admin/Accessibility हटाएं, ऐप अनइंस्टॉल करें और आवश्यकता होने पर फ़ैक्टरी रीसेट करें।",
            "Airplane Mode ఆన్ చేసి, Device Admin/Accessibility తొలగించి యాప్ తీసివేయండి; అవసరమైతే ఫ్యాక్టరీ రీసెట్ చేయండి.",
        ),
        "personal_data_exposure_risk": _cat(
            "Critical",
            "Contacts, SMS messages, files, and screen contents may be exposed to the app.",
            "ऐप के माध्यम से संपर्क, SMS, फ़ाइलें और स्क्रीन की जानकारी उजागर होने का गंभीर जोखिम।",
            "యాప్ ద్వారా కాంటాక్ట్‌లు, SMS, ఫైళ్లు మరియు స్క్రీన్ వివరాలు బయటపడే తీవ్ర ప్రమాదం.",
            "Fraudulent APKs often exfiltrate contact lists to target friends and family too.",
            "ठगी वाले APK अक्सर आपके संपर्कों की सूची भी निकाल लेते हैं।",
            "మోసపూరిత APK లు తరచూ మీ కాంటాక్ట్ జాబితాను కూడా సేకరిస్తాయి.",
            "Warn close contacts if suspicious messages are sent in your name and call 1930 if financial fraud occurs.",
            "यदि आपके नाम से संदिग्ध संदेश जाएं तो परिचितों को सतर्क करें और वित्तीय ठगी होने पर 1930 पर कॉल करें।",
            "మీ పేరుతో అనుమానాస్పద సందేశాలు వెళితే సన్నిహితులను హెచ్చరించండి; ఆర్థిక మోసం జరిగితే 1930 కు కాల్ చేయండి.",
        ),
    },
    "not_sure": {
        "financial_risk": _cat(
            "Medium",
            "Possible financial risk until you verify your bank and UPI statements.",
            "जब तक आप अपने बैंक और UPI स्टेटमेंट की जांच न कर लें, संभावित वित्तीय जोखिम बना रहता है।",
            "మీ బ్యాంక్ మరియు UPI స్టేట్‌మెంట్లు తనిఖీ చేసే వరకు సాధ్యమైన ఆర్థిక ప్రమాదం ఉంటుంది.",
            "Without knowing if OTPs, PINs, or payments occurred, recent debits must be checked.",
            "यह स्पष्ट न होने पर कि OTP/PIN या भुगतान हुआ या नहीं, हालिया कटौती जांचना ज़रूरी है।",
            "OTP, PIN లేదా చెల్లింపు జరిగిందో లేదో స్పష్టంగా లేనందున ఇటీవలి లావాదేవీలు తనిఖీ చేయాలి.",
            "Open your official bank/UPI app to verify balances and AutoPay mandates; call 1930 if money is missing.",
            "आधिकारिक बैंक/UPI ऐप में बैलेंस और AutoPay जांचें; पैसे कम दिखें तो तुरंत 1930 पर कॉल करें।",
            "అధికారిక బ్యాంక్/UPI యాప్‌లో బ్యాలెన్స్, AutoPay తనిఖీ చేసి, డబ్బు తగ్గితే వెంటనే 1930 కు కాల్ చేయండి.",
        ),
        "identity_theft_risk": _cat(
            "Medium",
            "Possible exposure if you submitted KYC, PAN, or Aadhaar details.",
            "यदि आपने KYC, PAN या आधार विवरण भेजे थे तो संभावित पहचान जोखिम।",
            "మీరు KYC, PAN లేదా ఆధార్ వివరాలు పంపి ఉంటే సాధ్యమైన గుర్తింపు ప్రమాదం.",
            "Scam interactions often disguise credential or document collection as routine checks.",
            "ठग अक्सर सामान्य जांच के बहाने दस्तावेज़ या जानकारी मांग लेते हैं।",
            "మోసగాళ్లు సాధారణ తనిఖీ పేరుతో పత్రాలను సేకరిస్తుంటారు.",
            "Review your recent chats/browser history to confirm no ID photos were sent.",
            "अपनी हालिया चैट और ब्राउज़र हिस्ट्री देखकर पुष्टि करें कि कोई ID फ़ोटो नहीं भेजी गई।",
            "ఇటీవలి చాట్‌లు మరియు బ్రౌజర్ హిస్టరీని చూసి గుర్తింపు ఫోటోలు పంపలేదని నిర్ధారించుకోండి.",
        ),
        "account_compromise_risk": _cat(
            "Medium",
            "Possible account risk if any login or verification code was shared.",
            "यदि कोई लॉगिन या सत्यापन कोड साझा हुआ था तो खाते को संभावित जोखिम।",
            "ఏదైనా లాగిన్ లేదా ధృవీకరణ కోడ్ పంచుకున్నట్లయితే ఖాతాకు ప్రమాదం ఉండవచ్చు.",
            "Uncertain interactions may involve fake login pages or accidental OTP forwarding.",
            "अनिश्चित घटना में नकली लॉगिन पेज या गलती से OTP साझा होना शामिल हो सकता है।",
            "అనిశ్చిత సంఘటనలో నకిలీ లాగిన్ లేదా పొరపాటున OTP పంపడం ఉండవచ్చు.",
            "Check recent login alerts and change passwords on any account you suspect.",
            "हालिया लॉगिन अलर्ट जांचें और संदेह होने पर संबंधित खाते का पासवर्ड बदलें।",
            "ఇటీవలి లాగిన్ అలర్ట్‌లను తనిఖీ చేసి, అనుమానం ఉన్న ఖాతాల పాస్‌వర్డ్ మార్చండి.",
        ),
        "device_security_risk": _cat(
            "Medium",
            "Possible device risk if any link triggered a file or app download.",
            "यदि किसी लिंक से कोई फ़ाइल या ऐप डाउनलोड हुआ हो तो संभावित डिवाइस जोखिम।",
            "ఏదైనా లింక్ ద్వారా ఫైల్ లేదా యాప్ డౌన్‌లోడ్ అయి ఉంటే పరికరానికి ప్రమాదం ఉండవచ్చు.",
            "Users sometimes tap 'Install' or 'Allow' quickly without noticing an APK download.",
            "कई बार अनजाने में किसी पॉप-अप पर क्लिक करके संदिग्ध ऐप डाउनलोड हो जाता है।",
            "కొన్నిసార్లు తెలియకుండానే పాప్-అప్‌పై నొక్కి అనుమానాస్పద యాప్ డౌన్‌లోడ్ అవుతుంది.",
            "Inspect recently installed apps and Downloads folder; remove anything unfamiliar.",
            "हाल ही में इंस्टॉल ऐप और Downloads फ़ोल्डर जांचें; कोई भी अनजान चीज़ हटा दें।",
            "ఇటీవల ఇన్‌స్టాల్ అయిన యాప్‌లు మరియు Downloads ఫోల్డర్ తనిఖీ చేసి తెలియని వాటిని తొలగించండి.",
        ),
        "personal_data_exposure_risk": _cat(
            "Medium",
            "Contact details and whatever information was exchanged may be exposed.",
            "संपर्क जानकारी और बातचीत में साझा किए गए विवरण उजागर होने का संभावित जोखिम।",
            "కాంటాక్ట్ వివరాలు మరియు సంభాషణలో పంచుకున్న సమాచారం బయటపడే అవకాశం ఉంది.",
            "Even partial interactions confirm active phone numbers and interests to scammers.",
            "आंशिक बातचीत से भी ठगों को सक्रिय नंबर और जानकारी मिल जाती है।",
            "పాక్షిక సంభాషణ కూడా మోసగాళ్లకు మీ నంబర్ యాక్టివ్‌గా ఉందని తెలుపుతుంది.",
            "Block the sender, preserve screenshots as evidence, and monitor accounts closely.",
            "प्रेषक को ब्लॉक करें, सबूत के लिए स्क्रीनशॉट रखें और खातों पर नज़र रखें।",
            "పంపినవారిని బ్లాక్ చేసి, సాక్ష్యంగా స్క్రీన్‌షాట్‌లు ఉంచుకుని ఖాతాలను గమనించండి.",
        ),
    },
}

_CATEGORY_NAMES: dict[str, dict[str, str]] = {
    "en": {
        "financial_risk": "financial risk",
        "identity_theft_risk": "identity theft risk",
        "account_compromise_risk": "account compromise risk",
        "device_security_risk": "device security risk",
        "personal_data_exposure_risk": "personal data exposure risk",
    },
    "hi": {
        "financial_risk": "वित्तीय जोखिम",
        "identity_theft_risk": "पहचान चोरी जोखिम",
        "account_compromise_risk": "खाता हाइजैक जोखिम",
        "device_security_risk": "डिवाइस सुरक्षा जोखिम",
        "personal_data_exposure_risk": "निजी डेटा उजागर जोखिम",
    },
    "te": {
        "financial_risk": "ఆర్థిక ప్రమాదం",
        "identity_theft_risk": "గుర్తింపు దొంగతనం ప్రమాదం",
        "account_compromise_risk": "ఖాతా ఆక్రమణ ప్రమాదం",
        "device_security_risk": "పరికర భద్రతా ప్రమాదం",
        "personal_data_exposure_risk": "వ్యక్తిగత డేటా బహిర్గత ప్రమాదం",
    },
}

_SUMMARY_AREA_NAMES: dict[str, dict[str, str]] = {
    "en": {
        "financial_risk": "FINANCIAL",
        "identity_theft_risk": "IDENTITY THEFT",
        "account_compromise_risk": "ACCOUNT COMPROMISE",
        "device_security_risk": "DEVICE SECURITY",
        "personal_data_exposure_risk": "PERSONAL DATA",
    },
    "hi": {
        "financial_risk": "वित्तीय",
        "identity_theft_risk": "पहचान चोरी",
        "account_compromise_risk": "खाता सुरक्षा",
        "device_security_risk": "डिवाइस सुरक्षा",
        "personal_data_exposure_risk": "निजी डेटा",
    },
    "te": {
        "financial_risk": "ఆర్థిక",
        "identity_theft_risk": "గుర్తింపు దొంగతనం",
        "account_compromise_risk": "ఖాతా భద్రత",
        "device_security_risk": "పరికర భద్రత",
        "personal_data_exposure_risk": "వ్యక్తిగత డేటా",
    },
}

_LEVEL_DISPLAY: dict[str, dict[str, str]] = {
    "en": {"Low": "Low", "Medium": "Medium", "High": "High", "Critical": "Critical"},
    "hi": {
        "Low": "कम (Low)",
        "Medium": "मध्यम (Medium)",
        "High": "उच्च (High)",
        "Critical": "गंभीर (Critical)",
    },
    "te": {
        "Low": "తక్కువ (Low)",
        "Medium": "మధ్యస్థం (Medium)",
        "High": "అధికం (High)",
        "Critical": "తీవ్రం (Critical)",
    },
}


def _join_names(names: list[str], lang: str) -> str:
    if len(names) == 1:
        return names[0]
    conj = {"en": "and", "hi": "और", "te": "మరియు"}[lang]
    return f"{', '.join(names[:-1])} {conj} {names[-1]}"


def _compute_overall_impact(categories: list[dict]) -> str:
    levels = [cat["level"] for cat in categories]
    return max(levels, key=lambda lvl: RISK_LEVEL_ORDER[lvl])


def _build_overall_explanation(
    overall_level: str,
    categories: list[dict],
    lang: str,
) -> str:
    top_names = [
        _CATEGORY_NAMES[lang][cat["category"]]
        for cat in categories
        if cat["level"] == overall_level
    ]
    secondary_high = [
        _CATEGORY_NAMES[lang][cat["category"]]
        for cat in categories
        if overall_level == "Critical" and cat["level"] == "High"
    ]
    overall_text = _LEVEL_DISPLAY[lang][overall_level]
    high_text = _LEVEL_DISPLAY[lang]["High"]
    joined_top = _join_names(top_names, lang)

    if len(top_names) == len(categories):
        if lang == "hi":
            return f"कुल प्रभाव {overall_text} है क्योंकि सभी पाँच जोखिम श्रेणियाँ {overall_text} हैं।"
        if lang == "te":
            return f"మొత్తం ప్రభావం {overall_text} గా ఉంది ఎందుకంటే ఐదు ప్రమాద విభాగాలూ {overall_text} స్థాయిలో ఉన్నాయి."
        return f"Overall impact is {overall_text} because all five risk categories are {overall_text}."

    if len(top_names) == 1 and not secondary_high:
        if lang == "hi":
            return f"कुल प्रभाव {overall_text} है क्योंकि {joined_top} {overall_text} है।"
        if lang == "te":
            return f"మొత్తం ప్రభావం {overall_text} గా ఉంది ఎందుకంటే {joined_top} {overall_text} స్థాయిలో ఉంది."
        return f"Overall impact is {overall_text} because the {joined_top} is {overall_text}."

    if secondary_high:
        joined_high = _join_names(secondary_high, lang)
        if lang == "hi":
            return (
                f"कुल प्रभाव {overall_text} है क्योंकि {joined_top} {overall_text} है, "
                f"और {joined_high} {high_text} स्तर पर हैं।"
            )
        if lang == "te":
            return (
                f"మొత్తం ప్రభావం {overall_text} గా ఉంది ఎందుకంటే {joined_top} {overall_text} స్థాయిలో ఉంది, "
                f"మరియు {joined_high} {high_text} స్థాయిలో ఉన్నాయి."
            )
        verb = "is" if len(top_names) == 1 else "are"
        high_verb = "is" if len(secondary_high) == 1 else "are"
        return (
            f"Overall impact is {overall_text} because {joined_top} {verb} {overall_text} "
            f"and {joined_high} {high_verb} {high_text}."
        )

    if lang == "hi":
        return f"कुल प्रभाव {overall_text} है क्योंकि {joined_top} {overall_text} स्तर पर हैं।"
    if lang == "te":
        return f"మొత్తం ప్రభావం {overall_text} గా ఉంది ఎందుకంటే {joined_top} {overall_text} స్థాయిలో ఉన్నాయి."
    return f"Overall impact is {overall_text} because {joined_top} are {overall_text}."


def _build_risk_summary_label(
    overall_level: str,
    categories: list[dict],
    lang: str,
) -> str:
    top_areas = [
        _SUMMARY_AREA_NAMES[lang][cat["category"]]
        for cat in categories
        if cat["level"] == overall_level
    ]
    if len(top_areas) == len(categories):
        if overall_level == "Low":
            return {
                "en": "LOW POSSIBLE RISK — NO COMPROMISE CONFIRMED",
                "hi": "कम संभावित जोखिम — किसी नुकसान की पुष्टि नहीं",
                "te": "తక్కువ సాధ్యమైన ప్రమాదం — ఖాతా రాజీ నిర్ధారించబడలేదు",
            }[lang]
        return {
            "en": "MEDIUM POSSIBLE RISK — VERIFY ACCOUNTS & DEVICE",
            "hi": "मध्यम संभावित जोखिम — खाते और डिवाइस की जांच करें",
            "te": "మధ్యస్థ సాధ్యమైన ప్రమాదం — ఖాతాలు & పరికరం తనిఖీ చేయండి",
        }[lang]

    areas_text = _join_names(top_areas, lang).upper() if lang == "en" else _join_names(top_areas, lang)
    if lang == "hi":
        return f"{_LEVEL_DISPLAY['hi'][overall_level]} — {areas_text}"
    if lang == "te":
        return f"{_LEVEL_DISPLAY['te'][overall_level]} — {areas_text}"
    return f"{overall_level.upper()} RISK — {areas_text}"

_ESTIMATE_DISCLAIMERS: dict[str, str] = {
    "en": (
        "Informational Estimate Only: This rule-based impact assessment estimates possible "
        "risks from your selected scenario and is NOT a forensic device or bank investigation. "
        "It cannot verify transactions or losses independently, confirm whether an account was hacked, "
        "or guarantee money recovery. Never enter real OTPs, passwords, UPI PINs, or card details anywhere on this site."
    ),
    "hi": (
        "केवल सूचनात्मक अनुमान: यह नियम-आधारित मूल्यांकन आपके चयन के आधार पर संभावित जोखिम बताता है "
        "और यह कोई फ़ॉरेंसिक या बैंक जांच नहीं है। यह लेनदेन या नुकसान की स्वतंत्र पुष्टि नहीं कर सकता, "
        "न ही खाता हैक होने की पुष्टि या पैसे वापस मिलने की गारंटी देता है। कभी भी इस साइट पर असली OTP, पासवर्ड, UPI PIN या कार्ड नंबर दर्ज न करें।"
    ),
    "te": (
        "కేవలం సమాచార అంచనా మాత్రమే: ఈ నియమ-ఆధారిత అంచనా మీ ఎంపిక ఆధారంగా సాధ్యమైన ప్రమాదాలను "
        "సూచిస్తుంది మరియు ఇది ఫోరెన్సిక్ లేదా బ్యాంక్ దర్యాప్తు కాదు. ఇది లావాదేవీలు లేదా నష్టాలను స్వతంత్రంగా "
        "ధృవీకరించలేదు మరియు డబ్బు తిరిగి వస్తుందని హామీ ఇవ్వదు. ఈ సైట్‌లో ఎప్పుడూ అసలైన OTP, పాస్‌వర్డ్‌లు, UPI PIN లేదా కార్డ్ వివరాలు నమోదు చేయవద్దు."
    ),
}


def assess_scam_impact(incident: str, language: str = "en") -> dict:
    """Return rule-based five-category impact assessment and recovery actions."""
    if not isinstance(incident, str) or incident.strip() not in VALID_INCIDENTS:
        raise ValueError(
            "Invalid incident selection. Choose one of the supported incident types."
        )

    incident_key = incident.strip()
    lang = normalize_language(language)

    emergency = get_emergency_guidance(incident_key, language=lang)
    matrix = _IMPACT_MATRIX[incident_key]

    categories = []
    for cat_key in _CATEGORY_ORDER:
        entry = matrix[cat_key]
        categories.append(
            {
                "category": cat_key,
                "level": entry["level"],
                "explanation": entry["explanation"][lang],
                "why_applies": entry["why_applies"][lang],
                "protective_action": entry["protective_action"][lang],
            }
        )

    overall_level = _compute_overall_impact(categories)
    overall_explanation = _build_overall_explanation(overall_level, categories, lang)
    risk_summary_label = _build_risk_summary_label(overall_level, categories, lang)

    return {
        "incident": incident_key,
        "language": lang,
        "overall_impact_level": overall_level,
        "overall_explanation": overall_explanation,
        "risk_summary_label": risk_summary_label,
        "compromise_status": emergency["compromise_status"],
        "categories": categories,
        "recovery_actions": emergency["checklist"],
        "emergency_contacts": emergency["emergency_contacts"],
        "assessment_disclaimer": _ESTIMATE_DISCLAIMERS[lang],
    }
