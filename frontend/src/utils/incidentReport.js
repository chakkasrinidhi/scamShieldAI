import { getTranslations } from "../data/translations";

export const MAX_DESCRIPTION_LENGTH = 2000;
export const MAX_UTR_LENGTH = 64;
export const MAX_OTHER_CHANNEL_LENGTH = 80;

const SAFE_UTR_PATTERN = /^[A-Za-z0-9\-_/.: ]*$/;

export function createInitialIncidentState() {
  return {
    incidentType: "",
    incidentDate: "",
    incidentTime: "",
    channel: "",
    otherChannel: "",
    description: "",
    moneyTransferred: "",
    paymentMethod: "",
    transactionRef: "",
    evidenceChecked: {},
    actionsTaken: {}
  };
}

export function validateIncidentForm(form, copy) {
  const description = form.description || "";
  const transactionRef = (form.transactionRef || "").trim();
  const otherChannel = (form.otherChannel || "").trim();

  if (description.length > MAX_DESCRIPTION_LENGTH) {
    return copy.validationTooLongDesc;
  }

  if (otherChannel.length > MAX_OTHER_CHANNEL_LENGTH) {
    return copy.validationTooLongChannel;
  }

  if (transactionRef.length > MAX_UTR_LENGTH) {
    return copy.validationTooLongUtr;
  }

  if (transactionRef && !SAFE_UTR_PATTERN.test(transactionRef)) {
    return copy.validationInvalidUtr;
  }

  return "";
}

function findOptionLabel(options, id) {
  const match = (options || []).find((item) => item.id === id);
  return match ? match.label : "";
}

function formatDateTime(incidentDate, incidentTime, notProvidedText) {
  const datePart = (incidentDate || "").trim();
  const timePart = (incidentTime || "").trim();
  if (datePart && timePart) {
    return `${datePart}, ${timePart}`;
  }
  return datePart || timePart || notProvidedText;
}

function computeAdditionalInfoNeeded(form, channelText, copy) {
  const missing = [];
  const hints = copy.missingHints;
  const evidence = form.evidenceChecked || {};

  if (!form.incidentType) {
    missing.push(hints.incidentType);
  }
  if (!form.incidentDate && !form.incidentTime) {
    missing.push(hints.dateTime);
  }
  if (!form.channel || channelText === copy.notProvided) {
    missing.push(hints.channel);
  }
  if (!(form.description || "").trim()) {
    missing.push(hints.description);
  }
  if (!form.moneyTransferred) {
    missing.push(hints.moneyTransferred);
  }

  if (form.moneyTransferred === "yes") {
    if (!form.paymentMethod) {
      missing.push(hints.paymentMethod);
    }
    if (!(form.transactionRef || "").trim() && !evidence.transaction_ref_doc) {
      missing.push(hints.transactionRef);
    }
    if (!evidence.payment_receipt) {
      missing.push(hints.paymentReceipt);
    }
    if (!evidence.bank_complaint) {
      missing.push(hints.bankComplaint);
    }
  }

  const isMessageChannel =
    !form.channel ||
    ["sms", "whatsapp", "email", "social_media", "other"].includes(form.channel);
  if (
    isMessageChannel &&
    !evidence.original_message &&
    !evidence.conversation_screenshot
  ) {
    missing.push(hints.messageEvidence);
  }

  if (
    (form.incidentType === "phishing_link" || form.channel === "website") &&
    !evidence.suspicious_url
  ) {
    missing.push(hints.suspiciousUrl);
  }

  if (form.channel === "phone_call" && !evidence.caller_details) {
    missing.push(hints.callerDetails);
  }

  return missing;
}

export function buildIncidentReport(form, language = "en", generatedAtText = "") {
  const t = getTranslations(language).evidenceReport;
  const notProvided = t.notProvided;
  const transferReported = form.moneyTransferred;
  const isNoTransfer = transferReported === "no";

  const incidentTypeLabel =
    findOptionLabel(t.incidentTypes, form.incidentType) || notProvided;
  const dateTimeText = formatDateTime(
    form.incidentDate,
    form.incidentTime,
    notProvided
  );

  let channelText = notProvided;
  if (form.channel === "other") {
    channelText =
      (form.otherChannel || "").trim() ||
      findOptionLabel(t.channels, "other") ||
      notProvided;
  } else if (form.channel) {
    channelText = findOptionLabel(t.channels, form.channel) || notProvided;
  }

  const whatHappenedText = (form.description || "").trim() || notProvided;
  const financialStatusText =
    t.financialAnswers[transferReported] || notProvided;

  const paymentMethodText = isNoTransfer
    ? t.notApplicable
    : findOptionLabel(t.paymentMethods, form.paymentMethod) || notProvided;

  const transactionRefText = isNoTransfer
    ? t.notApplicable
    : (form.transactionRef || "").trim() || notProvided;

  const availableEvidence = t.evidenceItems
    .filter((item) => Boolean(form.evidenceChecked?.[item.id]))
    .map((item) => item.label);

  const actionsTaken = t.actionOptions
    .filter((item) => Boolean(form.actionsTaken?.[item.id]))
    .map((item) => item.label);

  const additionalNeeded = computeAdditionalInfoNeeded(form, channelText, t);

  return {
    generatedAt: generatedAtText || notProvided,
    incidentTypeLabel,
    dateTimeText,
    channelText,
    whatHappenedText,
    financialStatusText,
    paymentMethodText,
    transactionRefText,
    availableEvidence,
    actionsTaken,
    additionalNeeded
  };
}

export function formatIncidentReportText(report, language = "en") {
  const t = getTranslations(language).evidenceReport;
  const s = t.reportSections;

  const evidenceLines =
    report.availableEvidence.length > 0
      ? report.availableEvidence.map((item) => `  - ${item}`)
      : [`  - ${t.noEvidenceCollected}`];

  const actionLines =
    report.actionsTaken.length > 0
      ? report.actionsTaken.map((item) => `  - ${item}`)
      : [`  - ${t.noActionsRecorded}`];

  const missingLines =
    report.additionalNeeded.length > 0
      ? report.additionalNeeded.map((item) => `  - ${item}`)
      : [`  - ${t.noMissingItems}`];

  return [
    "============================================================",
    `SCAM SHIELD AI — ${t.reportHeading}`,
    "============================================================",
    "",
    `[${s.overviewTitle}]`,
    `${s.generatedAt}: ${report.generatedAt}`,
    `${s.incidentType}: ${report.incidentTypeLabel}`,
    `${s.dateTime}: ${report.dateTimeText}`,
    `${s.channel}: ${report.channelText}`,
    "",
    `[${s.whatHappened}]`,
    report.whatHappenedText,
    "",
    `[${s.financialStatus}]`,
    `${s.financialStatus}: ${report.financialStatusText}`,
    `${s.paymentMethod}: ${report.paymentMethodText}`,
    `${s.transactionRef}: ${report.transactionRefText}`,
    "",
    `[${s.availableEvidence}]`,
    ...evidenceLines,
    "",
    `[${s.actionsTaken}]`,
    ...actionLines,
    "",
    `[${s.additionalNeeded}]`,
    ...missingLines,
    "",
    "------------------------------------------------------------",
    t.guidanceHeading,
    `${t.helplineLabel} 1930`,
    `${t.portalLabel} https://cybercrime.gov.in/`,
    t.bankAdvice,
    "",
    t.preserveNote,
    t.manualSubmissionNote,
    "------------------------------------------------------------"
  ].join("\n");
}
