import { memo, useCallback, useEffect, useRef, useState } from "react";
import "./App.css";
import "./styles/redesign.css";
import LearningZone from "./components/LearningZone";
import EmergencyAssistant from "./components/EmergencyAssistant";
import ScamImpactChecker from "./components/ScamImpactChecker";
import PatternIntelligence from "./components/PatternIntelligence";
import PatternReportView from "./components/PatternReportView";
import EvidenceReportAssistant from "./components/EvidenceReportAssistant";
import VoiceAudioAnalyzer from "./components/VoiceAudioAnalyzer";
import {
  AlertTriangleIcon,
  BrandShieldIcon,
  CheckShieldIcon,
  FeatureIcon,
  HeroCyberVisual,
  RiskGauge
} from "./components/Icons";
import { getTranslations, LANGUAGE_OPTIONS } from "./data/translations";
import { loadPatternStats, recordPatternStats } from "./utils/patternStats";

const API_BASE_URL =
  import.meta.env.VITE_API_URL?.trim().replace(/\/+$/, "") ||
  "http://127.0.0.1:8000";
const ALLOWED_IMAGE_TYPES = ["image/png", "image/jpeg", "image/jpg"];
const ALLOWED_IMAGE_EXT = /\.(png|jpe?g)$/i;

const HeroSection = memo(function HeroSection({
  t,
  onAnalyzeCta,
  onEmergencyCta
}) {
  return (
    <section className="hero-section panel-animate">
      <div className="hero-copy">
        <span className="hero-badge">
          <span className="hero-badge-dot" aria-hidden="true" />
          <span>{t.heroBadge}</span>
        </span>
        <h1>{t.heroTitle}</h1>
        <p className="hero-subtitle">{t.heroSubtitle}</p>

        <div className="hero-cta-row">
          <button
            type="button"
            className="primary-btn hero-primary-cta"
            onClick={onAnalyzeCta}
          >
            <FeatureIcon id="message" className="btn-icon" />
            <span>{t.heroCtaAnalyze}</span>
          </button>

          <button
            type="button"
            className="secondary-btn hero-secondary-cta"
            onClick={onEmergencyCta}
          >
            <FeatureIcon id="emergency" className="btn-icon" />
            <span>{t.heroCtaEmergency}</span>
          </button>
        </div>

        <div className="hero-trust-strip" role="list">
          {t.heroTrustItems.map((item, idx) => (
            <div key={idx} className="trust-pill" role="listitem">
              <CheckShieldIcon className="trust-pill-icon" />
              <span>{item}</span>
            </div>
          ))}
        </div>
      </div>

      <div className="hero-visual-col">
        <HeroCyberVisual />
      </div>
    </section>
  );
});

const FeatureCardsHub = memo(function FeatureCardsHub({
  t,
  mode,
  onSelectFeature
}) {
  return (
    <section className="features-hub" aria-labelledby="features-hub-title">
      <div className="section-heading-block">
        <h2 id="features-hub-title">{t.featuresHeading}</h2>
        <p>{t.featuresSubheading}</p>
      </div>

      <div className="feature-cards-grid">
        {t.featureCards.map((card, index) => {
          const isActive = mode === card.id;
          return (
            <button
              key={card.id}
              type="button"
              aria-pressed={isActive}
              className={`feature-nav-card ${isActive ? "active" : ""}`}
              onClick={() => onSelectFeature(card.id, true)}
            >
              <div className="feature-card-top">
                <span className="feature-icon-wrap">
                  <FeatureIcon id={card.id} className="feature-icon-svg" />
                </span>
                <span className="feature-step-num">
                  {String(index + 1).padStart(2, "0")}
                </span>
              </div>
              <h3>{card.title}</h3>
              <p>{card.description}</p>
            </button>
          );
        })}
      </div>
    </section>
  );
});

