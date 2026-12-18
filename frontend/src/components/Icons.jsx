import { memo } from "react";

export const BrandShieldIcon = memo(function BrandShieldIcon({
  className = "svg-icon"
}) {
  return (
    <svg
      className={className}
      viewBox="0 0 24 24"
      fill="none"
      stroke="currentColor"
      strokeWidth="1.9"
      strokeLinecap="round"
      strokeLinejoin="round"
      aria-hidden="true"
    >
      <path d="M12 2.5L4.5 5.8v5.4c0 5.1 3.2 9.7 7.5 11.3 4.3-1.6 7.5-6.2 7.5-11.3V5.8L12 2.5z" />
      <path d="M9.2 12.2l2 2 3.8-4.1" />
    </svg>
  );
});

export const FeatureIcon = memo(function FeatureIcon({
  id,
  className = "svg-icon"
}) {
  const props = {
    className,
    viewBox: "0 0 24 24",
    fill: "none",
    stroke: "currentColor",
    strokeWidth: "1.8",
    strokeLinecap: "round",
    strokeLinejoin: "round",
    "aria-hidden": "true"
  };

  switch (id) {
    case "message":
      return (
        <svg {...props}>
          <path d="M21 15a2 2 0 0 1-2 2H7l-4 4V5a2 2 0 0 1 2-2h14a2 2 0 0 1 2 2z" />
          <path d="M12 7v4" />
          <path d="M12 14h.01" />
        </svg>
      );
    case "url":
      return (
        <svg {...props}>
          <circle cx="12" cy="12" r="9.5" />
          <path d="M2.5 12h19" />
          <path d="M12 2.5a14.5 14.5 0 0 1 0 19 14.5 14.5 0 0 1 0-19" />
        </svg>
      );
    case "screenshot":
      return (
        <svg {...props}>
          <path d="M4 8V6a2 2 0 0 1 2-2h2" />
          <path d="M16 4h2a2 2 0 0 1 2 2v2" />
          <path d="M4 16v2a2 2 0 0 0 2 2h2" />
          <path d="M16 20h2a2 2 0 0 0 2-2v-2" />
          <path d="M7 9h10" />
          <path d="M7 13h6" />
          <path d="M7 16h4" />
        </svg>
      );
    case "learn":
      return (
        <svg {...props}>
          <path d="M2 8l10-4 10 4-10 4-10-4z" />
          <path d="M6 10v5.5c0 1.8 2.7 3.2 6 3.2s6-1.4 6-3.2V10" />
          <path d="M22 8v6" />
        </svg>
      );
    case "emergency":
      return (
        <svg {...props}>
          <circle cx="12" cy="12" r="9.5" />
          <circle cx="12" cy="12" r="4" />
          <path d="M12 2.5v5.5" />
          <path d="M12 16v5.5" />
          <path d="M2.5 12H8" />
          <path d="M16 12h5.5" />
        </svg>
      );
    case "impact":
      return (
        <svg {...props}>
          <path d="M3 12h4l2.5-6 4 12 2.5-6H21" />
        </svg>
      );
    case "patterns":
      return (
        <svg {...props}>
          <circle cx="6" cy="6" r="2.5" />
          <circle cx="18" cy="6" r="2.5" />
          <circle cx="12" cy="18" r="2.5" />
          <path d="M8.2 7.5L15.8 7.5" />
          <path d="M7.3 8.2L10.7 15.8" />
          <path d="M16.7 8.2L13.3 15.8" />
        </svg>
      );
    case "report":
      return (
        <svg {...props}>
          <path d="M14 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V8z" />
          <path d="M14 2v6h6" />
          <path d="M9 14l2 2 4-4" />
        </svg>
      );
    case "audio":
    default:
      return (
        <svg {...props}>
          <path d="M12 2.5a3 3 0 0 0-3 3v6a3 3 0 0 0 6 0v-6a3 3 0 0 0-3-3z" />
          <path d="M19 10.5v1a7 7 0 0 1-14 0v-1" />
          <path d="M12 18.5v3" />
          <path d="M8.5 21.5h7" />
        </svg>
      );
  }
});

