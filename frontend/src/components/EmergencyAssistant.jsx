import { memo, useState } from "react";
import { getTranslations } from "../data/translations";
import { AlertTriangleIcon, CheckShieldIcon } from "./Icons";

function EmergencyAssistant({ apiBaseUrl, language = "en" }) {
  const rootTranslations = getTranslations(language);
  const t = rootTranslations.emergencyHelp;
  const legacyEmergency = rootTranslations.emergency;

  const [selectedNeed, setSelectedNeed] = useState("");
  const [helpResult, setHelpResult] = useState(null);
  const [checkedSteps, setCheckedSteps] = useState({});
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState("");

  const validOptionIds = new Set(t.options.map((item) => item.id));

  const handleSelectNeed = (needId) => {
    setSelectedNeed(needId);
    setError("");
  };

  const fetchEmergencyHelp = async () => {
    if (!selectedNeed || !validOptionIds.has(selectedNeed)) {
      setError(t.selectionRequired);
      return;
    }

    setLoading(true);
    setError("");

    try {
      const response = await fetch(`${apiBaseUrl}/emergency-help`, {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({
          need: selectedNeed,
          language
        })
      });

      const data = await response.json().catch(() => ({}));

      if (!response.ok) {
        const detail = Array.isArray(data.detail)
          ? data.detail.map((item) => item.msg).join(", ")
          : data.detail;
        throw new Error(detail || t.requestFailedFallback);
      }

      setHelpResult(data);
      setCheckedSteps({});
    } catch (err) {
      if (err.message === "Failed to fetch") {
        setError(`${rootTranslations.backendUnreachable}${apiBaseUrl}.`);
      } else {
        setError(`${rootTranslations.backendErrorPrefix}${err.message}`);
      }
    } finally {
      setLoading(false);
    }
  };

  const handleReturnToAssistant = () => {
    setHelpResult(null);
    setCheckedSteps({});
    setError("");
  };

  const toggleStep = (stepId) => {
    setCheckedSteps((prev) => ({
      ...prev,
      [stepId]: !prev[stepId]
    }));
  };

  const resetSteps = () => {
    setCheckedSteps({});
  };

  const steps = helpResult?.steps || [];
  const completedCount = steps.filter((step) => checkedSteps[step.id]).length;
  const urgencyClass = helpResult?.urgency_level?.toLowerCase() || "high";

  return (
    <section className="emergency-assistant">
      {!helpResult ? (
        <div className="result-card emergency-intro-card">
          <h2>{t.title}</h2>
          <p className="lesson-summary">{t.subtitle}</p>

          <div className="safety-warning-banner" role="note">
            {legacyEmergency.neverShareWarning}
          </div>

          <div className="result-section">
            <h3>{t.questionHeading}</h3>
            <div
              className="incident-grid"
              role="radiogroup"
              aria-label={t.questionHeading}
            >
              {t.options.map((item) => {
                const isSelected = selectedNeed === item.id;
                return (
                  <button
                    key={item.id}
                    type="button"
                    role="radio"
                    aria-checked={isSelected}
                    className={`incident-option ${isSelected ? "selected" : ""}`}
                    onClick={() => handleSelectNeed(item.id)}
                  >
                    <span className="incident-indicator">
                      {isSelected ? "●" : "○"}
                    </span>
                    <span>{item.label}</span>
                  </button>
                );
              })}
            </div>
          </div>

          <div className="emergency-submit-row">
            <button
              type="button"
              className="primary-btn"
              disabled={loading}
              onClick={fetchEmergencyHelp}
            >
              {loading && <span className="btn-spinner" aria-hidden="true" />}
              <span>{loading ? t.loadingHelp : t.getHelpButton}</span>
            </button>
          </div>
        </div>
      ) : (
        <article className="result-card emergency-plan-card focused-module-card">
          <div className="emergency-back-row">
            <button
              type="button"
              className="secondary-btn"
              onClick={handleReturnToAssistant}
            >
              ← {t.backButton}
            </button>
            <div className={`risk-status ${urgencyClass}`}>
              {t.urgencyLabels[helpResult.urgency_level] ||
                helpResult.urgency_level}
            </div>
          </div>

          <h2>{helpResult.title}</h2>
          <p className="lesson-summary">{helpResult.summary}</p>

          <div className="emergency-urgent-banner" role="alert">
            <AlertTriangleIcon className="svg-icon-sm" />
            <div>
              <strong>{t.urgentActionLabel}: </strong>
              <span>{helpResult.urgent_banner}</span>
            </div>
          </div>

          <div className="result-section">
            <div className="checklist-header-row">
              <h3>{t.stepsHeading}</h3>
              <span className="checklist-progress">
                {t.stepProgressLabel}: {completedCount} {t.ofLabel}{" "}
                {steps.length}
              </span>
            </div>

            <div className="checklist-items">
              {steps.map((step, index) => {
                const checked = Boolean(checkedSteps[step.id]);
                const priorityLabel =
                  t.priorityLabels[step.priority] || step.priority;
                return (
                  <label
                    key={step.id}
                    className={`checklist-item ${checked ? "checked" : ""}`}
                  >
                    <input
                      type="checkbox"
                      checked={checked}
                      onChange={() => toggleStep(step.id)}
                    />
                    <div className="checklist-body">
                      <span
                        className={`priority-badge priority-${step.priority}`}
                      >
                        {index + 1}. {priorityLabel}
                      </span>
                      <span className="emergency-step-title">{step.title}</span>
                      <span className="checklist-text emergency-step-detail">
                        {step.detail}
                      </span>
                    </div>
                  </label>
                );
              })}
            </div>

            <div className="checklist-actions">
              <button
                type="button"
                className="secondary-btn"
                disabled={completedCount === 0}
                onClick={resetSteps}
              >
                {t.resetStepsButton}
              </button>
              <button
                type="button"
                className="secondary-btn"
                onClick={handleReturnToAssistant}
              >
                ← {t.backButton}
              </button>
            </div>
          </div>

          <div className="safety-warning-banner" role="note">
            <CheckShieldIcon className="inline-heading-icon safety-accent-icon" />
            <strong>{t.safetyWarningHeading}: </strong>
            <span>{helpResult.safety_warning}</span>
          </div>

          {helpResult.emergency_contacts && (
            <div className="emergency-contact-card">
              <h3>{legacyEmergency.emergencyBoxHeading}</h3>
              <p className="emergency-contact-line">
                <strong>{legacyEmergency.helplineLabel}</strong>{" "}
                <span className="helpline-number">
                  {helpResult.emergency_contacts.helpline}
                </span>
              </p>
              <p className="emergency-contact-line">
                <strong>{legacyEmergency.portalLabel}</strong>{" "}
                <a
                  href={helpResult.emergency_contacts.portal_url}
                  target="_blank"
                  rel="noopener noreferrer"
                >
                  {helpResult.emergency_contacts.portal_url}
                </a>
              </p>
              <p className="emergency-contact-guidance">
                {helpResult.emergency_contacts.guidance}
              </p>
            </div>
          )}

          <p className="disclaimer">{helpResult.safety_disclaimer}</p>
        </article>
      )}

      {error && (
        <div className="error-card">
          <h3>{rootTranslations.requestFailedTitle}</h3>
          <p>{error}</p>
        </div>
      )}
    </section>
  );
}

export default memo(EmergencyAssistant);
