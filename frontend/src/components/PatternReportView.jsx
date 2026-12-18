import { memo } from "react";
import { getTranslations } from "../data/translations";

function PatternReportView({ report, language = "en", compact = false }) {
  if (!report) return null;

  const t = getTranslations(language).patterns;
  const categories = report.detected_categories || [];
  const tactics = report.manipulation_tactics || [];

  if (compact && !report.has_patterns) {
    return null;
  }

  return (
    <div className={`pattern-report ${compact ? "pattern-report-inline" : ""}`}>
      <h3>{t.reportHeading}</h3>

      {!report.has_patterns ? (
        <div className="pattern-empty-box">
          <strong>{t.noPatternsTitle}</strong>
          <p>{report.pattern_explanation}</p>
        </div>
      ) : (
        <>
          {categories.length > 0 && (
            <div className="pattern-subsection">
              <h4>{t.detectedCategoriesHeading}</h4>
              <div className="pattern-cards">
                {categories.map((cat) => (
                  <div key={cat.id} className="pattern-card-item">
                    <span className="pattern-category-badge">{cat.name}</span>
                    <p className="pattern-matched-line">
                      <strong>{t.matchedPhrasesLabel}</strong>{" "}
                      {cat.matched_phrases.join(", ")}
                    </p>
                    <p className="pattern-item-text">{cat.explanation}</p>
                  </div>
                ))}
              </div>
            </div>
          )}

          {tactics.length > 0 && (
            <div className="pattern-subsection">
              <h4>{t.tacticsHeading}</h4>
              <div className="pattern-cards">
                {tactics.map((tactic) => (
                  <div key={tactic.id} className="pattern-card-item">
                    <strong className="tactic-title">{tactic.name}</strong>
                    <p className="pattern-matched-line">
                      <strong>{t.matchedIndicatorLabel}</strong>{" "}
                      {tactic.matched_indicators.join(", ")}
                    </p>
                    <p className="pattern-item-text">
                      <strong>{t.whyUsedLabel}</strong> {tactic.why_used}
                    </p>
                    <p className="pattern-item-text">
                      <strong>{t.howRecognizeLabel}</strong>{" "}
                      {tactic.how_to_recognize}
                    </p>
                  </div>
                ))}
              </div>
            </div>
          )}

          <div className="pattern-subsection">
            <h4>{t.patternExplanationHeading}</h4>
            <p className="pattern-item-text">{report.pattern_explanation}</p>
          </div>
        </>
      )}

      {!compact && report.precautions?.length > 0 && (
        <div className="pattern-subsection">
          <h4>{t.precautionsHeading}</h4>
          <ul className="pattern-precautions-list">
            {report.precautions.map((item, idx) => (
              <li key={idx}>{item}</li>
            ))}
          </ul>
        </div>
      )}

      {!compact && report.disclaimer && (
        <p className="disclaimer">{report.disclaimer}</p>
      )}
    </div>
  );
}

export default memo(PatternReportView);
