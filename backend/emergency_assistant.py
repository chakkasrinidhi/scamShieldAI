"""Rule-based Emergency Response Assistant for scam incidents."""

from __future__ import annotations

from safety_guidance import get_emergency_contacts, normalize_language

VALID_INCIDENTS = (
    "received_message",
    "clicked_link",
    "entered_password",
    "shared_otp",
    "shared_bank_upi",
    "transferred_money",
    "downloaded_app",
    "not_sure",
)

_DISCLAIMERS: dict[str, str] = {
    "en": (
        "This rule-based checklist provides general recovery steps only. "
        "It cannot secure your accounts automatically or guarantee money recovery. "
        "Never enter real OTPs, passwords, UPI PINs, or card details anywhere on this site."
    ),
    "hi": (
        "यह नियम-आधारित चेकलिस्ट केवल सामान्य सुरक्षा और रिकवरी कदम बताती है। "
        "यह आपके खाते को स्वचालित रूप से सुरक्षित नहीं कर सकती और न ही पैसे वापस मिलने की गारंटी देती है। "
        "इस वेबसाइट पर कभी भी अपना असली OTP, पासवर्ड, UPI PIN या कार्ड विवरण दर्ज न करें।"
    ),
    "te": (
        "ఈ నియమ-ఆధారిత చెక్‌లిస్ట్ కేవలం సాధారణ రికవరీ దశలను మాత్రమే అందిస్తుంది. "
        "ఇది మీ ఖాతాలను స్వయంచాలకంగా సురక్షితం చేయదు మరియు డబ్బు తప్పక తిరిగి వస్తుందని హామీ ఇవ్వదు. "
        "ఈ సైట్‌లో ఎప్పుడూ అసలైన OTP, పాస్‌వర్డ్‌లు, UPI PIN లేదా కార్డ్ వివరాలను నమోదు చేయవద్దు."
    ),
}


def _step(step_id: str, category: str, text_en: str, text_hi: str, text_te: str) -> dict:
    return {
        "id": step_id,
        "category": category,
        "text": {"en": text_en, "hi": text_hi, "te": text_te},
    }


