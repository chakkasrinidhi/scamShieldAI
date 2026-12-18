export const LEARNING_LESSONS = [
  {
    id: "upi-scams",
    title: "UPI Scams",
    category: "Payment Fraud",
    summary:
      "Scammers exploit UPI collect requests, fake QR codes, and disguised payment links by tricking victims into thinking they are receiving money when they are actually authorizing a debit.",
    redFlags: [
      "Someone tells you to enter your UPI PIN or scan a QR code to receive money or a refund.",
      "You receive an unexpected UPI Collect Request with labels like 'Cashback', 'Refund', or 'Prize'.",
      "A buyer or seller rushes you on WhatsApp or phone while keeping you on a call during payment."
    ],
    exampleType: "message",
    exampleMessage:
      "Hi, I am sending Rs. 4,500 advance for your OLX item. Scan this QR code and enter your UPI PIN to receive the amount immediately.",
    exampleExplanation:
      "Receiving money on UPI NEVER requires scanning a QR code or entering your UPI PIN. A UPI PIN is only used to send money out of your bank account.",
    safetyTips: [
      "Never enter your UPI PIN to receive funds, refunds, or cashback.",
      "Decline unknown UPI collect requests immediately.",
      "Verify any payment inside your official UPI or bank app rather than trusting screenshots."
    ]
  },
  {
    id: "kyc-phishing",
    title: "KYC Phishing",
    category: "Impersonation",
    summary:
      "Attackers pose as banks, telecom operators, or payment wallets claiming your KYC has expired and threatening immediate account suspension unless you click a link or install an app.",
    redFlags: [
      "Urgent warnings that your bank account, SIM card, or wallet will be blocked within 24 hours.",
      "Links to unofficial websites asking for PAN, Aadhaar, card details, or net-banking logins.",
      "Requests to install remote-access apps such as AnyDesk or TeamViewer for 'KYC verification'."
    ],
    exampleType: "message",
    exampleMessage:
      "Dear Customer, your bank KYC has expired! Your account will be blocked today. Update your KYC immediately at http://bit.ly/bank-kyc-verify-now.",
    exampleExplanation:
      "This combines artificial urgency ('blocked today'), account-suspension fear, and a shortened third-party link instead of an official bank domain.",
    safetyTips: [
      "Ignore SMS or WhatsApp links for KYC updates; open your bank's official app or visit a branch.",
      "Never install screen-sharing or APK files sent by strangers claiming to be customer support.",
      "Check the sender ID and official domain before entering any personal data."
    ]
  },
  {
    id: "otp-fraud",
    title: "OTP Fraud",
    category: "Account Takeover",
    summary:
      "A One-Time Password (OTP) is the final security lock on bank transfers and account logins. Fraudsters invent excuses to get you to read that code aloud or forward it.",
    redFlags: [
      "A caller claims they sent an OTP to your phone 'by mistake' and asks you to share it.",
      "Fake delivery agents or customer care executives ask for an OTP to 'cancel' an order or service.",
      "Someone offers to fix a failed transaction if you share the 4- to 8-digit verification code."
    ],
    exampleType: "message",
    exampleMessage:
      "Urgent: Your courier parcel is held at the warehouse. Please share the 6-digit OTP 482910 sent to your number to confirm delivery or avoid return.",
    exampleExplanation:
      "Legitimate couriers do not ask for banking or login OTPs over messages to prevent returns. The OTP could be authorizing a financial transfer or account takeover.",
    safetyTips: [
      "Treat every OTP like your ATM PIN—never share it with anyone, including supposed bank staff.",
      "Read the full SMS carefully: banks state what action the OTP authorizes (e.g., debit amount).",
      "Enable app-based 2FA where supported and report compromised accounts immediately."
    ]
  },
  {
    id: "fake-job-offers",
    title: "Fake Job Offers",
    category: "Employment & Task Scam",
    summary:
      "Fraudsters advertise effortless part-time work-from-home tasks (like liking videos or rating hotels) or high-paying jobs, then demand registration, training, or 'deposit' fees.",
    redFlags: [
      "Unsolicited job offers on WhatsApp or Telegram promising high daily pay for simple clicks.",
      "Requests to pay a 'registration fee', 'security deposit', or 'task recharge' before withdrawing earnings.",
      "Recruiters using free personal email domains or messaging-only interviews with no official verification."
    ],
    exampleType: "message",
    exampleMessage:
      "Congratulations! You are shortlisted for part-time work from home earning Rs. 3,000/day by liking YouTube videos. Pay registration fee Rs. 999 via UPI to activate your task ID.",
    exampleExplanation:
      "Genuine employers pay employees—they do not charge upfront registration or task activation fees. Small initial payouts are often used as bait before demanding larger deposits.",
    safetyTips: [
      "Never pay money to get a job, interview, or unlock 'task earnings'.",
      "Verify recruiters through the company's official careers page.",
      "Be skeptical of unsolicited Telegram/WhatsApp groups promising guaranteed daily income."
    ]
  },
  {
    id: "lottery-scams",
    title: "Lottery & Prize Scams",
    category: "Advance-Fee Fraud",
    summary:
      "Victims are told they won a huge cash prize, lucky draw, or gift hamper they never entered, followed by demands for taxes, customs duty, or processing fees to release the reward.",
    redFlags: [
      "Notifications that you won a contest, lottery, or KBC/brand giveaway you never participated in.",
      "Requests to pay a 'processing fee', 'GST', or 'delivery charge' upfront to claim the prize.",
      "Pressure to keep the win confidential and pay within a tight deadline."
    ],
    exampleType: "message",
    exampleMessage:
      "Congratulations! You have won a lottery of Rs. 25,00,000 in our annual lucky draw! Pay processing fee of Rs. 2,500 immediately to claim your prize.",
    exampleExplanation:
      "You cannot win a lottery you did not enter, and legitimate awards never require upfront UPI or bank transfers from the winner before disbursement.",
    safetyTips: [
      "Delete and block unexpected prize or lucky-draw messages.",
      "Never send processing fees, taxes, or gift cards to unlock a reward.",
      "Do not share bank account numbers or ID documents on prize claim forms."
    ]
  },
  {
    id: "fake-links",
    title: "Fake Links & Websites",
    category: "Malicious URLs",
    summary:
      "Phishing links mimic trusted brands using lookalike spellings, URL shorteners, raw IP addresses, or suspicious subdomains to steal credentials or drop malware.",
    redFlags: [
      "Misspelled brand names (typosquatting) like 'arnazon-verify.com' or extra words like 'bank-secure-login.xyz'.",
      "Shortened URLs (bit.ly, tinyurl) hiding the true destination inside urgent SMS/WhatsApp messages.",
      "URLs with raw IP addresses (http://192.168...), '@' symbols before the real host, or missing HTTPS."
    ],
    exampleType: "url",
    exampleMessage: "http://secure-bank-kyc-update.login-verify.example.com/auth",
    exampleExplanation:
      "Look at the actual root domain just before '.com'—here it is 'example.com', while 'secure-bank-kyc-update.login-verify' are deceptive subdomains designed to look official.",
    safetyTips: [
      "Always inspect the real root domain right before the top-level extension (.com, .in, .org).",
      "Avoid clicking shortened links in financial or account-alert messages.",
      "Navigate to banking and shopping sites by typing their official address or using saved bookmarks."
    ]
  }
];

