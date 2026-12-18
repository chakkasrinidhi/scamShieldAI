import { memo, useState } from "react";
import { getTranslations } from "../data/translations";

const IMPACT_PROGRESS = {
  low: 25,
  medium: 50,
  high: 75,
  critical: 100
};

function ScamImpactChecker({ apiBaseUrl, language = "en" }) {
  const rootTranslations = getTranslations(language);
  const t = rootTranslations.emergency;

  const [selectedIncident, setSelectedIncident] = useState("");
  const [impact, setImpact] = useState(null);
  const [checkedSteps, setCheckedSteps] = useState({});
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState("");

  const validIncidentIds = new Set(t.incidents.map((item) => item.id));

  const handleSelectIncident = (incidentId) => {
    setSelectedIncident(incidentId);
    setError("");
  };

  const fetchImpactAssessment = async () => {
    if (!selectedIncident || !validIncidentIds.has(selectedIncident)) {
      setError(t.selectionRequired);
      return;
    }

    setLoading(true);
    setError("");

    try {
      const response = await fetch(`${apiBaseUrl}/impact-assessment`, {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({
          incident: selectedIncident,
          language
        })
      });

      const impactData = await response.json().catch(() => ({}));

      if (!response.ok) {
        const detail = Array.isArray(impactData.detail)
          ? impactData.detail.map((item) => item.msg).join(", ")
          : impactData.detail;
        throw new Error(detail || t.requestFailedFallback);
      }

      setImpact(impactData);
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

  const toggleStep = (stepId) => {
    setCheckedSteps((prev) => ({
      ...prev,
      [stepId]: !prev[stepId]
    }));
  };

  const resetChecklist = () => {
    setCheckedSteps({});
  };

  const recoveryActions = impact?.recovery_actions || [];
  const completedCount = recoveryActions.filter(
    (step) => checkedSteps[step.id]
  ).length;
  const overallImpactClass =
    impact?.overall_impact_level?.toLowerCase() || "medium";

  return (
    <section className="emergency-assistant">
      <div className="result-card emergency-intro-card">
        <h2>{t.impactCheckerHeading}</h2>
        <p className="lesson-summary">{t.subtitle}</p>

        <div className="safety-warning-banner" role="note">
          {t.neverShareWarning}
        </div>

        <div className="result-section">
          <h3>{t.questionHeading}</h3>
          <div
            className="incident-grid"
            role="radiogroup"
            aria-label={t.questionHeading}
          >
            {t.incidents.map((item) => {
              const isSelected = selectedIncident === item.id;
              return (
                <button
                  key={item.id}
                  type="button"
                  role="radio"
                  aria-checked={isSelected}
                  className={`incident-option ${isSelected ? "selected" : ""}`}
                  onClick={() => handleSelectIncident(item.id)}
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
            onClick={fetchImpactAssessment}
          >
            {loading ? t.generatingPlan : t.getPlanButton}
          </button>
        </div>
      </div>

      {error && (
        <div className="error-card">
          <h3>{rootTranslations.requestFailedTitle}</h3>
          <p>{error}</p>
        </div>
      )}

      {impact && (
        <>
          <article className="result-card impact-card focused-module-card">
            <h2>{t.impactCheckerHeading}</h2>

            <div className={`risk-status ${overallImpactClass}`}>
              {t.overallImpactLabel}:{" "}
              {t.riskLevels[impact.overall_impact_level] ||
                impact.overall_impact_level}
            </div>

            <p className="compromise-status">{impact.compromise_status}</p>

            <div className="result-section">
              <p className="overall-rule-note">
                <strong>{t.howDeterminedLabel}</strong>{" "}
                {impact.overall_explanation}
              </p>
            </div>

            <div className="impact-categories-grid">
              {impact.categories.map((cat) => {
                const levelClass = cat.level.toLowerCase();
                const categoryTitle =
                  t.impactCategories[cat.category] || cat.category;
                const levelText = t.riskLevels[cat.level] || cat.level;
                const progressWidth = IMPACT_PROGRESS[levelClass] || 50;

                return (
                  <div key={cat.category} className="impact-category-item">
                    <div className="impact-category-header">
                      <h4>{categoryTitle}</h4>
                      <span className={`impact-badge impact-${levelClass}`}>
                        {levelText}
                      </span>
                    </div>

                    <div className="impact-meter-track" aria-hidden="true">
                      <div
                        className={`impact-meter-fill impact-${levelClass}`}
                        style={{ width: `${progressWidth}%` }}
                      />
                    </div>

                    <p className="impact-explanation">{cat.explanation}</p>

                    <p className="impact-detail">
                      <strong>{t.whyAppliesLabel}</strong> {cat.why_applies}
                    </p>

                    <p className="impact-detail">
                      <strong>{t.protectiveActionLabel}</strong>{" "}
                      {cat.protective_action}
                    </p>
                  </div>
                );
              })}
            </div>

            <p className="disclaimer">{impact.assessment_disclaimer}</p>
          </article>

          {recoveryActions.length > 0 && (
            <article className="result-card emergency-plan-card">
              <div className={`risk-status ${overallImpactClass}`}>
                {impact.risk_summary_label}
              </div>

              <div className="result-section">
                <div className="checklist-header-row">
                  <h3>{t.checklistHeading}</h3>
                  <span className="checklist-progress">
                    {t.progressLabel}: {completedCount} {t.ofLabel}{" "}
                    {recoveryActions.length}
                  </span>
                </div>

                <div className="checklist-items">
                  {recoveryActions.map((step, index) => {
                    const checked = Boolean(checkedSteps[step.id]);
                    const categoryLabel =
                      t.categoryLabels[step.category] || step.category;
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
                            className={`priority-badge priority-${step.category}`}
                          >
                            {index + 1}. {categoryLabel}
                          </span>
                          <span className="checklist-text">{step.text}</span>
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
                    onClick={resetChecklist}
                  >
                    {t.resetChecklist}
                  </button>
                </div>
              </div>

              {impact.emergency_contacts && (
                <div className="emergency-contact-card">
                  <h3>{t.emergencyBoxHeading}</h3>
                  <p className="emergency-contact-line">
                    <strong>{t.helplineLabel}</strong>{" "}
                    <span className="helpline-number">
                      {impact.emergency_contacts.helpline}
                    </span>
                  </p>
                  <p className="emergency-contact-line">
                    <strong>{t.portalLabel}</strong>{" "}
                    <a
                      href={impact.emergency_contacts.portal_url}
                      target="_blank"
                      rel="noopener noreferrer"
                    >
                      {impact.emergency_contacts.portal_url}
                    </a>
                  </p>
                  <p className="emergency-contact-guidance">
                    {impact.emergency_contacts.guidance}
                  </p>
                </div>
              )}
            </article>
          )}
        </>
      )}
    </section>
  );
}

export default memo(ScamImpactChecker);
