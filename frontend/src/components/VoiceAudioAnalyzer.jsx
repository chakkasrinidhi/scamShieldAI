import { memo, useEffect, useRef, useState } from "react";
import { getTranslations } from "../data/translations";
import {
  AlertTriangleIcon,
  CheckShieldIcon,
  FeatureIcon,
  RiskGauge
} from "./Icons";
import PatternReportView from "./PatternReportView";

const MAX_AUDIO_BYTES = 10 * 1024 * 1024;
const MAX_DURATION_SECONDS = 300;
const ALLOWED_AUDIO_EXT = /\.(wav|mp3|mpeg|mpg|m4a|aac|webm|ogg|opus)$/i;
const ALLOWED_AUDIO_TYPES = new Set([
  "audio/wav",
  "audio/x-wav",
  "audio/wave",
  "audio/vnd.wave",
  "audio/mpeg",
  "audio/x-mpeg",
  "audio/mpg",
  "audio/x-mpg",
  "audio/mp2",
  "audio/mp3",
  "video/mpeg",
  "video/x-mpeg",
  "video/mpg",
  "audio/mp4",
  "audio/m4a",
  "audio/x-m4a",
  "audio/aac",
  "audio/aacp",
  "audio/x-aac",
  "audio/webm",
  "video/webm",
  "audio/ogg",
  "audio/opus",
  "application/ogg"
]);

const RECORDER_MIME_CANDIDATES = [
  "audio/webm;codecs=opus",
  "audio/webm",
  "audio/ogg;codecs=opus",
  "audio/ogg",
  "audio/mp4"
];

function formatElapsed(totalSeconds) {
  const mins = Math.floor(totalSeconds / 60);
  const secs = totalSeconds % 60;
  return `${String(mins).padStart(2, "0")}:${String(secs).padStart(2, "0")}`;
}

function extensionForMime(mimeType) {
  const base = (mimeType || "").split(";")[0].trim().toLowerCase();
  if (base.includes("ogg")) return "ogg";
  if (base.includes("mp4")) return "m4a";
  if (base.includes("mpeg") || base.includes("mp3")) return "mp3";
  if (base.includes("wav")) return "wav";
  return "webm";
}