export const QUIZ_QUESTIONS = [
  {
    id: "q1",
    topic: "UPI Scams",
    question:
      "You list a chair for sale online. A buyer sends a QR code and says: 'Scan this and enter your UPI PIN to receive Rs. 2,000 advance.' What happens if you do?",
    sampleMessage:
      "Scan this QR code and enter your UPI PIN to receive Rs. 2,000 immediately.",
    options: [
      "Rs. 2,000 is credited to your bank account safely.",
      "Money will be debited from your bank account instead of credited.",
      "Your UPI app verifies your identity without transferring money.",
      "The bank holds the money in escrow until delivery."
    ],
    correctIndex: 1,
    explanation:
      "Correct answer: Money will be debited from your account. You never enter a UPI PIN or scan a payment QR code to receive money."
  },
  {
    id: "q2",
    topic: "KYC Phishing",
    question:
      "You receive an SMS: 'Your bank KYC expired. Account will be suspended in 2 hours. Click bit.ly/kyc-fix-now to verify.' What is the safest action?",
    sampleMessage:
      "Your bank KYC expired. Account will be suspended in 2 hours. Click bit.ly/kyc-fix-now.",
    options: [
      "Click the link quickly so your account is not blocked.",
      "Reply to the SMS with your PAN and Aadhaar numbers.",
      "Ignore the link and check KYC status directly in your bank's official app or branch.",
      "Install AnyDesk if a caller offers to complete KYC remotely."
    ],
    correctIndex: 2,
    explanation:
      "Urgent suspension threats paired with shortened links are classic KYC phishing. Always verify directly through your bank's official app, website, or branch."
  },
  {
    id: "q3",
    topic: "OTP Fraud",
    question:
      "A stranger calls saying they accidentally entered your phone number for a delivery and asks you to read out the 6-digit OTP you just received. What should you do?",
    options: [
      "Share the OTP because it is only for someone else's parcel.",
      "Refuse to share the OTP and end the call immediately.",
      "Share half the digits now and half after delivery.",
      "Forward the entire SMS to them on WhatsApp."
    ],
    correctIndex: 1,
    explanation:
      "Never share an OTP with anyone. Scammers use 'accidental OTP' stories to hijack accounts or authorize payments in your name."
  },
  {
    id: "q4",
    topic: "Fake Job Offers",
    question:
      "A Telegram message offers Rs. 3,500/day for liking social media posts, but asks for a Rs. 1,000 'refundable registration fee' first. How should you treat this?",
    options: [
      "Pay Rs. 1,000 since it says it is refundable.",
      "Pay using a friend's UPI ID to test if it works.",
      "Recognize it as a fake job/task scam and block the sender.",
      "Share your bank account details so they can deduct the fee from your first salary."
    ],
    correctIndex: 2,
    explanation:
      "Legitimate employers never ask candidates to pay registration, training, or task-activation fees."
  },
  {
    id: "q5",
    topic: "Lottery Scams",
    question:
      "An email congratulates you on winning a Rs. 10,00,000 international draw you never entered, and asks for Rs. 2,500 as 'processing tax'. Why is this fraudulent?",
    options: [
      "You cannot win a draw you never entered, and real prizes do not demand upfront fees.",
      "The processing tax is too low for a real lottery.",
      "International draws only message winners on Instagram.",
      "Real lotteries always ask for your UPI PIN instead of a transfer."
    ],
    correctIndex: 0,
    explanation:
      "Advance-fee lottery scams fabricate winnings and trick victims into paying fake taxes, customs, or processing charges."
  },
  {
    id: "q6",
    topic: "Fake Links & Websites",
    question:
      "Which of these URLs is the MOST suspicious indicator of a phishing link?",
    sampleMessage: "http://198.51.100.24/bank-login/verify-kyc",
    options: [
      "https://www.rbi.org.in",
      "http://198.51.100.24/bank-login/verify-kyc",
      "https://support.google.com",
      "https://www.wikipedia.org"
    ],
    correctIndex: 1,
    explanation:
      "Using an unencrypted HTTP raw IP address combined with sensitive keywords like 'bank-login' and 'verify-kyc' is a strong phishing signal."
  }
];

