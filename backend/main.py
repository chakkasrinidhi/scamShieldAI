from __future__ import annotations

import os

from fastapi import FastAPI, File, Form, HTTPException, UploadFile
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from pydantic import BaseModel, field_validator

from detector import MAX_MESSAGE_LENGTH, SCAM_PATTERNS, _OTP_CODE_TERMS_RE, analyze_message
from emergency_assistant import (
    VALID_HELP_NEEDS,
    VALID_INCIDENTS,
    get_emergency_guidance,
    get_emergency_help,
)
from impact_checker import assess_scam_impact
from ocr import (
    OCRPayloadTooLargeError,
    OCRServiceError,
    OCRValidationError,
    extract_text_from_image,
)
from audio_analyzer import (
    AudioPayloadTooLargeError,
    AudioServiceError,
    AudioValidationError,
    analyze_audio_upload,
)
from pattern_intelligence import build_pattern_report
from safety_guidance import normalize_language
from url_analyzer import MAX_URL_LENGTH, analyze_url

DEFAULT_ALLOWED_ORIGINS = [
    "https://scam-shield-ai-two-alpha.vercel.app",
    "http://localhost:5173",
    "http://127.0.0.1:5173",
    "http://localhost:4173",
    "http://127.0.0.1:4173",
]
DEFAULT_ALLOWED_ORIGIN_REGEX = (
    r"^https://scam-shield-ai(?:-[a-z0-9-]+)?\.vercel\.app$"
)


def get_allowed_origins() -> list[str]:
    raw_origins = os.getenv("ALLOWED_ORIGINS", "").strip()
    if not raw_origins:
        return list(DEFAULT_ALLOWED_ORIGINS)
    configured = [
        origin.strip().rstrip("/")
        for origin in raw_origins.split(",")
        if origin.strip()
    ]
    return list(dict.fromkeys([*DEFAULT_ALLOWED_ORIGINS, *configured]))


def get_allowed_origin_regex() -> str | None:
    if "ALLOWED_ORIGIN_REGEX" in os.environ:
        val = os.getenv("ALLOWED_ORIGIN_REGEX", "").strip()
        return val or None
    return DEFAULT_ALLOWED_ORIGIN_REGEX


class CatchUnhandledExceptionMiddleware:
    """Catch unhandled route exceptions inside CORSMiddleware so HTTP 500 retains CORS headers."""

    def __init__(self, app):
        self.app = app

    async def __call__(self, scope, receive, send):
        if scope["type"] != "http":
            await self.app(scope, receive, send)
            return

        response_started = False

        async def send_wrapper(message):
            nonlocal response_started
            if message["type"] == "http.response.start":
                response_started = True
            await send(message)

        try:
            await self.app(scope, receive, send_wrapper)
        except Exception:
            if response_started:
                raise
            response = JSONResponse(
                status_code=500,
                content={"detail": "Internal server error while processing the request."},
            )
            await response(scope, receive, send)


app = FastAPI(
    title="Scam Shield AI",
    description="Rule-based Scam Detection Platform",
    version="1.0.0",
)

# Register inner exception middleware first, then outer CORSMiddleware (add_middleware wraps LIFO)
# so both normal responses and caught 500 responses pass through CORSMiddleware.
app.add_middleware(CatchUnhandledExceptionMiddleware)
app.add_middleware(
    CORSMiddleware,
    allow_origins=get_allowed_origins(),
    allow_origin_regex=get_allowed_origin_regex(),
    allow_credentials=False,
    allow_methods=["GET", "POST", "OPTIONS"],
    allow_headers=["*"],
)


class MessageRequest(BaseModel):
    message: str
    language: str = "en"

    @field_validator("message")
    @classmethod
    def validate_message(cls, value: str) -> str:
        cleaned = value.strip()
        if not cleaned:
            raise ValueError("Message cannot be empty.")
        if len(cleaned) > MAX_MESSAGE_LENGTH:
            raise ValueError(
                f"Message must not exceed {MAX_MESSAGE_LENGTH} characters."
            )
        return cleaned

    @field_validator("language")
    @classmethod
    def validate_language(cls, value: str) -> str:
        return normalize_language(value)


