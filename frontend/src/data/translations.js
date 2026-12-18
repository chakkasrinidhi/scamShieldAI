export const LANGUAGE_OPTIONS = [
  { code: "en", label: "English" },
  { code: "hi", label: "हिन्दी (Hindi)" },
  { code: "te", label: "తెలుగు (Telugu)" }
];

export const TRANSLATIONS = {
  en: {
    appTitle: "Scam Shield AI",
    appSubtitle: "Digital Safety Companion",
    languageLabel: "Language",
    heroBadge: "Multilingual Cyber Protection • EN / HI / TE",
    heroTitle: "Stay Safe From Online Scams",
    heroSubtitle:
      "Your intelligent digital safety companion. Detect threats, understand risks, and take action before it's too late.",
    heroCtaAnalyze: "Analyze a Message",
    heroCtaEmergency: "Emergency Help (1930)",
    heroTrustItems: [
      "English • हिन्दी • తెలుగు",
      "Transparent Rule-Based Checks",
      "Privacy-First Browser Session",
      "India 1930 & Bank Reporting Ready"
    ],
    featuresHeading: "Complete 9-Module Protection Suite",
    featuresSubheading:
      "Inspect suspicious messages and links, learn scam tactics, check incident impact, and prepare clear cybercrime reports.",
    featureCards: [
      {
        id: "message",
        title: "Message Analysis",
        description: "Scan SMS, WhatsApp, or email text for OTP theft, KYC traps, and urgency cues."
      },
      {
        id: "url",
        title: "URL Analysis",
        description: "Inspect suspicious domains, raw IPs, @ tricks, punycode, and URL shorteners."
      },
      {
        id: "screenshot",
        title: "Screenshot OCR",
        description: "Upload PNG/JPG scam screenshots, extract text with OCR, edit, and analyze."
      },
      {
        id: "learn",
        title: "Learning Zone",
        description: "Explore 6 interactive scam awareness lessons and test yourself with a quiz."
      },
      {
        id: "emergency",
        title: "Emergency Response Assistant",
        description: "Get immediate step-by-step action guidance for bank accounts, cards, phones, and scam reporting."
      },
      {
        id: "impact",
        title: "Scam Impact Checker",
        description: "Assess financial, identity, account, device, and personal data exposure risks."
      },
      {
        id: "patterns",
        title: "Scam Pattern Intelligence",
        description: "Inspect 10 scam categories, manipulation tactics, and local browser statistics."
      },
      {
        id: "report",
        title: "Evidence Collection & Cybercrime Report Assistant",
        description: "Organize incident facts, track evidence, and export or print an official summary."
      },
      {
        id: "audio",
        title: "Voice Recorder & Audio Analyzer",
        description: "Record or upload suspicious voice messages, convert speech into text and inspect potential scam indicators."
      }
    ],
    tabs: {
      message: "Message Analysis",
      url: "URL Analysis",
      screenshot: "Screenshot OCR",
      learn: "Learning Zone",
      emergency: "Emergency Response Assistant",
      impact: "Scam Impact Checker",
      patterns: "Scam Pattern Intelligence",
      report: "Evidence Collection & Cybercrime Report Assistant",
      audio: "Voice Recorder & Audio Analyzer"
    },
    messagePlaceholder: "Paste your suspicious message here...",
    urlPlaceholder: "Paste suspicious website link here...",
    analyzeNow: "Analyze Now",
    analyzing: "Analyzing...",
    uploadPrompt: "Upload a screenshot (PNG, JPG, JPEG)",
    uploadSelectedPrefix: "Selected: ",
    uploadSubtitle: "Click to choose an image file from your device",
    previewAlt: "Uploaded screenshot preview",
    extractText: "Extract Text",
    extractingText: "Extracting Text...",
    clearImage: "Clear Image",
    extractedLabel: "Extracted Text (you can edit before analyzing)",
    extractedPlaceholder:
      "Extracted text will appear here. You can edit or add text before analyzing...",
    analyzeExtracted: "Analyze Extracted Text",
    ocrEmptyNotice:
      "No readable text was detected in this image. You can type or paste the message manually below.",
    ocrSuccessNotice:
      "Text extracted successfully. Review or edit it below before analyzing.",
    ocrFallbackNotice:
      "Hindi/Telugu Tesseract language data is not installed on the server, so English OCR was used. You can review or edit the text below.",
    unsupportedImageError:
      "Unsupported file format. Please upload a PNG, JPG, or JPEG image.",
    backendUnreachable: "Backend Error: Unable to reach the server at ",
    ocrErrorPrefix: "OCR Error: ",
    backendErrorPrefix: "Backend Error: ",
    ocrFailedFallback: "Text extraction failed",
    analysisFailedFallback: "Analysis failed",
    requestFailedTitle: "Request Failed",
    analysisResultTitle: "Analysis Result",
    invalidUrlTitle: "Invalid URL",
    riskLabels: {
      HIGH: "HIGH RISK",
      MEDIUM: "MEDIUM RISK",
      LOW: "LOW RISK",
      INVALID: "INVALID URL"
    },
    riskScoreLabel: "Risk Score",
    invalidUrlNote:
      "This input could not be analyzed as a valid website link, so no safety risk score was calculated. Verify the spelling or include a valid domain (for example, https://example.com).",
    whyInvalidHeading: "Why could this link not be analyzed?",
    whySuspiciousHeading: "Why is this suspicious?",
    noIndicators: "No specific suspicious indicators detected.",
    whatToDoHeading: "What should you do?",
    safetySuggestionsHeading: "Important Safety Suggestions",
    disclaimer:
      "This is an automated rule-based risk assessment. A LOW risk score does not guarantee that a message or link is safe.",
    footerCopyright: "Scam Shield AI © 2026",
    emergencyPrefix: "Cyber Fraud Emergency (India): Call ",
    emergencyMiddle: " or report at ",
    learn: {
      lessonsTab: "Scam Awareness Lessons",
      quizTab: "Interactive Quiz",
      lessonWord: "Lesson",
      ofWord: "of",
      redFlagsHeading: "Common Red Flags",
      exampleHeading: "Real-World Example",
      whySuspiciousPrefix: "Why it is suspicious:",
      howToStaySafeHeading: "How to Stay Safe",
      testInUrlAnalyzer: "Test Example in URL Analyzer",
      testInMessageAnalyzer: "Test Example in Message Analyzer",
      previous: "Previous",
      markAsRead: "Mark as Read",
      lessonCompleted: "Lesson Completed ✓",
      nextLesson: "Next Lesson",
      takeQuiz: "Take Quiz",
      questionWord: "Question",
      scoreWord: "Score",
      resetQuiz: "Reset Quiz",
      nextQuestion: "Next Question",
      finishViewScore: "Finish & View Score",
      correctLabel: "✓ Correct!",
      incorrectLabel: "✕ Incorrect",
      quizComplete: "Quiz Complete",
      questionReviewHeading: "Question Review",
      correctShort: "Correct ✓",
      incorrectShort: "Incorrect ✕",
      reviewLessons: "Review Lessons",
      retakeQuiz: "Retake Quiz",
      feedbackGreatHeadline: "Great Scam Awareness!",
      feedbackGreatMessage:
        "You spotted most of the common red flags. Keep verifying unexpected links, OTP requests, and payment prompts.",
      feedbackGoodHeadline: "Good Start — Keep Practicing",
      feedbackGoodMessage:
        "You caught several scam tactics, but reviewing the lessons above will help you spot subtler phishing and UPI tricks.",
      feedbackPracticeHeadline: "Needs More Practice",
      feedbackPracticeMessage:
        "Review the 6 scam awareness lessons carefully so you can recognize urgency traps, fake links, and OTP/UPI requests."
    },
    emergency: {
      title: "Emergency Response & Scam Impact Checker",
      subtitle:
        "Select what happened to see a rule-based Scam Impact Assessment across five risk areas and a prioritized recovery checklist. Never enter real OTPs, passwords, UPI PINs, or bank card numbers here.",
      questionHeading: "What happened?",
      selectionRequired: "Please select what happened before running the assessment.",
      getPlanButton: "Check Impact & Recovery Plan",
      generatingPlan: "Analyzing Incident...",
      resetChecklist: "Reset Checklist",
      neverShareWarning:
        "Important Safety Reminder: Never enter real OTPs, passwords, UPI PINs, card numbers, or banking credentials on this or any unverified site.",
      impactCheckerHeading: "Scam Impact Checker",
      overallImpactLabel: "Overall Impact Level",
      howDeterminedLabel: "How this level was determined:",
      whyAppliesLabel: "Why this risk may apply:",
      protectiveActionLabel: "Recommended protective action:",
      riskLevels: {
        Low: "LOW",
        Medium: "MEDIUM",
        High: "HIGH",
        Critical: "CRITICAL"
      },
      impactCategories: {
        financial_risk: "Financial Risk",
        identity_theft_risk: "Identity Theft Risk",
        account_compromise_risk: "Account Compromise Risk",
        device_security_risk: "Device Security Risk",
        personal_data_exposure_risk: "Personal Data Exposure Risk"
      },
      impactHeading: "Possible Impact & Risk Status",
      checklistHeading: "Prioritized Recovery Checklist",
      progressLabel: "Completed",
      ofLabel: "of",
      emergencyBoxHeading: "India Cybercrime Emergency & Bank Reporting",
      helplineLabel: "National Cybercrime Helpline (India):",
      portalLabel: "Official Reporting Portal:",
      requestFailedFallback: "Unable to load emergency recovery guidance.",
      urgencyLabels: {
        LOW: "LOW EXPOSURE — NO COMPROMISE CONFIRMED",
        MEDIUM: "POSSIBLE RISK — CHECK DETAILS CAREFULLY",
        HIGH: "HIGH RISK — ACT PROMPTLY",
        CRITICAL: "CRITICAL PRIORITY — ACT IMMEDIATELY"
      },
      categoryLabels: {
        immediate: "Immediate Action",
        account: "Account Protection",
        banking: "Banking & Payment Safety",
        reporting: "Reporting Guidance",
        followup: "Follow-Up Precautions"
      },
      incidents: [
        { id: "received_message", label: "I only received a suspicious message." },
        { id: "clicked_link", label: "I clicked a suspicious link." },
        { id: "entered_password", label: "I entered my password." },
        { id: "shared_otp", label: "I shared my OTP." },
        { id: "shared_bank_upi", label: "I shared banking or UPI details." },
        { id: "transferred_money", label: "I transferred money." },
        { id: "downloaded_app", label: "I downloaded a suspicious application." },
        { id: "not_sure", label: "I am not sure what happened." }
      ]
    },
    emergencyHelp: {
      title: "Emergency Response Assistant",
      subtitle:
        "Choose what action you need right now for immediate, step-by-step protection guidance. Never enter real OTPs, passwords, UPI PINs, or card details anywhere on this site.",
      questionHeading: "What help do you need right now?",
      selectionRequired: "Please select an emergency option before requesting help.",
      getHelpButton: "Get Emergency Help",
      loadingHelp: "Loading Emergency Help...",
      backButton: "Return to Emergency Response Assistant",
      urgentActionLabel: "Urgent Action",
      safetyWarningHeading: "Important Safety Warning",
      stepsHeading: "Step-by-Step Protection Guidance",
      stepProgressLabel: "Completed",
      ofLabel: "of",
      resetStepsButton: "Reset Steps",
      requestFailedFallback: "Unable to load emergency help guidance.",
      urgencyLabels: {
        MEDIUM: "ACTION NEEDED — PRESERVE EVIDENCE & REPORT",
        HIGH: "HIGH URGENCY — ACT IMMEDIATELY",
        CRITICAL: "CRITICAL PRIORITY — IMMEDIATE ACTION REQUIRED"
      },
      priorityLabels: {
        urgent: "Urgent Action",
        action: "Protect Now",
        verify: "Check & Verify",
        report: "Official Reporting"
      },
      options: [
        { id: "secure_bank_account", label: "I need to secure my bank account." },
        { id: "block_card", label: "I want to block my debit/credit card." },
        { id: "report_financial_fraud", label: "I need to report a financial fraud." },
        { id: "recover_hacked_account", label: "I want to recover my hacked account." },
        { id: "remove_suspicious_app", label: "I need to remove a suspicious application." },
        { id: "secure_phone", label: "I want to secure my phone." },
        { id: "report_scam", label: "I need help reporting a scam." },
        { id: "immediate_safety_guidance", label: "I need immediate safety guidance." }
      ]
    },
    patterns: {
      title: "Scam Pattern Intelligence",
      subtitle:
        "Inspect rule-based scam categories and psychological manipulation tactics used in suspicious messages, plus local statistics from messages analyzed here.",
      inputPlaceholder:
        "Paste a suspicious message to inspect its scam categories and manipulation tactics...",
      analyzeButton: "Analyze Scam Patterns",
      analyzingButton: "Analyzing Patterns...",
      reportHeading: "Explainable Pattern Report",
      detectedCategoriesHeading: "Detected Scam Categories",
      matchedPhrasesLabel: "Matched phrases / indicators:",
      tacticsHeading: "Detected Manipulation Tactics",
      matchedIndicatorLabel: "Matched indicator:",
      whyUsedLabel: "Why scammers use this tactic:",
      howRecognizeLabel: "How to recognize it:",
      patternExplanationHeading: "Pattern Explanation",
      precautionsHeading: "Recommended Precautions",
      noPatternsTitle: "No Matching Scam Patterns Detected",
      statsHeading: "Local Pattern Statistics",
      statsNote:
        "Statistics reflect only messages analyzed within this application on your browser. Full private messages are not saved or sent to external services.",
      totalAnalyzedLabel: "Messages Analyzed",
      suspiciousCountLabel: "Suspicious Messages",
      topCategoriesHeading: "Most Frequent Scam Categories",
      topTacticsHeading: "Most Frequent Manipulation Tactics",
      noStatsYet: "No messages have been analyzed yet.",
      clearStatsButton: "Clear Local Statistics",
      categoryNames: {
        fake_kyc_suspension: "Fake KYC / Bank Account Suspension",
        otp_theft: "OTP Theft",
        phishing_fake_login: "Phishing / Fake Login",
        lottery_prize: "Lottery / Prize Scams",
        fake_job: "Fake Job / Employment Scams",
        impersonation: "Impersonation Scams",
        upi_payment: "UPI / Payment Scams",
        loan_scam: "Loan Scams",
        delivery_parcel: "Delivery / Parcel Scams",
        urgency_fear: "Urgency and Fear Manipulation"
      },
      tacticNames: {
        creating_urgency: "Creating urgency or panic",
        account_suspension_threat: "Threatening account suspension",
        asking_otp_confidential: "Asking for OTP or confidential information",
        unrealistic_rewards: "Offering unrealistic rewards",
        impersonating_orgs: "Impersonating trusted organizations",
        link_payment_pressure: "Pressuring users to click links or transfer money",
        remote_access_pressure: "Requesting remote access or unknown app installation"
      }
    },
    evidenceReport: {
      title: "Evidence Collection & Cybercrime Report Assistant",
      subtitle:
        "Organize key incident details, track preserved evidence, and prepare a clear local summary for reporting to your bank, helpline 1930, or cybercrime.gov.in.",
      privacyBanner:
        "Privacy & Safety Notice: Never enter passwords, OTPs, UPI PINs, card numbers, CVV, or full bank account numbers. All details entered here stay in your browser session only—nothing is sent to external services or permanently saved.",
      preserveNote:
        "Preserve Original Evidence: Keep unedited screenshots, full message/email headers, call logs, and bank transaction slips securely on your device.",
      formHeading: "1. Incident Details",
      incidentTypeLabel: "Incident Type",
      selectPlaceholder: "-- Select an option --",
      incidentDateLabel: "Approximate Date",
      incidentTimeLabel: "Approximate Time",
      channelLabel: "Platform or Communication Channel",
      otherChannelLabel: "Specify Other Channel",
      otherChannelPlaceholder: "e.g., Telegram group, marketplace chat...",
      descriptionLabel: "Short Description of What Happened (max 2,000 characters)",
      descriptionPlaceholder:
        "Briefly describe how you were contacted and what happened. Do NOT include passwords, OTPs, PINs, or card numbers.",
      moneyTransferredLabel: "Was Money Transferred?",
      paymentMethodLabel: "Payment Method (if applicable)",
      transactionRefLabel: "Transaction Reference / UTR (optional)",
      transactionRefPlaceholder:
        "e.g., 12-digit UPI/IMPS UTR only (never card/account numbers)",
      actionsTakenHeading: "Actions Already Taken (optional)",
      checklistHeading: "2. Evidence Collection Checklist",
      checklistProgress: "Collected",
      ofLabel: "of",
      generateButton: "Generate Incident Summary",
      clearFormButton: "Clear Incident Form",
      clearedNotice: "Incident form and temporary summary cleared from this browser session.",
      staleNotice:
        "You edited the form after generating this summary. Click Generate Incident Summary to refresh it.",
      validationTooLongDesc: "Description cannot exceed 2,000 characters.",
      validationTooLongUtr: "Transaction reference / UTR cannot exceed 64 characters.",
      validationInvalidUtr:
        "Transaction reference / UTR may only contain letters, numbers, spaces, hyphens, underscores, slashes, colons, or periods.",
      validationTooLongChannel: "Other channel description cannot exceed 80 characters.",
      reportHeading: "3. Prepared Incident Summary",
      downloadButton: "Download Report (.txt)",
      printButton: "Print / Save as PDF",
      copyButton: "Copy Summary",
      copiedNotice: "Summary copied to clipboard.",
      manualSubmissionNote:
        "Informational Summary Only: Scam Shield AI does not automatically submit complaints to cybercrime.gov.in, 1930, or any bank. Use this summary as your reference when filing officially.",
      notProvided: "Not provided",
      notApplicable: "Not applicable (no transfer reported)",
      noEvidenceCollected: "No evidence items marked as collected yet.",
      noActionsRecorded: "No actions marked as taken yet.",
      noMissingItems:
        "All key summary fields and applicable evidence items are currently filled or marked.",
      reportSections: {
        overviewTitle: "Incident Overview",
        incidentType: "Incident Type",
        generatedAt: "Prepared On",
        dateTime: "Date & Approximate Time",
        channel: "Communication Channel",
        whatHappened: "What Happened",
        financialStatus: "Financial Loss Reported by User",
        paymentMethod: "Payment Method",
        transactionRef: "Transaction Reference / UTR",
        availableEvidence: "Available Evidence Marked as Collected",
        actionsTaken: "Actions Already Taken",
        additionalNeeded: "Additional Information Still Required"
      },
      financialAnswers: {
        yes: "Yes — financial transfer reported by the user",
        no: "No — no money transferred reported",
        not_sure: "Unsure — user is not sure whether money was transferred"
      },
      incidentTypes: [
        { id: "upi_payment_scam", label: "UPI / Payment Fraud" },
        { id: "fake_kyc_bank", label: "Fake KYC / Bank Impersonation" },
        { id: "otp_theft", label: "OTP / Verification Code Theft" },
        { id: "phishing_link", label: "Phishing Website / Fake Login Link" },
        { id: "fake_job", label: "Fake Job / Task Offer Scam" },
        { id: "lottery_prize", label: "Lottery / Prize / Cashback Scam" },
        { id: "loan_scam", label: "Instant Loan / Fee Fraud" },
        { id: "delivery_scam", label: "Fake Delivery / Customs Parcel Scam" },
        { id: "remote_access_app", label: "Suspicious App / Remote Access Scam" },
        { id: "other_unsure", label: "Other / Not Sure" }
      ],
      channels: [
        { id: "sms", label: "SMS / Text Message" },
        { id: "whatsapp", label: "WhatsApp" },
        { id: "phone_call", label: "Phone Call" },
        { id: "email", label: "Email" },
        { id: "website", label: "Website / Browser Link" },
        { id: "upi_app", label: "UPI / Payment App" },
        { id: "social_media", label: "Social Media (Instagram / Facebook / X)" },
        { id: "other", label: "Other Channel" }
      ],
      moneyOptions: [
        { id: "yes", label: "Yes, money was transferred" },
        { id: "no", label: "No money was transferred" },
        { id: "not_sure", label: "Not sure" }
      ],
      paymentMethods: [
        { id: "upi", label: "UPI (GPay / PhonePe / Paytm / BHIM / Bank UPI)" },
        { id: "bank_transfer", label: "Bank Transfer (IMPS / NEFT / RTGS)" },
        { id: "card", label: "Debit / Credit Card (do not enter card number)" },
        { id: "wallet", label: "Digital Wallet / Gift Voucher" },
        { id: "other", label: "Other Payment Method" }
      ],
      evidenceItems: [
        { id: "original_message", label: "Original suspicious message (SMS, email, or chat text)" },
        { id: "conversation_screenshot", label: "Screenshot of the conversation showing sender details" },
        { id: "suspicious_url", label: "Suspicious URL or website address (if applicable)" },
        { id: "caller_details", label: "Call details or caller phone number / timestamp" },
        { id: "payment_receipt", label: "Payment receipt or transaction screenshot (if money was transferred)" },
        { id: "transaction_ref_doc", label: "Transaction reference / UTR number (if available)" },
        { id: "bank_complaint", label: "Bank complaint acknowledgment or reference number (if already reported)" }
      ],
      actionOptions: [
        { id: "contacted_bank", label: "Contacted bank / payment app through official support" },
        { id: "called_1930", label: "Called National Cyber Crime Helpline 1930" },
        { id: "reported_portal", label: "Filed or drafted complaint at cybercrime.gov.in" },
        { id: "changed_passwords", label: "Changed affected account passwords & enabled 2FA" },
        { id: "blocked_removed", label: "Blocked sender / uninstalled suspicious application" }
      ],
      missingHints: {
        incidentType: "Select the incident type that best matches what happened.",
        dateTime: "Add the approximate date and time of the incident.",
        channel: "Specify the platform or communication channel involved.",
        description: "Provide a short factual description of what happened.",
        moneyTransferred: "Clarify whether any money was transferred.",
        paymentMethod: "Specify the payment method used for the reported transfer.",
        transactionRef: "Add the UTR / transaction reference ID if available on your bank slip.",
        paymentReceipt: "Collect the payment receipt or transaction screenshot before filing.",
        bankComplaint: "Contact your bank immediately via official channels and save the complaint acknowledgment number.",
        messageEvidence: "Save the original suspicious message text or an uncropped conversation screenshot.",
        suspiciousUrl: "Record the suspicious URL safely (without clicking it again).",
        callerDetails: "Note the caller phone number, date, and call duration."
      },
      guidanceHeading: "Official India Reporting Guidance",
      helplineLabel: "National Cyber Crime Helpline:",
      portalLabel: "Official Reporting Portal:",
      bankAdvice:
        "If money was transferred or banking credentials/OTP were exposed, contact your bank or UPI app's official fraud helpline immediately to request a transaction freeze or dispute ticket, then call 1930 and report at https://cybercrime.gov.in/."
    },
    audioAnalyzer: {
      privacyNotice:
        "Privacy & Safety Notice: Microphone access is requested only after you click Start Recording—never automatically or secretly for phone calls. Uploaded or recorded audio is sent only to your configured Scam Shield AI backend for local transcription and deleted immediately after processing. Transcript-based analysis cannot detect voice cloning or authenticate the speaker.",
      modeRecord: "Live Voice Recorder",
      modeUpload: "Upload Audio File",
      transcriptionLangLabel: "Spoken Language Hint",
      txLangOptions: [
        { code: "auto", label: "Auto-detect (English / Hindi / Telugu)" },
        { code: "en", label: "English" },
        { code: "hi", label: "Hindi (हिन्दी)" },
        { code: "te", label: "Telugu (తెలుగు)" }
      ],
      statusReady: "Ready to record",
      statusRecording: "Recording in progress",
      statusRecorded: "Recording ready for playback & analysis",
      elapsedLabel: "Elapsed Time",
      maxDurationNote: "Maximum length: 5 minutes (10 MB upload limit)",
      startRecording: "Start Recording",
      stopRecording: "Stop Recording",
      playPreview: "Play",
      pausePreview: "Pause",
      deleteAudio: "Delete",
      clearAndRetry: "Clear & Retry",
      analyzeAudio: "Transcribe & Analyze",
      analyzingAudio: "Transcribing & Analyzing...",
      uploadPrompt: "Upload an audio file (WAV, MP3, MPEG, M4A, WebM, OGG)",
      uploadSelectedPrefix: "Selected: ",
      uploadSubtitle: "Maximum size: 10 MB • Maximum duration: 5 minutes",
      playbackHeading: "Audio Playback Preview",
      micUnsupportedError:
        "Live audio recording (MediaRecorder API) is not supported in this browser or context. You can upload an audio file instead.",
      micDeniedError:
        "Microphone permission was denied. Please allow microphone access in your browser settings and try again, or upload an audio file.",
      micNotFoundError:
        "No microphone device was detected. Connect a microphone or upload an audio file instead.",
      micGenericError: "Unable to access microphone: ",
      unsupportedFormatError:
        "Unsupported audio file. Please upload a valid WAV, MP3, MPEG (.mpeg/.mpg), M4A, WebM, or OGG file.",
      emptyFileError: "The selected audio file is empty (0 bytes).",
      oversizedFileError:
        "Audio file exceeds the 10 MB maximum upload limit.",
      zeroDurationError: "Audio file appears to have zero playable duration.",
      longDurationError:
        "Audio exceeds the 5-minute maximum allowed duration.",
      transcriptionHeading: "Transcription Result",
      detectedLangLabel: "Detected / Used Language",
      durationLabel: "Audio Duration",
      engineLabel: "Transcription Engine",
      statusLabel: "Status",
      statusCompleted: "Completed",
      statusEmpty: "No intelligible speech detected",
      transcriptLabel: "Transcribed Text",
      emptyTranscriptNotice:
        "No intelligible speech could be transcribed from this audio, so no risk score was calculated. Try recording closer to the microphone or selecting the spoken language above.",
      truncatedNote:
        "Long transcript was trimmed to the 5,000-character detector limit.",
      riskHeading: "Audio Scam Risk Analysis",
      secondsUnit: "s"
    }
  },
  hi: {
    appTitle: "स्कैम शील्ड AI",
    appSubtitle: "आपका डिजिटल सुरक्षा साथी",
    languageLabel: "भाषा",
    heroBadge: "बहुभाषी साइबर सुरक्षा • EN / HI / TE",
    heroTitle: "ऑनलाइन धोखाधड़ी से सुरक्षित रहें",
    heroSubtitle:
      "आपका बुद्धिमान डिजिटल सुरक्षा साथी। खतरों को पहचानें, जोखिम समझें और देर होने से पहले सही कदम उठाएं।",
    heroCtaAnalyze: "संदेश की जांच करें",
    heroCtaEmergency: "आपातकालीन मदद (1930)",
    heroTrustItems: [
      "English • हिन्दी • తెలుగు",
      "पारदर्शी नियम-आधारित जांच",
      "गोपनीयता-प्रथम ब्राउज़र सत्र",
      "भारत 1930 और बैंक रिपोर्टिंग सहायता"
    ],
    featuresHeading: "संपूर्ण 9-मॉड्यूल सुरक्षा सूट",
    featuresSubheading:
      "संदिग्ध संदेशों और लिंक की जांच करें, ठगी के तरीके सीखें, प्रभाव का आकलन करें और साइबरक्राइम रिपोर्ट तैयार करें।",
    featureCards: [
      {
        id: "message",
        title: "संदेश विश्लेषण",
        description: "OTP चोरी, नकली KYC और जल्दबाज़ी के संकेतों के लिए SMS या चैट टेक्स्ट जांचें।"
      },
      {
        id: "url",
        title: "URL विश्लेषण",
        description: "संदिग्ध डोमेन, IP लिंक, @ चालें, प्यूनीकोड और शॉर्टनर लिंक की जांच करें।"
      },
      {
        id: "screenshot",
        title: "स्क्रीनशॉट OCR",
        description: "PNG/JPG स्क्रीनशॉट अपलोड करें, OCR से टेक्स्ट निकालें, संपादित करें और जांचें।"
      },
      {
        id: "learn",
        title: "लर्निंग ज़ोन",
        description: "6 इंटरैक्टिव जागरूकता पाठ पढ़ें और क्विज़ के ज़रिए अपनी तैयारी परखें।"
      },
      {
        id: "emergency",
        title: "आपातकालीन सहायता सहायक",
        description: "बैंक खाता, कार्ड ब्लॉक, हैक्ड अकाउंट रिकवरी, फ़ोन सुरक्षा और रिपोर्टिंग के लिए तुरंत चरणबद्ध मदद पाएं।"
      },
      {
        id: "impact",
        title: "स्कैम प्रभाव जांचकर्ता",
        description: "वित्तीय, पहचान, खाता, डिवाइस और व्यक्तिगत डेटा जोखिम का आकलन देखें।"
      },
      {
        id: "patterns",
        title: "स्कैम पैटर्न इंटेलिजेंस",
        description: "10 स्कैम श्रेणियाँ, मनोवैज्ञानिक रणनीतियाँ और स्थानीय आँकड़े समझें।"
      },
      {
        id: "report",
        title: "साक्ष्य संग्रह एवं साइबरक्राइम रिपोर्ट सहायक",
        description: "घटना विवरण व्यवस्थित करें, साक्ष्य ट्रैक करें और रिपोर्ट डाउनलोड या प्रिंट करें।"
      },
      {
        id: "audio",
        title: "वॉइस रिकॉर्डर एवं ऑडियो विश्लेषक",
        description: "संदिग्ध वॉइस संदेश रिकॉर्ड या अपलोड करें, बोली को टेक्स्ट में बदलें और धोखाधड़ी संकेतों की जांच करें।"
      }
    ],
    tabs: {
      message: "संदेश विश्लेषण",
      url: "URL विश्लेषण",
      screenshot: "स्क्रीनशॉट OCR",
      learn: "लर्निंग ज़ोन",
      emergency: "आपातकालीन सहायता सहायक",
      impact: "स्कैम प्रभाव जांचकर्ता",
      patterns: "स्कैम पैटर्न इंटेलिजेंस",
      report: "साक्ष्य संग्रह एवं साइबरक्राइम रिपोर्ट सहायक",
      audio: "वॉइस रिकॉर्डर एवं ऑडियो विश्लेषक"
    },
    messagePlaceholder: "अपना संदिग्ध संदेश यहाँ पेस्ट करें...",
    urlPlaceholder: "संदिग्ध वेबसाइट लिंक यहाँ पेस्ट करें...",
    analyzeNow: "अभी जांचें",
    analyzing: "जांच हो रही है...",
    uploadPrompt: "स्क्रीनशॉट अपलोड करें (PNG, JPG, JPEG)",
    uploadSelectedPrefix: "चयनित फ़ाइल: ",
    uploadSubtitle: "अपने डिवाइस से इमेज चुनने के लिए क्लिक करें",
    previewAlt: "अपलोड किए गए स्क्रीनशॉट का पूर्वावलोकन",
    extractText: "टेक्स्ट निकालें",
    extractingText: "टेक्स्ट निकाला जा रहा है...",
    clearImage: "इमेज हटाएं",
    extractedLabel: "निकाला गया टेक्स्ट (जांच से पहले संपादित कर सकते हैं)",
    extractedPlaceholder:
      "निकाला गया टेक्स्ट यहाँ दिखेगा। आप जांच से पहले इसे बदल या जोड़ सकते हैं...",
    analyzeExtracted: "निकाले गए टेक्स्ट की जांच करें",
    ocrEmptyNotice:
      "इस इमेज में पढ़ने योग्य टेक्स्ट नहीं मिला। आप नीचे संदेश स्वयं लिख या पेस्ट कर सकते हैं।",
    ocrSuccessNotice:
      "टेक्स्ट सफलतापूर्वक निकाला गया। जांच करने से पहले नीचे इसकी समीक्षा करें या संपादित करें।",
    ocrFallbackNotice:
      "सर्वर पर हिंदी/तेलुगु Tesseract भाषा फ़ाइल उपलब्ध नहीं है, इसलिए अंग्रेज़ी OCR का उपयोग किया गया। कृपया नीचे टेक्स्ट जांच लें।",
    unsupportedImageError:
      "असमर्थित फ़ाइल प्रारूप। कृपया PNG, JPG या JPEG इमेज अपलोड करें।",
    backendUnreachable: "बैकएंड त्रुटि: सर्वर से संपर्क नहीं हो सका: ",
    ocrErrorPrefix: "OCR त्रुटि: ",
    backendErrorPrefix: "बैकएंड त्रुटि: ",
    ocrFailedFallback: "टेक्स्ट निकालने में विफल",
    analysisFailedFallback: "विश्लेषण विफल रहा",
    requestFailedTitle: "अनुरोध विफल",
    analysisResultTitle: "विश्लेषण परिणाम",
    invalidUrlTitle: "अमान्य URL",
    riskLabels: {
      HIGH: "उच्च जोखिम",
      MEDIUM: "मध्यम जोखिम",
      LOW: "कम जोखिम",
      INVALID: "अमान्य URL"
    },
    riskScoreLabel: "जोखिम स्कोर",
    invalidUrlNote:
      "इस इनपुट को मान्य वेबसाइट लिंक के रूप में विश्लेषित नहीं किया जा सका, इसलिए कोई जोखिम स्कोर नहीं निकाला गया। कृपया वर्तनी जांचें या पूरा डोमेन (जैसे https://example.com) दर्ज करें।",
    whyInvalidHeading: "इस लिंक की जांच क्यों नहीं हो सकी?",
    whySuspiciousHeading: "यह संदिग्ध क्यों है?",
    noIndicators: "कोई विशेष संदिग्ध संकेत नहीं मिला।",
    whatToDoHeading: "आपको क्या करना चाहिए?",
    safetySuggestionsHeading: "महत्वपूर्ण सुरक्षा सुझाव",
    disclaimer:
      "यह एक स्वचालित नियम-आधारित जोखिम आकलन है। कम जोखिम स्कोर यह गारंटी नहीं देता कि संदेश या लिंक सुरक्षित है।",
    footerCopyright: "Scam Shield AI © 2026",
    emergencyPrefix: "साइबर धोखाधड़ी आपातकाल (भारत): कॉल करें ",
    emergencyMiddle: " या रिपोर्ट करें ",
    learn: {
      lessonsTab: "धोखाधड़ी जागरूकता पाठ",
      quizTab: "इंटरैक्टिव क्विज़",
      lessonWord: "पाठ",
      ofWord: "में से",
      redFlagsHeading: "सामान्य खतरे के संकेत",
      exampleHeading: "वास्तविक उदाहरण",
      whySuspiciousPrefix: "यह संदिग्ध क्यों है:",
      howToStaySafeHeading: "सुरक्षित कैसे रहें",
      testInUrlAnalyzer: "URL विश्लेषक में परीक्षण करें",
      testInMessageAnalyzer: "संदेश विश्लेषक में परीक्षण करें",
      previous: "पिछला",
      markAsRead: "पढ़ा हुआ चिह्नित करें",
      lessonCompleted: "पाठ पूर्ण ✓",
      nextLesson: "अगला पाठ",
      takeQuiz: "क्विज़ शुरू करें",
      questionWord: "प्रश्न",
      scoreWord: "स्कोर",
      resetQuiz: "क्विज़ रीसेट करें",
      nextQuestion: "अगला प्रश्न",
      finishViewScore: "समाप्त करें और स्कोर देखें",
      correctLabel: "✓ सही!",
      incorrectLabel: "✕ गलत",
      quizComplete: "क्विज़ पूर्ण",
      questionReviewHeading: "प्रश्न समीक्षा",
      correctShort: "सही ✓",
      incorrectShort: "गलत ✕",
      reviewLessons: "पाठ दोहराएं",
      retakeQuiz: "फिर से क्विज़ दें",
      feedbackGreatHeadline: "बेहतरीन साइबर जागरूकता!",
      feedbackGreatMessage:
        "आपने अधिकांश सामान्य धोखाधड़ी संकेतों को पहचान लिया। अनजान लिंक, OTP मांग और भुगतान अनुरोधों की हमेशा पुष्टि करें।",
      feedbackGoodHeadline: "अच्छी शुरुआत — अभ्यास जारी रखें",
      feedbackGoodMessage:
        "आपने कई चालें पकड़ लीं, लेकिन ऊपर दिए गए पाठ पढ़ने से आप और सूक्ष्म फ़िशिंग व UPI ठगी पहचान पाएंगे।",
      feedbackPracticeHeadline: "अधिक अभ्यास की आवश्यकता है",
      feedbackPracticeMessage:
        "कृपया सभी 6 जागरूकता पाठ ध्यान से पढ़ें ताकि आप नकली लिंक, जल्दबाज़ी के दबाव और OTP/UPI ठगी को पहचान सकें।"
    },
    emergency: {
      title: "आपातकालीन सहायता और प्रभाव जांच",
      subtitle:
        "पाँच जोखिम श्रेणियों में नियम-आधारित स्कैम प्रभाव मूल्यांकन और प्राथमिकता वाली रिकवरी चेकलिस्ट पाने के लिए चुनें कि क्या हुआ। यहाँ कभी भी असली OTP, पासवर्ड, UPI PIN या कार्ड नंबर दर्ज न करें।",
      questionHeading: "क्या हुआ?",
      selectionRequired: "मूल्यांकन से पहले कृपया चुनें कि क्या हुआ।",
      getPlanButton: "प्रभाव जांचें और रिकवरी प्लान पाएं",
      generatingPlan: "विश्लेषण हो रहा है...",
      resetChecklist: "चेकलिस्ट रीसेट करें",
      neverShareWarning:
        "महत्वपूर्ण सुरक्षा चेतावनी: इस या किसी भी अनजान साइट पर कभी भी अपना असली OTP, पासवर्ड, UPI PIN, कार्ड नंबर या बैंकिंग जानकारी दर्ज न करें।",
      impactCheckerHeading: "स्कैम प्रभाव जांच (Scam Impact Checker)",
      overallImpactLabel: "कुल प्रभाव स्तर",
      howDeterminedLabel: "यह स्तर कैसे तय किया गया:",
      whyAppliesLabel: "यह जोखिम क्यों लागू हो सकता है:",
      protectiveActionLabel: "सुझाया गया सुरक्षात्मक कदम:",
      riskLevels: {
        Low: "कम (LOW)",
        Medium: "मध्यम (MEDIUM)",
        High: "उच्च (HIGH)",
        Critical: "गंभीर (CRITICAL)"
      },
      impactCategories: {
        financial_risk: "वित्तीय जोखिम",
        identity_theft_risk: "पहचान चोरी जोखिम",
        account_compromise_risk: "खाता हाइजैक जोखिम",
        device_security_risk: "डिवाइस सुरक्षा जोखिम",
        personal_data_exposure_risk: "निजी डेटा उजागर जोखिम"
      },
      impactHeading: "संभावित प्रभाव और जोखिम स्थिति",
      checklistHeading: "प्राथमिकता के अनुसार रिकवरी चेकलिस्ट",
      progressLabel: "पूर्ण",
      ofLabel: "में से",
      emergencyBoxHeading: "भारत साइबर क्राइम हेल्पलाइन और बैंक रिपोर्टिंग",
      helplineLabel: "राष्ट्रीय साइबर क्राइम हेल्पलाइन (भारत):",
      portalLabel: "आधिकारिक रिपोर्टिंग पोर्टल:",
      requestFailedFallback: "आपातकालीन सहायता लोड नहीं हो सकी।",
      urgencyLabels: {
        LOW: "कम जोखिम — किसी नुकसान की पुष्टि नहीं",
        MEDIUM: "संभावित जोखिम — सावधानी से जांचें",
        HIGH: "उच्च जोखिम — तुरंत कदम उठाएं",
        CRITICAL: "गंभीर प्राथमिकता — तुरंत कार्रवाई करें"
      },
      categoryLabels: {
        immediate: "तत्काल कार्रवाई",
        account: "खाता सुरक्षा",
        banking: "बैंकिंग और भुगतान सुरक्षा",
        reporting: "रिपोर्टिंग मार्गदर्शन",
        followup: "आगे की सावधानियाँ"
      },
      incidents: [
        { id: "received_message", label: "मुझे केवल एक संदिग्ध संदेश मिला है।" },
        { id: "clicked_link", label: "मैंने एक संदिग्ध लिंक पर क्लिक किया है।" },
        { id: "entered_password", label: "मैंने अपना पासवर्ड दर्ज किया है।" },
        { id: "shared_otp", label: "मैंने अपना OTP साझा किया है।" },
        { id: "shared_bank_upi", label: "मैंने बैंकिंग या UPI विवरण साझा किया है।" },
        { id: "transferred_money", label: "मैंने पैसे ट्रांसफर कर दिए हैं।" },
        { id: "downloaded_app", label: "मैंने एक संदिग्ध ऐप डाउनलोड किया है।" },
        { id: "not_sure", label: "मुझे पक्का नहीं पता कि क्या हुआ।" }
      ]
    },
    emergencyHelp: {
      title: "आपातकालीन सहायता सहायक",
      subtitle:
        "तुरंत सुरक्षा के लिए चरणबद्ध मार्गदर्शन पाने हेतु चुनें कि आपको अभी किस मदद की आवश्यकता है। यहाँ कभी भी असली OTP, पासवर्ड, UPI PIN या कार्ड नंबर दर्ज न करें।",
      questionHeading: "आपको अभी क्या मदद चाहिए?",
      selectionRequired: "आपातकालीन मदद पाने के लिए कृपया एक विकल्प चुनें।",
      getHelpButton: "आपातकालीन सहायता पाएं",
      loadingHelp: "आपातकालीन मार्गदर्शन लोड हो रहा है...",
      backButton: "आपातकालीन सहायता सहायक पर वापस जाएं",
      urgentActionLabel: "तत्काल कार्रवाई",
      safetyWarningHeading: "महत्वपूर्ण सुरक्षा चेतावनी",
      stepsHeading: "चरणबद्ध सुरक्षा मार्गदर्शन",
      stepProgressLabel: "पूर्ण",
      ofLabel: "में से",
      resetStepsButton: "प्रगति रीसेट करें",
      requestFailedFallback: "आपातकालीन सहायता मार्गदर्शन लोड नहीं हो सका।",
      urgencyLabels: {
        MEDIUM: "कार्रवाई आवश्यक — साक्ष्य सुरक्षित रखें और रिपोर्ट करें",
        HIGH: "उच्च प्राथमिकता — तुरंत कदम उठाएं",
        CRITICAL: "गंभीर आपातकाल — तुरंत कार्रवाई करें"
      },
      priorityLabels: {
        urgent: "तत्काल कार्रवाई",
        action: "सुरक्षा कदम",
        verify: "जांच और पुष्टि",
        report: "आधिकारिक रिपोर्टिंग"
      },
      options: [
        { id: "secure_bank_account", label: "मुझे अपना बैंक खाता सुरक्षित करना है।" },
        { id: "block_card", label: "मैं अपना डेबिट/क्रेडिट कार्ड ब्लॉक करना चाहता हूँ।" },
        { id: "report_financial_fraud", label: "मुझे वित्तीय धोखाधड़ी की रिपोर्ट करनी है।" },
        { id: "recover_hacked_account", label: "मैं अपना हैक्ड खाता रिकवर करना चाहता हूँ।" },
        { id: "remove_suspicious_app", label: "मुझे एक संदिग्ध एप्लिकेशन हटाना है।" },
        { id: "secure_phone", label: "मैं अपना फ़ोन सुरक्षित करना चाहता हूँ।" },
        { id: "report_scam", label: "मुझे स्कैम की रिपोर्ट करने में मदद चाहिए।" },
        { id: "immediate_safety_guidance", label: "मुझे तत्काल सुरक्षा मार्गदर्शन चाहिए।" }
      ]
    },
    patterns: {
      title: "स्कैम पैटर्न इंटेलिजेंस",
      subtitle:
        "संदिग्ध संदेशों में उपयोग की जाने वाली नियम-आधारित धोखाधड़ी श्रेणियों और हेरफेर रणनीतियों को समझें, और इस ऐप में जांचे गए संदेशों के स्थानीय आँकड़े देखें।",
      inputPlaceholder:
        "धोखाधड़ी श्रेणियां और हेरफेर रणनीतियां देखने के लिए संदिग्ध संदेश यहाँ पेस्ट करें...",
      analyzeButton: "पैटर्न विश्लेषण करें",
      analyzingButton: "पैटर्न जांचे जा रहे हैं...",
      reportHeading: "व्याख्यात्मक पैटर्न रिपोर्ट",
      detectedCategoriesHeading: "पहचानी गई धोखाधड़ी श्रेणियां",
      matchedPhrasesLabel: "मिले हुए वाक्यांश / संकेत:",
      tacticsHeading: "पहचानी गई हेरफेर रणनीतियां",
      matchedIndicatorLabel: "मिला हुआ संकेत:",
      whyUsedLabel: "ठग इसका उपयोग क्यों करते हैं:",
      howRecognizeLabel: "इसे कैसे पहचानें:",
      patternExplanationHeading: "पैटर्न की व्याख्या",
      precautionsHeading: "सुझाई गई सावधानियां",
      noPatternsTitle: "कोई ज्ञात स्कैम पैटर्न नहीं मिला",
      statsHeading: "स्थानीय पैटर्न आँकड़े",
      statsNote:
        "आँकड़े केवल आपके ब्राउज़र में इस ऐप द्वारा विश्लेषित संदेशों को दर्शाते हैं। पूरे निजी संदेश सहेजे या बाहर भेजे नहीं जाते।",
      totalAnalyzedLabel: "विश्लेषित संदेश",
      suspiciousCountLabel: "संदिग्ध संदेश",
      topCategoriesHeading: "सबसे अधिक मिली धोखाधड़ी श्रेणियां",
      topTacticsHeading: "सबसे अधिक मिली हेरफेर रणनीतियां",
      noStatsYet: "अभी तक कोई संदेश विश्लेषित नहीं किया गया है।",
      clearStatsButton: "स्थानीय आँकड़े साफ़ करें",
      categoryNames: {
        fake_kyc_suspension: "नकली KYC / बैंक खाता निलंबन",
        otp_theft: "OTP चोरी",
        phishing_fake_login: "फ़िशिंग / नकली लॉगिन",
        lottery_prize: "लॉटरी / इनाम धोखाधड़ी",
        fake_job: "नकली नौकरी / रोज़गार धोखाधड़ी",
        impersonation: "पहचान प्रतिरूपण धोखाधड़ी",
        upi_payment: "UPI / भुगतान धोखाधड़ी",
        loan_scam: "नकली लोन धोखाधड़ी",
        delivery_parcel: "डिलीवरी / पार्सल धोखाधड़ी",
        urgency_fear: "जल्दबाज़ी और डर का दबाव"
      },
      tacticNames: {
        creating_urgency: "जल्दबाज़ी या घबराहट पैदा करना",
        account_suspension_threat: "खाता बंद या निलंबित करने की धमकी",
        asking_otp_confidential: "OTP या गोपनीय जानकारी मांगना",
        unrealistic_rewards: "अवास्तविक इनाम या लाभ का लालच देना",
        impersonating_orgs: "विश्वसनीय संस्थाओं का रूप धारण करना",
        link_payment_pressure: "लिंक पर क्लिक करने या पैसे भेजने का दबाव डालना",
        remote_access_pressure: "रिमोट एक्सेस या अनजान ऐप इंस्टॉल करने को कहना"
      }
    },
    evidenceReport: {
      title: "साक्ष्य संग्रह एवं साइबरक्राइम रिपोर्ट सहायक",
      subtitle:
        "घटना का विवरण व्यवस्थित करें, सुरक्षित रखे गए साक्ष्य ट्रैक करें और अपने बैंक, हेल्पलाइन 1930 या cybercrime.gov.in पर रिपोर्ट करने के लिए स्पष्ट सारांश तैयार करें।",
      privacyBanner:
        "गोपनीयता एवं सुरक्षा सूचना: कभी भी पासवर्ड, OTP, UPI PIN, कार्ड नंबर, CVV या पूरा बैंक खाता नंबर दर्ज न करें। यहाँ दर्ज विवरण केवल आपके ब्राउज़र सत्र में रहता है—इसे किसी बाहरी सेवा को नहीं भेजा जाता और स्थायी रूप से सेव नहीं किया जाता।",
      preserveNote:
        "मूल साक्ष्य सुरक्षित रखें: बिना एडिट किए स्क्रीनशॉट, पूरे संदेश/ईमेल विवरण, कॉल लॉग और लेन-देन रसीद अपने डिवाइस पर सुरक्षित रखें।",
      formHeading: "1. घटना का विवरण",
      incidentTypeLabel: "घटना का प्रकार",
      selectPlaceholder: "-- विकल्प चुनें --",
      incidentDateLabel: "अनुमानित दिनांक",
      incidentTimeLabel: "अनुमानित समय",
      channelLabel: "प्लेटफ़ॉर्म या संपर्क माध्यम",
      otherChannelLabel: "अन्य माध्यम लिखें",
      otherChannelPlaceholder: "जैसे: टेलीग्राम ग्रुप, मार्केटप्लेस चैट...",
      descriptionLabel: "क्या हुआ इसका संक्षिप्त विवरण (अधिकतम 2,000 अक्षर)",
      descriptionPlaceholder:
        "संक्षेप में बताएं कि आपसे कैसे संपर्क किया गया और क्या हुआ। कृपया पासवर्ड, OTP, PIN या कार्ड नंबर न लिखें।",
      moneyTransferredLabel: "क्या पैसे ट्रांसफर हुए थे?",
      paymentMethodLabel: "भुगतान का माध्यम (यदि लागू हो)",
      transactionRefLabel: "लेन-देन संदर्भ / UTR नंबर (वैकल्पिक)",
      transactionRefPlaceholder:
        "जैसे: केवल 12-अंकों का UPI/IMPS UTR (कार्ड या खाता नंबर न डालें)",
      actionsTakenHeading: "अब तक उठाए गए कदम (वैकल्पिक)",
      checklistHeading: "2. साक्ष्य संग्रह चेकलिस्ट",
      checklistProgress: "एकत्रित",
      ofLabel: "में से",
      generateButton: "घटना सारांश तैयार करें",
      clearFormButton: "फ़ॉर्म साफ़ करें",
      clearedNotice: "घटना फ़ॉर्म और अस्थायी सारांश इस ब्राउज़र सत्र से साफ़ कर दिया गया है।",
      staleNotice:
        "सारांश बनने के बाद आपने फ़ॉर्म में बदलाव किया है। इसे अपडेट करने के लिए 'घटना सारांश तैयार करें' पर क्लिक करें।",
      validationTooLongDesc: "विवरण 2,000 अक्षरों से अधिक नहीं हो सकता।",
      validationTooLongUtr: "लेन-देन संदर्भ / UTR 64 अक्षरों से अधिक नहीं हो सकता।",
      validationInvalidUtr:
        "लेन-देन संदर्भ / UTR में केवल अक्षर, अंक, स्पेस, हाइफ़न, अंडरस्कोर, स्लैश, कोलन या डॉट हो सकते हैं।",
      validationTooLongChannel: "अन्य माध्यम का नाम 80 अक्षरों से अधिक नहीं हो सकता।",
      reportHeading: "3. तैयार किया गया घटना सारांश",
      downloadButton: "रिपोर्ट डाउनलोड करें (.txt)",
      printButton: "प्रिंट करें / PDF सेव करें",
      copyButton: "सारांश कॉपी करें",
      copiedNotice: "सारांश क्लिपबोर्ड पर कॉपी हो गया है।",
      manualSubmissionNote:
        "केवल सूचनात्मक सारांश: Scam Shield AI आपकी शिकायत cybercrime.gov.in, 1930 या बैंक को स्वचालित रूप से नहीं भेजता है। आधिकारिक शिकायत दर्ज करते समय इस सारांश का उपयोग करें।",
      notProvided: "उपलब्ध नहीं कराया गया",
      notApplicable: "लागू नहीं (कोई ट्रांसफर रिपोर्ट नहीं)",
      noEvidenceCollected: "अभी तक कोई साक्ष्य एकत्रित के रूप में चिह्नित नहीं किया गया है।",
      noActionsRecorded: "अभी तक कोई कार्रवाई चिह्नित नहीं की गई है।",
      noMissingItems:
        "ऊपर दिए गए सभी प्रमुख विवरण और लागू साक्ष्य विकल्प भरे या चिह्नित किए जा चुके हैं।",
      reportSections: {
        overviewTitle: "घटना का संक्षिप्त विवरण",
        incidentType: "घटना का प्रकार",
        generatedAt: "तैयार करने का समय",
        dateTime: "अनुमानित दिनांक और समय",
        channel: "संपर्क माध्यम",
        whatHappened: "क्या हुआ",
        financialStatus: "उपयोगकर्ता द्वारा बताई गई वित्तीय हानि स्थिति",
        paymentMethod: "भुगतान माध्यम",
        transactionRef: "लेन-देन संदर्भ / UTR",
        availableEvidence: "एकत्रित किए गए उपलब्ध साक्ष्य",
        actionsTaken: "पहले से उठाए गए कदम",
        additionalNeeded: "अतिरिक्त जानकारी जो अभी आवश्यक है"
      },
      financialAnswers: {
        yes: "हाँ — उपयोगकर्ता द्वारा धन ट्रांसफर की सूचना दी गई",
        no: "नहीं — कोई धन ट्रांसफर नहीं बताया गया",
        not_sure: "अनिश्चित — उपयोगकर्ता को निश्चित जानकारी नहीं है"
      },
      incidentTypes: [
        { id: "upi_payment_scam", label: "UPI / भुगतान धोखाधड़ी" },
        { id: "fake_kyc_bank", label: "नकली KYC / बैंक अधिकारी प्रतिरूपण" },
        { id: "otp_theft", label: "OTP / सत्यापन कोड चोरी" },
        { id: "phishing_link", label: "फ़िशिंग वेबसाइट / नकली लॉगिन लिंक" },
        { id: "fake_job", label: "नकली नौकरी / टास्क ऑफ़र धोखाधड़ी" },
        { id: "lottery_prize", label: "लॉटरी / इनाम / कैशबैक धोखाधड़ी" },
        { id: "loan_scam", label: "तुरंत लोन / अग्रिम शुल्क धोखाधड़ी" },
        { id: "delivery_scam", label: "नकली डिलीवरी / कस्टम पार्सल धोखाधड़ी" },
        { id: "remote_access_app", label: "संदिग्ध ऐप / रिमोट एक्सेस धोखाधड़ी" },
        { id: "other_unsure", label: "अन्य / निश्चित नहीं" }
      ],
      channels: [
        { id: "sms", label: "SMS / टेक्स्ट संदेश" },
        { id: "whatsapp", label: "WhatsApp" },
        { id: "phone_call", label: "फ़ोन कॉल" },
        { id: "email", label: "ईमेल" },
        { id: "website", label: "वेबसाइट / ब्राउज़र लिंक" },
        { id: "upi_app", label: "UPI / भुगतान ऐप" },
        { id: "social_media", label: "सोशल मीडिया (Instagram / Facebook / X)" },
        { id: "other", label: "अन्य माध्यम" }
      ],
      moneyOptions: [
        { id: "yes", label: "हाँ, पैसे ट्रांसफर हुए थे" },
        { id: "no", label: "कोई पैसा ट्रांसफर नहीं हुआ" },
        { id: "not_sure", label: "निश्चित नहीं" }
      ],
      paymentMethods: [
        { id: "upi", label: "UPI (GPay / PhonePe / Paytm / BHIM / बैंक UPI)" },
        { id: "bank_transfer", label: "बैंक ट्रांसफर (IMPS / NEFT / RTGS)" },
        { id: "card", label: "डेबिट / क्रेडिट कार्ड (कार्ड नंबर न लिखें)" },
        { id: "wallet", label: "डिजिटल वॉलेट / गिफ्ट वाउचर" },
        { id: "other", label: "अन्य भुगतान माध्यम" }
      ],
      evidenceItems: [
        { id: "original_message", label: "मूल संदिग्ध संदेश (SMS, ईमेल या चैट टेक्स्ट)" },
        { id: "conversation_screenshot", label: "प्रेषक विवरण सहित बातचीत का स्क्रीनशॉट" },
        { id: "suspicious_url", label: "संदिग्ध URL या वेबसाइट पता (यदि लागू हो)" },
        { id: "caller_details", label: "कॉल विवरण या कॉलर का फ़ोन नंबर / समय" },
        { id: "payment_receipt", label: "भुगतान रसीद या लेन-देन स्क्रीनशॉट (यदि पैसे भेजे गए हों)" },
        { id: "transaction_ref_doc", label: "लेन-देन संदर्भ / UTR नंबर (यदि उपलब्ध हो)" },
        { id: "bank_complaint", label: "बैंक शिकायत पावती या रेफरेंस नंबर (यदि पहले से रिपोर्ट की गई हो)" }
      ],
      actionOptions: [
        { id: "contacted_bank", label: "आधिकारिक सहायता से बैंक / भुगतान ऐप से संपर्क किया" },
        { id: "called_1930", label: "राष्ट्रीय साइबर अपराध हेल्पलाइन 1930 पर कॉल किया" },
        { id: "reported_portal", label: "cybercrime.gov.in पर शिकायत दर्ज की या शुरू की" },
        { id: "changed_passwords", label: "प्रभावित खातों के पासवर्ड बदले और 2FA चालू किया" },
        { id: "blocked_removed", label: "प्रेषक को ब्लॉक किया / संदिग्ध ऐप हटाया" }
      ],
      missingHints: {
        incidentType: "ऐसा घटना प्रकार चुनें जो स्थिति से सबसे अधिक मेल खाता हो।",
        dateTime: "घटना की अनुमानित दिनांक और समय जोड़ें।",
        channel: "इसमें शामिल प्लेटफ़ॉर्म या संपर्क माध्यम बताएं।",
        description: "क्या हुआ इसका संक्षिप्त और तथ्यात्मक विवरण लिखें।",
        moneyTransferred: "स्पष्ट करें कि क्या कोई धनराशि ट्रांसफर हुई थी।",
        paymentMethod: "बताए गए ट्रांसफर में उपयोग किया गया भुगतान माध्यम चुनें।",
        transactionRef: "यदि बैंक रसीद पर उपलब्ध हो तो UTR / लेन-देन संदर्भ ID जोड़ें।",
        paymentReceipt: "रिपोर्ट दर्ज करने से पहले भुगतान रसीद या लेन-देन स्क्रीनशॉट सुरक्षित रखें।",
        bankComplaint: "आधिकारिक चैनलों से तुरंत अपने बैंक से संपर्क करें और शिकायत संख्या सहेजें।",
        messageEvidence: "मूल संदिग्ध संदेश या बिना कटा बातचीत स्क्रीनशॉट सहेजें।",
        suspiciousUrl: "संदिग्ध URL को बिना दोबारा खोले सुरक्षित रूप से नोट करें।",
        callerDetails: "कॉलर का फ़ोन नंबर, दिनांक और कॉल अवधि नोट करें।"
      },
      guidanceHeading: "भारत की आधिकारिक रिपोर्टिंग जानकारी",
      helplineLabel: "राष्ट्रीय साइबर अपराध हेल्पलाइन:",
      portalLabel: "आधिकारिक रिपोर्टिंग पोर्टल:",
      bankAdvice:
        "यदि पैसे ट्रांसफर हुए हैं या बैंकिंग विवरण/OTP उजागर हुए हैं, तो तुरंत अपने बैंक या UPI ऐप की आधिकारिक धोखाधड़ी हेल्पलाइन से संपर्क करें, फिर 1930 पर कॉल करें और https://cybercrime.gov.in/ पर रिपोर्ट दर्ज करें।"
    },
    audioAnalyzer: {
      privacyNotice:
        "गोपनीयता एवं सुरक्षा सूचना: माइक्रोफ़ोन की अनुमति केवल तब मांगी जाती है जब आप 'रिकॉर्डिंग शुरू करें' पर क्लिक करते हैं—फ़ोन कॉल कभी गुप्त रूप से रिकॉर्ड नहीं होते। ऑडियो केवल स्थानीय ट्रांसक्रिप्शन के लिए आपके Scam Shield AI बैकएंड पर भेजा जाता है और प्रोसेसिंग के बाद तुरंत हटा दिया जाता है। ट्रांसक्रिप्ट-आधारित जांच वॉइस क्लोनिंग या वक्ता की पहचान साबित नहीं कर सकती।",
      modeRecord: "लाइव वॉइस रिकॉर्डर",
      modeUpload: "ऑडियो फ़ाइल अपलोड करें",
      transcriptionLangLabel: "बोली गई भाषा (विकल्प)",
      txLangOptions: [
        { code: "auto", label: "स्वतः पहचान (अंग्रेज़ी / हिंदी / तेलुगु)" },
        { code: "en", label: "English (अंग्रेज़ी)" },
        { code: "hi", label: "हिन्दी (Hindi)" },
        { code: "te", label: "తెలుగు (Telugu)" }
      ],
      statusReady: "रिकॉर्डिंग के लिए तैयार",
      statusRecording: "रिकॉर्डिंग चल रही है",
      statusRecorded: "प्लेबैक और जांच के लिए रिकॉर्डिंग तैयार",
      elapsedLabel: "रिकॉर्डिंग समय",
      maxDurationNote: "अधिकतम अवधि: 5 मिनट (अधिकतम फ़ाइल आकार: 10 MB)",
      startRecording: "रिकॉर्डिंग शुरू करें",
      stopRecording: "रिकॉर्डिंग रोकें",
      playPreview: "चलाएं",
      pausePreview: "रोकें",
      deleteAudio: "हटाएं",
      clearAndRetry: "साफ़ करें और पुनः प्रयास करें",
      analyzeAudio: "टेक्स्ट बदलें और जांचें",
      analyzingAudio: "टेक्स्ट बदला और जांचा जा रहा है...",
      uploadPrompt: "ऑडियो फ़ाइल अपलोड करें (WAV, MP3, MPEG, M4A, WebM, OGG)",
      uploadSelectedPrefix: "चयनित फ़ाइल: ",
      uploadSubtitle: "अधिकतम आकार: 10 MB • अधिकतम अवधि: 5 मिनट",
      playbackHeading: "ऑडियो प्लेबैक पूर्वावलोकन",
      micUnsupportedError:
        "इस ब्राउज़र में लाइव रिकॉर्डिंग (MediaRecorder API) समर्थित नहीं है। कृपया ऑडियो फ़ाइल अपलोड करें।",
      micDeniedError:
        "माइक्रोफ़ोन अनुमति अस्वीकार की गई। ब्राउज़र सेटिंग्स में माइक्रोफ़ोन अनुमति दें या ऑडियो फ़ाइल अपलोड करें।",
      micNotFoundError:
        "कोई माइक्रोफ़ोन डिवाइस नहीं मिला। कृपया माइक्रोफ़ोन जोड़ें या ऑडियो फ़ाइल अपलोड करें।",
      micGenericError: "माइक्रोफ़ोन एक्सेस त्रुटि: ",
      unsupportedFormatError:
        "असमर्थित ऑडियो फ़ाइल। कृपया WAV, MP3, MPEG (.mpeg/.mpg), M4A, WebM या OGG फ़ाइल चुनें।",
      emptyFileError: "चयनित ऑडियो फ़ाइल खाली (0 बाइट्स) है।",
      oversizedFileError:
        "ऑडियो फ़ाइल 10 MB की अधिकतम सीमा से बड़ी है।",
      zeroDurationError: "ऑडियो फ़ाइल में कोई चलाने योग्य अवधि नहीं मिली।",
      longDurationError:
        "ऑडियो 5 मिनट की अधिकतम अनुमत अवधि से अधिक लंबा है।",
      transcriptionHeading: "ट्रांसक्रिप्शन परिणाम",
      detectedLangLabel: "पहचानी / प्रयुक्त भाषा",
      durationLabel: "ऑडियो अवधि",
      engineLabel: "ट्रांसक्रिप्शन इंजन",
      statusLabel: "स्थिति",
      statusCompleted: "पूर्ण",
      statusEmpty: "कोई स्पष्ट बोली नहीं मिली",
      transcriptLabel: "निकाला गया टेक्स्ट",
      emptyTranscriptNotice:
        "इस ऑडियो से कोई स्पष्ट बोली नहीं निकाली जा सकी, इसलिए जोखिम स्कोर नहीं निकाला गया। कृपया स्पष्ट रिकॉर्डिंग या सही भाषा विकल्प के साथ पुनः प्रयास करें।",
      truncatedNote:
        "लंबा ट्रांसक्रिप्ट डिटेक्टर की 5,000-अक्षर सीमा तक सीमित किया गया।",
      riskHeading: "ऑडियो धोखाधड़ी जोखिम विश्लेषण",
      secondsUnit: "से."
    }
  },
  te: {
    appTitle: "స్కామ్ షీల్డ్ AI",
    appSubtitle: "మీ డిజిటల్ భద్రతా సహచరుడు",
    languageLabel: "భాష",
    heroBadge: "బహుభాషా సైబర్ రక్షణ • EN / HI / TE",
    heroTitle: "ఆన్‌లైన్ మోసాల నుండి సురక్షితంగా ఉండండి",
    heroSubtitle:
      "మీ తెలివైన డిజిటల్ భద్రతా సహచరుడు. ముప్పులను గుర్తించండి, ప్రమాదాలను అర్థం చేసుకోండి మరియు ఆలస్యం కాకముందే సరైన చర్య తీసుకోండి.",
    heroCtaAnalyze: "సందేశాన్ని విశ్లేషించండి",
    heroCtaEmergency: "అత్యవసర సహాయం (1930)",
    heroTrustItems: [
      "English • हिन्दी • తెలుగు",
      "పారదర్శక నియమ-ఆధారిత తనిఖీ",
      "గోప్యతకు ప్రాధాన్యం ఇచ్చే సెషన్",
      "భారత 1930 & బ్యాంక్ ఫిర్యాదు సిద్ధత"
    ],
    featuresHeading: "సంపూర్ణ 9-మాడ్యూల్ భద్రతా సూట్",
    featuresSubheading:
      "అనుమానాస్పద సందేశాలు మరియు లింక్‌లను పరిశీలించండి, మోసపూరిత పద్ధతులు నేర్చుకోండి, ప్రభావాన్ని అంచనా వేసి రిపోర్ట్ సిద్ధం చేయండి.",
    featureCards: [
      {
        id: "message",
        title: "సందేశ విశ్లేషణ",
        description: "OTP దొంగతనం, నకిలీ KYC మరియు తొందరపాటు సంకేతాల కోసం SMS లేదా చాట్‌లను తనిఖీ చేయండి."
      },
      {
        id: "url",
        title: "URL విశ్లేషణ",
        description: "అనుమానాస్పద డొమైన్లు, IP లింక్‌లు, @ మోసాలు, ప్యూనీకోడ్ మరియు షార్ట్‌నర్లను పరిశీలించండి."
      },
      {
        id: "screenshot",
        title: "స్క్రీన్‌షాట్ OCR",
        description: "PNG/JPG స్క్రీన్‌షాట్ అప్‌లోడ్ చేసి, OCR తో టెక్స్ట్ తీసి, సవరించి విశ్లేషించండి."
      },
      {
        id: "learn",
        title: "లెర్నింగ్ జోన్",
        description: "6 అవగాహన పాఠాలు చదవండి మరియు క్విజ్‌తో మీ సైబర్ భద్రతా జ్ఞానాన్ని పరీక్షించుకోండి."
      },
      {
        id: "emergency",
        title: "అత్యవసర సహాయకుడు",
        description: "బ్యాంక్ ఖాతా, కార్డ్ బ్లాక్, ఫోన్ భద్రత, ఖాతా రికవరీ మరియు ఫిర్యాదు కోసం తక్షణ దశలవారీ సహాయం పొందండి."
      },
      {
        id: "impact",
        title: "స్కామ్ ప్రభావ తనిఖీ",
        description: "ఆర్థిక, గుర్తింపు, ఖాతా, పరికరం మరియు వ్యక్తిగత డేటా ప్రమాద స్థాయిలను అంచనా వేయండి."
      },
      {
        id: "patterns",
        title: "స్కామ్ ప్యాటర్న్ ఇంటెలిజెన్స్",
        description: "10 స్కామ్ వర్గాలు, మానసిక ఒత్తిడి తంత్రాలు మరియు స్థానిక గణాంకాలను పరిశీలించండి."
      },
      {
        id: "report",
        title: "సాక్ష్య సేకరణ & సైబర్‌క్రైమ్ రిపోర్ట్ సహాయకుడు",
        description: "సంఘటన వివరాలు క్రమబద్ధీకరించి, సాక్ష్యాలను గుర్తించి రిపోర్ట్ డౌన్‌లోడ్ లేదా ప్రింట్ చేయండి."
      },
      {
        id: "audio",
        title: "వాయిస్ రికార్డర్ & ఆడియో విశ్లేషకుడు",
        description: "అనుమానాస్పద వాయిస్ సందేశాలను రికార్డ్ లేదా అప్‌లోడ్ చేసి టెక్స్ట్‌గా మార్చి మోసపూరిత సంకేతాలను తనిఖీ చేయండి."
      }
    ],
    tabs: {
      message: "సందేశ విశ్లేషణ",
      url: "URL విశ్లేషణ",
      screenshot: "స్క్రీన్‌షాట్ OCR",
      learn: "లెర్నింగ్ జోన్",
      emergency: "అత్యవసర సహాయకుడు",
      impact: "స్కామ్ ప్రభావ తనిఖీ",
      patterns: "స్కామ్ ప్యాటర్న్ ఇంటెలిజెన్స్",
      report: "సాక్ష్య సేకరణ & సైబర్‌క్రైమ్ రిపోర్ట్ సహాయకుడు",
      audio: "వాయిస్ రికార్డర్ & ఆడియో విశ్లేషకుడు"
    },
    messagePlaceholder: "మీ అనుమానాస్పద సందేశాన్ని ఇక్కడ పేస్ట్ చేయండి...",
    urlPlaceholder: "అనుమానాస్పద వెబ్‌సైట్ లింక్‌ను ఇక్కడ పేస్ట్ చేయండి...",
    analyzeNow: "ఇప్పుడే విశ్లేషించండి",
    analyzing: "విశ్లేషిస్తోంది...",
    uploadPrompt: "స్క్రీన్‌షాట్ అప్‌లోడ్ చేయండి (PNG, JPG, JPEG)",
    uploadSelectedPrefix: "ఎంచుకున్న ఫైల్: ",
    uploadSubtitle: "మీ పరికరం నుండి చిత్రాన్ని ఎంచుకోవడానికి క్లిక్ చేయండి",
    previewAlt: "అప్‌లోడ్ చేసిన స్క్రీన్‌షాట్ ప్రివ్యూ",
    extractText: "టెక్స్ట్ తీయండి",
    extractingText: "టెక్స్ట్ తీస్తోంది...",
    clearImage: "చిత్రాన్ని తొలగించండి",
    extractedLabel: "తీసిన టెక్స్ట్ (విశ్లేషించే ముందు మార్చవచ్చు)",
    extractedPlaceholder:
      "తీసిన టెక్స్ట్ ఇక్కడ కనిపిస్తుంది. విశ్లేషించే ముందు మీరు సవరించవచ్చు...",
    analyzeExtracted: "తీసిన టెక్స్ట్‌ను విశ్లేషించండి",
    ocrEmptyNotice:
      "ఈ చిత్రంలో చదవగలిగే టెక్స్ట్ కనుగొనబడలేదు. మీరు క్రింద సందేశాన్ని మాన్యువల్‌గా టైప్ లేదా పేస్ట్ చేయవచ్చు.",
    ocrSuccessNotice:
      "టెక్స్ట్ విజయవంతంగా తీయబడింది. విశ్లేషించే ముందు క్రింద పరిశీలించి అవసరమైతే సవరించండి.",
    ocrFallbackNotice:
      "సర్వర్‌లో హిందీ/తెలుగు Tesseract భాషా డేటా ఇన్‌స్టాల్ కానందున ఇంగ్లీష్ OCR ఉపయోగించబడింది. క్రింద ఉన్న టెక్స్ట్‌ను పరిశీలించండి.",
    unsupportedImageError:
      "మద్దతు లేని ఫైల్ ఫార్మాట్. దయచేసి PNG, JPG లేదా JPEG చిత్రాన్ని అప్‌లోడ్ చేయండి.",
    backendUnreachable: "బ్యాకెండ్ లోపం: సర్వర్‌ను చేరుకోలేకపోయాము: ",
    ocrErrorPrefix: "OCR లోపం: ",
    backendErrorPrefix: "బ్యాకెండ్ లోపం: ",
    ocrFailedFallback: "టెక్స్ట్ తీయడం విఫలమైంది",
    analysisFailedFallback: "విశ్లేషణ విఫలమైంది",
    requestFailedTitle: "అభ్యర్థన విఫలమైంది",
    analysisResultTitle: "విశ్లేషణ ఫలితం",
    invalidUrlTitle: "చెల్లని URL",
    riskLabels: {
      HIGH: "అధిక ప్రమాదం",
      MEDIUM: "మధ్యస్థ ప్రమాదం",
      LOW: "తక్కువ ప్రమాదం",
      INVALID: "చెల్లని URL"
    },
    riskScoreLabel: "ప్రమాద స్కోరు",
    invalidUrlNote:
      "ఈ ఇన్‌పుట్‌ను సరైన వెబ్‌సైట్ లింక్‌గా విశ్లేషించలేకపోయాము, అందువల్ల ప్రమాద స్కోరు లెక్కించబడలేదు. అక్షరక్రమం తనిఖీ చేసి సరైన డొమైన్ (ఉదా: https://example.com) నమోదు చేయండి.",
    whyInvalidHeading: "ఈ లింక్‌ను ఎందుకు విశ్లేషించలేకపోయాము?",
    whySuspiciousHeading: "ఇది ఎందుకు అనుమానాస్పదంగా ఉంది?",
    noIndicators: "ప్రత్యేక అనుమానాస్పద సంకేతాలు కనిపించలేదు.",
    whatToDoHeading: "మీరు ఏమి చేయాలి?",
    safetySuggestionsHeading: "ముఖ్యమైన భద్రతా సూచనలు",
    disclaimer:
      "ఇది నియమ-ఆధారిత స్వయంచాలక ప్రమాద అంచనా మాత్రమే. తక్కువ ప్రమాద స్కోరు సందేశం లేదా లింక్ పూర్తిగా సురక్షితమని హామీ ఇవ్వదు.",
    footerCopyright: "Scam Shield AI © 2026",
    emergencyPrefix: "సైబర్ మోసాల అత్యవసర సహాయం (భారత్): కాల్ చేయండి ",
    emergencyMiddle: " లేదా ఫిర్యాదు చేయండి ",
    learn: {
      lessonsTab: "మోసాల అవగాహన పాఠాలు",
      quizTab: "ఇంటరాక్టివ్ క్విజ్",
      lessonWord: "పాఠం",
      ofWord: "లో",
      redFlagsHeading: "సాధారణ హెచ్చరిక సంకేతాలు",
      exampleHeading: "నిజ జీవిత ఉదాహరణ",
      whySuspiciousPrefix: "ఇది ఎందుకు అనుమానాస్పదం:",
      howToStaySafeHeading: "సురక్షితంగా ఎలా ఉండాలి",
      testInUrlAnalyzer: "URL విశ్లేషకంలో పరీక్షించండి",
      testInMessageAnalyzer: "సందేశ విశ్లేషకంలో పరీక్షించండి",
      previous: "మునుపటి",
      markAsRead: "చదివినట్లు గుర్తించండి",
      lessonCompleted: "పాఠం పూర్తయింది ✓",
      nextLesson: "తదుపరి పాఠం",
      takeQuiz: "క్విజ్ రాయండి",
      questionWord: "ప్రశ్న",
      scoreWord: "స్కోరు",
      resetQuiz: "క్విజ్ రీసెట్",
      nextQuestion: "తదుపరి ప్రశ్న",
      finishViewScore: "పూర్తి చేసి స్కోరు చూడండి",
      correctLabel: "✓ సరైనది!",
      incorrectLabel: "✕ తప్పు",
      quizComplete: "క్విజ్ పూర్తయింది",
      questionReviewHeading: "ప్రశ్నల సమీక్ష",
      correctShort: "సరైనది ✓",
      incorrectShort: "తప్పు ✕",
      reviewLessons: "పాఠాలు చూడండి",
      retakeQuiz: "మళ్లీ క్విజ్ రాయండి",
      feedbackGreatHeadline: "అద్భుతమైన అవగాహన!",
      feedbackGreatMessage:
        "మీరు చాలా సాధారణ మోస సంకేతాలను గుర్తించారు. అనుకోని లింక్‌లు, OTP అభ్యర్థనలు మరియు చెల్లింపు వినతులను ఎప్పుడూ ధృవీకరించండి.",
      feedbackGoodHeadline: "మంచి ప్రారంభం — సాధన కొనసాగించండి",
      feedbackGoodMessage:
        "మీరు కొన్ని మోస పద్ధతులను గుర్తించారు. పై పాఠాలను మరోసారి చదివితే సూక్ష్మమైన ఫిషింగ్ మరియు UPI మోసాలను కూడా గుర్తించగలరు.",
      feedbackPracticeHeadline: "మరింత సాధన అవసరం",
      feedbackPracticeMessage:
        "అత్యవసర ఒత్తిడి, నకిలీ లింక్‌లు మరియు OTP/UPI మోసాలను గుర్తించడానికి అన్ని 6 పాఠాలను జాగ్రత్తగా చదవండి."
    },
    emergency: {
      title: "అత్యవసర సహాయం & ప్రభావ తనిఖీ",
      subtitle:
        "ఐదు ప్రమాద విభాగాలలో నియమ-ఆధారిత స్కామ్ ప్రభావ అంచనా మరియు ప్రాధాన్యత రికవరీ చెక్‌లిస్ట్ పొందడానికి ఏం జరిగిందో ఎంచుకోండి. ఇక్కడ అసలైన OTP, పాస్‌వర్డ్‌లు, UPI PIN లేదా కార్డ్ నంబర్లను ఎప్పుడూ నమోదు చేయవద్దు.",
      questionHeading: "ఏం జరిగింది?",
      selectionRequired: "అంచనా పొందే ముందు దయచేసి ఏం జరిగిందో ఎంచుకోండి.",
      getPlanButton: "ప్రభావం & రికవరీ ప్లాన్ చూడండి",
      generatingPlan: "పరిశీలిస్తోంది...",
      resetChecklist: "చెక్‌లిస్ట్ రీసెట్",
      neverShareWarning:
        "ముఖ్యమైన భద్రతా హెచ్చరిక: ఈ సైట్‌లో గానీ మరే అనుమానాస్పద సైట్‌లో గానీ అసలైన OTP, పాస్‌వర్డ్‌లు, UPI PIN, కార్డ్ నంబర్లు లేదా బ్యాంకింగ్ వివరాలను ఎప్పుడూ నమోదు చేయవద్దు.",
      impactCheckerHeading: "స్కామ్ ప్రభావ తనిఖీ (Scam Impact Checker)",
      overallImpactLabel: "మొత్తం ప్రభావ స్థాయి",
      howDeterminedLabel: "ఈ స్థాయిని ఎలా నిర్ణయించారు:",
      whyAppliesLabel: "ఈ ప్రమాదం ఎందుకు వర్తించవచ్చు:",
      protectiveActionLabel: "సూచించిన రక్షణ చర్య:",
      riskLevels: {
        Low: "తక్కువ (LOW)",
        Medium: "మధ్యస్థం (MEDIUM)",
        High: "అధికం (HIGH)",
        Critical: "తీవ్రం (CRITICAL)"
      },
      impactCategories: {
        financial_risk: "ఆర్థిక ప్రమాదం",
        identity_theft_risk: "గుర్తింపు దొంగతనం ప్రమాదం",
        account_compromise_risk: "ఖాతా ఆక్రమణ ప్రమాదం",
        device_security_risk: "పరికర భద్రతా ప్రమాదం",
        personal_data_exposure_risk: "వ్యక్తిగత డేటా బహిర్గత ప్రమాదం"
      },
      impactHeading: "సాధ్యమైన ప్రభావం & ప్రమాద స్థితి",
      checklistHeading: "ప్రాధాన్యత ప్రకారం రికవరీ చెక్‌లిస్ట్",
      progressLabel: "పూర్తయినవి",
      ofLabel: "లో",
      emergencyBoxHeading: "భారత సైబర్ క్రైమ్ హెల్ప్‌లైన్ & బ్యాంక్ ఫిర్యాదు",
      helplineLabel: "జాతీయ సైబర్ క్రైమ్ హెల్ప్‌లైన్ (భారత్):",
      portalLabel: "అధికారిక ఫిర్యాదు పోర్టల్:",
      requestFailedFallback: "అత్యవసర రికవరీ మార్గదర్శకాన్ని లోడ్ చేయలేకపోయాము.",
      urgencyLabels: {
        LOW: "తక్కువ ప్రమాదం — ఖాతా రాజీ నిర్ధారించబడలేదు",
        MEDIUM: "సాధ్యమైన ప్రమాదం — వివరాలను జాగ్రత్తగా తనిఖీ చేయండి",
        HIGH: "అధిక ప్రమాదం — వెంటనే చర్య తీసుకోండి",
        CRITICAL: "తీవ్ర ప్రాధాన్యత — వెంటనే చర్య తీసుకోండి"
      },
      categoryLabels: {
        immediate: "తక్షణ చర్య",
        account: "ఖాతా భద్రత",
        banking: "బ్యాంకింగ్ & చెల్లింపు భద్రత",
        reporting: "ఫిర్యాదు మార్గదర్శకం",
        followup: "తదుపరి జాగ్రత్తలు"
      },
      incidents: [
        { id: "received_message", label: "నాకు కేవలం అనుమానాస్పద సందేశం మాత్రమే వచ్చింది." },
        { id: "clicked_link", label: "నేను అనుమానాస్పద లింక్‌పై క్లిక్ చేశాను." },
        { id: "entered_password", label: "నేను నా పాస్‌వర్డ్ నమోదు చేశాను." },
        { id: "shared_otp", label: "నేను నా OTP పంచుకున్నాను." },
        { id: "shared_bank_upi", label: "నేను బ్యాంకింగ్ లేదా UPI వివరాలు పంచుకున్నాను." },
        { id: "transferred_money", label: "నేను డబ్బు బదిలీ చేశాను." },
        { id: "downloaded_app", label: "నేను అనుమానాస్పద యాప్ డౌన్‌లోడ్ చేశాను." },
        { id: "not_sure", label: "ఏం జరిగిందో నాకు ఖచ్చితంగా తెలియదు." }
      ]
    },
    emergencyHelp: {
      title: "అత్యవసర సహాయకుడు",
      subtitle:
        "మిమ్మల్ని మీరు రక్షించుకోవడానికి వెంటనే ఏ చర్య తీసుకోవాలో దశలవారీగా తెలుసుకోవడానికి మీకు అవసరమైన సహాయాన్ని ఎంచుకోండి. ఈ సైట్‌లో అసలైన OTP, పాస్‌వర్డ్‌లు, UPI PIN లేదా కార్డ్ వివరాలను ఎప్పుడూ నమోదు చేయవద్దు.",
      questionHeading: "మీకు ఇప్పుడు ఏ సహాయం కావాలి?",
      selectionRequired: "దయచేసి ముందుగా మీకు అవసరమైన సహాయాన్ని ఎంచుకోండి.",
      getHelpButton: "అత్యవసర సహాయం పొందండి",
      loadingHelp: "అత్యవసర మార్గదర్శకం లోడ్ అవుతోంది...",
      backButton: "అత్యవసర సహాయకుడికి తిరిగి వెళ్లండి",
      urgentActionLabel: "తక్షణ చర్య",
      safetyWarningHeading: "ముఖ్యమైన భద్రతా హెచ్చరిక",
      stepsHeading: "దశలవారీ రక్షణ మార్గదర్శకాలు",
      stepProgressLabel: "పూర్తయినవి",
      ofLabel: "లో",
      resetStepsButton: "దశలను రీసెట్ చేయండి",
      requestFailedFallback: "అత్యవసర సహాయ మార్గదర్శకాన్ని లోడ్ చేయలేకపోయాము.",
      urgencyLabels: {
        MEDIUM: "చర్య అవసరం — సాక్ష్యాలను భద్రపరచి ఫిర్యాదు చేయండి",
        HIGH: "అధిక అత్యవసరం — వెంటనే చర్య తీసుకోండి",
        CRITICAL: "తీవ్ర ప్రాధాన్యత — తక్షణ చర్య అవసరం"
      },
      priorityLabels: {
        urgent: "తక్షణ చర్య",
        action: "రక్షణ దశ",
        verify: "పరిశీలించండి",
        report: "అధికారిక ఫిర్యాదు"
      },
      options: [
        { id: "secure_bank_account", label: "నా బ్యాంక్ ఖాతాను భద్రపరచాలి." },
        { id: "block_card", label: "నా డెబిట్/క్రెడిట్ కార్డ్‌ను బ్లాక్ చేయాలనుకుంటున్నాను." },
        { id: "report_financial_fraud", label: "ఆర్థిక మోసాన్ని నివేదించాలి." },
        { id: "recover_hacked_account", label: "హ్యాక్ అయిన నా ఖాతాను రికవర్ చేయాలనుకుంటున్నాను." },
        { id: "remove_suspicious_app", label: "అనుమానాస్పద యాప్‌ను తొలగించాలి." },
        { id: "secure_phone", label: "నా ఫోన్‌ను భద్రపరచుకోవాలనుకుంటున్నాను." },
        { id: "report_scam", label: "స్కామ్‌ను నివేదించడంలో సహాయం కావాలి." },
        { id: "immediate_safety_guidance", label: "నాకు తక్షణ భద్రతా మార్గదర్శకాలు కావాలి." }
      ]
    },
    patterns: {
      title: "స్కామ్ ప్యాటర్న్ ఇంటెలిజెన్స్",
      subtitle:
        "అనుమానాస్పద సందేశాలలో వాడే నియమ-ఆధారిత స్కామ్ వర్గాలు మరియు మానసిక ఒత్తిడి తంత్రాలను తెలుసుకోండి, మరియు ఈ యాప్‌లో విశ్లేషించిన సందేశాల స్థానిక గణాంకాలను చూడండి.",
      inputPlaceholder:
        "స్కామ్ వర్గాలు మరియు మోసపూరిత తంత్రాలను చూడటానికి అనుమానాస్పద సందేశాన్ని ఇక్కడ పేస్ట్ చేయండి...",
      analyzeButton: "ప్యాటర్న్ విశ్లేషణ చేయండి",
      analyzingButton: "ప్యాటర్న్‌లు పరిశీలిస్తోంది...",
      reportHeading: "వివరణాత్మక ప్యాటర్న్ నివేదిక",
      detectedCategoriesHeading: "గుర్తించబడిన స్కామ్ వర్గాలు",
      matchedPhrasesLabel: "సరిపోలిన పదాలు / సంకేతాలు:",
      tacticsHeading: "గుర్తించబడిన మోసపూరిత తంత్రాలు",
      matchedIndicatorLabel: "సరిపోలిన సంకేతం:",
      whyUsedLabel: "మోసగాళ్లు దీనిని ఎందుకు వాడతారు:",
      howRecognizeLabel: "దీనిని ఎలా గుర్తించాలి:",
      patternExplanationHeading: "ప్యాటర్న్ వివరణ",
      precautionsHeading: "సూచించిన జాగ్రత్తలు",
      noPatternsTitle: "తెలిసిన స్కామ్ ప్యాటర్న్‌లు ఏవీ కనిపించలేదు",
      statsHeading: "స్థానిక ప్యాటర్న్ గణాంకాలు",
      statsNote:
        "ఈ గణాంకాలు మీ బ్రౌజర్‌లో ఈ యాప్ ద్వారా విశ్లేషించిన సందేశాలను మాత్రమే చూపిస్తాయి. పూర్తి వ్యక్తిగత సందేశాలు నిల్వ చేయబడవు లేదా బయటకు పంపబడవు.",
      totalAnalyzedLabel: "విశ్లేషించిన సందేశాలు",
      suspiciousCountLabel: "అనుమానాస్పద సందేశాలు",
      topCategoriesHeading: "అధికంగా కనిపించిన స్కామ్ వర్గాలు",
      topTacticsHeading: "అధికంగా కనిపించిన మోసపూరిత తంత్రాలు",
      noStatsYet: "ఇప్పటివరకు ఏ సందేశం విశ్లేషించబడలేదు.",
      clearStatsButton: "స్థానిక గణాంకాలను క్లియర్ చేయండి",
      categoryNames: {
        fake_kyc_suspension: "నకిలీ KYC / బ్యాంక్ ఖాతా నిలిపివేత",
        otp_theft: "OTP దొంగతనం",
        phishing_fake_login: "ఫిషింగ్ / నకిలీ లాగిన్",
        lottery_prize: "లాటరీ / బహుమతి మోసాలు",
        fake_job: "నకిలీ ఉద్యోగం / ఉపాధి మోసాలు",
        impersonation: "అధికారి/సంస్థ వేషధారణ మోసాలు",
        upi_payment: "UPI / చెల్లింపు మోసాలు",
        loan_scam: "నకిలీ లోన్ మోసాలు",
        delivery_parcel: "డెలివరీ / పార్శిల్ మోసాలు",
        urgency_fear: "తొందరపాటు మరియు భయపెట్టే తంత్రం"
      },
      tacticNames: {
        creating_urgency: "తొందరపాటు లేదా భయాందోళన సృష్టించడం",
        account_suspension_threat: "ఖాతా నిలిపివేత బెదిరింపు",
        asking_otp_confidential: "OTP లేదా రహస్య వివరాలు అడగడం",
        unrealistic_rewards: "అవాస్తవ బహుమతులు లేదా లాభాల ఆశ చూపడం",
        impersonating_orgs: "నమ్మకమైన సంస్థల పేరుతో నటించడం",
        link_payment_pressure: "లింక్‌లపై క్లిక్ చేయమని లేదా డబ్బు పంపమని ఒత్తిడి చేయడం",
        remote_access_pressure: "రిమోట్ యాక్సెస్ లేదా తెలియని యాప్ ఇన్‌స్టాల్ చేయమని కోరడం"
      }
    },
    evidenceReport: {
      title: "సాక్ష్య సేకరణ & సైబర్‌క్రైమ్ రిపోర్ట్ సహాయకుడు",
      subtitle:
        "సంఘటన వివరాలను క్రమబద్ధీకరించండి, సేకరించిన సాక్ష్యాలను గుర్తించండి మరియు మీ బ్యాంక్, హెల్ప్‌లైన్ 1930 లేదా cybercrime.gov.in లో నివేదించడానికి స్పష్టమైన సారాంశాన్ని సిద్ధం చేయండి.",
      privacyBanner:
        "గోప్యత & భద్రతా సూచన: ఎప్పుడూ పాస్‌వర్డ్‌లు, OTP లు, UPI PIN లు, కార్డ్ నంబర్లు, CVV లేదా పూర్తి బ్యాంక్ ఖాతా నంబర్లను నమోదు చేయవద్దు. ఇక్కడ నమోదు చేసే వివరాలు మీ బ్రౌజర్ సెషన్‌లో మాత్రమే ఉంటాయి—బయటి సర్వీసులకు పంపబడవు మరియు శాశ్వతంగా నిల్వ చేయబడవు.",
      preserveNote:
        "అసలు సాక్ష్యాలను భద్రపరచండి: మార్పు చేయని స్క్రీన్‌షాట్లు, పూర్తి సందేశాలు/ఇమెయిల్ వివరాలు, కాల్ లాగ్‌లు మరియు లావాదేవీ రసీదులను మీ పరికరంలో సురక్షితంగా ఉంచండి.",
      formHeading: "1. సంఘటన వివరాలు",
      incidentTypeLabel: "సంఘటన రకం",
      selectPlaceholder: "-- ఒక ఎంపికను ఎంచుకోండి --",
      incidentDateLabel: "అంచనా తేదీ",
      incidentTimeLabel: "అంచనా సమయం",
      channelLabel: "ప్లాట్‌ఫారమ్ లేదా సంప్రదింపు మాధ్యమం",
      otherChannelLabel: "ఇతర మాధ్యమాన్ని పేర్కొనండి",
      otherChannelPlaceholder: "ఉదా: టెలిగ్రామ్ గ్రూప్, మార్కెట్‌ప్లేస్ చాట్...",
      descriptionLabel: "ఏం జరిగిందో సంక్షిప్త వివరణ (గరిష్టంగా 2,000 అక్షరాలు)",
      descriptionPlaceholder:
        "మిమ్మల్ని ఎలా సంప్రదించారు మరియు ఏం జరిగిందో సంక్షిప్తంగా వ్రాయండి. దయచేసి పాస్‌వర్డ్‌లు, OTP, PIN లేదా కార్డ్ నంబర్లు వ్రాయవద్దు.",
      moneyTransferredLabel: "డబ్బు బదిలీ అయిందా?",
      paymentMethodLabel: "చెల్లింపు పద్ధతి (వర్తిస్తే)",
      transactionRefLabel: "లావాదేవీ రిఫరెన్స్ / UTR (ఐచ్ఛికం)",
      transactionRefPlaceholder:
        "ఉదా: 12-అంకెల UPI/IMPS UTR మాత్రమే (కార్డ్/ఖాతా నంబర్లు కాదు)",
      actionsTakenHeading: "ఇప్పటికే తీసుకున్న చర్యలు (ఐచ్ఛికం)",
      checklistHeading: "2. సాక్ష్య సేకరణ చెక్‌లిస్ట్",
      checklistProgress: "సేకరించినవి",
      ofLabel: "లో",
      generateButton: "సంఘటన సారాంశం రూపొందించండి",
      clearFormButton: "ఫారమ్ క్లియర్ చేయండి",
      clearedNotice: "సంఘటన ఫారమ్ మరియు తాత్కాలిక సారాంశం ఈ బ్రౌజర్ సెషన్ నుండి క్లియర్ చేయబడ్డాయి.",
      staleNotice:
        "సారాంశం తయారు చేసిన తర్వాత మీరు ఫారమ్‌ను మార్చారు. అప్‌డేట్ చేయడానికి 'సంఘటన సారాంశం రూపొందించండి'పై క్లిక్ చేయండి.",
      validationTooLongDesc: "వివరణ 2,000 అక్షరాలకు మించకూడదు.",
      validationTooLongUtr: "లావాదేవీ రిఫరెన్స్ / UTR 64 అక్షరాలకు మించకూడదు.",
      validationInvalidUtr:
        "లావాదేవీ రిఫరెన్స్ / UTR లో అక్షరాలు, సంఖ్యలు, ఖాళీలు, హైఫన్, అండర్‌స్కోర్, స్లాష్, కోలన్ లేదా డాట్ మాత్రమే ఉండాలి.",
      validationTooLongChannel: "ఇతర మాధ్యమం పేరు 80 అక్షరాలకు మించకూడదు.",
      reportHeading: "3. సిద్ధం చేసిన సంఘటన సారాంశం",
      downloadButton: "నివేదికను డౌన్‌లోడ్ చేయండి (.txt)",
      printButton: "ప్రింట్ / PDF గా సేవ్ చేయండి",
      copyButton: "సారాంశం కాపీ చేయండి",
      copiedNotice: "సారాంశం క్లిప్‌బోర్డ్‌కు కాపీ చేయబడింది.",
      manualSubmissionNote:
        "సమాచార సారాంశం మాత్రమే: Scam Shield AI మీ ఫిర్యాదును cybercrime.gov.in, 1930 లేదా బ్యాంక్‌కు స్వయంచాలకంగా పంపదు. అధికారికంగా ఫిర్యాదు చేసేటప్పుడు దీనిని రిఫరెన్స్‌గా వాడండి.",
      notProvided: "అందించబడలేదు",
      notApplicable: "వర్తించదు (డబ్బు బదిలీ నమోదు కాలేదు)",
      noEvidenceCollected: "ఇప్పటివరకు ఏ సాక్ష్యం సేకరించినట్లు గుర్తించబడలేదు.",
      noActionsRecorded: "ఇప్పటివరకు ఏ చర్య తీసుకున్నట్లు గుర్తించబడలేదు.",
      noMissingItems:
        "ప్రస్తుత ప్రధాన వివరాలు మరియు వర్తించే సాక్ష్యాలు అన్నీ పూరించబడ్డాయి లేదా గుర్తించబడ్డాయి.",
      reportSections: {
        overviewTitle: "సంఘటన అవలోకనం",
        incidentType: "సంఘటన రకం",
        generatedAt: "సిద్ధం చేసిన సమయం",
        dateTime: "అంచనా తేదీ మరియు సమయం",
        channel: "సంప్రదింపు మాధ్యమం",
        whatHappened: "ఏం జరిగింది",
        financialStatus: "వినియోగదారు తెలిపిన ఆర్థిక నష్టం స్థితి",
        paymentMethod: "చెల్లింపు పద్ధతి",
        transactionRef: "లావాదేవీ రిఫరెన్స్ / UTR",
        availableEvidence: "సేకరించినట్లు గుర్తించిన అందుబాటులో ఉన్న సాక్ష్యాలు",
        actionsTaken: "ఇప్పటికే తీసుకున్న చర్యలు",
        additionalNeeded: "ఇంకా అవసరమైన అదనపు సమాచారం"
      },
      financialAnswers: {
        yes: "అవును — వినియోగదారు డబ్బు బదిలీ అయినట్లు తెలిపారు",
        no: "లేదు — డబ్బు బదిలీ జరగలేదని తెలిపారు",
        not_sure: "ఖచ్చితంగా తెలియదు — డబ్బు బదిలీ జరిగిందో లేదో స్పష్టంగా తెలియదు"
      },
      incidentTypes: [
        { id: "upi_payment_scam", label: "UPI / చెల్లింపు మోసం" },
        { id: "fake_kyc_bank", label: "నకిలీ KYC / బ్యాంక్ అధికారి వేషధారణ" },
        { id: "otp_theft", label: "OTP / ధృవీకరణ కోడ్ దొంగతనం" },
        { id: "phishing_link", label: "ఫిషింగ్ వెబ్‌సైట్ / నకిలీ లాగిన్ లింక్" },
        { id: "fake_job", label: "నకిలీ ఉద్యోగం / టాస్క్ ఆఫర్ మోసం" },
        { id: "lottery_prize", label: "లాటరీ / బహుమతి / క్యాష్‌బ్యాక్ మోసం" },
        { id: "loan_scam", label: "తక్షణ లోన్ / ముందస్తు ఫీజు మోసం" },
        { id: "delivery_scam", label: "నకిలీ డెలివరీ / కస్టమ్స్ పార్శిల్ మోసం" },
        { id: "remote_access_app", label: "అనుమానాస్పద యాప్ / రిమోట్ యాక్సెస్ మోసం" },
        { id: "other_unsure", label: "ఇతర / ఖచ్చితంగా తెలియదు" }
      ],
      channels: [
        { id: "sms", label: "SMS / టెక్స్ట్ సందేశం" },
        { id: "whatsapp", label: "WhatsApp" },
        { id: "phone_call", label: "ఫోన్ కాల్" },
        { id: "email", label: "ఇమెయిల్" },
        { id: "website", label: "వెబ్‌సైట్ / బ్రౌజర్ లింక్" },
        { id: "upi_app", label: "UPI / చెల్లింపు యాప్" },
        { id: "social_media", label: "సోషల్ మీడియా (Instagram / Facebook / X)" },
        { id: "other", label: "ఇతర మాధ్యమం" }
      ],
      moneyOptions: [
        { id: "yes", label: "అవును, డబ్బు బదిలీ అయింది" },
        { id: "no", label: "డబ్బు బదిలీ కాలేదు" },
        { id: "not_sure", label: "ఖచ్చితంగా తెలియదు" }
      ],
      paymentMethods: [
        { id: "upi", label: "UPI (GPay / PhonePe / Paytm / BHIM / బ్యాంక్ UPI)" },
        { id: "bank_transfer", label: "బ్యాంక్ బదిలీ (IMPS / NEFT / RTGS)" },
        { id: "card", label: "డెబిట్ / క్రెడిట్ కార్డ్ (కార్డ్ నంబర్ వ్రాయవద్దు)" },
        { id: "wallet", label: "డిజిటల్ వాలెట్ / గిఫ్ట్ వోచర్" },
        { id: "other", label: "ఇతర చెల్లింపు పద్ధతి" }
      ],
      evidenceItems: [
        { id: "original_message", label: "అసలు అనుమానాస్పద సందేశం (SMS, ఇమెయిల్ లేదా చాట్)" },
        { id: "conversation_screenshot", label: "పంపినవారి వివరాలతో సంభాషణ స్క్రీన్‌షాట్" },
        { id: "suspicious_url", label: "అనుమానాస్పద URL లేదా వెబ్‌సైట్ చిరునామా (వర్తిస్తే)" },
        { id: "caller_details", label: "కాల్ వివరాలు లేదా కాలర్ ఫోన్ నంబర్ / సమయం" },
        { id: "payment_receipt", label: "చెల్లింపు రసీదు లేదా లావాదేవీ స్క్రీన్‌షాట్ (డబ్బు పంపితే)" },
        { id: "transaction_ref_doc", label: "లావాదేవీ రిఫరెన్స్ / UTR నంబర్ (అందుబాటులో ఉంటే)" },
        { id: "bank_complaint", label: "బ్యాంక్ ఫిర్యాదు రసీదు లేదా రిఫరెన్స్ నంబర్ (ఇప్పటికే నివేదిస్తే)" }
      ],
      actionOptions: [
        { id: "contacted_bank", label: "అధికారిక సహాయం ద్వారా బ్యాంక్ / పేమెంట్ యాప్‌ను సంప్రదించాను" },
        { id: "called_1930", label: "జాతీయ సైబర్ క్రైమ్ హెల్ప్‌లైన్ 1930కు కాల్ చేశాను" },
        { id: "reported_portal", label: "cybercrime.gov.in లో ఫిర్యాదు నమోదు చేశాను లేదా ప్రారంభించాను" },
        { id: "changed_passwords", label: "సంబంధిత ఖాతాల పాస్‌వర్డ్‌లు మార్చి 2FA ప్రారంభించాను" },
        { id: "blocked_removed", label: "పంపినవారిని బ్లాక్ చేశాను / అనుమానాస్పద యాప్‌ను తొలగించాను" }
      ],
      missingHints: {
        incidentType: "జరిగిన దానికి సరిపోయే సంఘటన రకాన్ని ఎంచుకోండి.",
        dateTime: "సంఘటన జరిగిన అంచనా తేదీ మరియు సమయాన్ని నమోదు చేయండి.",
        channel: "సంప్రదించిన ప్లాట్‌ఫారమ్ లేదా మాధ్యమాన్ని పేర్కొనండి.",
        description: "ఏం జరిగిందో సంక్షిప్తంగా, వాస్తవంగా వ్రాయండి.",
        moneyTransferred: "డబ్బు బదిలీ అయిందో లేదో స్పష్టం చేయండి.",
        paymentMethod: "నివేదించిన బదిలీకి ఉపయోగించిన చెల్లింపు పద్ధతిని ఎంచుకోండి.",
        transactionRef: "మీ బ్యాంక్ రసీదులో ఉంటే UTR / లావాదేవీ రిఫరెన్స్ ID నమోదు చేయండి.",
        paymentReceipt: "నివేదించే ముందు చెల్లింపు రసీదు లేదా లావాదేవీ స్క్రీన్‌షాట్ భద్రపరచండి.",
        bankComplaint: "వెంటనే అధికారిక మార్గాల్లో మీ బ్యాంక్‌ను సంప్రదించి ఫిర్యాదు నంబర్‌ను సేవ్ చేయండి.",
        messageEvidence: "అసలు అనుమానాస్పద సందేశం లేదా కత్తిరించని చాట్ స్క్రీన్‌షాట్ భద్రపరచండి.",
        suspiciousUrl: "అనుమానాస్పద URLను మళ్లీ క్లిక్ చేయకుండా సురక్షితంగా నోట్ చేయండి.",
        callerDetails: "కాలర్ ఫోన్ నంబర్, తేదీ మరియు కాల్ సమయాన్ని నోట్ చేయండి."
      },
      guidanceHeading: "అధికారిక భారత సైబర్‌క్రైమ్ రిపోర్టింగ్ మార్గదర్శకత్వం",
      helplineLabel: "జాతీయ సైబర్ క్రైమ్ హెల్ప్‌లైన్:",
      portalLabel: "అధికారిక రిపోర్టింగ్ పోర్టల్:",
      bankAdvice:
        "డబ్బు బదిలీ అయినా లేదా బ్యాంకింగ్ వివరాలు/OTP బహిర్గతమైనా, వెంటనే మీ బ్యాంక్ లేదా UPI యాప్ అధికారిక ఫ్రాడ్ హెల్ప్‌లైన్‌ను సంప్రదించి, ఆపై 1930కు కాల్ చేసి https://cybercrime.gov.in/ లో నివేదించండి."
    },
    audioAnalyzer: {
      privacyNotice:
        "గోప్యత & భద్రతా సూచన: మీరు 'రికార్డింగ్ ప్రారంభించండి'పై క్లిక్ చేసిన తర్వాతే మైక్రోఫోన్ అనుమతి అడగబడుతుంది—ఫోన్ కాల్స్ ఎప్పుడూ రహస్యంగా రికార్డ్ చేయబడవు. ఆడియో స్థానిక ట్రాన్స్‌క్రిప్షన్ కోసం మాత్రమే మీ Scam Shield AI బ్యాకెండ్‌కు పంపబడి, ప్రాసెసింగ్ తర్వాత వెంటనే తొలగించబడుతుంది. ట్రాన్స్‌క్రిప్ట్-ఆధారిత విశ్లేషణ వాయిస్ క్లోనింగ్‌ను గుర్తించలేదు లేదా మాట్లాడేవారిని ధృవీకరించలేదు.",
      modeRecord: "లైవ్ వాయిస్ రికార్డర్",
      modeUpload: "ఆడియో ఫైల్ అప్‌లోడ్",
      transcriptionLangLabel: "మాట్లాడే భాష (ఐచ్ఛికం)",
      txLangOptions: [
        { code: "auto", label: "స్వయంచాలక గుర్తింపు (English / Hindi / Telugu)" },
        { code: "en", label: "English" },
        { code: "hi", label: "హిందీ (हिन्दी)" },
        { code: "te", label: "తెలుగు (Telugu)" }
      ],
      statusReady: "రికార్డింగ్‌కు సిద్ధంగా ఉంది",
      statusRecording: "రికార్డింగ్ కొనసాగుతోంది",
      statusRecorded: "ప్లేబ్యాక్ & విశ్లేషణకు రికార్డింగ్ సిద్ధంగా ఉంది",
      elapsedLabel: "రికార్డింగ్ సమయం",
      maxDurationNote: "గరిష్ట సమయం: 5 నిమిషాలు (గరిష్ట పరిమాణం: 10 MB)",
      startRecording: "రికార్డింగ్ ప్రారంభించండి",
      stopRecording: "రికార్డింగ్ ఆపండి",
      playPreview: "ప్లే",
      pausePreview: "పాజ్",
      deleteAudio: "తొలగించండి",
      clearAndRetry: "క్లియర్ చేసి మళ్లీ ప్రయత్నించండి",
      analyzeAudio: "టెక్స్ట్‌గా మార్చి విశ్లేషించండి",
      analyzingAudio: "టెక్స్ట్ మార్పిడి & విశ్లేషణ జరుగుతోంది...",
      uploadPrompt: "ఆడియో ఫైల్ అప్‌లోడ్ చేయండి (WAV, MP3, MPEG, M4A, WebM, OGG)",
      uploadSelectedPrefix: "ఎంచుకున్న ఫైల్: ",
      uploadSubtitle: "గరిష్ట పరిమాణం: 10 MB • గరిష్ట సమయం: 5 నిమిషాలు",
      playbackHeading: "ఆడియో ప్లేబ్యాక్ ప్రివ్యూ",
      micUnsupportedError:
        "ఈ బ్రౌజర్‌లో లైవ్ రికార్డింగ్ (MediaRecorder API) మద్దతు లేదు. దయచేసి ఆడియో ఫైల్ అప్‌లోడ్ చేయండి.",
      micDeniedError:
        "మైక్రోఫోన్ అనుమతి నిరాకరించబడింది. బ్రౌజర్ సెట్టింగ్స్‌లో మైక్రోఫోన్ అనుమతి ఇవ్వండి లేదా ఆడియో ఫైల్ అప్‌లోడ్ చేయండి.",
      micNotFoundError:
        "మైక్రోఫోన్ పరికరం కనుగొనబడలేదు. దయచేసి మైక్రోఫోన్ కనెక్ట్ చేయండి లేదా ఆడియో ఫైల్ అప్‌లోడ్ చేయండి.",
      micGenericError: "మైక్రోఫోన్ లోపం: ",
      unsupportedFormatError:
        "మద్దతు లేని ఆడియో ఫైల్. దయచేసి WAV, MP3, MPEG (.mpeg/.mpg), M4A, WebM లేదా OGG ఫైల్ ఎంచుకోండి.",
      emptyFileError: "ఎంచుకున్న ఆడియో ఫైల్ ఖాళీగా (0 బైట్లు) ఉంది.",
      oversizedFileError:
        "ఆడియో ఫైల్ 10 MB గరిష్ట అప్‌లోడ్ పరిమితిని మించిపోయింది.",
      zeroDurationError: "ఆడియో ఫైల్‌లో ప్లే చేయగల సమయం శూన్యంగా ఉంది.",
      longDurationError:
        "ఆడియో 5 నిమిషాల గరిష్ట పరిమితిని మించి ఉంది.",
      transcriptionHeading: "ట్రాన్స్‌క్రిప్షన్ ఫలితం",
      detectedLangLabel: "గుర్తించిన / వాడిన భాష",
      durationLabel: "ఆడియో నిడివి",
      engineLabel: "ట్రాన్స్‌క్రిప్షన్ ఇంజిన్",
      statusLabel: "స్థితి",
      statusCompleted: "పూర్తయింది",
      statusEmpty: "స్పష్టమైన మాటలు ఏవీ గుర్తించబడలేదు",
      transcriptLabel: "రూపాంతరం చేసిన టెక్స్ట్",
      emptyTranscriptNotice:
        "ఈ ఆడియో నుండి స్పష్టమైన మాటలు గుర్తించబడనందున ప్రమాద స్కోరు లెక్కించబడలేదు. దయచేసి స్పష్టంగా రికార్డ్ చేయండి లేదా సరైన భాషను ఎంచుకుని మళ్లీ ప్రయత్నించండి.",
      truncatedNote:
        "పొడవైన ట్రాన్స్‌క్రిప్ట్ డిటెక్టర్ 5,000-అక్షరాల పరిమితికి తగ్గించబడింది.",
      riskHeading: "ఆడియో స్కామ్ ప్రమాద విశ్లేషణ",
      secondsUnit: "సె."
    }
  }
};

export function getTranslations(language) {
  return TRANSLATIONS[language] || TRANSLATIONS.en;
}
