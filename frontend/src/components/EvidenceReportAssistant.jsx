import { memo, useEffect, useState } from "react";
import { getTranslations } from "../data/translations";
import {
  buildIncidentReport,
  createInitialIncidentState,
  formatIncidentReportText,
  MAX_DESCRIPTION_LENGTH,
  MAX_OTHER_CHANNEL_LENGTH,
  MAX_UTR_LENGTH,
  validateIncidentForm
} from "../utils/incidentReport";

function EvidenceReportAssistant({ language = "en" }) {
  const rootTranslations = getTranslations(language);
  const t = rootTranslations.evidenceReport;

  const [form, setForm] = useState(() => createInitialIncidentState());
  const [snapshot, setSnapshot] = useState(null);
  const [isStale, setIsStale] = useState(false);
  const [validationError, setValidationError] = useState("");
  const [statusNotice, setStatusNotice] = useState("");

  useEffect(() => {
    const cleanupPrintClass = () => {
      document.body.classList.remove("printing-incident-report");
    };
    window.addEventListener("afterprint", cleanupPrintClass);
    return () => {
      window.removeEventListener("afterprint", cleanupPrintClass);
      cleanupPrintClass();
    };
  }, []);

  const updateField = (field, value) => {
    setForm((prev) => {
      const next = { ...prev, [field]: value };
      if (field === "moneyTransferred" && value === "no") {
        next.paymentMethod = "";
        next.transactionRef = "";
      }
      if (field === "channel" && value !== "other") {
        next.otherChannel = "";
      }
      return next;
    });
    setValidationError("");
    setStatusNotice("");
    if (snapshot) {
      setIsStale(true);
    }
  };

  const toggleEvidenceItem = (itemId) => {
    setForm((prev) => ({
      ...prev,
      evidenceChecked: {
        ...prev.evidenceChecked,
        [itemId]: !prev.evidenceChecked[itemId]
      }
    }));
    setStatusNotice("");
    if (snapshot) {
      setIsStale(true);
    }
  };

  const toggleActionItem = (actionId) => {
    setForm((prev) => ({
      ...prev,
      actionsTaken: {
        ...prev.actionsTaken,
        [actionId]: !prev.actionsTaken[actionId]
      }
    }));
    setStatusNotice("");
    if (snapshot) {
      setIsStale(true);
    }
  };

  const handleGenerateReport = () => {
    const err = validateIncidentForm(form, t);
    if (err) {
      setValidationError(err);
      return;
    }

    setValidationError("");
    setStatusNotice("");
    setSnapshot({
      form: {
        ...form,
        evidenceChecked: { ...form.evidenceChecked },
        actionsTaken: { ...form.actionsTaken }
      },
      generatedAt: new Date().toLocaleString()
    });
    setIsStale(false);
  };

  const handleClearForm = () => {
    setForm(createInitialIncidentState());
    setSnapshot(null);
    setIsStale(false);
    setValidationError("");
    setStatusNotice(t.clearedNotice);
  };

  const generatedReport = snapshot
    ? buildIncidentReport(snapshot.form, language, snapshot.generatedAt)
    : null;

  const handleDownloadTxt = () => {
    if (!generatedReport) return;
    const textContent = formatIncidentReportText(generatedReport, language);
    const blob = new Blob([textContent], { type: "text/plain;charset=utf-8" });
    const objectUrl = URL.createObjectURL(blob);
    const dateStamp = snapshot.form.incidentDate || "summary";
    const link = document.createElement("a");
    link.href = objectUrl;
    link.download = `scam-shield-incident-report-${dateStamp}.txt`;
    document.body.appendChild(link);
    link.click();
    document.body.removeChild(link);
    URL.revokeObjectURL(objectUrl);
  };

  const handlePrintReport = () => {
    if (!generatedReport) return;
    document.body.classList.add("printing-incident-report");
    window.print();
    window.setTimeout(() => {
      document.body.classList.remove("printing-incident-report");
    }, 300);
  };

  const handleCopyReport = async () => {
    if (!generatedReport) return;
    const textContent = formatIncidentReportText(generatedReport, language);
    try {
      if (navigator.clipboard?.writeText) {
        await navigator.clipboard.writeText(textContent);
        setStatusNotice(t.copiedNotice);
      }
    } catch {
      // Ignore clipboard permission errors cleanly; download and print remain available.
    }
  };

  const collectedCount = t.evidenceItems.filter(
    (item) => form.evidenceChecked[item.id]
  ).length;
  const isTransferNo = form.moneyTransferred === "no";

  return (
    <section className="evidence-report-section">
      <div className="result-card evidence-intro-card no-print">
        <h2>{t.title}</h2>
        <p className="lesson-summary">{t.subtitle}</p>

        <div className="safety-warning-banner" role="note">
          {t.privacyBanner}
        </div>

        <p className="preserve-evidence-note">{t.preserveNote}</p>
      </div>

      <div className="result-card evidence-form-card no-print">
        <h3>{t.formHeading}</h3>

        <div className="evidence-form-grid">
          <div className="form-field">
            <label htmlFor="incident-type-select">{t.incidentTypeLabel}</label>
            <select
              id="incident-type-select"
              value={form.incidentType}
              onChange={(e) => updateField("incidentType", e.target.value)}
            >
              <option value="">{t.selectPlaceholder}</option>
              {t.incidentTypes.map((item) => (
                <option key={item.id} value={item.id}>
                  {item.label}
                </option>
              ))}
            </select>
          </div>

          <div className="form-field">
            <label htmlFor="channel-select">{t.channelLabel}</label>
            <select
              id="channel-select"
              value={form.channel}
              onChange={(e) => updateField("channel", e.target.value)}
            >
              <option value="">{t.selectPlaceholder}</option>
              {t.channels.map((item) => (
                <option key={item.id} value={item.id}>
                  {item.label}
                </option>
              ))}
            </select>
          </div>

          <div className="form-field">
            <label htmlFor="incident-date">{t.incidentDateLabel}</label>
            <input
              id="incident-date"
              type="date"
              value={form.incidentDate}
              onChange={(e) => updateField("incidentDate", e.target.value)}
            />
          </div>

          <div className="form-field">
            <label htmlFor="incident-time">{t.incidentTimeLabel}</label>
            <input
              id="incident-time"
              type="time"
              value={form.incidentTime}
              onChange={(e) => updateField("incidentTime", e.target.value)}
            />
          </div>
        </div>

        {form.channel === "other" && (
          <div className="form-field form-field-full">
            <label htmlFor="other-channel">{t.otherChannelLabel}</label>
            <input
              id="other-channel"
              type="text"
              maxLength={MAX_OTHER_CHANNEL_LENGTH}
              placeholder={t.otherChannelPlaceholder}
              value={form.otherChannel}
              onChange={(e) => updateField("otherChannel", e.target.value)}
            />
          </div>
        )}

        <div className="form-field form-field-full">
          <div className="field-label-row">
            <label htmlFor="incident-description">{t.descriptionLabel}</label>
            <span className="char-counter">
              {form.description.length}/{MAX_DESCRIPTION_LENGTH}
            </span>
          </div>
          <textarea
            id="incident-description"
            maxLength={MAX_DESCRIPTION_LENGTH}
            placeholder={t.descriptionPlaceholder}
            value={form.description}
            onChange={(e) => updateField("description", e.target.value)}
          />
        </div>

        <div className="evidence-form-grid">
          <div className="form-field">
            <label htmlFor="money-transferred">{t.moneyTransferredLabel}</label>
            <select
              id="money-transferred"
              value={form.moneyTransferred}
              onChange={(e) => updateField("moneyTransferred", e.target.value)}
            >
              <option value="">{t.selectPlaceholder}</option>
              {t.moneyOptions.map((item) => (
                <option key={item.id} value={item.id}>
                  {item.label}
                </option>
              ))}
            </select>
          </div>

          <div className="form-field">
            <label htmlFor="payment-method">{t.paymentMethodLabel}</label>
            <select
              id="payment-method"
              disabled={isTransferNo}
              value={form.paymentMethod}
              onChange={(e) => updateField("paymentMethod", e.target.value)}
            >
              <option value="">{t.selectPlaceholder}</option>
              {t.paymentMethods.map((item) => (
                <option key={item.id} value={item.id}>
                  {item.label}
                </option>
              ))}
            </select>
          </div>
        </div>

        <div className="form-field form-field-full">
          <label htmlFor="transaction-ref">{t.transactionRefLabel}</label>
          <input
            id="transaction-ref"
            type="text"
            disabled={isTransferNo}
            maxLength={MAX_UTR_LENGTH}
            placeholder={t.transactionRefPlaceholder}
            value={form.transactionRef}
            onChange={(e) => updateField("transactionRef", e.target.value)}
          />
        </div>

        <div className="result-section">
          <h4>{t.actionsTakenHeading}</h4>
          <div className="checklist-items">
            {t.actionOptions.map((action) => {
              const checked = Boolean(form.actionsTaken[action.id]);
              return (
                <label
                  key={action.id}
                  className={`checklist-item ${checked ? "checked" : ""}`}
                >
                  <input
                    type="checkbox"
                    checked={checked}
                    onChange={() => toggleActionItem(action.id)}
                  />
                  <span className="checklist-text">{action.label}</span>
                </label>
              );
            })}
          </div>
        </div>
      </div>

      <div className="result-card evidence-checklist-card no-print">
        <div className="checklist-header-row">
          <h3>{t.checklistHeading}</h3>
          <span className="checklist-progress">
            {t.checklistProgress}: {collectedCount} {t.ofLabel}{" "}
            {t.evidenceItems.length}
          </span>
        </div>

        <div className="checklist-items">
          {t.evidenceItems.map((item) => {
            const checked = Boolean(form.evidenceChecked[item.id]);
            return (
              <label
                key={item.id}
                className={`checklist-item ${checked ? "checked" : ""}`}
              >
                <input
                  type="checkbox"
                  checked={checked}
                  onChange={() => toggleEvidenceItem(item.id)}
                />
                <span className="checklist-text">{item.label}</span>
              </label>
            );
          })}
        </div>

        {validationError && (
          <div className="error-card">
            <h3>{rootTranslations.requestFailedTitle}</h3>
            <p>{validationError}</p>
          </div>
        )}

        {statusNotice && <p className="ocr-notice">{statusNotice}</p>}

        <div className="evidence-actions-row">
          <button
            type="button"
            className="primary-btn"
            onClick={handleGenerateReport}
          >
            {t.generateButton}
          </button>

          <button
            type="button"
            className="secondary-btn"
            onClick={handleClearForm}
          >
            {t.clearFormButton}
          </button>
        </div>
      </div>

      {generatedReport && (
        <article className="result-card report-printable-card">
          <div className="checklist-header-row">
            <h2>{t.reportHeading}</h2>
            <div className="report-export-actions no-print">
              <button
                type="button"
                className="secondary-btn report-action-btn"
                onClick={handleDownloadTxt}
              >
                {t.downloadButton}
              </button>
              <button
                type="button"
                className="secondary-btn report-action-btn"
                onClick={handlePrintReport}
              >
                {t.printButton}
              </button>
              <button
                type="button"
                className="secondary-btn report-action-btn"
                onClick={handleCopyReport}
              >
                {t.copyButton}
              </button>
            </div>
          </div>

          {isStale && <p className="stale-report-notice no-print">{t.staleNotice}</p>}

          <div className="report-summary-grid">
            <div className="report-summary-row">
              <strong>{t.reportSections.generatedAt}:</strong>
              <span>{generatedReport.generatedAt}</span>
            </div>
            <div className="report-summary-row">
              <strong>{t.reportSections.incidentType}:</strong>
              <span>{generatedReport.incidentTypeLabel}</span>
            </div>
            <div className="report-summary-row">
              <strong>{t.reportSections.dateTime}:</strong>
              <span>{generatedReport.dateTimeText}</span>
            </div>
            <div className="report-summary-row">
              <strong>{t.reportSections.channel}:</strong>
              <span>{generatedReport.channelText}</span>
            </div>
            <div className="report-summary-row">
              <strong>{t.reportSections.financialStatus}:</strong>
              <span>{generatedReport.financialStatusText}</span>
            </div>
            <div className="report-summary-row">
              <strong>{t.reportSections.paymentMethod}:</strong>
              <span>{generatedReport.paymentMethodText}</span>
            </div>
            <div className="report-summary-row">
              <strong>{t.reportSections.transactionRef}:</strong>
              <span>{generatedReport.transactionRefText}</span>
            </div>
          </div>

          <div className="result-section">
            <h3>{t.reportSections.whatHappened}</h3>
            <p className="report-paragraph">{generatedReport.whatHappenedText}</p>
          </div>

          <div className="result-section">
            <h3>{t.reportSections.availableEvidence}</h3>
            {generatedReport.availableEvidence.length > 0 ? (
              <ul>
                {generatedReport.availableEvidence.map((item, idx) => (
                  <li key={idx}>{item}</li>
                ))}
              </ul>
            ) : (
              <p className="report-muted">{t.noEvidenceCollected}</p>
            )}
          </div>

          <div className="result-section">
            <h3>{t.reportSections.actionsTaken}</h3>
            {generatedReport.actionsTaken.length > 0 ? (
              <ul>
                {generatedReport.actionsTaken.map((item, idx) => (
                  <li key={idx}>{item}</li>
                ))}
              </ul>
            ) : (
              <p className="report-muted">{t.noActionsRecorded}</p>
            )}
          </div>

          <div className="result-section">
            <h3>{t.reportSections.additionalNeeded}</h3>
            {generatedReport.additionalNeeded.length > 0 ? (
              <ul>
                {generatedReport.additionalNeeded.map((item, idx) => (
                  <li key={idx}>{item}</li>
                ))}
              </ul>
            ) : (
              <p className="report-muted">{t.noMissingItems}</p>
            )}
          </div>

          <div className="emergency-contact-card">
            <h3>{t.guidanceHeading}</h3>
            <p className="emergency-contact-line">
              <strong>{t.helplineLabel}</strong>{" "}
              <span className="helpline-number">1930</span>
            </p>
            <p className="emergency-contact-line">
              <strong>{t.portalLabel}</strong>{" "}
              <a
                href="https://cybercrime.gov.in/"
                target="_blank"
                rel="noopener noreferrer"
              >
                https://cybercrime.gov.in/
              </a>
            </p>
            <p className="emergency-contact-guidance">{t.bankAdvice}</p>
          </div>

          <p className="disclaimer">{t.manualSubmissionNote}</p>
        </article>
      )}
    </section>
  );
}

export default memo(EvidenceReportAssistant);