const LEARNING_LESSONS_HI = [
  {
    id: "upi-scams",
    title: "UPI धोखाधड़ी",
    category: "भुगतान ठगी",
    summary:
      "ठग नकली QR कोड, कलेक्ट रिक्वेस्ट और भ्रामक लिंक भेजकर पीड़ित को यह विश्वास दिलाते हैं कि उन्हें पैसे मिल रहे हैं, जबकि वास्तव में उनके खाते से पैसे कट जाते हैं।",
    redFlags: [
      "कोई पैसे या रिफंड पाने के लिए आपसे UPI PIN दर्ज करने या QR कोड स्कैन करने को कहे।",
      "'कैशबैक', 'रिफंड' या 'इनाम' के नाम पर अनजान UPI कलेक्ट रिक्वेस्ट आए।",
      "खरीदार या विक्रेता कॉल पर रखकर तुरंत भुगतान पूरा करने का दबाव डाले।"
    ],
    exampleType: "message",
    exampleMessage:
      "नमस्ते, मैं आपके सामान के लिए ₹4,500 एडवांस भेज रहा हूँ। पैसे तुरंत प्राप्त करने के लिए यह QR कोड स्कैन करें और अपना यूपीआई पिन दर्ज करें।",
    exampleExplanation:
      "UPI पर पैसे प्राप्त करने के लिए कभी भी QR कोड स्कैन करने या UPI PIN दर्ज करने की आवश्यकता नहीं होती। UPI PIN केवल पैसे भेजने के लिए होता है।",
    safetyTips: [
      "पैसे, रिफंड या कैशबैक पाने के लिए कभी भी UPI PIN दर्ज न करें।",
      "अनजान UPI कलेक्ट रिक्वेस्ट को तुरंत अस्वीकार करें।",
      "स्क्रीनशॉट पर भरोसा करने के बजाय अपने आधिकारिक UPI या बैंक ऐप में बैलेंस जांचें।"
    ]
  },
  {
    id: "kyc-phishing",
    title: "KYC फ़िशिंग",
    category: "पहचान प्रतिरूपण",
    summary:
      "धोखेबाज़ बैंक, टेलीकॉम कंपनी या वॉलेट सेवा बनकर संदेश भेजते हैं कि आपका KYC समाप्त हो गया है और खाता तुरंत बंद होने की धमकी देकर नकली लिंक पर क्लिक करवाते हैं।",
    redFlags: [
      "24 घंटे में बैंक खाता, सिम कार्ड या वॉलेट ब्लॉक होने की चेतावनी।",
      "PAN, आधार, कार्ड विवरण या नेट-बैंकिंग लॉगिन मांगने वाले अनजान लिंक।",
      "'KYC सत्यापन' के लिए AnyDesk या TeamViewer जैसे रिमोट-एक्सेस ऐप इंस्टॉल करने को कहना।"
    ],
    exampleType: "message",
    exampleMessage:
      "प्रिय ग्राहक, आपका बैंक केवाईसी समाप्त हो गया है! आज ही आपका खाता बंद हो जाएगा। तुरंत केवाईसी अपडेट करें: http://bit.ly/bank-kyc-verify-now",
    exampleExplanation:
      "इसमें नकली जल्दबाज़ी ('आज ही खाता बंद'), डर और आधिकारिक बैंक वेबसाइट के बजाय शॉर्ट किए गए लिंक का उपयोग किया गया है।",
    safetyTips: [
      "SMS या WhatsApp लिंक से KYC न करें; सीधे बैंक के आधिकारिक ऐप या शाखा से जांच करें।",
      "ग्राहक सहायता बनकर आने वाले किसी भी व्यक्ति के कहने पर स्क्रीन-शेयरिंग या APK ऐप इंस्टॉल न करें।",
      "जानकारी दर्ज करने से पहले प्रेषक और आधिकारिक डोमेन की पुष्टि करें।"
    ]
  },
  {
    id: "otp-fraud",
    title: "OTP धोखाधड़ी",
    category: "खाता हाइजैक",
    summary:
      "वन-टाइम पासवर्ड (OTP) आपके बैंक लेनदेन और लॉगिन की अंतिम सुरक्षा कुंजी है। ठग अलग-अलग बहाने बनाकर आपसे यह कोड पूछते हैं।",
    redFlags: [
      "कॉलर कहे कि उसने 'गलती से' आपके नंबर पर OTP भेज दिया है और कोड बताने को कहे।",
      "नकली डिलीवरी एजेंट ऑर्डर कैंसिल करने के बहाने OTP मांगे।",
      "विफल लेनदेन ठीक करने के नाम पर 4 से 8 अंकों का सत्यापन कोड मांगा जाए।"
    ],
    exampleType: "message",
    exampleMessage:
      "अति आवश्यक: आपका कूरियर पार्सल गोदाम में रुका है। डिलीवरी की पुष्टि के लिए अपने नंबर पर आया 6-अंकीय ओटीपी बताएं 482910।",
    exampleExplanation:
      "असली कूरियर सेवाएं पार्सल रोकने या वापस करने के नाम पर बैंकिंग या लॉगिन OTP नहीं मांगतीं। यह OTP किसी पैसे के लेनदेन या अकाउंट लॉगिन को मंजूरी दे सकता है।",
    safetyTips: [
      "हर OTP को अपने ATM PIN की तरह गोपनीय रखें—किसी से साझा न करें।",
      "SMS पूरा पढ़ें: बैंक स्पष्ट लिखते हैं कि OTP किस कार्य (जैसे पैसे कटने) के लिए है।",
      "यदि खाता प्रभावित होने का संदेह हो तो तुरंत बैंक को सूचित करें।"
    ]
  },
  {
    id: "fake-job-offers",
    title: "नकली नौकरी के प्रस्ताव",
    category: "रोज़गार व टास्क ठगी",
    summary:
      "ठग घर बैठे वीडियो लाइक करने या सरल कार्यों के बदले बड़ी दैनिक कमाई का लालच देते हैं और फिर रजिस्ट्रेशन शुल्क या सिक्योरिटी डिपॉज़िट मांगते हैं।",
    redFlags: [
      "WhatsApp या Telegram पर बिना आवेदन के आसान काम से हजारों रुपये रोज़ कमाने का प्रस्ताव।",
      "कमाई निकालने से पहले 'रजिस्ट्रेशन शुल्क', 'ट्रेनिंग फीस' या 'टास्क रीचार्ज' मांगना।",
      "बिना आधिकारिक साक्षात्कार या कंपनी ईमेल के केवल चैट पर भर्ती की पुष्टि।"
    ],
    exampleType: "message",
    exampleMessage:
      "बधाई हो! यूट्यूब वीडियो लाइक करके ₹3,000/दिन कमाने के लिए आपका चयन हुआ है। टास्क आईडी सक्रिय करने के लिए UPI से ₹999 रजिस्ट्रेशन शुल्क का भुगतान करें।",
    exampleExplanation:
      "असली नियोक्ता कर्मचारियों को वेतन देते हैं—नौकरी या टास्क शुरू करने के लिए पहले पैसे नहीं मांगते।",
    safetyTips: [
      "नौकरी, इंटरव्यू या 'टास्क कमाई' अनलॉक करने के लिए कभी पैसे न दें।",
      "कंपनी के आधिकारिक करियर पेज से भर्ती की पुष्टि करें।",
      "गारंटीड दैनिक आय का वादा करने वाले अनजान Telegram/WhatsApp समूहों से बचें।"
    ]
  },
  {
    id: "lottery-scams",
    title: "लॉटरी और इनाम धोखाधड़ी",
    category: "एडवांस-फीस ठगी",
    summary:
      "पीड़ित को बताया जाता है कि उसने कोई बड़ा नकद इनाम या लॉटरी जीती है जिसमें उसने कभी भाग ही नहीं लिया, और इनाम पाने के लिए टैक्स या प्रोसेसिंग शुल्क मांगा जाता है।",
    redFlags: [
      "ऐसे किसी कॉन्टेस्ट या लॉटरी में जीतने का संदेश जिसमें आपने भाग नहीं लिया।",
      "पुरस्कार जारी करने से पहले 'प्रोसेसिंग शुल्क', 'GST' या 'डिलीवरी चार्ज' मांगना।",
      "जीत को गुप्त रखने और सीमित समय में पैसे भेजने का दबाव।"
    ],
    exampleType: "message",
    exampleMessage:
      "बधाई हो! आप हमारे वार्षिक लकी ड्रॉ में ₹25,00,000 की लॉटरी जीत गए हैं! इनाम पाने के लिए तुरंत ₹2,500 प्रोसेसिंग शुल्क भेजें।",
    exampleExplanation:
      "जिस लॉटरी में आपने भाग नहीं लिया उसे आप जीत नहीं सकते, और असली पुरस्कार कभी पहले से शुल्क नहीं मांगते।",
    safetyTips: [
      "अप्रत्याशित इनाम या लकी ड्रॉ संदेशों को हटा दें और प्रेषक को ब्लॉक करें।",
      "इनाम पाने के लिए कभी भी प्रोसेसिंग शुल्क या टैक्स न भेजें।",
      "इनाम क्लेम फॉर्म पर बैंक खाता संख्या या पहचान दस्तावेज़ साझा न करें।"
    ]
  },
  {
    id: "fake-links",
    title: "नकली लिंक और वेबसाइट",
    category: "दुर्भावनापूर्ण URL",
    summary:
      "फ़िशिंग लिंक मिलती-जुलती स्पेलिंग, URL शॉर्टनर, IP पते या भ्रामक सबडोमेन का उपयोग करके पासवर्ड और बैंकिंग जानकारी चुराने की कोशिश करते हैं।",
    redFlags: [
      "ब्रांड के नाम की गलत वर्तनी जैसे 'arnazon-verify.com' या अतिरिक्त शब्द जैसे 'bank-secure-login.xyz'।",
      "अत्यावश्यक SMS/WhatsApp में असली पता छिपाने वाले शॉर्ट लिंक (bit.ly, tinyurl)।",
      "सीधे IP पते (http://192.168...), '@' चिह्न या बिना HTTPS वाले संदिग्ध लिंक।"
    ],
    exampleType: "url",
    exampleMessage: "http://secure-bank-kyc-update.login-verify.example.com/auth",
    exampleExplanation:
      "'.com' से ठीक पहले वाला असली मूल डोमेन यहाँ 'example.com' है, जबकि 'secure-bank-kyc-update.login-verify' केवल नकली सबडोमेन हैं।",
    safetyTips: [
      "हमेशा '.com', '.in' आदि से ठीक पहले वाले मुख्य डोमेन नाम की जांच करें।",
      "बैंकिंग या खाता चेतावनी संदेशों में शॉर्ट लिंक पर क्लिक करने से बचें।",
      "आधिकारिक वेबसाइट का पता स्वयं टाइप करके या बुकमार्क से खोलें।"
    ]
  }
];