_INCIDENT_RULES: dict[str, dict] = {
    "received_message": {
        "urgency": "LOW",
        "compromise_status": {
            "en": "Possible exposure only — no compromise confirmed",
            "hi": "केवल संभावित जोखिम — किसी नुकसान की पुष्टि नहीं",
            "te": "సాధ్యమైన ప్రమాదం మాత్రమే — ఖాతా రాజీ నిర్ధారించబడలేదు",
        },
        "impact": {
            "en": (
                "Simply receiving a suspicious SMS, email, or WhatsApp message does not "
                "compromise your account or device by itself, as long as you did not click "
                "links, reply with sensitive details, or install any app."
            ),
            "hi": (
                "केवल संदिग्ध SMS, ईमेल या WhatsApp संदेश मिलने से आपका खाता या डिवाइस "
                "हैक्ड नहीं होता, बशर्ते आपने किसी लिंक पर क्लिक न किया हो, जानकारी न भेजी हो "
                "और कोई ऐप इंस्टॉल न किया हो।"
            ),
            "te": (
                "కేవలం అనుమానాస్పద SMS, ఇమెయిల్ లేదా WhatsApp సందేశం రావడం వల్ల మాత్రమే "
                "మీ ఖాతా లేదా పరికరం ప్రమాదంలో పడదు—మీరు లింక్ క్లిక్ చేయకపోతే, వివరాలు ఇవ్వకపోతే "
                "మరియు యాప్ ఇన్‌స్టాల్ చేయకపోతే సురక్షితమే."
            ),
        },
        "checklist": [
            _step(
                "rm-1",
                "immediate",
                "Do not reply to the sender, click any links, or call phone numbers inside the message.",
                "प्रेषक को जवाब न दें, किसी लिंक पर क्लिक न करें और संदेश में दिए नंबर पर कॉल न करें।",
                "పంపినవారికి ప్రత్యుత్తరం ఇవ్వవద్దు, లింక్‌లపై క్లిక్ చేయవద్దు మరియు సందేశంలోని నంబర్లకు కాల్ చేయవద్దు.",
            ),
            _step(
                "rm-2",
                "account",
                "If the message claims to be from your bank or delivery company, verify independently in their official app.",
                "यदि संदेश बैंक या कूरियर कंपनी का होने का दावा करता है, तो उनके आधिकारिक ऐप में स्वतंत्र रूप से जांचें।",
                "సందేశం బ్యాంక్ లేదా కొరియర్ నుండి వచ్చినట్లు చెబితే, వారి అధికారిక యాప్‌లో స్వతంత్రంగా సరిచూసుకోండి.",
            ),
            _step(
                "rm-3",
                "reporting",
                "Block and report the sender number inside your messaging app, and optionally report suspicious fraud attempts at https://cybercrime.gov.in/.",
                "मैसेजिंग ऐप में प्रेषक को ब्लॉक व रिपोर्ट करें, और चाहें तो https://cybercrime.gov.in/ पर संदिग्ध प्रयास की रिपोर्ट करें।",
                "మెసేజింగ్ యాప్‌లో పంపినవారిని బ్లాక్ చేసి రిపోర్ట్ చేయండి, మరియు అవసరమైతే https://cybercrime.gov.in/ లో నివేదించండి.",
            ),
            _step(
                "rm-4",
                "followup",
                "Delete the suspicious message after taking a screenshot if you want to report it.",
                "यदि रिपोर्ट करनी हो तो स्क्रीनशॉट लेकर संदिग्ध संदेश को डिलीट कर दें।",
                "ఫిర్యాదు చేయాలనుకుంటే స్క్రీన్‌షాట్ తీసుకున్న తర్వాత ఆ అనుమానాస్పద సందేశాన్ని తొలగించండి.",
            ),
        ],
    },
    "clicked_link": {
        "urgency": "MEDIUM",
        "compromise_status": {
            "en": "Possible risk — check whether credentials were entered or files downloaded",
            "hi": "संभावित जोखिम — जांचें कि कहीं जानकारी दर्ज या फ़ाइल डाउनलोड तो नहीं हुई",
            "te": "సాధ్యమైన ప్రమాదం — వివరాలు నమోదు చేశారా లేదా ఫైల్ డౌన్‌లోడ్ అయిందా తనిఖీ చేయండి",
        },
        "impact": {
            "en": (
                "Opening a suspicious link does not automatically mean your bank account is "
                "compromised, but the page may attempt phishing, silent file downloads, or "
                "session tracking. Risk rises sharply if you typed credentials or downloaded an APK."
            ),
            "hi": (
                "संदिग्ध लिंक खोलने भर से बैंक खाता तुरंत हैक नहीं हो जाता, लेकिन वह पेज "
                "फ़िशिंग फॉर्म दिखा सकता है या अनजान फ़ाइल डाउनलोड करा सकता है। यदि आपने जानकारी "
                "दर्ज की या ऐप डाउनलोड किया है तो जोखिम काफी बढ़ जाता है।"
            ),
            "te": (
                "అనుమానాస్పద లింక్ తెరిచినంత మాత్రాన మీ బ్యాంక్ ఖాతా వెంటనే హ్యాక్ అయినట్లు కాదు, "
                "కానీ ఆ పేజీ ఫిషింగ్ లేదా అనవసర ఫైల్ డౌన్‌లోడ్‌కు ప్రయత్నించవచ్చు. మీరు వివరాలు "
                "నమోదు చేసినా లేదా APK డౌన్‌లోడ్ చేసినా ప్రమాదం ఎక్కువగా ఉంటుంది."
            ),
        },
        "checklist": [
            _step(
                "cl-1",
                "immediate",
                "Close the browser tab immediately without tapping anything else or reopening the link.",
                "उस लिंक को दोबारा खोले या कहीं और क्लिक किए बिना तुरंत ब्राउज़र टैब बंद कर दें।",
                "మరోసారి క్లిక్ చేయకుండా లేదా లింక్ తెరవకుండా వెంటనే బ్రౌజర్ ట్యాబ్‌ను మూసివేయండి.",
            ),
            _step(
                "cl-2",
                "immediate",
                "Check your browser Downloads folder to ensure no APK, EXE, or unknown file was saved.",
                "अपने ब्राउज़र के Downloads फ़ोल्डर की जांच करें कि कोई APK, EXE या अनजान फ़ाइल डाउनलोड तो नहीं हुई।",
                "మీ బ్రౌజర్ Downloads ఫోల్డర్‌లో APK, EXE లేదా తెలియని ఫైల్ ఏదీ డౌన్‌లోడ్ కాలేదని నిర్ధారించుకోండి.",
            ),
            _step(
                "cl-3",
                "account",
                "Clear site data/cookies for that webpage and review recent logins on any account you keep signed in.",
                "उस वेबसाइट के कुकीज़ और साइट डेटा साफ़ करें और लॉग-इन खातों की हालिया गतिविधि जांचें।",
                "ఆ వెబ్‌సైట్ కుకీలు మరియు సైట్ డేటాను క్లియర్ చేసి, సైన్-ఇన్ చేసిన ఖాతాల ఇటీవలి లాగిన్‌లను తనిఖీ చేయండి.",
            ),
            _step(
                "cl-4",
                "banking",
                "If you entered any password or payment details on that page, treat it as exposed and change passwords / alert your bank immediately.",
                "यदि आपने उस पेज पर कोई पासवर्ड या भुगतान जानकारी दर्ज की है, तो तुरंत पासवर्ड बदलें और बैंक को सूचित करें।",
                "ఆ పేజీలో మీరు పాస్‌వర్డ్ లేదా చెల్లింపు వివరాలు నమోదు చేసి ఉంటే, వెంటనే పాస్‌వర్డ్ మార్చి బ్యాంక్‌కు తెలియజేయండి.",
            ),
            _step(
                "cl-5",
                "followup",
                "Keep device OS/browser updated and monitor bank SMS alerts over the next few days.",
                "अपने डिवाइस और ब्राउज़र को अपडेट रखें और अगले कुछ दिनों तक बैंक SMS अलर्ट पर नज़र रखें।",
                "మీ పరికరం మరియు బ్రౌజర్‌ను అప్‌డేట్ చేసి, రాబోయే కొద్ది రోజులు బ్యాంక్ SMS అలర్ట్‌లను గమనించండి.",
            ),
        ],
    },
    "entered_password": {
        "urgency": "HIGH",
        "compromise_status": {
            "en": "High risk of account compromise — assume the entered password is exposed",
            "hi": "खाता खतरे में होने का उच्च जोखिम — मान लें कि दर्ज किया गया पासवर्ड उजागर हो गया है",
            "te": "ఖాతా రాజీ పడే అధిక ప్రమాదం — నమోదు చేసిన పాస్‌వర్డ్ బహిర్గతమైందని భావించండి",
        },
        "impact": {
            "en": (
                "If you typed your password on a suspicious page, attackers can test it on "
                "your email, banking, social media, or UPI-linked accounts—especially if you "
                "reuse the same password across services."
            ),
            "hi": (
                "यदि आपने किसी संदिग्ध पेज पर अपना पासवर्ड डाला है, तो हमलावर उसका उपयोग "
                "आपके ईमेल, बैंकिंग, सोशल मीडिया या अन्य खातों में लॉगिन करने के लिए कर सकते हैं—विशेषकर "
                "यदि आपने वही पासवर्ड कई जगह इस्तेमाल किया है।"
            ),
            "te": (
                "మీరు అనుమానాస్పద పేజీలో పాస్‌వర్డ్ నమోదు చేసినట్లయితే, మోసగాళ్లు దానితో మీ "
                "ఇమెయిల్, బ్యాంకింగ్, సోషల్ మీడియా లేదా ఇతర ఖాతాలలో లాగిన్ చేయడానికి ప్రయత్నించవచ్చు—"
                "ముఖ్యంగా అదే పాస్‌వర్డ్‌ను ఇతర చోట్ల కూడా వాడితే ప్రమాదం ఎక్కువ."
            ),
        },
        "checklist": [
            _step(
                "ep-1",
                "immediate",
                "Change the compromised password immediately using a trusted official app or website on a clean device.",
                "किसी सुरक्षित डिवाइस पर आधिकारिक ऐप या वेबसाइट खोलकर तुरंत वह पासवर्ड बदलें।",
                "సురక్షితమైన పరికరంలో అధికారిక యాప్ లేదా వెబ్‌సైట్ ద్వారా వెంటనే ఆ పాస్‌వర్డ్‌ను మార్చండి.",
            ),
            _step(
                "ep-2",
                "account",
                "Change passwords on every other account (especially email and banking) that used the same or a similar password.",
                "उन सभी अन्य खातों (विशेषकर ईमेल और बैंकिंग) का पासवर्ड बदलें जहाँ वही या मिलता-जुलता पासवर्ड था।",
                "అదే లేదా అలాంటి పాస్‌వర్డ్ వాడిన ఇతర ఖాతాలన్నింటి (ముఖ్యంగా ఇమెయిల్, బ్యాంకింగ్) పాస్‌వర్డ్‌లను మార్చండి.",
            ),
            _step(
                "ep-3",
                "account",
                "Sign out all active sessions/devices in account security settings and enable Two-Factor Authentication (2FA).",
                "खाते की सुरक्षा सेटिंग्स से सभी सक्रिय सत्र लॉग-आउट करें और 2-फैक्टर प्रमाणीकरण (2FA) चालू करें।",
                "ఖాతా భద్రతా సెట్టింగ్స్‌లో అన్ని యాక్టివ్ సెషన్లను లాగ్-అవుట్ చేసి 2FA ని ఎనేబుల్ చేయండి.",
            ),
            _step(
                "ep-4",
                "banking",
                "If it was a banking or net-banking password, contact your bank through official channels to lock/reset credentials.",
                "यदि यह बैंकिंग या नेट-बैंकिंग पासवर्ड था, तो आधिकारिक माध्यम से बैंक से संपर्क कर लॉगिन लॉक या रीसेट कराएं।",
                "అది బ్యాంకింగ్ లేదా నెట్-బ్యాంకింగ్ పాస్‌వర్డ్ అయితే, అధికారిక మార్గాల్లో బ్యాంక్‌ను సంప్రదించి లాగిన్ లాక్/రీసెట్ చేయండి.",
            ),
            _step(
                "ep-5",
                "followup",
                "Check email forwarding rules and recovery phone/email settings for unauthorized changes.",
                "जांचें कि किसी ने आपके ईमेल में अनजान फॉरवर्डिंग नियम या रिकवरी नंबर तो नहीं जोड़ा।",
                "మీ ఇమెయిల్ ఫార్వార్డింగ్ నియమాలు లేదా రికవరీ ఫోన్/ఇమెయిల్ మార్చబడ్డాయో లేదో తనిఖీ చేయండి.",
            ),
        ],
    },
    "shared_otp": {
        "urgency": "CRITICAL",
        "compromise_status": {
            "en": "High risk of unauthorized transaction or account takeover",
            "hi": "अनधिकृत लेनदेन या खाता हाइजैक होने का गंभीर जोखिम",
            "te": "అనధికార లావాదేవీ లేదా ఖాతా ఆక్రమణ జరిగే తీవ్ర ప్రమాదం",
        },
        "impact": {
            "en": (
                "An OTP is used to authorize payments, card charges, SIM/WhatsApp logins, or "
                "account resets. Sharing an OTP may allow an attacker to complete an action "
                "immediately—check your bank and account activity without delay."
            ),
            "hi": (
                "OTP का उपयोग भुगतान, कार्ड चार्ज, लॉगिन या पासवर्ड रीसेट की अनुमति देने के लिए "
                "होता है। OTP साझा करने से ठग तुरंत लेनदेन या खाता हाइजैक कर सकते हैं—तुरंत अपने "
                "बैंक और खाते की जांच करें।"
            ),
            "te": (
                "చెల్లింపులు, కార్డ్ ఛార్జీలు, లాగిన్ లేదా ఖాతా రీసెట్‌లను అనుమతించడానికి OTP "
                "ఉపయోగించబడుతుంది. OTP పంచుకోవడం వల్ల మోసగాళ్లు వెంటనే లావాదేవీ పూర్తి చేయవచ్చు—"
                "ఆలస్యం చేయకుండా మీ బ్యాంక్ మరియు ఖాతాను తనిఖీ చేయండి."
            ),
        },
        "checklist": [
            _step(
                "so-1",
                "immediate",
                "Read the OTP SMS carefully to identify which bank, card, wallet, or app issued it.",
                "OTP वाले SMS को ध्यान से पढ़ें ताकि पता चले कि वह किस बैंक, कार्ड, वॉलेट या ऐप का था।",
                "ఆ OTP ఏ బ్యాంక్, కార్డ్, వాలెట్ లేదా యాప్ నుండి వచ్చిందో తెలుసుకోవడానికి SMS ను జాగ్రత్తగా చదవండి.",
            ),
            _step(
                "so-2",
                "banking",
                "Open your official bank/UPI app immediately to check for any unauthorized debit or pending mandate.",
                "तुरंत अपना आधिकारिक बैंक या UPI ऐप खोलकर जांचें कि कोई अनधिकृत कटौती तो नहीं हुई।",
                "వెంటనే మీ అధికారిక బ్యాంక్ లేదా UPI యాప్ తెరిచి అనధికార డెబిట్ ఏదైనా జరిగిందో లేదో చూడండి.",
            ),
            _step(
                "so-3",
                "banking",
                "Contact your bank through official channels right away to block cards, freeze net-banking/UPI, and dispute any unauthorized charge.",
                "कार्ड ब्लॉक करने, नेट-बैंकिंग/UPI फ्रीज़ करने और अनधिकृत लेनदेन की शिकायत के लिए तुरंत आधिकारिक नंबर से बैंक को कॉल करें।",
                "కార్డ్ బ్లాక్ చేయడానికి, నెట్-బ్యాంకింగ్/UPI నిలిపివేయడానికి మరియు ఫిర్యాదు చేయడానికి వెంటనే అధికారిక ఛానెల్ ద్వారా బ్యాంక్‌ను సంప్రదించండి.",
            ),
            _step(
                "so-4",
                "reporting",
                "If money was deducted or you suspect financial fraud, call 1930 immediately and report at https://cybercrime.gov.in/.",
                "यदि पैसे कटे हैं या वित्तीय धोखाधड़ी की आशंका है, तो तुरंत 1930 पर कॉल करें और https://cybercrime.gov.in/ पर रिपोर्ट करें।",
                "డబ్బు కట్ అయినా లేదా ఆర్థిక మోసం జరిగిందని అనిపించినా వెంటనే 1930 కు కాల్ చేసి https://cybercrime.gov.in/ లో నివేదించండి.",
            ),
            _step(
                "so-5",
                "account",
                "If the OTP was for email, social media, or messaging login, change your password and enable 2FA immediately.",
                "यदि OTP ईमेल, सोशल मीडिया या मैसेजिंग ऐप के लॉगिन के लिए था, तो तुरंत पासवर्ड बदलें और 2FA चालू करें।",
                "ఆ OTP ఇమెయిల్, సోషల్ మీడియా లేదా మెసేజింగ్ లాగిన్ కోసం అయితే వెంటనే పాస్‌వర్డ్ మార్చి 2FA ఎనేబుల్ చేయండి.",
            ),
        ],
    },
    "shared_bank_upi": {
        "urgency": "CRITICAL",
        "compromise_status": {
            "en": "User-reported banking/UPI disclosure — urgent bank verification required (Scam Shield AI cannot independently verify accounts)",
            "hi": "उपयोगकर्ता द्वारा रिपोर्ट की गई बैंकिंग/UPI जानकारी साझा — तुरंत बैंक से पुष्टि आवश्यक (Scam Shield AI खातों की स्वतंत्र पुष्टि नहीं कर सकता)",
            "te": "వినియోగదారు నివేదించిన బ్యాంకింగ్/UPI వివరాలు — వెంటనే బ్యాంక్ ధృవీకరణ అవసరం (Scam Shield AI ఖాతాలను స్వతంత్రంగా ధృవీకరించలేదు)",
        },
        "impact": {
            "en": (
                "If you shared card numbers, CVV, PIN, net-banking passwords, or authorized a "
                "UPI collect/mandate, unauthorized debits can occur even if money has not left "
                "your account yet. Quick action with your bank can help block further misuse, though "
                "recovery of already-debited funds is never guaranteed."
            ),
            "hi": (
                "यदि आपने कार्ड नंबर, CVV, PIN, नेट-बैंकिंग पासवर्ड साझा किया है या UPI अनुरोध "
                "मंज़ूर किया है, तो पैसे अभी न कटने पर भी अनधिकृत निकासी हो सकती है। बैंक से तुरंत "
                "संपर्क करने से आगे का नुकसान रोका जा सकता है, हालांकि कट चुके पैसे वापस मिलने की गारंटी नहीं होती।"
            ),
            "te": (
                "మీరు కార్డ్ నంబర్లు, CVV, PIN, నెట్-బ్యాంకింగ్ పాస్‌వర్డ్‌లు పంచుకున్నా లేదా UPI "
                "రిక్వెస్ట్ ఆమోదించినా, ఇంకా డబ్బు కట్ కాకపోయినా అనధికార డెబిట్ జరగవచ్చు. వెంటనే "
                "బ్యాంక్‌ను సంప్రదిస్తే తదుపరి నష్టాన్ని ఆపవచ్చు, కానీ పోయిన డబ్బు తప్పక తిరిగి వస్తుందని హామీ ఇవ్వలేము."
            ),
        },
        "checklist": [
            _step(
                "sb-1",
                "immediate",
                "Contact your bank immediately using the official customer care number on your card/passbook, official app, or branch.",
                "अपने कार्ड/पासबुक पर दिए आधिकारिक नंबर, आधिकारिक ऐप या शाखा के माध्यम से तुरंत बैंक से संपर्क करें।",
                "మీ కార్డ్/పాస్‌బుక్‌పై ఉన్న అధికారిక నంబర్, అధికారిక యాప్ లేదా బ్రాంచ్ ద్వారా వెంటనే మీ బ్యాంక్‌ను సంప్రదించండి.",
            ),
            _step(
                "sb-2",
                "banking",
                "Request temporary blocking/replacement of exposed debit/credit cards, reset UPI PIN, and disable international/online limits or freeze net-banking.",
                "उजागर डेबिट/क्रेडिट कार्ड ब्लॉक कराएं, UPI PIN रीसेट करें और ऑनलाइन/इंटरनेशनल सीमा बंद या नेट-बैंकिंग फ्रीज़ कराएं।",
                "బహిర్గతమైన డెబిట్/క్రెడిట్ కార్డులను బ్లాక్ చేయించి, UPI PIN మార్చి, ఆన్‌లైన్ పరిమితులు లేదా నెట్-బ్యాంకింగ్ నిలిపివేయండి.",
            ),
            _step(
                "sb-3",
                "banking",
                "Check for and cancel any unfamiliar UPI AutoPay mandates or standing instructions in your official UPI/bank app.",
                "आधिकारिक UPI या बैंक ऐप में किसी भी अनजान UPI AutoPay या स्थायी निर्देश की जांच कर उसे रद्द करें।",
                "అధికారిక UPI లేదా బ్యాంక్ యాప్‌లో తెలియని UPI AutoPay మాండేట్‌లు ఉంటే వెంటనే రద్దు చేయండి.",
            ),
            _step(
                "sb-4",
                "reporting",
                "If any unauthorized transaction occurred, call 1930 immediately and submit details at https://cybercrime.gov.in/.",
                "यदि कोई अनधिकृत लेनदेन हुआ है, तो तुरंत 1930 पर कॉल करें और https://cybercrime.gov.in/ पर रिपोर्ट दर्ज करें।",
                "అనధికార లావాదేవీ జరిగితే వెంటనే 1930 కు కాల్ చేసి https://cybercrime.gov.in/ లో వివరాలతో ఫిర్యాదు చేయండి.",
            ),
            _step(
                "sb-5",
                "followup",
                "Save bank complaint/ticket numbers and review account statements regularly for the next 30 days.",
                "बैंक की शिकायत/टिकट संख्या संभालकर रखें और अगले 30 दिनों तक खाते का स्टेटमेंट नियमित रूप से जांचें।",
                "బ్యాంక్ ఫిర్యాదు/టికెట్ నంబర్‌లను భద్రపరుచుకుని, రాబోయే 30 రోజులు ఖాతా స్టేట్‌మెంట్‌ను గమనించండి.",
            ),
        ],
    },
    "transferred_money": {
        "urgency": "CRITICAL",
        "compromise_status": {
            "en": "User-reported financial transfer — time-critical reporting required (Scam Shield AI cannot independently verify transactions or losses)",
            "hi": "उपयोगकर्ता द्वारा रिपोर्ट किया गया वित्तीय लेनदेन — तुरंत रिपोर्ट करना आवश्यक (Scam Shield AI लेनदेन या नुकसान की स्वतंत्र पुष्टि नहीं कर सकता)",
            "te": "వినియోగదారు నివేదించిన ఆర్థిక బదిలీ — తక్షణమే ఫిర్యాదు చేయడం అవసరం (Scam Shield AI లావాదేవీలు లేదా నష్టాలను స్వతంత్రంగా ధృవీకరించలేదు)",
        },
        "impact": {
            "en": (
                "Based on the financial transfer you reported, acting within the first few minutes "
                "or hours gives authorities and banks the best chance to flag or freeze recipient "
                "accounts. Scam Shield AI cannot independently verify transactions or losses, "
                "and full recovery cannot be guaranteed."
            ),
            "hi": (
                "आपके द्वारा रिपोर्ट किए गए वित्तीय ट्रांसफर के आधार पर, पहले कुछ मिनटों या घंटों में "
                "शिकायत करने से बैंक और साइबर पुलिस को प्राप्तकर्ता खाता फ्रीज़ करने का बेहतर अवसर "
                "मिलता है। Scam Shield AI लेनदेन या नुकसान की स्वतंत्र पुष्टि नहीं कर सकता, और पूरी "
                "राशि वापस मिलने की गारंटी नहीं होती।"
            ),
            "te": (
                "మీరు నివేదించిన ఆర్థిక బదిలీ ఆధారంగా, మొదటి కొన్ని నిమిషాలు లేదా గంటల్లో ఫిర్యాదు "
                "చేయడం వల్ల బ్యాంక్ మరియు సైబర్ అధికారులు గ్రహీత ఖాతాను ఫ్రీజ్ చేసే అవకాశం పెరుగుతుంది. "
                "Scam Shield AI లావాదేవీలు లేదా నష్టాలను స్వతంత్రంగా ధృవీకరించలేదు మరియు పూర్తి రికవరీకి "
                "హామీ ఇవ్వలేము."
            ),
        },
        "checklist": [
            _step(
                "tm-1",
                "immediate",
                "Call India's Cybercrime Helpline 1930 immediately—early reporting helps authorities attempt to freeze the money trail.",
                "भारत की साइबर क्राइम हेल्पलाइन 1930 पर तुरंत कॉल करें—जल्दी रिपोर्ट करने से धनराशि फ्रीज़ करने की कोशिश में मदद मिलती है।",
                "భారత సైబర్ క్రైమ్ హెల్ప్‌లైన్ 1930 కు వెంటనే కాల్ చేయండి—త్వరగా ఫిర్యాదు చేయడం వల్ల నగదు బదిలీని నిలిపే అవకాశం పెరుగుతుంది.",
            ),
            _step(
                "tm-2",
                "reporting",
                "File a formal complaint at https://cybercrime.gov.in/ with transaction ID/UTR, date/time, amount, and screenshots.",
                "https://cybercrime.gov.in/ पर लेनदेन ID/UTR, तिथि/समय, राशि और स्क्रीनशॉट के साथ औपचारिक शिकायत दर्ज करें।",
                "లావాదేవీ ID/UTR, తేదీ/సమయం, మొత్తం మరియు స్క్రీన్‌షాట్‌లతో https://cybercrime.gov.in/ లో అధికారిక ఫిర్యాదు నమోదు చేయండి.",
            ),
            _step(
                "tm-3",
                "banking",
                "Contact your bank immediately via official channels to log a fraud dispute and block compromised cards/UPI/net-banking if needed.",
                "धोखाधड़ी विवाद दर्ज कराने और आवश्यकता होने पर कार्ड/UPI/नेट-बैंकिंग ब्लॉक कराने के लिए तुरंत आधिकारिक माध्यम से बैंक से संपर्क करें।",
                "మోసం ఫిర్యాదు నమోదు చేయడానికి మరియు అవసరమైతే కార్డ్/UPI/నెట్-బ్యాంకింగ్ బ్లాక్ చేయడానికి వెంటనే అధికారిక ఛానెల్ ద్వారా బ్యాంక్‌ను సంప్రదించండి.",
            ),
            _step(
                "tm-4",
                "immediate",
                "Stop all contact with the scammer and do not pay any extra 'refund fee' or 'tax' to recover lost money.",
                "ठग से संपर्क तुरंत बंद करें और पैसे वापस पाने के नाम पर कोई अतिरिक्त 'फीस' या 'टैक्स' न भेजें।",
                "మోసగాడితో అన్ని సంప్రదింపులు ఆపండి మరియు పోయిన డబ్బు తిరిగి పొందడానికి మరే 'ఫీజు' లేదా 'పన్ను' చెల్లించవద్దు.",
            ),
            _step(
                "tm-5",
                "followup",
                "Preserve all chat logs, call records, bank statements, and acknowledgment numbers for police/bank follow-up.",
                "पुलिस और बैंक फॉलो-अप के लिए सभी चैट, कॉल रिकॉर्ड, बैंक स्टेटमेंट और शिकायत संख्या सुरक्षित रखें।",
                "పోలీసు మరియు బ్యాంక్ విచారణ కోసం అన్ని చాట్‌లు, కాల్ రికార్డులు, బ్యాంక్ స్టేట్‌మెంట్లు మరియు ఫిర్యాదు నంబర్లను భద్రపరచండి.",
            ),
        ],
    },
    "downloaded_app": {
        "urgency": "HIGH",
        "compromise_status": {
            "en": "High device risk — malicious APK or remote-access tools may read screen/SMS",
            "hi": "डिवाइस को उच्च जोखिम — संदिग्ध APK या रिमोट-एक्सेस ऐप स्क्रीन/SMS पढ़ सकते हैं",
            "te": "పరికరానికి అధిక ప్రమాదం — హానికర APK లేదా రిమోట్-యాక్సెస్ యాప్‌లు స్క్రీన్/SMS చూడవచ్చు",
        },
        "impact": {
            "en": (
                "Unknown APK files or remote-access apps (such as screen-sharing tools) can "
                "let attackers view OTPs, watch banking sessions, or perform actions on your "
                "phone. Disconnect network access before banking or changing passwords on that device."
            ),
            "hi": (
                "अनजान APK फ़ाइलें या रिमोट-एक्सेस/स्क्रीन-शेयरिंग ऐप हमलावरों को आपके OTP देखने, "
                "बैंकिंग सत्र देखने या फ़ोन नियंत्रित करने दे सकते हैं। डिवाइस साफ़ होने तक उस पर बैंकिंग न करें।"
            ),
            "te": (
                "తెలియని APK ఫైల్‌లు లేదా రిమోట్-యాక్సెస్/స్క్రీన్-షేరింగ్ యాప్‌లు మోసగాళ్లకు మీ "
                "OTP లు, బ్యాంకింగ్ స్క్రీన్‌లు చూడటానికి లేదా ఫోన్‌ను నియంత్రించడానికి వీలు కల్పిస్తాయి. "
                "పరికరం శుభ్రం చేసే వరకు దానిలో బ్యాంకింగ్ చేయవద్దు."
            ),
        },
        "checklist": [
            _step(
                "da-1",
                "immediate",
                "Turn off Wi-Fi and mobile data (or enable Airplane Mode) immediately to cut off any active remote session.",
                "किसी भी सक्रिय रिमोट सत्र को रोकने के लिए तुरंत Wi-Fi और मोबाइल डेटा बंद करें (या Airplane Mode चालू करें)।",
                "ఏదైనా రిమోట్ సెషన్ నడుస్తుంటే నిలిపివేయడానికి వెంటనే Wi-Fi మరియు మొబైల్ డేటా ఆఫ్ చేయండి (లేదా Airplane Mode ఆన్ చేయండి).",
            ),
            _step(
                "da-2",
                "immediate",
                "Uninstall the suspicious app/APK and revoke Accessibility, Device Admin, and SMS/Notification permissions in Settings.",
                "संदिग्ध ऐप/APK को अनइंस्टॉल करें और Settings में Accessibility, Device Admin तथा SMS अनुमतियाँ हटाएं।",
                "అనుమానాస్పద యాప్/APK ను అన్‌ఇన్‌స్టాల్ చేసి Settings లో Accessibility, Device Admin మరియు SMS అనుమతులను తొలగించండి.",
            ),
            _step(
                "da-3",
                "account",
                "From a separate clean device, change banking, email, and UPI-linked passwords you used while the app was installed.",
                "किसी दूसरे सुरक्षित डिवाइस से उन बैंकिंग, ईमेल और UPI से जुड़े खातों के पासवर्ड बदलें जिनका उपयोग ऐप रहते समय किया गया था।",
                "ఆ యాప్ ఉన్న సమయంలో ఉపయోగించిన బ్యాంకింగ్, ఇమెయిల్ మరియు UPI ఖాతాల పాస్‌వర్డ్‌లను మరొక సురక్షిత పరికరం నుండి మార్చండి.",
            ),
            _step(
                "da-4",
                "banking",
                "Verify bank/UPI balances on a clean device and contact your bank via official channels if any suspicious activity appears.",
                "किसी सुरक्षित डिवाइस पर बैंक/UPI बैलेंस जांचें और संदिग्ध गतिविधि दिखने पर आधिकारिक माध्यम से बैंक को सूचित करें।",
                "సురక్షిత పరికరంలో బ్యాంక్/UPI బ్యాలెన్స్ తనిఖీ చేసి, అనుమానాస్పద లావాదేవీ ఉంటే అధికారిక ఛానెల్ ద్వారా బ్యాంక్‌కు తెలియజేయండి.",
            ),
            _step(
                "da-5",
                "followup",
                "Run Google Play Protect / trusted antivirus scan; if the app cannot be removed, back up essential files and factory reset the device.",
                "Google Play Protect या विश्वसनीय स्कैन चलाएं; यदि ऐप न हटे तो ज़रूरी डेटा बैकअप लेकर फ़ैक्टरी रीसेट करें।",
                "Google Play Protect లేదా నమ్మకమైన స్కాన్ చేయండి; యాప్ తొలగించబడకపోతే ముఖ్యమైన ఫైళ్లను బ్యాకప్ తీసుకుని ఫ్యాక్టరీ రీసెట్ చేయండి.",
            ),
        ],
    },
    "not_sure": {
        "urgency": "MEDIUM",
        "compromise_status": {
            "en": "Uncertain exposure — verify recent account, device, and bank activity safely",
            "hi": "अनिश्चित जोखिम — अपने खाते, डिवाइस और बैंक गतिविधि की सुरक्षित रूप से जांच करें",
            "te": "అనిశ్చిత ప్రమాదం — మీ ఖాతా, పరికరం మరియు బ్యాంక్ కార్యకలాపాలను సురక్షితంగా తనిఖీ చేయండి",
        },
        "impact": {
            "en": (
                "Because it is unclear whether only a link was clicked or credentials/payments "
                "were shared, start by checking your bank statements, SMS alerts, and installed "
                "apps so you can escalate immediately if anything looks wrong."
            ),
            "hi": (
                "चूंकि यह स्पष्ट नहीं है कि केवल लिंक खुला था या कोई जानकारी/भुगतान भी साझा हुआ, "
                "पहले अपने बैंक स्टेटमेंट, SMS अलर्ट और इंस्टॉल किए गए ऐप जांचें ताकि गड़बड़ी दिखने "
                "पर तुरंत कदम उठाया जा सके।"
            ),
            "te": (
                "కేవలం లింక్ మాత్రమే తెరిచారా లేక వివరాలు/డబ్బు ఏమైనా పంచుకున్నారా స్పష్టంగా "
                "లేనందున, ముందుగా మీ బ్యాంక్ స్టేట్‌మెంట్లు, SMS అలర్ట్‌లు మరియు ఇన్‌స్టాల్ చేసిన యాప్‌లను "
                "తనిఖీ చేసి తేడా కనిపిస్తే వెంటనే చర్య తీసుకోండి."
            ),
        },
        "checklist": [
            _step(
                "ns-1",
                "immediate",
                "Pause all communication with the suspected scammer and do not click links or share any codes.",
                "संदिग्ध व्यक्ति से बातचीत तुरंत रोकें और कोई लिंक न खोलें या कोई कोड साझा न करें।",
                "అనుమానిత వ్యక్తితో సంభాషణ వెంటనే ఆపి, మరే లింక్ క్లిక్ చేయవద్దు లేదా కోడ్‌లు పంచుకోవద్దు.",
            ),
            _step(
                "ns-2",
                "banking",
                "Open your official bank and UPI apps to inspect recent transactions, pending collect requests, and AutoPay mandates.",
                "आधिकारिक बैंक और UPI ऐप खोलकर हालिया लेनदेन, पेंडिंग कलेक्ट रिक्वेस्ट और AutoPay की जांच करें।",
                "అధికారిక బ్యాంక్ మరియు UPI యాప్‌లను తెరిచి ఇటీవలి లావాదేవీలు, పెండింగ్ రిక్వెస్ట్‌లు మరియు AutoPay ను తనిఖీ చేయండి.",
            ),
            _step(
                "ns-3",
                "account",
                "Check your phone's recently installed apps and browser Downloads for anything unfamiliar, and change any password you suspect was entered.",
                "फ़ोन में हाल ही में इंस्टॉल ऐप और Downloads जांचें, और संदेह होने पर संबंधित पासवर्ड बदल दें।",
                "ఫోన్‌లో ఇటీవల ఇన్‌స్టాల్ అయిన యాప్‌లు, Downloads చూసి, నమోదు చేసి ఉండవచ్చని అనుమానించే పాస్‌వర్డ్‌లను మార్చండి.",
            ),
            _step(
                "ns-4",
                "reporting",
                "If money is missing or credentials were exposed, contact your bank via official channels, call 1930, and report at https://cybercrime.gov.in/.",
                "यदि पैसे कम दिखें या जानकारी उजागर हुई हो, तो आधिकारिक माध्यम से बैंक से संपर्क करें, 1930 पर कॉल करें और https://cybercrime.gov.in/ पर रिपोर्ट करें।",
                "డబ్బు తగ్గినట్లు కనిపించినా లేదా వివరాలు బయటపడినా అధికారిక ఛానెల్ ద్వారా బ్యాంక్‌ను సంప్రదించి, 1930 కు కాల్ చేసి https://cybercrime.gov.in/ లో ఫిర్యాదు చేయండి.",
            ),
            _step(
                "ns-5",
                "followup",
                "Keep all screenshots and SMS alerts as evidence in case you need to file a report.",
                "रिपोर्ट करने की आवश्यकता पड़ने पर सबूत के तौर पर सभी स्क्रीनशॉट और SMS अलर्ट संभालकर रखें।",
                "అవసరమైతే ఫిర్యాదు చేయడానికి సాక్ష్యంగా అన్ని స్క్రీన్‌షాట్‌లు మరియు SMS అలర్ట్‌లను భద్రపరచండి.",
            ),
        ],
    },
}


