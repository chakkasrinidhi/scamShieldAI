# 🛡️ Scam Shield AI

Scam Shield AI is a rule-based online scam detection and cyber safety awareness web application. Users can analyze suspicious messages, inspect website links, extract text from screenshots using Tesseract OCR, and learn common fraud patterns in **English**, **Hindi (हिन्दी)**, and **Telugu (తెలుగు)**.

> **Important Note on Detection Logic:** Scam Shield AI uses deterministic **rule-based keyword/pattern detection and URL heuristics**—it is **not** a trained machine-learning or LLM model.

---

## Features

- **Message Analysis (`POST /analyze`):** Scores suspicious text across 7 fraud categories (OTP/credential theft, account threats, KYC fraud, prize/lottery scams, urgency pressure, suspicious payment requests, and remote-access requests), embedded links, and verification codes.
- **URL Analysis (`POST /analyze-url`):** Evaluates links using heuristic checks (missing HTTPS, raw IPv4 hostnames, `@` userinfo tricks, punycode `xn--`, overly long domains, excessive subdomains, known URL shorteners, and sensitive domain keywords) and handles invalid URLs safely.
- **Screenshot OCR (`POST /extract-text`):** Accepts PNG/JPG/JPEG uploads up to **10 MB**, validates real image bytes with Pillow, extracts text via **OCR.space Cloud API** (`OCR_SPACE_API_KEY`, ideal for Vercel serverless) or local Tesseract OCR (non-blocking via `run_in_threadpool`), lets users edit extracted text, and passes it into scam analysis.
- **Learning Zone:** Interactive scam awareness lessons covering 6 real-world fraud categories (UPI scams, KYC phishing, OTP fraud, fake job offers, lottery scams, and fake links) with examples, "Test Example in Analyzer" shortcuts, and a 6-question quiz with live scoring.
- **Emergency Response Assistant & Scam Impact Checker (`POST /emergency-guidance`, `POST /impact-assessment`):** Rule-based incident triage for 8 scam scenarios providing a five-category impact assessment (Financial, Identity Theft, Account Compromise, Device Security, Personal Data Exposure), overall impact determination, interactive prioritized recovery checklist, and Indian cybercrime reporting guidance (**1930** / [cybercrime.gov.in](https://cybercrime.gov.in/)).
- **Scam Pattern Intelligence (`POST /pattern-intelligence` & `POST /analyze`):** Rule-based detection across 10 scam categories and 7 manipulation tactics with evidence-only matched phrases, tactic explanations, precautions, and privacy-preserving local pattern statistics (`localStorage`, counts only—no full messages stored).
- **Evidence Collection & Cybercrime Report Assistant:** Browser-local incident details form (no credentials/PINs requested, nothing transmitted or persisted permanently), 7-item evidence checklist, structured incident summary generator marking missing fields as `Not provided`, `.txt` download and printable PDF export, and Indian cybercrime guidance (**1930** / [cybercrime.gov.in](https://cybercrime.gov.in/)).
- **Voice Recorder & Audio Analyzer (`POST /analyze-audio`):** Record audio in the browser via MediaRecorder (only after clicking Start Recording) or upload WAV/MP3/MPEG/MPG/M4A/AAC/WebM/OGG/Opus files (including WhatsApp voice messages exported as `.mpeg`) up to **10 MB / 5 minutes**, inspect actual container signatures, transcribe speech via **Groq Cloud Whisper** (`GROQ_API_KEY`, `whisper-large-v3-turbo`) or optional local `faster-whisper`, run the transcript through the rule-based detector and pattern intelligence, and delete temporary audio immediately after processing.
- **Multilingual Support (English, Hindi, Telugu):** Language selector in the header translates UI copy, Learning Zone lessons/quizzes, rule-based scam detection results, and safety recommendations without paid external APIs.
- **Consistent Safety & Emergency Guidance:** All valid analyses include actionable Indian cyber safety steps, including calling **1930** and reporting at [cybercrime.gov.in](https://cybercrime.gov.in/).

---

## Tech Stack

- **Backend:** Python, FastAPI, Pydantic v2, Uvicorn, Pillow, httpx (Groq Cloud Whisper & OCR.space APIs), optional local PyTesseract / Tesseract OCR & faster-whisper
- **Frontend:** React 19, Vite, ESLint, plain CSS dark theme

---

## Prerequisites

- **Python** 3.10+
- **Node.js** 18+ and **npm**
- **Speech-to-Text (`GROQ_API_KEY` — Recommended for Vercel & Cloud):**
  - Set `GROQ_API_KEY` to enable cloud transcription using Groq Whisper (`whisper-large-v3-turbo`, configurable via `GROQ_WHISPER_MODEL`).
  - Optional local-only fallback: install `faster-whisper>=1.1.0` separately for offline transcription when `GROQ_API_KEY` is not set.
- **Screenshot OCR (`OCR_SPACE_API_KEY` — Recommended for Vercel & Cloud):**
  - Set `OCR_SPACE_API_KEY` to enable cloud OCR via `https://api.ocr.space/parse/image`.
  - Optional local-only fallback: install Tesseract OCR (`C:\Program Files\Tesseract-OCR\tesseract.exe`, on `PATH`, or configured via `TESSERACT_CMD`) plus optional `hin.traineddata`/`tel.traineddata` for offline OCR when `OCR_SPACE_API_KEY` is not set.

---

## Setup & Running Locally

### 1. Backend Setup

```powershell
cd D:\scamShieldAI\backend
python -m venv venv
.\venv\Scripts\Activate.ps1
pip install -r requirements.txt
uvicorn main:app --reload
```

Backend runs at `http://127.0.0.1:8000` (Swagger docs at `http://127.0.0.1:8000/docs`).

Required/optional backend environment variables (see `backend/.env.example`):
- `GROQ_API_KEY`: Groq API key for cloud Whisper audio transcription on Vercel/production.
- `GROQ_WHISPER_MODEL`: Groq Whisper model ID (defaults to `whisper-large-v3-turbo`).
- `OCR_SPACE_API_KEY`: OCR.space API key for cloud screenshot OCR on Vercel/production.
- `ALLOWED_ORIGINS`: Comma-separated allowed CORS origins (includes `https://scam-shield-ai-two-alpha.vercel.app` and localhost defaults).
- `TESSERACT_CMD`: Custom local path to the Tesseract executable (local fallback only).
- `WHISPER_MODEL_SIZE` / `WHISPER_DEVICE` / `WHISPER_COMPUTE_TYPE` / `WHISPER_LOCAL_FILES_ONLY`: Local-only `faster-whisper` fallback options.

### 2. Frontend Setup

```powershell
cd D:\scamShieldAI\frontend
npm install
npm run dev
```

Frontend runs at `http://localhost:5173`.

Optional frontend environment variable:
- `VITE_API_URL`: Backend base URL (defaults to `http://127.0.0.1:8000`).

---

## Verification & Tests

### Backend Compilation & API Tests
From `D:\scamShieldAI\backend`:

```powershell
python -m py_compile main.py detector.py url_analyzer.py ocr.py audio_analyzer.py safety_guidance.py emergency_assistant.py impact_checker.py pattern_intelligence.py test_api.py
pytest -v
```

### Frontend Lint & Production Build
From `D:\scamShieldAI\frontend`:

```powershell
npm run lint
npm run build
```

---

## Known Limitations

- **Rule-based detection only:** Novel scam phrasing, heavily obfuscated slang, or unseen phishing domains not matching the configured rules can score `LOW`. A `LOW` score never guarantees safety.
- **No live URL fetching or threat-intelligence feed:** URL checks inspect URL structure/domain patterns locally without visiting external sites or querying paid reputation APIs.
- **Hindi/Telugu OCR depends on server traineddata:** If `hin` or `tel` Tesseract language packs are not installed, OCR automatically falls back to English (`eng`) and notifies the user.
- **No voice cloning / deepfake detection:** Audio analysis inspects only transcribed text and cannot verify speaker identity or detect AI-synthesized voices.
- **In-memory client state:** Quiz progress and analysis results are not persisted in a database.