const QUIZ_QUESTIONS_HI = [
  {
    id: "q1",
    topic: "UPI धोखाधड़ी",
    question:
      "आपने ऑनलाइन कुर्सी बेचने का विज्ञापन डाला। खरीदार QR कोड भेजकर कहता है: '₹2,000 एडवांस पाने के लिए इसे स्कैन करें और UPI PIN डालें।' ऐसा करने पर क्या होगा?",
    sampleMessage: "₹2,000 तुरंत पाने के लिए QR कोड स्कैन करें और UPI PIN दर्ज करें।",
    options: [
      "आपके बैंक खाते में ₹2,000 सुरक्षित जमा हो जाएंगे।",
      "पैसे मिलने के बजाय आपके बैंक खाते से पैसे कट जाएंगे।",
      "आपका UPI ऐप बिना पैसे ट्रांसफर किए पहचान सत्यापित करेगा।",
      "बैंक डिलीवरी तक पैसे सुरक्षित रखेगा।"
    ],
    correctIndex: 1,
    explanation:
      "सही उत्तर: आपके खाते से पैसे कट जाएंगे। पैसे प्राप्त करने के लिए कभी भी UPI PIN नहीं डाला जाता और न ही पेमेंट QR कोड स्कैन किया जाता है।"
  },
  {
    id: "q2",
    topic: "KYC फ़िशिंग",
    question:
      "आपको SMS आता है: 'आपका बैंक KYC समाप्त हो गया है। 2 घंटे में खाता बंद होगा। bit.ly/kyc-fix-now पर क्लिक करें।' सबसे सुरक्षित कदम क्या है?",
    sampleMessage: "आपका बैंक KYC समाप्त हो गया है। bit.ly/kyc-fix-now पर क्लिक करें।",
    options: [
      "खाता बंद होने से बचाने के लिए तुरंत लिंक पर क्लिक करें।",
      "SMS के जवाब में अपना PAN और आधार नंबर भेजें।",
      "लिंक को अनदेखा करें और बैंक के आधिकारिक ऐप या शाखा में जाकर KYC जांचें।",
      "यदि कॉलर कहे तो रिमोट KYC के लिए AnyDesk इंस्टॉल करें।"
    ],
    correctIndex: 2,
    explanation:
      "खाता बंद होने की धमकी और शॉर्ट लिंक KYC फ़िशिंग की पहचान हैं। हमेशा आधिकारिक बैंक ऐप, वेबसाइट या शाखा से पुष्टि करें।"
  },
  {
    id: "q3",
    topic: "OTP धोखाधड़ी",
    question:
      "एक अनजान कॉलर कहता है कि उसने डिलीवरी के लिए गलती से आपका नंबर डाल दिया है और आपसे अभी आया 6-अंकीय OTP बताने को कहता है। आपको क्या करना चाहिए?",
    options: [
      "OTP बता दें क्योंकि यह किसी और के पार्सल का है।",
      "OTP बताने से मना करें और तुरंत कॉल काट दें।",
      "अभी आधे अंक बताएं और बाकी डिलीवरी के बाद।",
      "पूरा SMS WhatsApp पर फॉरवर्ड कर दें।"
    ],
    correctIndex: 1,
    explanation:
      "किसी के साथ कभी भी OTP साझा न करें। ठग 'गलत नंबर' का बहाना बनाकर खाता हाईजैक या भुगतान अधिकृत करते हैं।"
  },
  {
    id: "q4",
    topic: "नकली नौकरी के प्रस्ताव",
    question:
      "एक Telegram संदेश पोस्ट लाइक करने के लिए ₹3,500/दिन देने का वादा करता है, लेकिन पहले ₹1,000 'रिफंडेबल रजिस्ट्रेशन शुल्क' मांगता है। आप इसे कैसे समझेंगे?",
    options: [
      "₹1,000 दे दें क्योंकि यह रिफंडेबल बताया गया है।",
      "जांचने के लिए दोस्त की UPI ID से भुगतान करें।",
      "इसे नकली नौकरी/टास्क ठगी पहचानें और प्रेषक को ब्लॉक करें।",
      "अपने बैंक खाते की जानकारी दें ताकि वे पहली सैलरी से शुल्क काट लें।"
    ],
    correctIndex: 2,
    explanation:
      "असली नियोक्ता कभी भी रजिस्ट्रेशन, ट्रेनिंग या टास्क सक्रिय करने के लिए शुल्क नहीं मांगते।"
  },
  {
    id: "q5",
    topic: "लॉटरी और इनाम धोखाधड़ी",
    question:
      "एक ईमेल आपको ₹10,00,000 का अंतरराष्ट्रीय ड्रॉ जीतने की बधाई देता है जिसमें आपने भाग नहीं लिया, और 'प्रोसेसिंग टैक्स' के रूप में ₹2,500 मांगता है। यह धोखाधड़ी क्यों है?",
    options: [
      "आप बिना भाग लिए कोई ड्रॉ नहीं जीत सकते, और असली इनाम पहले पैसे नहीं मांगते।",
      "प्रोसेसिंग टैक्स असली लॉटरी के लिए बहुत कम है।",
      "अंतरराष्ट्रीय ड्रॉ केवल Instagram पर विजेताओं को संदेश भेजते हैं।",
      "असली लॉटरी में ट्रांसफर के बजाय UPI PIN मांगा जाता है।"
    ],
    correctIndex: 0,
    explanation:
      "एडवांस-फीस लॉटरी ठगी में नकली जीत बताकर टैक्स या प्रोसेसिंग शुल्क के नाम पर पैसे ठगे जाते हैं।"
  },
  {
    id: "q6",
    topic: "नकली लिंक और वेबसाइट",
    question: "इनमें से कौन-सा URL फ़िशिंग लिंक का सबसे संदिग्ध संकेत है?",
    sampleMessage: "http://198.51.100.24/bank-login/verify-kyc",
    options: [
      "https://www.rbi.org.in",
      "http://198.51.100.24/bank-login/verify-kyc",
      "https://support.google.com",
      "https://www.wikipedia.org"
    ],
    correctIndex: 1,
    explanation:
      "बिना HTTPS वाले कच्चे IP पते के साथ 'bank-login' और 'verify-kyc' जैसे शब्दों का उपयोग फ़िशिंग का मजबूत संकेत है।"
  }
];