export const AlertTriangleIcon = memo(function AlertTriangleIcon({
  className = "svg-icon-sm"
}) {
  return (
    <svg
      className={className}
      viewBox="0 0 24 24"
      fill="none"
      stroke="currentColor"
      strokeWidth="1.9"
      strokeLinecap="round"
      strokeLinejoin="round"
      aria-hidden="true"
    >
      <path d="M10.3 3.9L1.8 18.2A2 2 0 0 0 3.5 21h17a2 2 0 0 0 1.7-2.8L13.7 3.9a2 2 0 0 0-3.4 0z" />
      <path d="M12 9v4" />
      <path d="M12 17h.01" />
    </svg>
  );
});

export const CheckShieldIcon = memo(function CheckShieldIcon({
  className = "svg-icon-sm"
}) {
  return (
    <svg
      className={className}
      viewBox="0 0 24 24"
      fill="none"
      stroke="currentColor"
      strokeWidth="1.9"
      strokeLinecap="round"
      strokeLinejoin="round"
      aria-hidden="true"
    >
      <path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10z" />
      <path d="M9 12l2 2 4-4" />
    </svg>
  );
});

export const HeroCyberVisual = memo(function HeroCyberVisual() {
  return (
    <div className="hero-visual" aria-hidden="true">
      <div className="hero-visual-glow" />
      <div className="hero-ring hero-ring-outer" />
      <div className="hero-ring hero-ring-inner" />

      <div className="hero-shield-orb">
        <svg
          className="hero-shield-svg"
          width="132"
          height="132"
          viewBox="0 0 180 180"
          fill="none"
          xmlns="http://www.w3.org/2000/svg"
        >
          <defs>
            <linearGradient id="shieldStroke" x1="25" y1="15" x2="155" y2="165" gradientUnits="userSpaceOnUse">
              <stop offset="0%" stopColor="#38bdf8" />
              <stop offset="50%" stopColor="#2dd4bf" />
              <stop offset="100%" stopColor="#a78bfa" />
            </linearGradient>
            <linearGradient id="shieldFill" x1="90" y1="22" x2="90" y2="158" gradientUnits="userSpaceOnUse">
              <stop offset="0%" stopColor="rgba(56, 189, 248, 0.25)" />
              <stop offset="60%" stopColor="rgba(20, 184, 166, 0.14)" />
              <stop offset="100%" stopColor="rgba(139, 92, 246, 0.2)" />
            </linearGradient>
          </defs>

          <circle cx="90" cy="90" r="76" stroke="rgba(56, 189, 248, 0.22)" strokeDasharray="4 6" strokeWidth="1.5" />
          <path
            d="M90 22L38 44V86C38 121.5 60.2 151.6 90 160C119.8 151.6 142 121.5 142 86V44L90 22Z"
            fill="url(#shieldFill)"
            stroke="url(#shieldStroke)"
            strokeWidth="2.8"
            strokeLinejoin="round"
          />
          <path
            d="M90 36L50 53V86C50 113.5 66.8 137 90 144.8C113.2 137 130 113.5 130 86V53L90 36Z"
            stroke="rgba(186, 230, 253, 0.28)"
            strokeWidth="1.4"
            strokeLinejoin="round"
          />
          <path
            d="M70 91L84 105L112 75"
            stroke="#5eead4"
            strokeWidth="6"
            strokeLinecap="round"
            strokeLinejoin="round"
          />
        </svg>
      </div>

      <div className="hero-node hero-node-top">
        <span className="node-dot node-dot-cyan" />
        <span>SMS • URL • OCR</span>
      </div>
      <div className="hero-node hero-node-bottom">
        <span className="node-dot node-dot-teal" />
        <span>1930 Guidance</span>
      </div>
    </div>
  );
});

export const RiskGauge = memo(function RiskGauge({
  score = 0,
  riskClass = "low"
}) {
  const safeScore = Math.max(0, Math.min(100, Number(score) || 0));
  const radius = 42;
  const circumference = 2 * Math.PI * radius;
  const strokeDashoffset = circumference - (safeScore / 100) * circumference;

  return (
    <div className={`risk-gauge risk-gauge-${riskClass}`} aria-hidden="true">
      <svg viewBox="0 0 100 100" className="risk-gauge-svg">
        <circle cx="50" cy="50" r={radius} className="risk-gauge-track" />
        <circle
          cx="50"
          cy="50"
          r={radius}
          className="risk-gauge-progress"
          strokeDasharray={circumference}
          strokeDashoffset={strokeDashoffset}
        />
      </svg>
      <div className="risk-gauge-center">
        <strong>{safeScore}</strong>
        <span>/100</span>
      </div>
    </div>
  );
});