function VoiceAudioAnalyzer({
  apiBaseUrl,
  language = "en",
  onPatternReport
}) {
  const rootT = getTranslations(language);
  const t = rootT.audioAnalyzer;

  const [inputMode, setInputMode] = useState("record");
  const [txLanguage, setTxLanguage] = useState("auto");
  const [isRecording, setIsRecording] = useState(false);
  const [isPlaying, setIsPlaying] = useState(false);
  const [elapsedSeconds, setElapsedSeconds] = useState(0);
  const [audioFile, setAudioFile] = useState(null);
  const [audioUrl, setAudioUrl] = useState("");
  const [analyzing, setAnalyzing] = useState(false);
  const [error, setError] = useState("");
  const [audioResult, setAudioResult] = useState(null);

  const fileInputRef = useRef(null);
  const audioElemRef = useRef(null);
  const recorderRef = useRef(null);
  const streamRef = useRef(null);
  const chunksRef = useRef([]);
  const timerRef = useRef(null);
  const cancelledRef = useRef(false);

  useEffect(() => {
    return () => {
      if (audioUrl) {
        URL.revokeObjectURL(audioUrl);
      }
    };
  }, [audioUrl]);

  useEffect(() => {
    return () => {
      cancelledRef.current = true;
      if (timerRef.current) {
        window.clearInterval(timerRef.current);
      }
      if (recorderRef.current && recorderRef.current.state !== "inactive") {
        try {
          recorderRef.current.stop();
        } catch {
          // Ignore recorder stop errors during unmount cleanup.
        }
      }
      if (streamRef.current) {
        streamRef.current.getTracks().forEach((track) => track.stop());
      }
    };
  }, []);

  const stopStreamTracks = () => {
    if (streamRef.current) {
      streamRef.current.getTracks().forEach((track) => track.stop());
      streamRef.current = null;
    }
  };

  const clearTimer = () => {
    if (timerRef.current) {
      window.clearInterval(timerRef.current);
      timerRef.current = null;
    }
  };

  const resetAudioState = () => {
    if (audioElemRef.current) {
      audioElemRef.current.pause();
    }
    setIsPlaying(false);
    setAudioFile(null);
    setAudioUrl("");
    setAudioResult(null);
    setError("");
    setElapsedSeconds(0);
    if (fileInputRef.current) {
      fileInputRef.current.value = "";
    }
  };

  const switchInputMode = (nextTab) => {
    if (isRecording) return;
    setInputMode(nextTab);
    resetAudioState();
  };

  const stopRecording = () => {
    clearTimer();
    if (recorderRef.current && recorderRef.current.state !== "inactive") {
      try {
        recorderRef.current.stop();
      } catch {
        stopStreamTracks();
        setIsRecording(false);
      }
    } else {
      stopStreamTracks();
      setIsRecording(false);
    }
  };

  const startRecording = async () => {
    if (
      !navigator.mediaDevices?.getUserMedia ||
      typeof MediaRecorder === "undefined"
    ) {
      setError(t.micUnsupportedError);
      return;
    }

    resetAudioState();
    cancelledRef.current = false;

    try {
      const stream = await navigator.mediaDevices.getUserMedia({ audio: true });
      streamRef.current = stream;

      let chosenMime = "";
      if (typeof MediaRecorder.isTypeSupported === "function") {
        chosenMime =
          RECORDER_MIME_CANDIDATES.find((candidate) =>
            MediaRecorder.isTypeSupported(candidate)
          ) || "";
      }

      const recorder = chosenMime
        ? new MediaRecorder(stream, { mimeType: chosenMime })
        : new MediaRecorder(stream);

      chunksRef.current = [];
      recorderRef.current = recorder;

      recorder.ondataavailable = (event) => {
        if (event.data && event.data.size > 0) {
          chunksRef.current.push(event.data);
        }
      };

      recorder.onstop = () => {
        clearTimer();
        stopStreamTracks();
        setIsRecording(false);

        if (cancelledRef.current) {
          chunksRef.current = [];
          return;
        }

        const mimeType =
          recorder.mimeType || chosenMime || "audio/webm";
        const blob = new Blob(chunksRef.current, { type: mimeType });
        chunksRef.current = [];

        if (!blob.size) {
          setError(t.emptyFileError);
          return;
        }
        if (blob.size > MAX_AUDIO_BYTES) {
          setError(t.oversizedFileError);
          return;
        }

        const ext = extensionForMime(mimeType);
        const recordedFile = new File([blob], `voice-recording.${ext}`, {
          type: mimeType.split(";")[0]
        });

        setAudioFile(recordedFile);
        setAudioUrl(URL.createObjectURL(blob));
      };

      recorder.start(250);
      setIsRecording(true);
      setElapsedSeconds(0);

      timerRef.current = window.setInterval(() => {
        setElapsedSeconds((prev) => {
          const next = prev + 1;
          if (next >= MAX_DURATION_SECONDS) {
            stopRecording();
          }
          return next;
        });
      }, 1000);
    } catch (err) {
      stopStreamTracks();
      setIsRecording(false);
      if (
        err?.name === "NotAllowedError" ||
        err?.name === "PermissionDeniedError"
      ) {
        setError(t.micDeniedError);
      } else if (
        err?.name === "NotFoundError" ||
        err?.name === "DevicesNotFoundError"
      ) {
        setError(t.micNotFoundError);
      } else {
        setError(`${t.micGenericError}${err?.message || ""}`);
      }
    }
  };

  const handleFileChange = (event) => {
    const file = event.target.files?.[0];
    if (!file) return;

    const baseMime = (file.type || "").split(";")[0].trim().toLowerCase();
    const validMime = baseMime ? ALLOWED_AUDIO_TYPES.has(baseMime) : false;
    const validExt = ALLOWED_AUDIO_EXT.test(file.name);
    const isOctetOrEmpty = !baseMime || baseMime === "application/octet-stream";
    const isAllowed = baseMime
      ? validMime || (isOctetOrEmpty && validExt)
      : validExt;

    if (!isAllowed) {
      resetAudioState();
      setError(t.unsupportedFormatError);
      return;
    }

    if (file.size === 0) {
      resetAudioState();
      setError(t.emptyFileError);
      return;
    }

    if (file.size > MAX_AUDIO_BYTES) {
      resetAudioState();
      setError(t.oversizedFileError);
      return;
    }

    const previewObjectUrl = URL.createObjectURL(file);
    setError("");
    setAudioResult(null);
    setIsPlaying(false);
    setAudioFile(file);
    setAudioUrl(previewObjectUrl);

    const probe = new Audio();
    probe.preload = "metadata";
    probe.onloadedmetadata = () => {
      if (Number.isFinite(probe.duration)) {
        if (probe.duration <= 0) {
          setError(t.zeroDurationError);
          setAudioFile(null);
          setAudioUrl("");
        } else if (probe.duration > MAX_DURATION_SECONDS) {
          setError(t.longDurationError);
          setAudioFile(null);
          setAudioUrl("");
        }
      }
    };
    probe.src = previewObjectUrl;
  };

  const togglePlayback = () => {
    const el = audioElemRef.current;
    if (!el) return;
    if (el.paused) {
      el.play().catch(() => {});
    } else {
      el.pause();
    }
  };

  const analyzeAudio = async () => {
    if (!audioFile || isRecording) return;

    setAnalyzing(true);
    setError("");
    setAudioResult(null);

    const formData = new FormData();
    formData.append("file", audioFile);
    formData.append("language", language);
    formData.append("transcription_language", txLanguage);

    try {
      const response = await fetch(`${apiBaseUrl}/analyze-audio`, {
        method: "POST",
        body: formData
      });

      const data = await response.json().catch(() => ({}));

      if (!response.ok) {
        const detailMessage = Array.isArray(data.detail)
          ? data.detail.map((item) => item.msg).join(", ")
          : data.detail;
        throw new Error(detailMessage || rootT.analysisFailedFallback);
      }

      setAudioResult(data);
      if (data.analysis?.pattern_report && onPatternReport) {
        onPatternReport(data.analysis.pattern_report, data.analysis.risk_level);
      }
    } catch (err) {
      if (err.message === "Failed to fetch") {
        setError(`${rootT.backendUnreachable}${apiBaseUrl}.`);
      } else {
        setError(`${rootT.backendErrorPrefix}${err.message}`);
      }
    } finally {
      setAnalyzing(false);
    }
  };

  const analysis = audioResult?.analysis;
  const riskClass = analysis?.risk_level?.toLowerCase() || "low";
  const riskLabel =
    rootT.riskLabels[analysis?.risk_level] || `${analysis?.risk_level} RISK`;

  return (
    <section className="audio-analyzer-section">
      <div className="glass-workspace-card">
        <div className="safety-warning-banner audio-privacy-banner" role="note">
          {t.privacyNotice}
        </div>

        <div className="audio-controls-header">
          <div className="learn-subnav audio-subnav" role="tablist">
            <button
              type="button"
              role="tab"
              aria-selected={inputMode === "record"}
              disabled={isRecording || analyzing}
              className={inputMode === "record" ? "active" : ""}
              onClick={() => switchInputMode("record")}
            >
              {t.modeRecord}
            </button>

            <button
              type="button"
              role="tab"
              aria-selected={inputMode === "upload"}
              disabled={isRecording || analyzing}
              className={inputMode === "upload" ? "active" : ""}
              onClick={() => switchInputMode("upload")}
            >
              {t.modeUpload}
            </button>
          </div>

          <div className="audio-tx-lang-select">
            <label htmlFor="audio-tx-language">{t.transcriptionLangLabel}</label>
            <select
              id="audio-tx-language"
              value={txLanguage}
              disabled={isRecording || analyzing}
              onChange={(e) => setTxLanguage(e.target.value)}
            >
              {t.txLangOptions.map((opt) => (
                <option key={opt.code} value={opt.code}>
                  {opt.label}
                </option>
              ))}
            </select>
          </div>
        </div>

        {inputMode === "record" ? (
          <div className="recorder-panel">
            <div className="recorder-status-row">
              <div className="recorder-indicator-group">
                <span
                  className={`recorder-dot ${isRecording ? "recording" : ""}`}
                  aria-hidden="true"
                />
                <span className="recorder-status-text">
                  {isRecording
                    ? t.statusRecording
                    : audioUrl
                      ? t.statusRecorded
                      : t.statusReady}
                </span>
              </div>

              <div className="recorder-timer">
                <span>{t.elapsedLabel}:</span>
                <strong>{formatElapsed(elapsedSeconds)}</strong>
              </div>
            </div>

            <div
              className={`audio-waveform ${isRecording ? "active" : ""}`}
              aria-hidden="true"
            >
              {Array.from({ length: 12 }).map((_, idx) => (
                <span
                  key={idx}
                  className="waveform-bar"
                  style={{ animationDelay: `${(idx % 4) * 0.14}s` }}
                />
              ))}
            </div>

            <p className="audio-limit-note">{t.maxDurationNote}</p>

            <div className="ocr-actions">
              {!isRecording ? (
                <button
                  type="button"
                  className="primary-btn"
                  disabled={analyzing}
                  onClick={startRecording}
                >
                  <FeatureIcon id="audio" className="btn-icon" />
                  <span>{t.startRecording}</span>
                </button>
              ) : (
                <button
                  type="button"
                  className="secondary-btn stop-recording-btn"
                  onClick={stopRecording}
                >
                  <span>■</span>
                  <span>{t.stopRecording}</span>
                </button>
              )}
            </div>
          </div>
        ) : (
          <div className="audio-upload-panel">
            <label className="upload-dropzone" htmlFor="audio-file-upload">
              <input
                ref={fileInputRef}
                id="audio-file-upload"
                type="file"
                accept=".wav,.mp3,.mpeg,.mpg,.m4a,.aac,.webm,.ogg,.opus,audio/wav,audio/mpeg,audio/x-mpeg,audio/mpg,video/mpeg,audio/mp4,audio/x-m4a,audio/aac,audio/webm,audio/ogg,audio/opus"
                disabled={analyzing}
                onChange={handleFileChange}
              />
              <span className="upload-icon-badge" aria-hidden="true">
                <FeatureIcon id="audio" className="feature-icon-svg" />
              </span>
              <span className="upload-title">
                {audioFile
                  ? `${t.uploadSelectedPrefix}${audioFile.name}`
                  : t.uploadPrompt}
              </span>
              <span className="upload-subtitle">{t.uploadSubtitle}</span>
            </label>
          </div>
        )}

        {audioUrl && !isRecording && (
          <div className="audio-preview-box">
            <h3>{t.playbackHeading}</h3>
            <audio
              ref={audioElemRef}
              controls
              src={audioUrl}
              className="audio-player-control"
              onPlay={() => setIsPlaying(true)}
              onPause={() => setIsPlaying(false)}
              onEnded={() => setIsPlaying(false)}
            />

            <div className="ocr-actions">
              <button
                type="button"
                className="secondary-btn"
                disabled={analyzing}
                onClick={togglePlayback}
              >
                {isPlaying ? t.pausePreview : t.playPreview}
              </button>

              <button
                type="button"
                className="secondary-btn"
                disabled={analyzing}
                onClick={resetAudioState}
              >
                {t.deleteAudio}
              </button>

              <button
                type="button"
                className="primary-btn"
                disabled={!audioFile || analyzing}
                onClick={analyzeAudio}
              >
                {analyzing && (
                  <span className="btn-spinner" aria-hidden="true" />
                )}
                <span>{analyzing ? t.analyzingAudio : t.analyzeAudio}</span>
              </button>
            </div>
          </div>
        )}
      </div>

      {analyzing && (
        <div className="scan-loading-bar" role="status">
          <div className="scan-loading-track">
            <div className="scan-loading-shimmer" />
          </div>
          <span>{t.analyzingAudio}</span>
        </div>
      )}

      {error && (
        <div className="error-card panel-animate">
          <div className="error-card-header">
            <AlertTriangleIcon className="error-icon" />
            <h3>{rootT.requestFailedTitle}</h3>
          </div>
          <p>{error}</p>
        </div>
      )}

      {audioResult && (
        <section className="result-card result-visualization-card panel-animate">
          <div className="result-top-bar">
            <h2>{t.transcriptionHeading}</h2>
            <button
              type="button"
              className="secondary-btn stats-clear-btn"
              onClick={resetAudioState}
            >
              {t.clearAndRetry}
            </button>
          </div>

          <div className="audio-meta-grid">
            <div className="audio-meta-chip">
              <span>{t.statusLabel}:</span>
              <strong>
                {audioResult.transcription_status === "empty"
                  ? t.statusEmpty
                  : t.statusCompleted}
              </strong>
            </div>
            <div className="audio-meta-chip">
              <span>{t.detectedLangLabel}:</span>
              <strong>{audioResult.detected_language || "unknown"}</strong>
            </div>
            <div className="audio-meta-chip">
              <span>{t.durationLabel}:</span>
              <strong>
                {audioResult.duration_seconds != null
                  ? `${audioResult.duration_seconds} ${t.secondsUnit}`
                  : "—"}
              </strong>
            </div>
            <div className="audio-meta-chip">
              <span>{t.engineLabel}:</span>
              <strong>{audioResult.engine || "faster-whisper"}</strong>
            </div>
          </div>

          {audioResult.transcription_status === "empty" ? (
            <p className="ocr-notice audio-empty-notice">
              {t.emptyTranscriptNotice}
            </p>
          ) : (
            <div className="transcript-panel">
              <h3>{t.transcriptLabel}</h3>
              <p className="transcript-text">{audioResult.transcript}</p>
              {audioResult.transcript_truncated && (
                <p className="transcript-truncated-note">{t.truncatedNote}</p>
              )}
            </div>
          )}

          {analysis && (
            <div className="audio-risk-section">
              <div className="result-top-bar">
                <h2>{t.riskHeading}</h2>
                <div className={`risk-status-pill ${riskClass}`}>
                  {riskClass === "high" || riskClass === "medium" ? (
                    <AlertTriangleIcon className="svg-icon-sm" />
                  ) : (
                    <CheckShieldIcon className="svg-icon-sm" />
                  )}
                  <span>{riskLabel}</span>
                </div>
              </div>

              <div className="risk-hero-meter">
                <RiskGauge score={analysis.risk_score} riskClass={riskClass} />
                <div className="risk-meter-details">
                  <div className="risk-score-row">
                    <span className="risk-score-title">
                      {rootT.riskScoreLabel}
                    </span>
                    <strong className={`risk-score-value ${riskClass}`}>
                      {analysis.risk_score}/100
                    </strong>
                  </div>
                  <div className="risk-linear-track" aria-hidden="true">
                    <div
                      className={`risk-linear-fill ${riskClass}`}
                      style={{
                        width: `${Math.max(
                          0,
                          Math.min(100, Number(analysis.risk_score) || 0)
                        )}%`
                      }}
                    />
                  </div>
                  <p className="risk-meter-recommendation">
                    {analysis.recommendation}
                  </p>
                </div>
              </div>

              <div className="result-visual-grid">
                <div className="result-evidence-panel">
                  <h3>
                    <AlertTriangleIcon className="inline-heading-icon" />
                    <span>{rootT.whySuspiciousHeading}</span>
                  </h3>
                  {analysis.reasons?.length > 0 ? (
                    <ul className="styled-reason-list">
                      {analysis.reasons.map((reason, index) => (
                        <li key={index}>{reason}</li>
                      ))}
                    </ul>
                  ) : (
                    <p className="result-empty-copy">{rootT.noIndicators}</p>
                  )}
                </div>

                <div className="result-safety-panel">
                  <h3>
                    <CheckShieldIcon className="inline-heading-icon safety-accent-icon" />
                    <span>{rootT.whatToDoHeading}</span>
                  </h3>
                  <p className="safety-panel-lead">{analysis.recommendation}</p>

                  {analysis.safety_steps?.length > 0 && (
                    <div className="safety-steps-block">
                      <h4>{rootT.safetySuggestionsHeading}</h4>
                      <ul className="styled-safety-list">
                        {analysis.safety_steps.map((step, index) => {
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

              {analysis.pattern_report?.has_patterns && (
                <div className="result-patterns-panel">
                  <PatternReportView
                    report={analysis.pattern_report}
                    language={language}
                    compact
                  />
                </div>
              )}
            </div>
          )}

          {audioResult.voice_authenticity_notice && (
            <div className="voice-authenticity-note" role="note">
              {audioResult.voice_authenticity_notice}
            </div>
          )}

          <p className="disclaimer">
            {audioResult.disclaimer || rootT.disclaimer}
          </p>
        </section>
      )}
    </section>
  );
}

export default memo(VoiceAudioAnalyzer);