const LEARNING_LESSONS_TE = [
  {
    id: "upi-scams",
    title: "UPI మోసాలు",
    category: "చెల్లింపు మోసం",
    summary:
      "మోసగాళ్లు నకిలీ QR కోడ్‌లు, UPI కలెక్ట్ రిక్వెస్ట్‌లు పంపి మీరు డబ్బు పొందుతున్నారని నమ్మించి, నిజానికి మీ ఖాతా నుండి డబ్బు కట్ అయ్యేలా చేస్తారు.",
    redFlags: [
      "డబ్బు లేదా రీఫండ్ పొందడానికి UPI PIN నమోదు చేయమని లేదా QR కోడ్ స్కాన్ చేయమని చెప్పడం.",
      "'క్యాష్‌బ్యాక్', 'రీఫండ్' లేదా 'బహుమతి' పేరుతో అనుకోని UPI కలెక్ట్ రిక్వెస్ట్ రావడం.",
      "చెల్లింపు సమయంలో ఫోన్ కాల్‌లో ఉంచి వెంటనే చేయమని ఒత్తిడి చేయడం."
    ],
    exampleType: "message",
    exampleMessage:
      "హాయ్, మీ OLX వస్తువు కోసం రూ.4,500 అడ్వాన్స్ పంపుతున్నాను. వెంటనే డబ్బు పొందడానికి ఈ QR కోడ్ స్కాన్ చేసి మీ యూపీఐ పిన్ నమోదు చేయండి.",
    exampleExplanation:
      "UPI లో డబ్బు పొందడానికి ఎప్పుడూ QR కోడ్ స్కాన్ చేయడం లేదా UPI PIN నమోదు చేయడం అవసరం లేదు. UPI PIN కేవలం డబ్బు పంపడానికి మాత్రమే.",
    safetyTips: [
      "డబ్బు, రీఫండ్ లేదా క్యాష్‌బ్యాక్ పొందడానికి ఎప్పుడూ UPI PIN నమోదు చేయవద్దు.",
      "తెలియని UPI కలెక్ట్ అభ్యర్థనలను వెంటనే తిరస్కరించండి.",
      "స్క్రీన్‌షాట్‌లను నమ్మకుండా మీ అధికారిక UPI లేదా బ్యాంక్ యాప్‌లో బ్యాలెన్స్ తనిఖీ చేయండి."
    ]
  },
  {
    id: "kyc-phishing",
    title: "KYC ఫిషింగ్",
    category: "నకిలీ గుర్తింపు మోసం",
    summary:
      "బ్యాంకు లేదా టెలికాం సంస్థల పేరుతో మీ KYC గడువు ముగిసిందని, ఖాతా బ్లాక్ అవుతుందని భయపెట్టి నకిలీ లింక్‌లపై క్లిక్ చేయిస్తారు.",
    redFlags: [
      "24 గంటల్లో బ్యాంక్ ఖాతా, సిమ్ కార్డ్ లేదా వాలెట్ బ్లాక్ అవుతుందని అత్యవసర హెచ్చరికలు.",
      "PAN, ఆధార్, కార్డ్ వివరాలు లేదా నెట్-బ్యాంకింగ్ లాగిన్ అడిగే అనధికార వెబ్‌సైట్ లింక్‌లు.",
      "'KYC ధృవీకరణ' కోసం AnyDesk లేదా TeamViewer వంటి రిమోట్-యాక్సెస్ యాప్‌లు ఇన్‌స్టాల్ చేయమని చెప్పడం."
    ],
    exampleType: "message",
    exampleMessage:
      "ప్రియమైన కస్టమర్, మీ బ్యాంక్ కేవైసీ గడువు ముగిసింది! ఈ రోజే ఖాతా బ్లాక్ అవుతుంది. వెంటనే అప్‌డేట్ చేయండి: http://bit.ly/bank-kyc-verify-now",
    exampleExplanation:
      "ఇందులో కృత్రిమ అత్యవసరత ('ఈ రోజే ఖాతా బ్లాక్'), భయం మరియు అధికారిక బ్యాంక్ డొమైన్‌కు బదులు షార్ట్ చేసిన లింక్ ఉన్నాయి.",
    safetyTips: [
      "KYC కోసం SMS లేదా WhatsApp లింక్‌లను పట్టించుకోకండి; అధికారిక బ్యాంక్ యాప్ లేదా బ్రాంచ్ ద్వారా తనిఖీ చేయండి.",
      "కస్టమర్ కేర్ పేరుతో తెలియని వ్యక్తులు పంపే స్క్రీన్-షేరింగ్ లేదా APK ఫైల్‌లను ఇన్‌స్టాల్ చేయవద్దు.",
      "వివరాలు ఇచ్చే ముందు పంపినవారి ID మరియు అధికారిక డొమైన్‌ను సరిచూసుకోండి."
    ]
  },
  {
    id: "otp-fraud",
    title: "OTP మోసం",
    category: "ఖాతా ఆక్రమణ",
    summary:
      "బ్యాంక్ బదిలీలు మరియు లాగిన్‌లకు OTP చివరి భద్రతా తాళం లాంటిది. మోసగాళ్లు రకరకాల కారణాలు చెప్పి ఆ కోడ్‌ను మీ నుండి తెలుసుకుంటారు.",
    redFlags: [
      "'పొరపాటున' మీ నంబర్‌కు OTP వచ్చిందని చెప్పి ఆ కోడ్ చెప్పమని అడగడం.",
      "ఆర్డర్ రద్దు చేయడానికి లేదా డెలివరీ కోసం OTP అడిగే నకిలీ ఏజెంట్లు.",
      "విఫలమైన చెల్లింపును సరిచేయడానికి 4 నుండి 8 అంకెల కోడ్ చెప్పమని కోరడం."
    ],
    exampleType: "message",
    exampleMessage:
      "అత్యవసరం: మీ కొరియర్ పార్శిల్ వేర్‌హౌస్‌లో ఆగిపోయింది. డెలివరీ నిర్ధారణ కోసం మీ నంబర్‌కు వచ్చిన 6-అంకెల ఓటీపీ చెప్పండి 482910.",
    exampleExplanation:
      "నిజమైన కొరియర్ సంస్థలు పార్శిల్ నిలిపివేత పేరుతో బ్యాంకింగ్ లేదా లాగిన్ OTP అడగవు. ఆ OTP డబ్బు బదిలీని అనుమతించవచ్చు.",
    safetyTips: [
      "ప్రతి OTP ని మీ ATM PIN లాగా రహస్యంగా ఉంచండి—ఎవరితోనూ పంచుకోవద్దు.",
      "SMS ను పూర్తిగా చదవండి: ఆ OTP ఏ లావాదేవీకి సంబంధించినదో బ్యాంక్ స్పష్టంగా పేర్కొంటుంది.",
      "ఖాతా ప్రమాదంలో ఉందనిపిస్తే వెంటనే బ్యాంక్‌కు తెలియజేయండి."
    ]
  },
  {
    id: "fake-job-offers",
    title: "నకిలీ ఉద్యోగ ఆఫర్లు",
    category: "ఉద్యోగ & టాస్క్ మోసం",
    summary:
      "వీడియోలకు లైక్ చేయడం వంటి సులభమైన వర్క్-ఫ్రమ్-హోమ్ పనులకు భారీ రోజువారీ జీతం ఇస్తామని ఆశ చూపి, రిజిస్ట్రేషన్ లేదా డిపాజిట్ ఫీజులు వసూలు చేస్తారు.",
    redFlags: [
      "WhatsApp లేదా Telegram లో దరఖాస్తు లేకుండానే సులభమైన పనికి భారీ రోజువారీ ఆదాయం ఆఫర్.",
      "డబ్బు విత్‌డ్రా చేయడానికి ముందు 'రిజిస్ట్రేషన్ ఫీజు' లేదా 'సెక్యూరిటీ డిపాజిట్' కట్టమని కోరడం.",
      "అధికారిక ఇంటర్వ్యూ లేకుండా కేవలం చాట్ ద్వారానే ఎంపికైనట్లు చెప్పడం."
    ],
    exampleType: "message",
    exampleMessage:
      "అభినందనలు! యూట్యూబ్ వీడియోలు లైక్ చేస్తూ రోజుకు రూ.3,000 సంపాదించే వర్క్-ఫ్రమ్-హోమ్ పనికి మీరు ఎంపికయ్యారు. టాస్క్ ID కోసం UPI ద్వారా రూ.999 రిజిస్ట్రేషన్ ఫీజు చెల్లించండి.",
    exampleExplanation:
      "నిజమైన సంస్థలు ఉద్యోగులకు జీతం ఇస్తాయి—పని ప్రారంభించడానికి ముందు రిజిస్ట్రేషన్ ఫీజు వసూలు చేయవు.",
    safetyTips: [
      "ఉద్యోగం, ఇంటర్వ్యూ లేదా 'టాస్క్ ఆదాయం' కోసం ఎప్పుడూ డబ్బు చెల్లించవద్దు.",
      "సంస్థ అధికారిక కెరీర్స్ వెబ్‌సైట్ ద్వారా రిక్రూటర్లను ధృవీకరించండి.",
      "ఖచ్చితమైన రోజువారీ ఆదాయం హామీ ఇచ్చే తెలియని Telegram/WhatsApp గ్రూపులను నమ్మవద్దు."
    ]
  },
  {
    id: "lottery-scams",
    title: "లాటరీ & బహుమతి మోసాలు",
    category: "ముందస్తు ఫీజు మోసం",
    summary:
      "మీరు ఎన్నడూ పాల్గొనని లాటరీ లేదా లక్కీ డ్రాలో భారీ నగదు గెలిచారని చెప్పి, బహుమతి విడుదల చేయడానికి పన్నులు లేదా ప్రాసెసింగ్ ఫీజు చెల్లించమని మోసం చేస్తారు.",
    redFlags: [
      "మీరు పాల్గొనని పోటీ, లాటరీ లేదా గివ్‌అవేలో గెలిచినట్లు సందేశాలు.",
      "బహుమతి పొందడానికి ముందుగా 'ప్రాసెసింగ్ ఫీజు', 'GST' లేదా 'డెలివరీ ఛార్జ్' అడగడం.",
      "విషయాన్ని రహస్యంగా ఉంచి త్వరగా డబ్బు పంపమని ఒత్తిడి చేయడం."
    ],
    exampleType: "message",
    exampleMessage:
      "అభినందనలు! మా వార్షిక లక్కీ డ్రాలో మీరు రూ.25,00,000 లాటరీ గెలిచారు! బహుమతి పొందడానికి వెంటనే రూ.2,500 ప్రాసెసింగ్ ఫీజు చెల్లించండి.",
    exampleExplanation:
      "మీరు పాల్గొనని లాటరీని గెలవలేరు, మరియు నిజమైన బహుమతులకు విజేత ముందుగా డబ్బు చెల్లించాల్సిన అవసరం ఉండదు.",
    safetyTips: [
      "అనుకోకుండా వచ్చే బహుమతి లేదా లక్కీ డ్రా సందేశాలను తొలగించి బ్లాక్ చేయండి.",
      "బహుమతి కోసం ఎప్పుడూ ప్రాసెసింగ్ ఫీజులు లేదా పన్నులు పంపవద్దు.",
      "బహుమతి ఫారమ్‌లలో బ్యాంక్ ఖాతా లేదా గుర్తింపు పత్రాల వివరాలు ఇవ్వవద్దు."
    ]
  },
  {
    id: "fake-links",
    title: "నకిలీ లింక్‌లు & వెబ్‌సైట్లు",
    category: "హానికర URL లు",
    summary:
      "ఫిషింగ్ లింక్‌లు ప్రముఖ బ్రాండ్ల పేర్లను పోలిన స్పెల్లింగ్‌లు, URL షార్ట్‌నర్లు, IP చిరునామాలు లేదా మోసపూరిత సబ్‌డొమైన్‌లను ఉపయోగించి లాగిన్ వివరాలు దొంగిలిస్తాయి.",
    redFlags: [
      "'arnazon-verify.com' వంటి తప్పు స్పెల్లింగ్ బ్రాండ్ పేర్లు లేదా 'bank-secure-login.xyz' వంటి అదనపు పదాలు.",
      "అసలు వెబ్‌సైట్‌ను దాచే షార్ట్‌నర్ లింక్‌లు (bit.ly, tinyurl).",
      "నేరుగా IP చిరునామా (http://192.168...), '@' గుర్తు లేదా HTTPS లేని లింక్‌లు."
    ],
    exampleType: "url",
    exampleMessage: "http://secure-bank-kyc-update.login-verify.example.com/auth",
    exampleExplanation:
      "'.com' కు ముందు ఉన్న అసలు రూట్ డొమైన్ ఇక్కడ 'example.com' మాత్రమే; 'secure-bank-kyc-update.login-verify' అనేవి నమ్మించేందుకు పెట్టిన నకిలీ సబ్‌డొమైన్‌లు.",
    safetyTips: [
      "'.com', '.in' వంటి వాటికి ముందు ఉన్న అసలు ప్రధాన డొమైన్ పేరును ఎప్పుడూ గమనించండి.",
      "బ్యాంకింగ్ లేదా ఖాతా హెచ్చరిక సందేశాలలోని షార్ట్ లింక్‌లపై క్లిక్ చేయవద్దు.",
      "అధికారిక వెబ్‌సైట్ చిరునామాను స్వయంగా టైప్ చేసి లేదా సేవ్ చేసిన బుక్‌మార్క్ ద్వారా తెరవండి."
    ]
  }
];

