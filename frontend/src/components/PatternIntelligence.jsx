import { memo, useState } from "react";
import { getTranslations } from "../data/translations";
import {
  clearPatternStats,
  getTopCounts,
  recordPatternStats
} from "../utils/patternStats";
import PatternReportView from "./PatternReportView";

function PatternIntelligence({
  apiBaseUrl,
  language = "en",
  stats,
  onStatsChange
}) {
  const rootTranslations = getTranslations(language);
  const t = rootTranslations.patterns;

  const [sampleText, setSampleText] = useState("");
  const [report, setReport] = useState(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState("");

  const analyzePatterns = async () => {
    if (!sampleText.trim()) return;

    setLoading(true);
    setError("");
    setReport(null);

    try {
      const response = await fetch(`${apiBaseUrl}/pattern-intelligence`, {
        method: "POST",
        headers: {
          "Content-Type": "application/json"
        },
        body: JSON.stringify({
          message: sampleText,
          language
        })
      });

      const data = await response.json().catch(() => ({}));

      if (!response.ok) {
        const detail = Array.isArray(data.detail)
          ? data.detail.map((item) => item.msg).join(", ")
          : data.detail;
        throw new Error(detail || rootTranslations.analysisFailedFallback);
      }

      setReport(data);
      const updated = recordPatternStats(data, null);
      if (onStatsChange) {
        onStatsChange(updated);
      }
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

  const handleClearStats = () => {
    const empty = clearPatternStats();
    if (onStatsChange) {
      onStatsChange(empty);
    }
  };

  const topCategories = getTopCounts(stats?.categoryCounts);
  const topTactics = getTopCounts(stats?.tacticCounts);

  return (
    <section className="pattern-intelligence-section">
      <div className="result-card pattern-intro-card">
        <h2>{t.title}</h2>
        <p className="lesson-summary">{t.subtitle}</p>

        <div className="pattern-input-box">
          <textarea
            placeholder={t.inputPlaceholder}
            value={sampleText}
            onChange={(e) => {
              setSampleText(e.target.value);
              setReport(null);
              setError("");
            }}
          />

          <button
            type="button"
            className="primary-btn"
            disabled={!sampleText.trim() || loading}
            onClick={analyzePatterns}
          >
            {loading ? t.analyzingButton : t.analyzeButton}
          </button>
        </div>
      </div>

      {error && (
        <div className="error-card">
          <h3>{rootTranslations.requestFailedTitle}</h3>
          <p>{error}</p>
        </div>
      )}

      {report && (
        <article className="result-card pattern-result-card">
          <PatternReportView report={report} language={language} />
        </article>
      )}

      <article className="result-card pattern-stats-card">
        <div className="checklist-header-row">
          <h3>{t.statsHeading}</h3>
          <button
            type="button"
            className="secondary-btn stats-clear-btn"
            disabled={!stats?.totalAnalyzed}
            onClick={handleClearStats}
          >
            {t.clearStatsButton}
          </button>
        </div>

        <div className="stats-summary-grid">
          <div className="stat-box">
            <span className="stat-value">{stats?.totalAnalyzed || 0}</span>
            <span className="stat-label">{t.totalAnalyzedLabel}</span>
          </div>
          <div className="stat-box">
            <span className="stat-value">{stats?.suspiciousCount || 0}</span>
            <span className="stat-label">{t.suspiciousCountLabel}</span>
          </div>
        </div>

        {stats?.totalAnalyzed === 0 ? (
          <p className="stats-empty-note">{t.noStatsYet}</p>
        ) : (
          <div className="stats-breakdown-grid">
            <div className="stats-list-box">
              <h4>{t.topCategoriesHeading}</h4>
              {topCategories.length > 0 ? (
                <ul>
                  {topCategories.map(([catId, count]) => (
                    <li key={catId}>
                      <span>{t.categoryNames[catId] || catId}</span>
                      <strong>{count}</strong>
                    </li>
                  ))}
                </ul>
              ) : (
                <p className="stats-empty-note">—</p>
              )}
            </div>

            <div className="stats-list-box">
              <h4>{t.topTacticsHeading}</h4>
              {topTactics.length > 0 ? (
                <ul>
                  {topTactics.map(([tacticId, count]) => (
                    <li key={tacticId}>
                      <span>{t.tacticNames[tacticId] || tacticId}</span>
                      <strong>{count}</strong>
                    </li>
                  ))}
                </ul>
              ) : (
                <p className="stats-empty-note">—</p>
              )}
            </div>
          </div>
        )}

        <p className="disclaimer">{t.statsNote}</p>
      </article>
    </section>
  );
}

export default memo(PatternIntelligence);
