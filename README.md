# 🛡️ Scam Shield AI

Scam Shield AI is a rule-based online scam detection and cyber safety awareness web application. Users can analyze suspicious messages, inspect website links, extract text from screenshots using Tesseract OCR, and learn common fraud patterns in **English**, **Hindi (हिन्दी)**, and **Telugu (తెలుగు)**.

> **Important Note on Detection Logic:** Scam Shield AI uses deterministic **rule-based keyword/pattern detection and URL heuristics**—it is **not** a trained machine-learning or LLM model.

---

## Features

- **Message Analysis (`POST /analyze`):** Scores suspicious text across 7 fraud categories (OTP/credential theft, account threats, KYC fraud, prize/lottery scams, urgency pressure, suspicious payment requests, and remote-access requests), embedded links, and verification codes.
- **URL Analysis (`POST /analyze-url`):** Evaluates links using heuristic checks (missing HTTPS, raw IPv4 hostnames, `@` userinfo tricks, punycode `xn--`, overly long domains, excessive subdomains, known URL shorteners, and sensitive domain keywords) and handles invalid URLs safely.
- **Screenshot OCR (`POST /extract-text`):** Accepts PNG/JPG/JPEG uploads up to **10 MB**, validates real image bytes with Pillow, extracts text via Tesseract OCR (non-blocking via `run_in_threadpool`), lets users edit extracted text, and passes it into scam analysis.
- **Learning Zone:** Interactive scam awareness lessons covering 6 real-world fraud categories (UPI scams, KYC phishing, OTP fraud, fake job offers, lottery scams, and fake links) with examples, "Test Example in Analyzer" shortcuts, and a 6-question quiz with live scoring.
- **Emergency Response Assistant & Scam Impact Checker (`POST /emergency-guidance`, `POST /impact-assessment`):** Rule-based incident triage for 8 scam scenarios providing a five-category impact assessment (Financial, Identity Theft, Account Compromise, Device Security, Personal Data Exposure), overall impact determination, interactive prioritized recovery checklist, and Indian cybercrime reporting guidance (**1930** / [cybercrime.gov.in](https://cybercrime.gov.in/)).
- **Scam Pattern Intelligence (`POST /pattern-intelligence` & `POST /analyze`):** Rule-based detection across 10 scam categories and 7 manipulation tactics with evidence-only matched phrases, tactic explanations, precautions, and privacy-preserving local pattern statistics (`localStorage`, counts only—no full messages stored).
- **Evidence Collection & Cybercrime Report Assistant:** Browser-local incident details form (no credentials/PINs requested, nothing transmitted or persisted permanently), 7-item evidence checklist, structured incident summary generator marking missing fields as `Not provided`, `.txt` download and printable PDF export, and Indian cybercrime guidance (**1930** / [cybercrime.gov.in](https://cybercrime.gov.in/)).
- **Voice Recorder & Audio Analyzer (`POST /analyze-audio`):** Record audio in the browser via MediaRecorder (only after clicking Start Recording) or upload WAV/MP3/MPEG/MPG/M4A/AAC/WebM/OGG/Opus files (including WhatsApp voice messages exported as `.mpeg`) up to **10 MB / 5 minutes**, inspect actual container signatures and normalize non-WAV audio to 16 kHz mono WAV via PyAV/FFmpeg, transcribe speech locally with `faster-whisper` (English, Hindi, Telugu), run the transcript through the rule-based detector and pattern intelligence, and delete temporary audio immediately after processing.
- **Multilingual Support (English, Hindi, Telugu):** Language selector in the header translates UI copy, Learning Zone lessons/quizzes, rule-based scam detection results, and safety recommendations without paid external APIs.
- **Consistent Safety & Emergency Guidance:** All valid analyses include actionable Indian cyber safety steps, including calling **1930** and reporting at [cybercrime.gov.in](https://cybercrime.gov.in/).

---

## Tech Stack

- **Backend:** Python, FastAPI, Pydantic v2, Uvicorn, Pillow, PyTesseract (Tesseract OCR), faster-whisper (local Whisper STT)
- **Frontend:** React 19, Vite, ESLint, plain CSS dark theme

---

## Prerequisites

- **Python** 3.10+
- **Node.js** 18+ and **npm**
- **Tesseract OCR** installed on the machine:
  - Windows default path supported automatically: `C:\Program Files\Tesseract-OCR\tesseract.exe`
  - Or available on `PATH`, or configured via `TESSERACT_CMD`
  - Optional: install `hin.traineddata` and `tel.traineddata` in Tesseract's `tessdata` directory for native Hindi/Telugu screenshot OCR (otherwise the server falls back safely to English OCR).
- **Local Speech-to-Text (`faster-whisper`):**
  - Installed via `pip install -r requirements.txt` (includes `faster-whisper` and PyAV container decoding).
  - First run of `/analyze-audio` downloads the configured Whisper model (`WHISPER_MODEL_SIZE` defaults to `base`, ~145 MB; `small` is ~465 MB). Set `WHISPER_LOCAL_FILES_ONLY=1` if using a pre-cached offline model.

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

Optional backend environment variables:
- `TESSERACT_CMD`: Custom path to the Tesseract executable.
- `ALLOWED_ORIGINS`: Comma-separated allowed CORS origins (defaults to `http://localhost:5173`, `http://127.0.0.1:5173`, `http://localhost:4173`, `http://127.0.0.1:4173`).
- `WHISPER_MODEL_SIZE`: Whisper model for `/analyze-audio` (`tiny` ~75 MB, `base` ~145 MB default, `small` ~465 MB).
- `WHISPER_DEVICE` / `WHISPER_COMPUTE_TYPE`: Inference device (`cpu` default) and quantization (`int8` default).
- `WHISPER_LOCAL_FILES_ONLY`: Set `1` to prevent network model downloads when using a local cache.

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