const QUIZ_QUESTIONS_TE = [
  {
    id: "q1",
    topic: "UPI మోసాలు",
    question:
      "మీరు ఆన్‌లైన్‌లో కుర్చీ అమ్మకానికి పెట్టారు. ఒక కొనుగోలుదారు QR కోడ్ పంపి 'రూ.2,000 అడ్వాన్స్ పొందడానికి దీన్ని స్కాన్ చేసి మీ UPI PIN నమోదు చేయండి' అంటారు. అలా చేస్తే ఏమవుతుంది?",
    sampleMessage: "రూ.2,000 వెంటనే పొందడానికి QR కోడ్ స్కాన్ చేసి UPI PIN నమోదు చేయండి.",
    options: [
      "మీ బ్యాంక్ ఖాతాలో రూ.2,000 సురక్షితంగా జమ అవుతుంది.",
      "డబ్బు రావడానికి బదులుగా మీ బ్యాంక్ ఖాతా నుండి డబ్బు కట్ అవుతుంది.",
      "డబ్బు బదిలీ కాకుండా మీ UPI యాప్ గుర్తింపును ధృవీకరిస్తుంది.",
      "డెలివరీ అయ్యే వరకు బ్యాంక్ డబ్బును భద్రపరుస్తుంది."
    ],
    correctIndex: 1,
    explanation:
      "సరైన సమాధానం: మీ ఖాతా నుండి డబ్బు కట్ అవుతుంది. డబ్బు పొందడానికి ఎప్పుడూ UPI PIN నమోదు చేయరు లేదా చెల్లింపు QR కోడ్ స్కాన్ చేయరు."
  },
  {
    id: "q2",
    topic: "KYC ఫిషింగ్",
    question:
      "మీకు SMS వచ్చింది: 'మీ బ్యాంక్ KYC గడువు ముగిసింది. 2 గంటల్లో ఖాతా బ్లాక్ అవుతుంది. bit.ly/kyc-fix-now క్లిక్ చేయండి.' సురక్షితమైన చర్య ఏది?",
    sampleMessage: "మీ బ్యాంక్ KYC గడువు ముగిసింది. bit.ly/kyc-fix-now పై క్లిక్ చేయండి.",
    options: [
      "ఖాతా బ్లాక్ కాకుండా ఉండటానికి వెంటనే లింక్‌పై క్లిక్ చేయడం.",
      "SMS కు ప్రత్యుత్తరంగా మీ PAN మరియు ఆధార్ నంబర్లు పంపడం.",
      "లింక్‌ను విస్మరించి మీ బ్యాంక్ అధికారిక యాప్ లేదా బ్రాంచ్ ద్వారా KYC స్థితిని తనిఖీ చేయడం.",
      "కస్టమర్ కేర్ కోరితే AnyDesk ఇన్‌స్టాల్ చేయడం."
    ],
    correctIndex: 2,
    explanation:
      "ఖాతా బ్లాక్ హెచ్చరికలు మరియు షార్ట్ లింక్‌లు KYC ఫిషింగ్ సంకేతాలు. ఎల్లప్పుడూ అధికారిక యాప్, వెబ్‌సైట్ లేదా బ్రాంచ్ ద్వారా నిర్ధారించుకోండి."
  },
  {
    id: "q3",
    topic: "OTP మోసం",
    question:
      "డెలివరీ కోసం పొరపాటున మీ నంబర్ ఇచ్చానని చెబుతూ ఒక అపరిచితుడు ఇప్పుడే మీకు వచ్చిన 6-అంకెల OTP చెప్పమని అడిగితే మీరు ఏమి చేయాలి?",
    options: [
      "అది వేరొకరి పార్శిల్ కోసం కాబట్టి OTP చెప్పేయడం.",
      "OTP చెప్పడానికి నిరాకరించి వెంటనే కాల్ కట్ చేయడం.",
      "ఇప్పుడు సగం అంకెలు, డెలివరీ తర్వాత మిగతావి చెప్పడం.",
      "మొత్తం SMS ను WhatsApp లో ఫార్వర్డ్ చేయడం."
    ],
    correctIndex: 1,
    explanation:
      "ఎవరితోనూ ఎప్పుడూ OTP పంచుకోవద్దు. మోసగాళ్లు 'పొరపాటు OTP' కథలతో ఖాతాలను ఆక్రమిస్తారు లేదా డబ్బు దోచుకుంటారు."
  },
  {
    id: "q4",
    topic: "నకిలీ ఉద్యోగ ఆఫర్లు",
    question:
      "ఒక Telegram సందేశం పోస్ట్‌లకు లైక్ చేసినందుకు రోజుకు రూ.3,500 ఇస్తామని చెబుతూ, ముందుగా రూ.1,000 'రీఫండబుల్ రిజిస్ట్రేషన్ ఫీజు' అడుగుతుంది. దీనిని ఎలా పరిగణించాలి?",
    options: [
      "రీఫండబుల్ అన్నారు కాబట్టి రూ.1,000 చెల్లించడం.",
      "పనిచేస్తుందో లేదో చూడటానికి స్నేహితుడి UPI ID తో చెల్లించడం.",
      "దీనిని నకిలీ ఉద్యోగ/టాస్క్ మోసంగా గుర్తించి పంపినవారిని బ్లాక్ చేయడం.",
      "మొదటి జీతం నుండి ఫీజు తీసుకునేలా బ్యాంక్ వివరాలు ఇవ్వడం."
    ],
    correctIndex: 2,
    explanation:
      "నిజమైన సంస్థలు రిజిస్ట్రేషన్, శిక్షణ లేదా టాస్క్ ప్రారంభ ఫీజులను ఎప్పుడూ అడగవు."
  },
  {
    id: "q5",
    topic: "లాటరీ & బహుమతి మోసాలు",
    question:
      "మీరు ఎప్పుడూ పాల్గొనని అంతర్జాతీయ డ్రాలో రూ.10,00,000 గెలిచారని, 'ప్రాసెసింగ్ ట్యాక్స్' కోసం రూ.2,500 పంపమని ఇమెయిల్ వస్తే అది ఎందుకు మోసం?",
    options: [
      "పాల్గొనని డ్రాను మీరు గెలవలేరు మరియు నిజమైన బహుమతులు ముందస్తు ఫీజులు అడగవు.",
      "నిజమైన లాటరీకి ప్రాసెసింగ్ ట్యాక్స్ చాలా తక్కువగా ఉంది.",
      "అంతర్జాతీయ డ్రాలు కేవలం Instagram లో మాత్రమే సందేశం పంపుతాయి.",
      "నిజమైన లాటరీలు ఎప్పుడూ UPI PIN అడుగుతాయి."
    ],
    correctIndex: 0,
    explanation:
      "ముందస్తు ఫీజు లాటరీ మోసాలలో నకిలీ గెలుపు చూపించి పన్ను లేదా ప్రాసెసింగ్ ఛార్జీల పేరుతో డబ్బు వసూలు చేస్తారు."
  },
  {
    id: "q6",
    topic: "నకిలీ లింక్‌లు & వెబ్‌సైట్లు",
    question: "వీటిలో ఏ URL ఫిషింగ్ లింక్‌కు అత్యంత అనుమానాస్పద సంకేతం?",
    sampleMessage: "http://198.51.100.24/bank-login/verify-kyc",
    options: [
      "https://www.rbi.org.in",
      "http://198.51.100.24/bank-login/verify-kyc",
      "https://support.google.com",
      "https://www.wikipedia.org"
    ],
    correctIndex: 1,
    explanation:
      "HTTPS లేని నేరుగా IP చిరునామాతో పాటు 'bank-login' మరియు 'verify-kyc' వంటి పదాలు ఉండటం బలమైన ఫిషింగ్ సంకేతం."
  }
];

const LESSONS_BY_LANG = {
  en: LEARNING_LESSONS,
  hi: LEARNING_LESSONS_HI,
  te: LEARNING_LESSONS_TE
};

const QUIZZES_BY_LANG = {
  en: QUIZ_QUESTIONS,
  hi: QUIZ_QUESTIONS_HI,
  te: QUIZ_QUESTIONS_TE
};

export function getLearningContent(language) {
  return {
    lessons: LESSONS_BY_LANG[language] || LEARNING_LESSONS,
    questions: QUIZZES_BY_LANG[language] || QUIZ_QUESTIONS
  };
}