def get_emergency_guidance(incident: str, language: str = "en") -> dict:
    """Return rule-based emergency recovery guidance for a validated incident."""
    if not isinstance(incident, str) or incident.strip() not in _INCIDENT_RULES:
        raise ValueError(
            "Invalid incident selection. Choose one of the supported incident types."
        )

    incident_key = incident.strip()
    lang = normalize_language(language)
    rule = _INCIDENT_RULES[incident_key]

    checklist = [
        {
            "id": item["id"],
            "category": item["category"],
            "text": item["text"][lang],
        }
        for item in rule["checklist"]
    ]

    return {
        "incident": incident_key,
        "language": lang,
        "urgency_level": rule["urgency"],
        "compromise_status": rule["compromise_status"][lang],
        "impact_explanation": rule["impact"][lang],
        "checklist": checklist,
        "emergency_contacts": get_emergency_contacts(lang),
        "safety_disclaimer": _DISCLAIMERS[lang],
    }


VALID_HELP_NEEDS = (
    "secure_bank_account",
    "block_card",
    "report_financial_fraud",
    "recover_hacked_account",
    "remove_suspicious_app",
    "secure_phone",
    "report_scam",
    "immediate_safety_guidance",
)


def _help_step(
    step_id: str,
    priority: str,
    title_en: str,
    title_hi: str,
    title_te: str,
    detail_en: str,
    detail_hi: str,
    detail_te: str,
) -> dict:
    return {
        "id": step_id,
        "priority": priority,
        "title": {"en": title_en, "hi": title_hi, "te": title_te},
        "detail": {"en": detail_en, "hi": detail_hi, "te": detail_te},
    }