function App() {
  const [language, setLanguage] = useState("en");
  const [mode, setMode] = useState("message");
  const [message, setMessage] = useState("");
  const [url, setUrl] = useState("");
  const [selectedFile, setSelectedFile] = useState(null);
  const [previewUrl, setPreviewUrl] = useState("");
  const [extractedText, setExtractedText] = useState("");
  const [hasExtracted, setHasExtracted] = useState(false);
  const [extracting, setExtracting] = useState(false);
  const [ocrNotice, setOcrNotice] = useState("");
  const [result, setResult] = useState(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState("");
  const [patternStats, setPatternStats] = useState(() => loadPatternStats());

  const fileInputRef = useRef(null);
  const workspaceRef = useRef(null);
  const messageInputRef = useRef(null);

  const t = getTranslations(language);

  useEffect(() => {
    return () => {
      if (previewUrl) {
        URL.revokeObjectURL(previewUrl);
      }
    };
  }, [previewUrl]);

  const handleLanguageChange = (nextLanguage) => {
    setLanguage(nextLanguage);
    setResult(null);
    setError("");
    setOcrNotice("");
  };

  const switchMode = useCallback((nextMode, shouldScroll = false) => {
    setMode(nextMode);
    setResult(null);
    setError("");
    if (shouldScroll && workspaceRef.current) {
      workspaceRef.current.scrollIntoView({ behavior: "smooth", block: "start" });
    }
  }, []);

  const handleHeroAnalyzeCta = useCallback(() => {
    setMode("message");
    setResult(null);
    setError("");
    if (workspaceRef.current) {
      workspaceRef.current.scrollIntoView({ behavior: "smooth", block: "start" });
    }
    window.setTimeout(() => {
      messageInputRef.current?.focus();
    }, 250);
  }, []);

  const handleHeroEmergencyCta = useCallback(() => {
    switchMode("emergency", true);
  }, [switchMode]);

  const tryExampleInAnalyzer = useCallback((targetMode, sampleText) => {
    setMode(targetMode);
    if (targetMode === "url") {
      setUrl(sampleText);
    } else {
      setMessage(sampleText);
    }
    setResult(null);
    setError("");
    if (workspaceRef.current) {
      workspaceRef.current.scrollIntoView({ behavior: "smooth", block: "start" });
    }
  }, []);

  const handleFileChange = (event) => {
    const file = event.target.files?.[0];
    if (!file) return;

    const validMime = ALLOWED_IMAGE_TYPES.includes(file.type.toLowerCase());
    const validExt = ALLOWED_IMAGE_EXT.test(file.name);

    if (!validMime && !validExt) {
      setError(t.unsupportedImageError);
      setSelectedFile(null);
      setPreviewUrl("");
      setExtractedText("");
      setHasExtracted(false);
      setOcrNotice("");
      setResult(null);
      if (fileInputRef.current) {
        fileInputRef.current.value = "";
      }
      return;
    }

    setError("");
    setResult(null);
    setOcrNotice("");
    setExtractedText("");
    setHasExtracted(false);
    setSelectedFile(file);
    setPreviewUrl(URL.createObjectURL(file));
  };

  const handleAudioPatternStats = useCallback((patternReport, riskLevel) => {
    setPatternStats(recordPatternStats(patternReport, riskLevel));
  }, []);

  const clearScreenshot = () => {
    setSelectedFile(null);
    setPreviewUrl("");
    setExtractedText("");
    setHasExtracted(false);
    setOcrNotice("");
    setResult(null);
    setError("");
    if (fileInputRef.current) {
      fileInputRef.current.value = "";
    }
  };

  const extractText = async () => {
    if (!selectedFile) return;

    setExtracting(true);
    setError("");
    setOcrNotice("");
    setResult(null);

    const formData = new FormData();
    formData.append("file", selectedFile);
    formData.append("language", language);

    try {
      const response = await fetch(`${API_BASE_URL}/extract-text`, {
        method: "POST",
        body: formData
      });

      const data = await response.json().catch(() => ({}));

      if (!response.ok) {
        throw new Error(data.detail || t.ocrFailedFallback);
      }

      const text = (data.extracted_text || "").trim();
      setExtractedText(text);
      setHasExtracted(true);

      if (!text) {
        setOcrNotice(t.ocrEmptyNotice);
      } else if (language !== "en" && data.requested_language_supported === false) {
        setOcrNotice(t.ocrFallbackNotice);
      } else {
        setOcrNotice(t.ocrSuccessNotice);
      }
    } catch (err) {
      if (err.message === "Failed to fetch") {
        setError(`${t.backendUnreachable}${API_BASE_URL}.`);
      } else {
        setError(`${t.ocrErrorPrefix}${err.message}`);
      }
    } finally {
      setExtracting(false);
    }
  };

  const analyze = async () => {
    const value =
      mode === "message"
        ? message
        : mode === "url"
          ? url
          : extractedText;

    if (!value.trim()) return;

    setLoading(true);
    setResult(null);
    setError("");

    const endpoint =
      mode === "url"
        ? `${API_BASE_URL}/analyze-url`
        : `${API_BASE_URL}/analyze`;

    const body =
      mode === "url"
        ? { url: value, language }
        : { message: value, language };

    try {
      const response = await fetch(endpoint, {
        method: "POST",
        headers: {
          "Content-Type": "application/json"
        },
        body: JSON.stringify(body)
      });

      const data = await response.json().catch(() => ({}));

      if (!response.ok) {
        const detailMessage = Array.isArray(data.detail)
          ? data.detail.map((item) => item.msg).join(", ")
          : data.detail;
        throw new Error(detailMessage || t.analysisFailedFallback);
      }

      setResult(data);
      if (mode !== "url" && data.pattern_report) {
        setPatternStats(recordPatternStats(data.pattern_report, data.risk_level));
      }
    } catch (err) {
      if (err.message === "Failed to fetch") {
        setError(`${t.backendUnreachable}${API_BASE_URL}.`);
      } else {
        setError(`${t.backendErrorPrefix}${err.message}`);
      }
    } finally {
      setLoading(false);
    }
  };

  const riskClass = result?.risk_level?.toLowerCase();
  const isInvalidResult = result?.risk_level === "INVALID";
  const riskLabel =
    t.riskLabels[result?.risk_level] || `${result?.risk_level} RISK`;
  const isAnalyzerMode =
    mode === "message" || mode === "url" || mode === "screenshot";
  const activeFeature =
    t.featureCards.find((card) => card.id === mode) || t.featureCards[0];

  return (
    <div className="app">
      <div className="ambient-backdrop" aria-hidden="true">
        <div className="ambient-orb ambient-orb-blue" />
        <div className="ambient-orb ambient-orb-teal" />
        <div className="ambient-orb ambient-orb-violet" />
        <div className="ambient-grid" />
      </div>

      <header className="topbar">
        <div className="header-content">
          <div className="brand">
            <div className="brand-mark">
              <BrandShieldIcon className="brand-mark-svg" />
            </div>
            <div>
              <h2>{t.appTitle}</h2>
              <p>{t.appSubtitle}</p>
            </div>
          </div>

          <div className="header-actions">
            <div className="language-selector">
              <label htmlFor="language-select">{t.languageLabel}</label>
              <select
                id="language-select"
                aria-label={t.languageLabel}
                value={language}
                onChange={(e) => handleLanguageChange(e.target.value)}
              >
                {LANGUAGE_OPTIONS.map((option) => (
                  <option key={option.code} value={option.code}>
                    {option.label}
                  </option>
                ))}
              </select>
            </div>
          </div>
        </div>
      </header>

      <main className="main-container">
        <HeroSection
          t={t}
          onAnalyzeCta={handleHeroAnalyzeCta}
          onEmergencyCta={handleHeroEmergencyCta}
        />

        <FeatureCardsHub t={t} mode={mode} onSelectFeature={switchMode} />

        <section
          id="workspace-panel"
          ref={workspaceRef}
          className="workspace-panel"
        >
          <div key={mode} className="workspace-banner panel-animate">
            <div className="workspace-banner-icon">
              <FeatureIcon id={activeFeature.id} className="feature-icon-svg" />
            </div>
            <div>
              <h2>{activeFeature.title}</h2>
              <p>{activeFeature.description}</p>
            </div>
          </div>

          {mode === "message" && (
            <div className="glass-workspace-card panel-animate">
              <div className="input-shell">
                <textarea
                  id="message-input"
                  ref={messageInputRef}
                  placeholder={t.messagePlaceholder}
                  value={message}
                  onChange={(e) => {
                    setMessage(e.target.value);
                    setResult(null);
                    setError("");
                  }}
                />
                <div className="input-shell-footer">
                  <span className="char-counter">{message.length}/5000</span>
                  <button
                    type="button"
                    className="primary-btn analyze-submit-btn"
                    disabled={!message.trim() || loading}
                    onClick={analyze}
                  >
                    {loading && <span className="btn-spinner" aria-hidden="true" />}
                    <span>{loading ? t.analyzing : t.analyzeNow}</span>
                  </button>
                </div>
              </div>
            </div>
          )}

          {mode === "url" && (
            <div className="glass-workspace-card panel-animate">
              <div className="url-input-shell">
                <div className="url-input-row">
                  <span className="url-input-icon" aria-hidden="true">
                    <FeatureIcon id="url" className="svg-icon-sm" />
                  </span>
                  <input
                    type="text"
                    placeholder={t.urlPlaceholder}
                    value={url}
                    onChange={(e) => {
                      setUrl(e.target.value);
                      setResult(null);
                      setError("");
                    }}
                  />
                </div>

                <div className="input-shell-footer">
                  <span className="char-counter">{url.length}/2048</span>
                  <button
                    type="button"
                    className="primary-btn analyze-submit-btn"
                    disabled={!url.trim() || loading}
                    onClick={analyze}
                  >
                    {loading && <span className="btn-spinner" aria-hidden="true" />}
                    <span>{loading ? t.analyzing : t.analyzeNow}</span>
                  </button>
                </div>
              </div>
            </div>
          )}

          {mode === "screenshot" && (
            <div className="glass-workspace-card panel-animate">
              <section className="screenshot-panel">
                <label className="upload-dropzone" htmlFor="screenshot-upload">
                  <input
                    ref={fileInputRef}
                    id="screenshot-upload"
                    type="file"
                    accept="image/png,image/jpeg,.png,.jpg,.jpeg"
                    onChange={handleFileChange}
                  />
                  <span className="upload-icon-badge" aria-hidden="true">
                    <FeatureIcon id="screenshot" className="feature-icon-svg" />
                  </span>
                  <span className="upload-title">
                    {selectedFile
                      ? `${t.uploadSelectedPrefix}${selectedFile.name}`
                      : t.uploadPrompt}
                  </span>
                  <span className="upload-subtitle">{t.uploadSubtitle}</span>
                </label>

                {previewUrl && (
                  <div className="preview-box">
                    <img
                      src={previewUrl}
                      alt={t.previewAlt}
                      className="preview-image"
                      decoding="async"
                    />

                    <div className="ocr-actions">
                      <button
                        type="button"
                        className="primary-btn"
                        disabled={extracting || loading}
                        onClick={extractText}
                      >
                        {extracting && (
                          <span className="btn-spinner" aria-hidden="true" />
                        )}
                        <span>{extracting ? t.extractingText : t.extractText}</span>
                      </button>

                      <button
                        type="button"
                        className="secondary-btn"
                        disabled={extracting || loading}
                        onClick={clearScreenshot}
                      >
                        {t.clearImage}
                      </button>
                    </div>
                  </div>
                )}

                {ocrNotice && <p className="ocr-notice">{ocrNotice}</p>}

                {(hasExtracted || extractedText) && (
                  <div className="extracted-section">
                    <label htmlFor="extracted-text" className="extracted-label">
                      {t.extractedLabel}
                    </label>
                    <textarea
                      id="extracted-text"
                      placeholder={t.extractedPlaceholder}
                      value={extractedText}
                      onChange={(e) => {
                        setExtractedText(e.target.value);
                        setResult(null);
                        setError("");
                      }}
                    />

                    <button
                      type="button"
                      className="primary-btn"
                      disabled={!extractedText.trim() || loading || extracting}
                      onClick={analyze}
                    >
                      {loading && <span className="btn-spinner" aria-hidden="true" />}
                      <span>{loading ? t.analyzing : t.analyzeExtracted}</span>
                    </button>
                  </div>
                )}
              </section>
            </div>
          )}

          {mode === "learn" && (
            <div className="panel-animate">
              <LearningZone
                language={language}
                onTryExample={tryExampleInAnalyzer}
              />
            </div>
          )}

          {mode === "emergency" && (
            <div className="panel-animate">
              <EmergencyAssistant
                key={language}
                apiBaseUrl={API_BASE_URL}
                language={language}
              />
            </div>
          )}

          {mode === "impact" && (
            <div className="panel-animate">
              <ScamImpactChecker
                key={language}
                apiBaseUrl={API_BASE_URL}
                language={language}
              />
            </div>
          )}

          {mode === "patterns" && (
            <div className="panel-animate">
              <PatternIntelligence
                key={language}
                apiBaseUrl={API_BASE_URL}
                language={language}
                stats={patternStats}
                onStatsChange={setPatternStats}
              />
            </div>
          )}

          {mode === "report" && (
            <div className="panel-animate">
              <EvidenceReportAssistant language={language} />
            </div>
          )}

          {mode === "audio" && (
            <div className="panel-animate">
              <VoiceAudioAnalyzer
                apiBaseUrl={API_BASE_URL}
                language={language}
                onPatternReport={handleAudioPatternStats}
              />
            </div>
          )}

          {isAnalyzerMode && loading && (
            <div className="scan-loading-bar" role="status">
              <div className="scan-loading-track">
                <div className="scan-loading-shimmer" />
              </div>
              <span>{t.analyzing}</span>
            </div>
          )}

          {isAnalyzerMode && error && (
            <div className="error-card panel-animate">
              <div className="error-card-header">
                <AlertTriangleIcon className="error-icon" />
                <h3>{t.requestFailedTitle}</h3>
              </div>
              <p>{error}</p>
            </div>
          )}

          {isAnalyzerMode && result && (
            <section className="result-card result-visualization-card panel-animate">
              <div className="result-top-bar">
                <h2>
                  {isInvalidResult ? t.invalidUrlTitle : t.analysisResultTitle}
                </h2>
                <div className={`risk-status-pill ${riskClass}`}>
                  {isInvalidResult || riskClass === "high" || riskClass === "medium" ? (
                    <AlertTriangleIcon className="svg-icon-sm" />
                  ) : (
                    <CheckShieldIcon className="svg-icon-sm" />
                  )}
                  <span>{riskLabel}</span>
                </div>
              </div>

              {isInvalidResult ? (
                <div className="invalid-result-body">
                  <p className="invalid-url-note">{t.invalidUrlNote}</p>

                  <div className="result-visual-grid">
                    <div className="result-evidence-panel">
                      <h3>
                        <AlertTriangleIcon className="inline-heading-icon" />
                        <span>{t.whyInvalidHeading}</span>
                      </h3>
                      {result.reasons?.length > 0 ? (
                        <ul className="styled-reason-list">
                          {result.reasons.map((reason, index) => (
                            <li key={index}>{reason}</li>
                          ))}
                        </ul>
                      ) : (
                        <p>{t.noIndicators}</p>
                      )}
                    </div>

                    <div className="result-safety-panel">
                      <h3>
                        <CheckShieldIcon className="inline-heading-icon safety-accent-icon" />
                        <span>{t.whatToDoHeading}</span>
                      </h3>
                      <p className="safety-panel-lead">{result.recommendation}</p>
                    </div>
                  </div>
                </div>
              ) : (
                <>
                  <div className="risk-hero-meter">
                    <RiskGauge score={result.risk_score} riskClass={riskClass} />
                    <div className="risk-meter-details">
                      <div className="risk-score-row">
                        <span className="risk-score-title">{t.riskScoreLabel}</span>
                        <strong className={`risk-score-value ${riskClass}`}>
                          {result.risk_score}/100
                        </strong>
                      </div>
                      <div className="risk-linear-track" aria-hidden="true">
                        <div
                          className={`risk-linear-fill ${riskClass}`}
                          style={{
                            width: `${Math.max(
                              0,
                              Math.min(100, Number(result.risk_score) || 0)
                            )}%`
                          }}
                        />
                      </div>
                      <p className="risk-meter-recommendation">
                        {result.recommendation}
                      </p>
                    </div>
                  </div>

                  <div className="result-visual-grid">
                    <div className="result-evidence-panel">
                      <h3>
                        <AlertTriangleIcon className="inline-heading-icon" />
                        <span>{t.whySuspiciousHeading}</span>
                      </h3>

                      {result.reasons?.length > 0 ? (
                        <ul className="styled-reason-list">
                          {result.reasons.map((reason, index) => (
                            <li key={index}>{reason}</li>
                          ))}
                        </ul>
                      ) : (
                        <p className="result-empty-copy">{t.noIndicators}</p>
                      )}
                    </div>

                    <div className="result-safety-panel">
                      <h3>
                        <CheckShieldIcon className="inline-heading-icon safety-accent-icon" />
                        <span>{t.whatToDoHeading}</span>
                      </h3>
                      <p className="safety-panel-lead">{result.recommendation}</p>

                      {result.safety_steps?.length > 0 && (
                        <div className="safety-steps-block">
                          <h4>{t.safetySuggestionsHeading}</h4>
                          <ul className="styled-safety-list">
                            {result.safety_steps.map((step, index) => {
                              const isEmergency =
                                step.includes("1930") ||
                                step.includes("cybercrime.gov.in");
                              return (
                                <li
                                  key={index}
                                  className={
                                    isEmergency
                                      ? "safety-step-item safety-step-emergency"
                                      : "safety-step-item"
                                  }
                                >
                                  <span
                                    className="safety-step-icon"
                                    aria-hidden="true"
                                  >
                                    {isEmergency ? (
                                      <AlertTriangleIcon className="svg-icon-sm" />
                                    ) : (
                                      <CheckShieldIcon className="svg-icon-sm" />
                                    )}
                                  </span>
                                  <span>{step}</span>
                                </li>
                              );
                            })}
                          </ul>
                        </div>
                      )}
                    </div>
                  </div>

                  {mode !== "url" && result.pattern_report?.has_patterns && (
                    <div className="result-patterns-panel">
                      <PatternReportView
                        report={result.pattern_report}
                        language={language}
                        compact
                      />
                    </div>
                  )}
                </>
              )}

              <p className="disclaimer">{t.disclaimer}</p>
            </section>
          )}
        </section>
      </main>

      <footer className="site-footer">
        <div className="footer-inner">
          <p>{t.footerCopyright}</p>
          <p className="emergency-footer">
            {t.emergencyPrefix}
            <strong>1930</strong>
            {t.emergencyMiddle}
            <a
              href="https://cybercrime.gov.in/"
              target="_blank"
              rel="noopener noreferrer"
            >
              cybercrime.gov.in
            </a>
          </p>
        </div>
      </footer>
    </div>
  );
}

export default App;