class URLRequest(BaseModel):
    url: str
    language: str = "en"

    @field_validator("url")
    @classmethod
    def validate_url(cls, value: str) -> str:
        cleaned = value.strip()
        if not cleaned:
            raise ValueError("URL cannot be empty.")
        if len(cleaned) > MAX_URL_LENGTH:
            raise ValueError(
                f"URL must not exceed {MAX_URL_LENGTH} characters."
            )
        return cleaned

    @field_validator("language")
    @classmethod
    def validate_language(cls, value: str) -> str:
        return normalize_language(value)


class EmergencyRequest(BaseModel):
    incident: str
    language: str = "en"

    @field_validator("incident")
    @classmethod
    def validate_incident(cls, value: str) -> str:
        cleaned = value.strip()
        if cleaned not in VALID_INCIDENTS:
            raise ValueError(
                "Invalid incident selection. Choose a valid incident option."
            )
        return cleaned

    @field_validator("language")
    @classmethod
    def validate_language(cls, value: str) -> str:
        return normalize_language(value)


class EmergencyHelpRequest(BaseModel):
    need: str
    language: str = "en"

    @field_validator("need")
    @classmethod
    def validate_need(cls, value: str) -> str:
        cleaned = value.strip()
        if cleaned not in VALID_HELP_NEEDS:
            raise ValueError(
                "Invalid emergency help selection. Choose a valid help option."
            )
        return cleaned

    @field_validator("language")
    @classmethod
    def validate_language(cls, value: str) -> str:
        return normalize_language(value)


@app.get("/")
def home():
    return {
        "message": "Welcome to Scam Shield AI",
        "status": "Backend is running successfully",
    }


@app.get("/health")
def health():
    return {"status": "healthy"}


@app.post("/analyze")
def analyze(request: MessageRequest):
    return analyze_message(request.message, language=request.language)


@app.post("/pattern-intelligence")
def pattern_intelligence(request: MessageRequest):
    return build_pattern_report(
        request.message,
        language=request.language,
        base_patterns=SCAM_PATTERNS,
        otp_regex=_OTP_CODE_TERMS_RE,
    )


@app.post("/analyze-url")
def analyze_url_endpoint(request: URLRequest):
    return analyze_url(request.url, language=request.language)


@app.post("/emergency-guidance")
def emergency_guidance(request: EmergencyRequest):
    return get_emergency_guidance(request.incident, language=request.language)


@app.post("/emergency-help")
def emergency_help(request: EmergencyHelpRequest):
    return get_emergency_help(request.need, language=request.language)


@app.post("/impact-assessment")
def impact_assessment(request: EmergencyRequest):
    return assess_scam_impact(request.incident, language=request.language)


@app.post("/extract-text")
async def extract_text(
    file: UploadFile = File(...),
    language: str = Form("en"),
):
    try:
        return await extract_text_from_image(file, language=language)
    except OCRPayloadTooLargeError as error:
        raise HTTPException(status_code=413, detail=str(error)) from error
    except OCRValidationError as error:
        raise HTTPException(status_code=400, detail=str(error)) from error
    except OCRServiceError as error:
        raise HTTPException(status_code=503, detail=str(error)) from error
    except Exception as error:
        raise HTTPException(
            status_code=500,
            detail="OCR processing failed due to an unexpected server error.",
        ) from error


@app.post("/analyze-audio")
async def analyze_audio(
    file: UploadFile = File(...),
    language: str = Form("en"),
    transcription_language: str = Form("auto"),
):
    try:
        return await analyze_audio_upload(
            file,
            language=language,
            transcription_language=transcription_language,
        )
    except AudioPayloadTooLargeError as error:
        raise HTTPException(status_code=413, detail=str(error)) from error
    except AudioValidationError as error:
        raise HTTPException(status_code=400, detail=str(error)) from error
    except AudioServiceError as error:
        raise HTTPException(status_code=503, detail=str(error)) from error
    except Exception as error:
        raise HTTPException(
            status_code=500,
            detail="Audio analysis failed due to an unexpected server error.",
        ) from error