_HELP_GUIDES: dict[str, dict] = {
    "secure_bank_account": {
        "urgency": "CRITICAL",
        "title": {
            "en": "Secure Your Bank Account",
            "hi": "अपना बैंक खाता सुरक्षित करें",
            "te": "మీ బ్యాంక్ ఖాతాను భద్రపరచండి",
        },
        "summary": {
            "en": (
                "If your bank login, UPI, or account details may have been exposed, contact your "
                "bank directly through verified official channels and lock down access right away."
            ),
            "hi": (
                "यदि आपका बैंक लॉगिन, UPI या खाता विवरण उजागर होने की आशंका है, तो तुरंत "
                "आधिकारिक माध्यम से बैंक से संपर्क करें और खाते की सुरक्षा कड़ी करें।"
            ),
            "te": (
                "మీ బ్యాంక్ లాగిన్, UPI లేదా ఖాతా వివరాలు బహిర్గతమై ఉండవచ్చని అనిపిస్తే, వెంటనే "
                "అధికారిక ఛానెల్ ద్వారా మీ బ్యాంక్‌ను సంప్రదించి ఖాతా భద్రతను పెంచండి."
            ),
        },
        "urgent_banner": {
            "en": "Act immediately via your bank's official helpline or app. Never use phone numbers sent inside suspicious SMS or WhatsApp messages.",
            "hi": "तुरंत अपने बैंक की आधिकारिक हेल्पलाइन या ऐप का उपयोग करें। संदिग्ध SMS या WhatsApp में दिए गए नंबर पर कभी कॉल न करें।",
            "te": "వెంటనే మీ బ్యాంక్ అధికారిక హెల్ప్‌లైన్ లేదా యాప్ ద్వారా సంప్రదించండి. అనుమానాస్పద SMS లేదా WhatsApp లోని నంబర్లకు కాల్ చేయవద్దు.",
        },
        "safety_warning": {
            "en": "Scam Shield AI cannot lock or secure your bank account automatically. Never share your OTP, UPI PIN, net-banking password, or CVV with anyone.",
            "hi": "Scam Shield AI आपका बैंक खाता स्वचालित रूप से लॉक नहीं कर सकता। किसी को भी अपना OTP, UPI PIN, नेट-बैंकिंग पासवर्ड या CVV न बताएं।",
            "te": "Scam Shield AI మీ బ్యాంక్ ఖాతాను స్వయంచాలకంగా లాక్ చేయదు. ఎవరితోనూ OTP, UPI PIN, నెట్-బ్యాంకింగ్ పాస్‌వర్డ్ లేదా CVV పంచుకోవద్దు.",
        },
        "steps": [
            _help_step(
                "sba-1",
                "urgent",
                "Contact your bank through its official number",
                "आधिकारिक नंबर से अपने बैंक से संपर्क करें",
                "అధికారిక నంబర్ ద్వారా మీ బ్యాంక్‌ను సంప్రదించండి",
                "Use only the official customer care number printed on the back of your debit/credit card, your passbook, or inside the official bank app/website.",
                "केवल अपने डेबिट/क्रेडिट कार्ड के पीछे, पासबुक पर या आधिकारिक बैंक ऐप/वेबसाइट पर दिए नंबर का ही उपयोग करें।",
                "మీ డెబిట్/క్రెడిట్ కార్డ్ వెనుక, పాస్‌బుక్ లేదా అధికారిక బ్యాంక్ యాప్/వెబ్‌సైట్‌లో ఉన్న నంబర్‌ను మాత్రమే ఉపయోగించండి.",
            ),
            _help_step(
                "sba-2",
                "action",
                "Request account security measures",
                "खाता सुरक्षा उपाय तुरंत लागू कराएं",
                "ఖాతా భద్రతా చర్యలను అభ్యర్థించండి",
                "Ask your bank to temporarily freeze net-banking/UPI debits, lower daily transfer limits, or place a hold if credentials were shared.",
                "बैंक से नेट-बैंकिंग/UPI निकासी अस्थायी रूप से फ्रीज़ करने या दैनिक ट्रांसफर सीमा कम करने का अनुरोध करें।",
                "వివరాలు పంచుకుంటే నెట్-బ్యాంకింగ్/UPI డెబిట్‌లను తాత్కాలికంగా నిలిపివేయమని లేదా పరిమితి తగ్గించమని బ్యాంక్‌ను కోరండి.",
            ),
            _help_step(
                "sba-3",
                "verify",
                "Check recent transactions and mandates",
                "हालिया लेनदेन और AutoPay जांचें",
                "ఇటీవలి లావాదేవీలు మరియు మాండేట్‌లను తనిఖీ చేయండి",
                "Open your official bank/UPI app to review recent debits, pending collect requests, and unfamiliar UPI AutoPay mandates.",
                "आधिकारिक बैंक/UPI ऐप में हाल के लेनदेन, पेंडिंग रिक्वेस्ट और अनजान UPI AutoPay की जांच करें।",
                "అధికారిక బ్యాంక్/UPI యాప్‌లో ఇటీవలి లావాదేవీలు, పెండింగ్ రిక్వెస్ట్‌లు మరియు తెలియని UPI AutoPay మాండేట్‌లను చూడండి.",
            ),
            _help_step(
                "sba-4",
                "action",
                "Change compromised banking credentials",
                "बैंकिंग पासवर्ड और UPI PIN बदलें",
                "బ్యాంకింగ్ పాస్‌వర్డ్ మరియు UPI PIN మార్చండి",
                "From a clean, trusted device, reset your net-banking password, mobile banking PIN, and UPI PIN (never reuse old passwords).",
                "किसी सुरक्षित डिवाइस से अपना नेट-बैंकिंग पासवर्ड, मोबाइल बैंकिंग PIN और UPI PIN तुरंत बदलें।",
                "సురక్షితమైన పరికరం నుండి మీ నెట్-బ్యాంకింగ్ పాస్‌వర్డ్, మొబైల్ బ్యాంకింగ్ PIN మరియు UPI PIN ను మార్చండి.",
            ),
            _help_step(
                "sba-5",
                "report",
                "Report unauthorized transactions immediately",
                "अनधिकृत लेनदेन की तुरंत शिकायत करें",
                "అనధికార లావాదేవీలను వెంటనే నివేదించండి",
                "If any money was debited without your consent, file a dispute with the bank, call 1930 immediately, and report at https://cybercrime.gov.in/.",
                "यदि आपकी अनुमति के बिना पैसे कटे हैं, तो बैंक में विवाद दर्ज कराएं, तुरंत 1930 पर कॉल करें और https://cybercrime.gov.in/ पर रिपोर्ट करें।",
                "మీ అనుమతి లేకుండా డబ్బు కట్ అయితే బ్యాంక్‌లో ఫిర్యాదు చేసి, వెంటనే 1930 కు కాల్ చేసి https://cybercrime.gov.in/ లో నివేదించండి.",
            ),
        ],
    },
    "block_card": {
        "urgency": "CRITICAL",
        "title": {
            "en": "Block Your Debit or Credit Card",
            "hi": "अपना डेबिट या क्रेडिट कार्ड ब्लॉक करें",
            "te": "మీ డెబిట్ లేదా క్రెడిట్ కార్డ్‌ను బ్లాక్ చేయండి",
        },
        "summary": {
            "en": (
                "If your card number, expiry date, CVV, PIN, or card OTP may have been exposed, "
                "block the card through official bank channels right away to stop further charges."
            ),
            "hi": (
                "यदि आपका कार्ड नंबर, एक्सपायरी, CVV, PIN या कार्ड OTP उजागर हुआ है, तो आगे के "
                "अनधिकृत खर्च रोकने के लिए आधिकारिक माध्यम से तुरंत कार्ड ब्लॉक कराएं।"
            ),
            "te": (
                "మీ కార్డ్ నంబర్, గడువు తేదీ, CVV, PIN లేదా కార్డ్ OTP బహిర్గతమై ఉంటే, తదుపరి "
                "ఛార్జీలను ఆపడానికి అధికారిక బ్యాంక్ ఛానెళ్ల ద్వారా వెంటనే కార్డ్‌ను బ్లాక్ చేయండి."
            ),
        },
        "urgent_banner": {
            "en": "Block the exposed card first via your official banking app or the helpline on the back of your card before checking statements.",
            "hi": "पहले अपने आधिकारिक बैंकिंग ऐप या कार्ड के पीछे दिए हेल्पलाइन नंबर से कार्ड तुरंत ब्लॉक कराएं।",
            "te": "ముందుగా మీ అధికారిక బ్యాంకింగ్ యాప్ లేదా కార్డ్ వెనుక ఉన్న హెల్ప్‌లైన్ ద్వారా కార్డ్‌ను వెంటనే బ్లాక్ చేయండి.",
        },
        "safety_warning": {
            "en": "This guide does not block your card automatically. Never type your card number, CVV, or PIN on this website or share them over phone calls.",
            "hi": "यह गाइड आपका कार्ड स्वचालित रूप से ब्लॉक नहीं करता। इस वेबसाइट या किसी कॉल पर अपना कार्ड नंबर, CVV या PIN कभी साझा न करें।",
            "te": "ఈ గైడ్ మీ కార్డ్‌ను స్వయంచాలకంగా బ్లాక్ చేయదు. ఈ సైట్‌లో గానీ ఫోన్ కాల్స్‌లో గానీ కార్డ్ నంబర్, CVV లేదా PIN ఎప్పుడూ ఇవ్వవద్దు.",
        },
        "steps": [
            _help_step(
                "bc-1",
                "urgent",
                "Contact your bank through official channels",
                "आधिकारिक माध्यम से बैंक से संपर्क करें",
                "అధికారిక మార్గాల్లో బ్యాంక్‌ను సంప్రదించండి",
                "Open your official mobile banking app's Card Management section or call the official bank helpline printed on your card or passbook.",
                "अपने आधिकारिक मोबाइल बैंकिंग ऐप के कार्ड सेक्शन का उपयोग करें या कार्ड/पासबुक पर दिए आधिकारिक नंबर पर कॉल करें।",
                "మీ అధికారిక మొబైల్ బ్యాంకింగ్ యాప్‌లోని కార్డ్ సెక్షన్ తెరవండి లేదా కార్డ్/పాస్‌బుక్‌పై ఉన్న బ్యాంక్ నంబర్‌కు కాల్ చేయండి.",
            ),
            _help_step(
                "bc-2",
                "action",
                "Request immediate card blocking",
                "कार्ड तुरंत ब्लॉक करने का अनुरोध करें",
                "కార్డ్‌ను వెంటనే బ్లాక్ చేయమని కోరండి",
                "Block the compromised card immediately (and disable online, contactless, and international transactions) and save the blocking confirmation number.",
                "प्रभावित कार्ड को तुरंत ब्लॉक कराएं (ऑनलाइन, कॉन्टैक्टलेस और इंटरनेशनल उपयोग बंद करें) और कन्फर्मेशन नंबर सुरक्षित रखें।",
                "ప్రభావితమైన కార్డ్‌ను వెంటనే బ్లాక్ చేసి (ఆన్‌లైన్, కాంటాక్ట్‌లెస్, అంతర్జాతీయ లావాదేవీలు ఆపండి), నిర్ధారణ నంబర్‌ను భద్రపరచండి.",
            ),
            _help_step(
                "bc-3",
                "verify",
                "Check recent card transactions",
                "हाल के कार्ड लेनदेन की जांच करें",
                "ఇటీవలి కార్డ్ లావాదేవీలను తనిఖీ చేయండి",
                "Inspect recent card statements and SMS alerts. If any unauthorized transaction occurred, call 1930 and report at https://cybercrime.gov.in/.",
                "हाल के कार्ड स्टेटमेंट और SMS अलर्ट जांचें। अनधिकृत चार्ज दिखने पर बैंक विवाद दर्ज करें, 1930 पर कॉल करें और https://cybercrime.gov.in/ पर रिपोर्ट करें।",
                "ఇటీవలి కార్డ్ స్టేట్‌మెంట్లు మరియు SMS అలర్ట్‌లు చూడండి. అనధికార ఖర్చు ఉంటే 1930 కు కాల్ చేసి https://cybercrime.gov.in/ లో నివేదించండి.",
            ),
            _help_step(
                "bc-4",
                "action",
                "Request a replacement card if necessary",
                "आवश्यकता होने पर नया कार्ड मंगाएं",
                "అవసరమైతే కొత్త కార్డ్ కోసం అభ్యర్థించండి",
                "If card details or CVV were shared on a phishing page, permanently hotlist the old card and request a replacement card directly from the bank.",
                "यदि कार्ड नंबर या CVV नकली साइट पर दर्ज हुए थे, तो पुराने कार्ड को स्थायी रूप से बंद कराकर बैंक से नया कार्ड जारी कराएं।",
                "ఫిషింగ్ సైట్‌లో కార్డ్ వివరాలు లేదా CVV నమోదు చేసి ఉంటే, పాత కార్డ్‌ను శాశ్వతంగా బ్లాక్ చేసి బ్యాంక్ నుండి కొత్త కార్డ్ తీసుకోండి.",
            ),
        ],
    },
    "report_financial_fraud": {
        "urgency": "CRITICAL",
        "title": {
            "en": "Report a Financial Fraud Immediately",
            "hi": "वित्तीय धोखाधड़ी की तुरंत रिपोर्ट करें",
            "te": "ఆర్థిక మోసాన్ని వెంటనే నివేదించండి",
        },
        "summary": {
            "en": (
                "Fast reporting gives banks and cybercrime authorities the strongest chance to trace "
                "or hold stolen funds, although full recovery can never be guaranteed."
            ),
            "hi": (
                "तेज़ी से रिपोर्ट करने पर बैंक और साइबर पुलिस को धनराशि का पता लगाने या रोकने का "
                "बेहतर अवसर मिलता है, हालांकि पूरे पैसे वापस मिलने की गारंटी नहीं होती।"
            ),
            "te": (
                "త్వరగా ఫిర్యాదు చేయడం వల్ల బ్యాంకులు మరియు సైబర్ అధికారులు పోయిన డబ్బును గుర్తించే "
                "లేదా నిలిపే అవకాశం పెరుగుతుంది, అయితే పూర్తి రికవరీకి ఎప్పుడూ హామీ ఇవ్వలేము."
            ),
        },
        "urgent_banner": {
            "en": "Time-critical: Call India's Cybercrime Helpline 1930 first, then file on cybercrime.gov.in and alert your bank.",
            "hi": "अत्यंत महत्वपूर्ण: तुरंत भारत की साइबर क्राइम हेल्पलाइन 1930 पर कॉल करें, फिर cybercrime.gov.in और बैंक में रिपोर्ट करें।",
            "te": "సమయం చాలా కీలకం: ముందుగా భారత సైబర్ క్రైమ్ హెల్ప్‌లైన్ 1930 కు కాల్ చేసి, తర్వాత cybercrime.gov.in మరియు మీ బ్యాంక్‌లో నివేదించండి.",
        },
        "safety_warning": {
            "en": "Never pay any 'recovery fee', 'tax', or 'agent charge' to get money back—and never share OTPs or PINs while filing a report.",
            "hi": "पैसे वापस दिलाने के नाम पर किसी भी 'रिकवरी फीस' या 'टैक्स' का भुगतान न करें और रिपोर्ट करते समय OTP या PIN साझा न करें।",
            "te": "డబ్బు తిరిగి ఇప్పిస్తామని చెప్పేవారికి ఎలాంటి 'రికవరీ ఫీజు' లేదా 'పన్ను' చెల్లించవద్దు మరియు OTP/PIN పంచుకోవద్దు.",
        },
        "steps": [
            _help_step(
                "rff-1",
                "urgent",
                "Call India's cybercrime helpline 1930",
                "भारत की साइबर क्राइम हेल्पलाइन 1930 पर कॉल करें",
                "భారత సైబర్ క్రైమ్ హెల్ప్‌లైన్ 1930 కు కాల్ చేయండి",
                "Dial 1930 immediately with the transaction time, amount, UTR/reference ID, and your bank details so a financial fraud ticket can be raised rapidly.",
                "लेनदेन का समय, राशि, UTR/संदर्भ संख्या और बैंक विवरण लेकर तुरंत 1930 पर कॉल करें ताकि त्वरित कार्रवाई हो सके।",
                "లావాదేవీ సమయం, మొత్తం, UTR/రిఫరెన్స్ ID మరియు బ్యాంక్ వివరాలతో వెంటనే 1930 కు కాల్ చేయండి.",
            ),
            _help_step(
                "rff-2",
                "report",
                "Visit https://cybercrime.gov.in/",
                "https://cybercrime.gov.in/ पर शिकायत दर्ज करें",
                "https://cybercrime.gov.in/ లో ఫిర్యాదు నమోదు చేయండి",
                "Submit your official financial cybercrime complaint at https://cybercrime.gov.in/ and note down the generated complaint acknowledgment number.",
                "https://cybercrime.gov.in/ पर आधिकारिक शिकायत दर्ज करें और प्राप्त शिकायत पावती (Acknowledgment) संख्या संभालकर रखें।",
                "https://cybercrime.gov.in/ లో అధికారిక ఫిర్యాదు నమోదు చేసి, వచ్చిన అక్నాలెడ్జ్‌మెంట్ నంబర్‌ను భద్రపరచండి.",
            ),
            _help_step(
                "rff-3",
                "verify",
                "Keep transaction IDs and relevant evidence",
                "लेनदेन ID और संबंधित साक्ष्य सुरक्षित रखें",
                "లావాదేవీ ID లు మరియు సంబంధిత సాక్ష్యాలను భద్రపరచండి",
                "Preserve UTR numbers, bank statement entries, UPI app screenshots, suspicious chat logs, caller numbers, and URLs without editing screenshots.",
                "UTR नंबर, बैंक स्टेटमेंट, UPI स्क्रीनशॉट, चैट रिकॉर्ड, कॉलर नंबर और URL बिना एडिट किए संभालकर रखें।",
                "UTR నంబర్లు, బ్యాంక్ స్టేట్‌మెంట్లు, UPI స్క్రీన్‌షాట్‌లు, చాట్‌లు, కాల్ నంబర్లు మరియు URL లను మార్చకుండా భద్రపరచండి.",
            ),
            _help_step(
                "rff-4",
                "action",
                "Contact your bank immediately",
                "तुरंत अपने बैंक से संपर्क करें",
                "వెంటనే మీ బ్యాంక్‌ను సంప్రదించండి",
                "Reach your bank through official customer support or branch to log a formal fraud dispute and block exposed cards, UPI, or net-banking.",
                "धोखाधड़ी विवाद दर्ज कराने और प्रभावित कार्ड/UPI/नेट-बैंकिंग को सुरक्षित करने के लिए आधिकारिक माध्यम से तुरंत बैंक को सूचित करें।",
                "మోసం ఫిర్యాదు నమోదు చేసి ప్రభావితమైన కార్డ్/UPI/నెట్-ब్యాంకింగ్‌ను సురక్షితం చేయడానికి వెంటనే అధికారిక ఛానెల్ ద్వారా బ్యాంక్‌కు తెలియజేయండి.",
            ),
        ],
    },
    "recover_hacked_account": {
        "urgency": "HIGH",
        "title": {
            "en": "Recover Your Compromised Account",
            "hi": "अपना हैक्ड खाता रिकवर करें",
            "te": "హ్యాక్ అయిన మీ ఖాతాను రికవర్ చేయండి",
        },
        "summary": {
            "en": (
                "Regain control using the official platform's recovery flow on a clean device, "
                "lock out active sessions, and add two-factor authentication."
            ),
            "hi": (
                "सुरक्षित डिवाइस से आधिकारिक प्लेटफॉर्म की रिकवरी प्रक्रिया का उपयोग करें, सभी "
                "सक्रिय सत्र लॉग-आउट करें और 2-फैक्टर प्रमाणीकरण चालू करें।"
            ),
            "te": (
                "సురక్షిత పరికరంలో అధికారిక ప్లాట్‌ఫారమ్ రికవరీ ప్రక్రియను ఉపయోగించి, తెలియని "
                "సెషన్లను లాగ్-అవుట్ చేసి, టూ-ఫ్యాక్టర్ అథెంటికేషన్ ఆన్ చేయండి."
            ),
        },
        "urgent_banner": {
            "en": "Never click 'account recovery' links from emails or chats—open the service directly in your browser or official app.",
            "hi": "संदेशों में आए 'खाता रिकवरी' लिंक पर क्लिक न करें—सीधे आधिकारिक ऐप या वेबसाइट खोलें।",
            "te": "ఇమెయిల్ లేదా చాట్‌లలో వచ్చే 'ఖాతా రికవరీ' లింక్‌లపై క్లిక్ చేయకండి—నేరుగా అధికారిక యాప్ లేదా వెబ్‌సైట్ తెరవండి.",
        },
        "safety_warning": {
            "en": "Scam Shield AI cannot verify account ownership or recover accounts for you. Avoid paid 'hacker recovery' offers—they are secondary scams.",
            "hi": "Scam Shield AI आपका खाता स्वयं रिकवर नहीं कर सकता। पैसे लेकर खाता वापस दिलाने वाले 'रिकवरी एजेंट' से सावधान रहें—वे भी ठगी होते हैं।",
            "te": "Scam Shield AI మీ ఖాతాను స్వయంగా రికవర్ చేయదు. డబ్బు తీసుకుని ఖాతా తిరిగి ఇప్పిస్తామనే వ్యక్తులను నమ్మకండి—అవి మరో మోసం.",
        },
        "steps": [
            _help_step(
                "rha-1",
                "urgent",
                "Use the platform's official account recovery process",
                "प्लेटफ़ॉर्म की आधिकारिक रिकवरी प्रक्रिया अपनाएं",
                "ప్లాట్‌ఫారమ్ అధికారిక ఖాతా రికవరీ ప్రక్రియను ఉపయోగించండి",
                "Navigate manually to the service's official Help / Account Recovery page (e.g., Google, Meta/WhatsApp, Microsoft, or bank portal) to verify identity.",
                "सीधे सेवा की आधिकारिक वेबसाइट या ऐप के Account Recovery पेज पर जाकर पहचान सत्यापित करें।",
                "నేరుగా ఆ సేవ యొక్క అధికారిక వెబ్‌సైట్ లేదా యాప్‌లోని Account Recovery పేజీకి వెళ్లి ఖాతాను తిరిగి పొందండి.",
            ),
            _help_step(
                "rha-2",
                "action",
                "Change passwords from a trusted device",
                "सुरक्षित डिवाइस से पासवर्ड बदलें",
                "సురక్షితమైన పరికరం నుండి పాస్‌వర్డ్ మార్చండి",
                "Once signed in, set a new unique password on that account AND on every other account (especially email and banking) that shared the old password.",
                "सुरक्षित डिवाइस से नया अनोखा पासवर्ड सेट करें और उन सभी अन्य खातों का पासवर्ड भी बदलें जहाँ वही पासवर्ड इस्तेमाल होता था।",
                "సురక్షిత పరికరం నుండి కొత్త ప్రత్యేక పాస్‌వర్డ్ పెట్టుకోండి; అదే పాస్‌వర్డ్ వాడిన ఇతర ఖాతాల పాస్‌వర్డ్‌లనూ మార్చండి.",
            ),
            _help_step(
                "rha-3",
                "action",
                "Enable two-factor authentication (2FA)",
                "टू-फ़ैक्टर प्रमाणीकरण (2FA) चालू करें",
                "టూ-ఫ్యాక్టర్ అథెంటికేషన్ (2FA) ఎనేబుల్ చేయండి",
                "Turn on 2FA using an authenticator app or hardware key where possible, and verify your recovery phone number and backup email.",
                "खाते में 2FA चालू करें (जहाँ संभव हो ऑथेंटिकेटर ऐप चुनें) और अपना रिकवरी फ़ोन नंबर तथा ईमेल जांचें।",
                "సాధ్యమైతే అథెంటికేటర్ యాప్‌తో 2FA ఆన్ చేసి, మీ రికవరీ ఫోన్ నంబర్ మరియు బ్యాకప్ ఇమెయిల్‌ను తనిఖీ చేయండి.",
            ),
            _help_step(
                "rha-4",
                "verify",
                "Sign out of unknown sessions and check rules",
                "अनजान सत्र लॉग-आउट करें और सेटिंग जांचें",
                "తెలియని సెషన్లను లాగ్-అవుట్ చేసి సెట్టింగ్స్ చూడండి",
                "Use 'Sign out of all devices', revoke suspicious connected apps, and check email accounts for unauthorized forwarding filters or WhatsApp linked devices.",
                "'सभी डिवाइस से लॉग-आउट' करें, अनजान जुड़े ऐप्स हटाएं और ईमेल फ़ॉरवर्डिंग या WhatsApp लिंक्ड डिवाइस जांचें।",
                "అన్ని పరికరాల నుండి సైన్-అవుట్ చేసి, తెలియని కనెక్ట్ అయిన యాప్‌లు, ఇమెయిల్ ఫార్వార్డింగ్ లేదా WhatsApp లింక్డ్ డివైజ్‌లను తొలగించండి.",
            ),
        ],
    },
    "remove_suspicious_app": {
        "urgency": "HIGH",
        "title": {
            "en": "Remove a Suspicious Application Safely",
            "hi": "संदिग्ध ऐप को सुरक्षित रूप से हटाएं",
            "te": "అనుమానాస్పద యాప్‌ను సురక్షితంగా తొలగించండి",
        },
        "summary": {
            "en": (
                "Unknown APK files or remote-access/screen-sharing apps can capture OTPs, "
                "messages, or banking sessions. Cut network access first and clean up permissions."
            ),
            "hi": (
                "अनजान APK फ़ाइलें या रिमोट-एक्सेस ऐप आपके OTP, संदेश या बैंकिंग सत्र देख सकते हैं। "
                "पहले इंटरनेट बंद करें और फिर ऐप व अनुमतियाँ हटाएं।"
            ),
            "te": (
                "తెలియని APK ఫైల్‌లు లేదా రిమోట్-యాక్సెస్ యాప్‌లు మీ OTP లు, సందేశాలు లేదా బ్యాంకింగ్ "
                "సెషన్లను చూడగలవు. ముందుగా ఇంటర్నెట్ ఆపి యాప్ మరియు అనుమతులను తొలగించండి."
            ),
        },
        "urgent_banner": {
            "en": "Disconnect Wi-Fi and mobile data immediately before opening banking apps or changing passwords if remote control is suspected.",
            "hi": "यदि रिमोट एक्सेस की आशंका है, तो तुरंत Wi-Fi और मोबाइल डेटा बंद करें और उस फ़ोन पर बैंकिंग न खोलें।",
            "te": "రిమోట్ కంట్రోల్ ఉందని అనుమానిస్తే వెంటనే Wi-Fi మరియు మొబైల్ డేటా ఆఫ్ చేయండి; శుభ్రం చేసే వరకు బ్యాంకింగ్ యాప్‌లు తెరవవద్దు.",
        },
        "safety_warning": {
            "en": "Removing an app does not automatically undo actions already taken while it was installed. Always verify accounts from a separate clean device.",
            "hi": "केवल ऐप हटाने से पहले हो चुकी किसी गतिविधि की भरपाई अपने आप नहीं होती। किसी दूसरे सुरक्षित डिवाइस से अपने खाते जरूर जांचें।",
            "te": "యాప్‌ను తీసివేసినంత మాత్రాన అంతకుముందు జరిగిన మార్పులు ఆటోమేటిక్‌గా సరిదిద్దబడవు. మరొక సురక్షిత పరికరం నుండి ఖాతాలను తనిఖీ చేయండి.",
        },
        "steps": [
            _help_step(
                "rsa-1",
                "urgent",
                "Disconnect from the internet if malicious activity is suspected",
                "संदिग्ध गतिविधि पर इंटरनेट तुरंत बंद करें",
                "హానికర చర్య అనుమానిస్తే ఇంటర్నెట్ డిస్‌కనెక్ట్ చేయండి",
                "Turn off Wi-Fi and mobile data (or enable Airplane Mode) immediately to interrupt any active remote screen-sharing or data exfiltration.",
                "किसी भी सक्रिय रिमोट सेशन या डेटा ट्रांसफर को रोकने के लिए तुरंत Wi-Fi और मोबाइल डेटा बंद करें (या Airplane Mode चालू करें)।",
                "ఏదైనా రిమోట్ స్క్రీన్-షేరింగ్ లేదా డేటా పంపిణీని ఆపడానికి వెంటనే Wi-Fi మరియు మొబైల్ డేటా ఆఫ్ చేయండి (లేదా Airplane Mode వేయండి).",
            ),
            _help_step(
                "rsa-2",
                "action",
                "Uninstall the suspicious application",
                "संदिग्ध एप्लिकेशन को अनइंस्टॉल करें",
                "అనుమానాస్పద అప్లికేషన్‌ను అన్‌ఇన్‌స్టాల్ చేయండి",
                "Go to Settings → Apps to uninstall the unknown app or remote-access tool (and delete the APK from Downloads). If blocked, turn off Device Admin access first.",
                "Settings → Apps में जाकर संदिग्ध ऐप या रिमोट टूल हटाएं (Downloads से APK भी हटाएं)। न हटे तो पहले Device Admin अनुमति बंद करें।",
                "Settings → Apps లోకి వెళ్లి ఆ యాప్‌ను అన్‌ఇన్‌స్టాల్ చేసి Downloads నుండి APK తొలగించండి. అన్‌ఇన్‌స్టాల్ కాకపోతే ముందు Device Admin అనుమతిని తీసివేయండి.",
            ),
            _help_step(
                "rsa-3",
                "verify",
                "Review app permissions",
                "ऐप अनुमतियों की समीक्षा करें",
                "యాప్ అనుమతులను పరిశీలించండి",
                "Check Accessibility Services, Device Admin apps, Notification Access, and SMS permissions in device Settings and revoke anything unfamiliar.",
                "Settings में Accessibility, Device Admin, Notification और SMS अनुमतियाँ जांचें और किसी भी अनजान ऐप की अनुमति बंद करें।",
                "పరికర Settings లో Accessibility, Device Admin, Notification మరియు SMS అనుమతులు తనిఖీ చేసి తెలియని వాటిని తొలగించండి.",
            ),
            _help_step(
                "rsa-4",
                "action",
                "Run a trusted security scan",
                "विश्वसनीय सुरक्षा स्कैन चलाएं",
                "నమ్మకమైన సెక్యూరిటీ స్కాన్ చేయండి",
                "Reconnect briefly to update and run Google Play Protect (Android) or a built-in/trusted security scanner. If stubborn malware remains, factory reset after backing up.",
                "Google Play Protect या विश्वसनीय एंटीवायरस स्कैन चलाएं। यदि संदिग्ध गतिविधि बनी रहे, तो ज़रूरी डेटा बैकअप लेकर फ़ैक्टरी रीसेट करें।",
                "Google Play Protect లేదా నమ్మకమైన సెక్యూరిటీ స్కాన్ రన్ చేయండి. అనుమానాస్పద యాప్ తొలగకపోతే ముఖ్యమైన ఫైళ్లను బ్యాకప్ తీసుకుని ఫ్యాక్టరీ రీసెట్ చేయండి.",
            ),
            _help_step(
                "rsa-5",
                "action",
                "Change compromised passwords using a trusted device",
                "सुरक्षित डिवाइस से पासवर्ड बदलें",
                "సురక్షిత పరికరంలో పాస్‌వర్డ్‌లను మార్చండి",
                "From a separate, trusted phone or computer, change email, banking, and UPI passwords used while the app was installed, and check recent bank transactions.",
                "किसी दूसरे सुरक्षित डिवाइस से ईमेल, बैंकिंग और UPI पासवर्ड बदलें और हाल के लेनदेन जांचें।",
                "మరొక సురక్షిత పరికరం నుండి ఇమెయిల్, బ్యాంకింగ్ మరియు UPI పాస్‌వర్డ్‌లు మార్చి ఇటీవలి బ్యాంక్ లావాదేవీలను తనిఖీ చేయండి.",
            ),
        ],
    },
    "secure_phone": {
        "urgency": "HIGH",
        "title": {
            "en": "Secure Your Phone",
            "hi": "अपना फ़ोन सुरक्षित करें",
            "te": "మీ ఫోన్‌ను భద్రపరచండి",
        },
        "summary": {
            "en": (
                "Harden your mobile device against hidden spyware, risky permissions, and "
                "unauthorized account access with a quick security check."
            ),
            "hi": (
                "तुरंत सुरक्षा जांच करके अपने मोबाइल फ़ोन को अनजान ऐप्स, जोखिम भरी अनुमतियों और "
                "अनधिकृत पहुंच से सुरक्षित करें।"
            ),
            "te": (
                "త్వరిత భద్రతా తనిఖీ ద్వారా మీ ఫోన్‌ను తెలియని యాప్‌లు, ప్రమాదకర అనుమతులు మరియు "
                "అనధికార యాక్సెస్ నుండి రక్షించండి."
            ),
        },
        "urgent_banner": {
            "en": "Check Accessibility Services and Device Administrator permissions first—malicious apps often abuse these to read OTPs or block uninstallation.",
            "hi": "सबसे पहले Accessibility और Device Admin अनुमतियाँ जांचें—खतरनाक ऐप्स अक्सर OTP पढ़ने के लिए इनका दुरुपयोग करते हैं।",
            "te": "ముందుగా Accessibility మరియు Device Admin అనుమతులను తనిఖీ చేయండి—హానికర యాప్‌లు OTP లు చదవడానికి వీటిని వాడుకుంటాయి.",
        },
        "safety_warning": {
            "en": "Manual review is essential—no website can inspect your phone's installed apps or confirm your device is clean.",
            "hi": "फ़ोन की मैन्युअल जांच आवश्यक है—कोई भी वेबसाइट आपके फ़ोन के इंस्टॉल ऐप्स की जांच या सुरक्षित होने की पुष्टि नहीं कर सकती।",
            "te": "మీరే స్వయంగా తనిఖీ చేసుకోవడం అవసరం—ఏ వెబ్‌సైట్ కూడా మీ ఫోన్‌లోని యాప్‌లను స్కాన్ చేసి సురక్షితమని నిర్ధారించలేదు.",
        },
        "steps": [
            _help_step(
                "sp-1",
                "verify",
                "Review recently installed applications",
                "हाल ही में इंस्टॉल किए गए ऐप्स जांचें",
                "ఇటీవల ఇన్‌స్టాల్ చేసిన యాప్‌లను పరిశీలించండి",
                "Open Settings → Apps (sort by recently installed/updated if available) and check browser Downloads for unfamiliar APK or installer files.",
                "Settings → Apps खोलकर हाल में इंस्टॉल ऐप्स देखें और ब्राउज़र Downloads फ़ोल्डर में अनजान APK फ़ाइलें जांचें।",
                "Settings → Apps లో ఇటీవల ఇన్‌స్టాల్ అయిన యాప్‌లను చూడండి మరియు బ్రౌజర్ Downloads ఫోల్డర్‌లో తెలియని APK ఫైళ్లను తనిఖీ చేయండి.",
            ),
            _help_step(
                "sp-2",
                "action",
                "Remove unknown applications",
                "अनजान एप्लिकेशन हटाएं",
                "తెలియని యాప్‌లను తొలగించండి",
                "Uninstall any unfamiliar apps, screen-sharing tools you no longer need, and revoke 'Install unknown apps' permission for browsers and chat apps.",
                "किसी भी अनजान ऐप या अनावश्यक स्क्रीन-शेयरिंग टूल को हटाएं और ब्राउज़र/चैट ऐप से 'Install unknown apps' अनुमति बंद करें।",
                "తెలియని యాప్‌లను మరియు అనవసర స్క్రీన్-షేరింగ్ యాప్‌లను తొలగించి, బ్రౌజర్/చాట్ యాప్‌లలో 'Install unknown apps' అనుమతిని ఆపండి.",
            ),
            _help_step(
                "sp-3",
                "urgent",
                "Check accessibility and device administrator permissions",
                "Accessibility और Device Admin अनुमतियाँ जांचें",
                "Accessibility మరియు Device Admin అనుమతులు తనిఖీ చేయండి",
                "In Settings → Privacy / Security / Accessibility, turn off Accessibility, Device Admin, Notification Read, and SMS access for any untrusted app.",
                "Settings में Accessibility, Device Admin, Notification और SMS एक्सेस की जांच करें और संदिग्ध ऐप की अनुमति तुरंत हटाएं।",
                "Settings లోని Accessibility, Device Admin, Notification మరియు SMS అనుమతులలో నమ్మకం లేని యాప్‌లను వెంటనే ఆఫ్ చేయండి.",
            ),
            _help_step(
                "sp-4",
                "action",
                "Update the operating system",
                "ऑपरेटिंग सिस्टम और ऐप्स अपडेट करें",
                "ఆపరేటింగ్ సిస్టమ్ మరియు యాప్‌లను అప్‌డేట్ చేయండి",
                "Install pending Android/iOS security patches, Google Play system updates, and browser updates to close known security flaws.",
                "नए सुरक्षा पैच पाने के लिए Android/iOS सिस्टम अपडेट, Play Store अपडेट और ब्राउज़र अपडेट इंस्टॉल करें।",
                "తెలిసిన భద్రతా లోపాలను మూసివేయడానికి Android/iOS సెక్యూరిటీ అప్‌డేట్‌లు మరియు బ్రౌజర్ అప్‌డేట్‌లను ఇన్‌స్టాల్ చేయండి.",
            ),
            _help_step(
                "sp-5",
                "verify",
                "Review important account security settings",
                "महत्वपूर्ण खाता सुरक्षा सेटिंग्स जांचें",
                "ముఖ్యమైన ఖాతా భద్రతా సెట్టింగ్స్ పరిశీలించండి",
                "Verify Play Protect / device lock, check signed-in devices on your Google/Apple ID, and inspect SMS/WhatsApp for unauthorized linked sessions.",
                "Google/Apple ID में लॉग-इन डिवाइस, स्क्रीन लॉक और WhatsApp लिंक्ड डिवाइस की जांच करें।",
                "మీ Google/Apple ID లో లాగిన్ అయిన పరికరాలు, స్క్రీన్ లాక్ మరియు WhatsApp లింక్డ్ డివైజ్‌లను తనిఖీ చేయండి.",
            ),
        ],
    },
    "report_scam": {
        "urgency": "MEDIUM",
        "title": {
            "en": "Report an Online Scam",
            "hi": "ऑनलाइन स्कैम की रिपोर्ट करें",
            "te": "ఆన్‌లైన్ మోసాన్ని నివేదించండి",
        },
        "summary": {
            "en": (
                "Organize clear evidence without altering original screenshots, then submit your "
                "report through India's official cybercrime portal or helpline."
            ),
            "hi": (
                "बिना एडिट किए स्क्रीनशॉट और संदेश सहेजें, और फिर भारत के आधिकारिक साइबर क्राइम "
                "पोर्टल या हेल्पलाइन के माध्यम से शिकायत दर्ज करें।"
            ),
            "te": (
                "స్క్రీన్‌షాట్‌లను మార్చకుండా అసలు సాక్ష్యాలను భద్రపరిచి, భారత అధికారిక సైబర్‌క్రైమ్ "
                "పోర్టల్ లేదా హెల్ప్‌లైన్ ద్వారా ఫిర్యాదు చేయండి."
            ),
        },
        "urgent_banner": {
            "en": "If any money was transferred or banking/OTP details were shared, call 1930 immediately rather than waiting.",
            "hi": "यदि पैसे ट्रांसफर हुए हैं या OTP/बैंकिंग विवरण साझा हुआ है, तो देर किए बिना तुरंत 1930 पर कॉल करें।",
            "te": "డబ్బు బదిలీ అయి ఉంటే లేదా OTP/బ్యాంకింగ్ వివరాలు పంచుకున్నట్లయితే ఆలస్యం చేయకుండా వెంటనే 1930 కు కాల్ చేయండి.",
        },
        "safety_warning": {
            "en": "Scam Shield AI does not automatically submit reports to authorities or banks. Always redact/never enter real passwords or PINs in public summaries.",
            "hi": "Scam Shield AI आपकी शिकायत पुलिस या बैंक को स्वचालित रूप से नहीं भेजता। सारांश में कभी भी अपना पासवर्ड या PIN शामिल न करें।",
            "te": "Scam Shield AI మీ ఫిర్యాదును అధికారులకు లేదా బ్యాంకులకు స్వయంచాలకంగా పంపదు. ఎప్పుడూ పాస్‌వర్డ్‌లు లేదా PIN లను నమోదు చేయవద్దు.",
        },
        "steps": [
            _help_step(
                "rs-1",
                "verify",
                "Preserve screenshots and messages",
                "स्क्रीनशॉट और संदेश सुरक्षित रखें",
                "స్క్రీన్‌షాట్‌లు మరియు సందేశాలను భద్రపరచండి",
                "Take uncropped screenshots showing sender name/number, date, timestamp, and full SMS, email, or WhatsApp chat messages before deleting anything.",
                "डिलीट करने से पहले प्रेषक का नाम/नंबर, तिथि, समय और पूरा संदेश दिखाने वाले बिना क्रॉप किए स्क्रीनशॉट सुरक्षित रखें।",
                "తొలగించే ముందు పంపినవారి పేరు/నంబర్, తేదీ, సమయం మరియు పూర్తి సందేశం కనిపించేలా క్రాప్ చేయని స్క్రీన్‌షాట్‌లు తీసుకోండి.",
            ),
            _help_step(
                "rs-2",
                "verify",
                "Save relevant phone numbers and URLs",
                "संबंधित फ़ोन नंबर और URL नोट करें",
                "సంబంధిత ఫోన్ నంబర్లు మరియు URL లను సేవ్ చేయండి",
                "Record scammer phone numbers, WhatsApp/Telegram IDs, UPI IDs, and suspicious URLs safely as text (without opening links again), plus UTR numbers if paid.",
                "ठग के फ़ोन नंबर, सोशल/UPI ID, संदिग्ध URL (दोबारा खोले बिना) और लागू हो तो लेनदेन UTR संख्या नोट करें।",
                "మోసగాడి ఫోన్ నంబర్లు, UPI ID లు, అనుమానాస్పద URL లు (మళ్లీ తెరవకుండా) మరియు డబ్బు పంపితే UTR నంబర్‌ను రాసి ఉంచుకోండి.",
            ),
            _help_step(
                "rs-3",
                "report",
                "Report through cybercrime.gov.in",
                "cybercrime.gov.in पर रिपोर्ट दर्ज करें",
                "cybercrime.gov.in ద్వారా ఫిర్యాదు చేయండి",
                "Visit India's official National Cybercrime Reporting Portal at https://cybercrime.gov.in/ (and also block/report spam numbers in Sanchar Saathi Chakshu if SMS/call).",
                "भारत के आधिकारिक पोर्टल https://cybercrime.gov.in/ पर शिकायत दर्ज करें (स्पैम कॉल/SMS के लिए संचार साथी चक्षु का भी उपयोग कर सकते हैं)।",
                "భారత అధికారిక పోర్టల్ https://cybercrime.gov.in/ లో ఫిర్యాదు చేయండి (అలాగే స్పామ్ కాల్/SMS లకు సంచార్ సాథీ చక్షు లోనూ రిపోర్ట్ చేయవచ్చు).",
            ),
            _help_step(
                "rs-4",
                "urgent",
                "Use 1930 for financial cyber fraud",
                "वित्तीय साइबर धोखाधड़ी के लिए 1930 पर कॉल करें",
                "ఆర్థిక సైబర్ మోసం కోసం 1930 ఉపయోగించండి",
                "For any monetary loss, unauthorized debit, or exposed banking credentials, dial 1930 immediately and alert your bank through official customer support.",
                "किसी भी धन हानि या बैंकिंग जानकारी उजागर होने पर तुरंत 1930 डायल करें और आधिकारिक सहायता से अपने बैंक को सूचित करें।",
                "డబ్బు నష్టం జరిగినా లేదా బ్యాంకింగ్ వివరాలు బయటపడినా వెంటనే 1930 కు కాల్ చేసి అధికారిక మద్దతు ద్వారా బ్యాంక్‌కు తెలియజేయండి.",
            ),
        ],
    },
    "immediate_safety_guidance": {
        "urgency": "HIGH",
        "title": {
            "en": "Immediate Scam Safety Guidance",
            "hi": "तत्काल साइबर सुरक्षा मार्गदर्शन",
            "te": "తక్షణ సైబర్ భద్రతా మార్గదర్శకాలు",
        },
        "summary": {
            "en": (
                "Follow these essential protection rules immediately when facing a suspicious call, "
                "message, link, or pressure tactic to prevent compromise."
            ),
            "hi": (
                "किसी भी संदिग्ध कॉल, संदेश, लिंक या दबाव की स्थिति में नुकसान रोकने के लिए तुरंत "
                "इन आवश्यक सुरक्षा नियमों का पालन करें।"
            ),
            "te": (
                "అనుమానాస్పద కాల్, సందేశం, లింక్ లేదా ఒత్తిడి ఎదురైనప్పుడు నష్టాన్ని ఆపడానికి "
                "వెంటనే ఈ ముఖ్యమైన రక్షణ నియమాలను పాటించండి."
            ),
        },
        "urgent_banner": {
            "en": "Pause before acting! Scammers rely on fake urgency ('blocked today', 'arrest', 'lottery'). Stop communicating and verify independently.",
            "hi": "जल्दबाज़ी में कोई कदम न उठाएं! ठग नकली डर या लालच दिखाते हैं। बातचीत रोकें और स्वयं आधिकारिक जांच करें।",
            "te": "తొందరపడి చర్య తీసుకోవద్దు! మోసగాళ్లు నకిలీ భయం లేదా ఆశ చూపుతారు. సంభాషణ ఆపి స్వతంత్రంగా నిర్ధారించుకోండి.",
        },
        "safety_warning": {
            "en": "No genuine bank, RBI, police, courier, or tech support team will ask for your OTP, UPI PIN, password, or remote-access app installation.",
            "hi": "कोई भी असली बैंक, RBI, पुलिस या कस्टमर केयर आपसे OTP, UPI PIN, पासवर्ड या रिमोट ऐप इंस्टॉल करने को नहीं कहता।",
            "te": "ఏ నిజమైన బ్యాంక్, RBI, పోలీసు లేదా కస్టమర్ కేర్ మీ OTP, UPI PIN, పాస్‌వర్డ్ లేదా రిమోట్ యాప్ ఇన్‌స్టాల్ చేయమని అడగదు.",
        },
        "steps": [
            _help_step(
                "isg-1",
                "urgent",
                "Avoid sharing OTPs, passwords, and UPI PINs",
                "OTP, पासवर्ड और UPI PIN कभी साझा न करें",
                "OTP లు, పాస్‌వర్డ్‌లు మరియు UPI PIN లను పంచుకోవద్దు",
                "Keep OTPs, UPI PINs, CVV, card numbers, and login passwords strictly private—remember you never enter a UPI PIN or scan a QR code to receive money.",
                "OTP, UPI PIN, CVV और पासवर्ड हमेशा गुप्त रखें—ध्यान रखें कि पैसे प्राप्त करने के लिए कभी UPI PIN डालने या QR स्कैन करने की ज़रूरत नहीं होती।",
                "OTP, UPI PIN, CVV మరియు పాస్‌వర్డ్‌లను రహస్యంగా ఉంచండి—డబ్బు పొందడానికి ఎప్పుడూ UPI PIN వేయడం లేదా QR స్కాన్ చేయడం అవసరం లేదు.",
            ),
            _help_step(
                "isg-2",
                "urgent",
                "Stop interacting with suspicious contacts",
                "संदिग्ध संपर्कों से बातचीत तुरंत रोकें",
                "అనుమానాస్పద వ్యక్తులతో సంప్రదింపులు ఆపండి",
                "Hang up on threatening or urgent callers, do not reply to scam chats, do not click unverified links, and block/report the sender.",
                "धमकी या जल्दबाज़ी करने वाले कॉल तुरंत काटें, संदिग्ध चैट का जवाब न दें, अनजान लिंक न खोलें और नंबर ब्लॉक करें।",
                "బెదిరింపు లేదా తొందరపెట్టే కాల్స్ కట్ చేసి, సందేశాలకు ప్రత్యుత్తరం ఇవ్వకుండా, లింక్‌లు తెరవకుండా నంబర్‌ను బ్లాక్ చేయండి.",
            ),
            _help_step(
                "isg-3",
                "action",
                "Secure compromised accounts",
                "प्रभावित या संदिग्ध खातों को सुरक्षित करें",
                "ప్రభావితమైన ఖాతాలను భద్రపరచండి",
                "If you already clicked, typed details, or noticed unusual activity, change passwords from a clean device, enable 2FA, and sign out unknown sessions.",
                "यदि आपने कोई जानकारी दर्ज की या लिंक खोला था, तो सुरक्षित डिवाइस से पासवर्ड बदलें, 2FA चालू करें और अनजान सत्र हटाएं।",
                "మీరు వివరాలు నమోదు చేసి ఉంటే, సురక్షిత పరికరం నుండి పాస్‌వర్డ్ మార్చి, 2FA ఆన్ చేసి తెలియని సెషన్లను లాగ్-అవుట్ చేయండి.",
            ),
            _help_step(
                "isg-4",
                "report",
                "Contact your bank or service provider officially",
                "आधिकारिक बैंक या सेवा प्रदाता से संपर्क करें",
                "అధికారిక బ్యాంక్ లేదా సేవా సంస్థను సంప్రదించండి",
                "Verify account status directly via your bank/provider's official app or card number, and for financial cyber fraud call 1930 and report at https://cybercrime.gov.in/.",
                "आधिकारिक ऐप/वेबसाइट से खाता जांचें, और वित्तीय धोखाधड़ी होने पर तुरंत 1930 पर कॉल करें तथा https://cybercrime.gov.in/ पर रिपोर्ट करें।",
                "అధికారిక యాప్ ద్వారా ఖాతాను తనిఖీ చేసి, ఆర్థిక సైబర్ మోసం జరిగితే వెంటనే 1930 కు కాల్ చేసి https://cybercrime.gov.in/ లో నివేదించండి.",
            ),
        ],
    },
}


def get_emergency_help(need: str, language: str = "en") -> dict:
    """Return immediate, option-specific step-by-step emergency protection guidance."""
    if not isinstance(need, str) or need.strip() not in _HELP_GUIDES:
        raise ValueError(
            "Invalid emergency help selection. Choose one of the supported help options."
        )

    need_key = need.strip()
    lang = normalize_language(language)
    guide = _HELP_GUIDES[need_key]

    steps = [
        {
            "id": item["id"],
            "priority": item["priority"],
            "title": item["title"][lang],
            "detail": item["detail"][lang],
        }
        for item in guide["steps"]
    ]

    return {
        "need": need_key,
        "language": lang,
        "title": guide["title"][lang],
        "urgency_level": guide["urgency"],
        "summary": guide["summary"][lang],
        "urgent_banner": guide["urgent_banner"][lang],
        "safety_warning": guide["safety_warning"][lang],
        "steps": steps,
        "emergency_contacts": get_emergency_contacts(lang),
        "safety_disclaimer": _DISCLAIMERS[lang],
    }
