from __future__ import annotations

import io
import os
import shutil
from contextlib import ExitStack
from pathlib import Path
from typing import Any

import httpx
import pytesseract
from fastapi import UploadFile
from fastapi.concurrency import run_in_threadpool
from PIL import Image, ImageOps, UnidentifiedImageError

from safety_guidance import normalize_language

MAX_IMAGE_BYTES = 10 * 1024 * 1024  # 10 MB
_OCR_SPACE_MAX_PAYLOAD_BYTES = 950 * 1024  # Keep comfortably under OCR.space 1 MB free-tier cap
_READ_CHUNK_BYTES = 64 * 1024
ALLOWED_IMAGE_TYPES = {"image/png", "image/jpeg", "image/jpg"}
ALLOWED_IMAGE_EXTENSIONS = {".png", ".jpg", ".jpeg"}
ALLOWED_PILLOW_FORMATS = {"PNG", "JPEG"}
DEFAULT_WINDOWS_TESSERACT = r"C:\Program Files\Tesseract-OCR\tesseract.exe"
OCR_SPACE_API_URL = "https://api.ocr.space/parse/image"

_TESSERACT_LANG_CODES = {
    "en": "eng",
    "hi": "hin",
    "te": "tel",
}

# Guard against decompression-bomb images consuming excessive memory.
Image.MAX_IMAGE_PIXELS = 25_000_000


class OCRValidationError(ValueError):
    """Raised when the uploaded image is invalid, empty, or unsupported."""


class OCRPayloadTooLargeError(ValueError):
    """Raised when the uploaded image exceeds MAX_IMAGE_BYTES."""


class OCRServiceError(RuntimeError):
    """Raised when the OCR engine is unavailable or fails."""


def resolve_tesseract_cmd() -> str | None:
    """Resolve the Tesseract executable via env var, PATH, or Windows fallback."""
    env_cmd = os.getenv("TESSERACT_CMD", "").strip()
    if env_cmd:
        return env_cmd

    path_cmd = shutil.which("tesseract")
    if path_cmd:
        return path_cmd

    if os.path.exists(DEFAULT_WINDOWS_TESSERACT):
        return DEFAULT_WINDOWS_TESSERACT

    return None


def _configure_tesseract() -> None:
    cmd = resolve_tesseract_cmd()
    pytesseract.pytesseract.tesseract_cmd = cmd or "tesseract"


def _select_tesseract_lang(language: str) -> tuple[str | None, bool]:
    """Select installed Tesseract language code without breaking English OCR."""
    lang = normalize_language(language)
    desired = _TESSERACT_LANG_CODES[lang]

    if lang == "en":
        return "eng", True

    try:
        installed = set(pytesseract.get_languages(config=""))
    except Exception:
        return None, False

    if desired in installed:
        if "eng" in installed:
            return f"{desired}+eng", True
        return desired, True

    if "eng" in installed:
        return "eng", False

    return None, False


def validate_upload_metadata(file: UploadFile) -> None:
    """Validate content-type or filename extension before reading bytes."""
    content_type = (file.content_type or "").split(";", 1)[0].lower().strip()
    extension = Path(file.filename or "").suffix.lower()

    has_valid_mime = content_type in ALLOWED_IMAGE_TYPES
    has_valid_ext = extension in ALLOWED_IMAGE_EXTENSIONS

    if content_type and not has_valid_mime:
        if not (content_type == "application/octet-stream" and has_valid_ext):
            raise OCRValidationError("Please upload a PNG or JPG image.")
    elif not content_type and not has_valid_ext:
        raise OCRValidationError("Please upload a PNG or JPG image.")


async def _read_bounded_bytes(file: UploadFile) -> bytes:
    chunks: list[bytes] = []
    total_size = 0

    while True:
        chunk = await file.read(_READ_CHUNK_BYTES)
        if not chunk:
            break
        total_size += len(chunk)
        if total_size > MAX_IMAGE_BYTES:
            raise OCRPayloadTooLargeError(
                "Image file is too large. Maximum allowed size is 10 MB."
            )
        chunks.append(chunk)

    image_bytes = b"".join(chunks)
    if not image_bytes:
        raise OCRValidationError("Uploaded image file is empty.")

    return image_bytes


def _encode_for_cloud_ocr(
    prepared: Image.Image,
    original_bytes: bytes,
    img_format: str,
    was_transposed: bool = False,
) -> tuple[bytes, str, str]:
    """Ensure validated PNG/JPEG bytes fit comfortably inside OCR.space size limits."""
    if (
        not was_transposed
        and len(original_bytes) <= _OCR_SPACE_MAX_PAYLOAD_BYTES
        and img_format in ALLOWED_PILLOW_FORMATS
    ):
        ext = ".png" if img_format == "PNG" else ".jpg"
        mime = "image/png" if img_format == "PNG" else "image/jpeg"
        return original_bytes, f"screenshot{ext}", mime

    working = prepared
    if working.mode not in ("RGB", "L"):
        working = working.convert("RGB")

    # Try PNG first when near the threshold, then progressive JPEG optimization.
    if img_format == "PNG":
        png_buf = io.BytesIO()
        working.save(png_buf, format="PNG", optimize=True)
        png_bytes = png_buf.getvalue()
        if len(png_bytes) <= _OCR_SPACE_MAX_PAYLOAD_BYTES:
            return png_bytes, "screenshot.png", "image/png"

    current = working
    for _ in range(5):
        for quality in (90, 80, 70, 58):
            jpg_buf = io.BytesIO()
            rgb_img = current.convert("RGB") if current.mode != "RGB" else current
            rgb_img.save(jpg_buf, format="JPEG", quality=quality, optimize=True)
            jpg_bytes = jpg_buf.getvalue()
            if len(jpg_bytes) <= _OCR_SPACE_MAX_PAYLOAD_BYTES:
                return jpg_bytes, "screenshot.jpg", "image/jpeg"

        next_w = max(320, int(current.width * 0.8))
        next_h = max(320, int(current.height * 0.8))
        if next_w == current.width and next_h == current.height:
            break
        current = current.resize((next_w, next_h))

    fallback_buf = io.BytesIO()
    (current.convert("RGB") if current.mode != "RGB" else current).save(
        fallback_buf, format="JPEG", quality=55, optimize=True
    )
    return fallback_buf.getvalue(), "screenshot.jpg", "image/jpeg"


def _call_ocr_space_api(
    endpoint: str,
    api_key: str,
    upload_bytes: bytes,
    filename: str,
    mime_type: str,
    ocr_engine: str,
    ocr_language: str,
    timeout_seconds: float,
) -> dict[str, Any]:
    try:
        response = httpx.post(
            endpoint,
            headers={"apikey": api_key},
            files={"file": (filename, upload_bytes, mime_type)},
            data={
                "language": ocr_language,
                "OCREngine": ocr_engine,
                "scale": "true",
                "isOverlayRequired": "false",
            },
            timeout=timeout_seconds,
        )
    except httpx.TimeoutException as err:
        raise OCRServiceError("Cloud OCR request timed out. Please try again.") from err
    except httpx.RequestError as err:
        raise OCRServiceError(
            "Unable to reach the cloud OCR service. Please try again shortly."
        ) from err

    if response.status_code in {401, 403}:
        raise OCRServiceError(
            "Cloud OCR authentication failed. Verify OCR_SPACE_API_KEY in server environment variables."
        )
    if response.status_code == 413:
        raise OCRPayloadTooLargeError("Image file exceeds the cloud OCR size limit.")
    if response.status_code == 429:
        raise OCRServiceError(
            "Cloud OCR rate limit reached. Please try again in a moment."
        )
    if response.status_code >= 400:
        raise OCRServiceError(
            f"Cloud OCR service returned HTTP {response.status_code}."
        )

    try:
        payload = response.json()
    except ValueError as err:
        raise OCRServiceError("Cloud OCR service returned an invalid response.") from err

    if not isinstance(payload, dict):
        raise OCRServiceError("Cloud OCR service returned an unexpected payload.")

    if payload.get("IsErroredOnProcessing"):
        err_msg = payload.get("ErrorMessage")
        if isinstance(err_msg, list):
            detail = "; ".join(str(item) for item in err_msg if item)
        else:
            detail = str(err_msg or "")
        raise OCRServiceError(detail or "Cloud OCR failed to process the image.")

    return payload


def _parse_ocr_space_text(payload: dict[str, Any]) -> str:
    results = payload.get("ParsedResults") or []
    parts: list[str] = []
    for item in results:
        if isinstance(item, dict):
            parsed = str(item.get("ParsedText") or "").strip()
            if parsed:
                parts.append(parsed)
    return "\n".join(parts).strip()


def _extract_with_ocr_space_sync(
    upload_bytes: bytes,
    filename: str,
    mime_type: str,
    requested_lang: str,
) -> tuple[str, str, bool]:
    api_key = os.getenv("OCR_SPACE_API_KEY", "").strip()
    if not api_key:
        raise OCRServiceError(
            "Cloud OCR requires OCR_SPACE_API_KEY in server environment variables."
        )

    endpoint = (
        os.getenv("OCR_SPACE_API_URL", OCR_SPACE_API_URL).strip()
        or OCR_SPACE_API_URL
    )
    desired_code = _TESSERACT_LANG_CODES[requested_lang]

    if requested_lang == "en":
        payload = _call_ocr_space_api(
            endpoint=endpoint,
            api_key=api_key,
            upload_bytes=upload_bytes,
            filename=filename,
            mime_type=mime_type,
            ocr_engine="2",
            ocr_language="eng",
            timeout_seconds=25.0,
        )
        return _parse_ocr_space_text(payload), "eng", True

    # Hindi/Telugu require OCR Engine 3 on OCR.space; fall back safely to Engine 2 English if Engine 3 is unavailable.
    try:
        payload = _call_ocr_space_api(
            endpoint=endpoint,
            api_key=api_key,
            upload_bytes=upload_bytes,
            filename=filename,
            mime_type=mime_type,
            ocr_engine="3",
            ocr_language="auto",
            timeout_seconds=35.0,
        )
        return _parse_ocr_space_text(payload), desired_code, True
    except OCRServiceError as engine3_err:
        err_lower = str(engine3_err).lower()
        if "authentication" in err_lower or "rate limit" in err_lower:
            raise
        fallback_payload = _call_ocr_space_api(
            endpoint=endpoint,
            api_key=api_key,
            upload_bytes=upload_bytes,
            filename=filename,
            mime_type=mime_type,
            ocr_engine="2",
            ocr_language="eng",
            timeout_seconds=25.0,
        )
        return _parse_ocr_space_text(fallback_payload), "eng", False


def _extract_with_tesseract_sync(
    prepared: Image.Image,
    requested_lang: str,
) -> tuple[str, str, bool]:
    _configure_tesseract()
    try:
        tess_lang, lang_supported = _select_tesseract_lang(requested_lang)
        if tess_lang:
            text = pytesseract.image_to_string(prepared, lang=tess_lang).strip()
        else:
            text = pytesseract.image_to_string(prepared).strip()
        return text, tess_lang or "eng", lang_supported
    except pytesseract.TesseractNotFoundError as err:
        raise OCRServiceError(
            "OCR engine is not configured on the server. "
            "Set OCR_SPACE_API_KEY in server environment variables for cloud OCR, "
            "or install Tesseract locally."
        ) from err
    except pytesseract.TesseractError as err:
        raise OCRServiceError("OCR engine failed while processing the image.") from err


def _extract_text_sync(image_bytes: bytes, language: str = "en") -> tuple[str, str | None, bool]:
    requested_lang = normalize_language(language)
    provider = os.getenv("OCR_PROVIDER", "auto").strip().lower()
    has_ocr_space_key = bool(os.getenv("OCR_SPACE_API_KEY", "").strip())

    # Phase 1: Validate and normalize image strictly with Pillow (separate from OCR execution
    # so OCR/subprocess OSError never masquerades as a corrupt-image validation failure).
    with ExitStack() as stack:
        try:
            img = stack.enter_context(Image.open(io.BytesIO(image_bytes)))
            img_format = (img.format or "").upper()
            if img_format not in ALLOWED_PILLOW_FORMATS:
                raise OCRValidationError("Please upload a valid PNG or JPG image.")

            img.load()
            transposed = ImageOps.exif_transpose(img)
            if transposed is not img:
                stack.callback(transposed.close)

            if transposed.mode not in ("RGB", "L"):
                prepared = transposed.convert("RGB")
                stack.callback(prepared.close)
            else:
                prepared = transposed
        except OCRValidationError:
            raise
        except (UnidentifiedImageError, Image.DecompressionBombError, OSError) as err:
            raise OCRValidationError(
                "Invalid or corrupted image file. Please upload a valid PNG or JPG image."
            ) from err

        # Phase 2: Perform OCR via OCR.space (cloud) or local Tesseract.
        if provider == "ocrspace" or (provider == "auto" and has_ocr_space_key):
            upload_bytes, filename, mime_type = _encode_for_cloud_ocr(
                prepared,
                image_bytes,
                img_format,
                was_transposed=(transposed is not img),
            )
            return _extract_with_ocr_space_sync(
                upload_bytes=upload_bytes,
                filename=filename,
                mime_type=mime_type,
                requested_lang=requested_lang,
            )

        return _extract_with_tesseract_sync(prepared, requested_lang)


async def extract_text_from_image(
    file: UploadFile,
    language: str = "en",
) -> dict[str, str | bool]:
    validate_upload_metadata(file)
    image_bytes = await _read_bounded_bytes(file)
    requested_lang = normalize_language(language)
    extracted_text, ocr_lang_used, lang_supported = await run_in_threadpool(
        _extract_text_sync,
        image_bytes,
        requested_lang,
    )

    if requested_lang != "en" and not lang_supported:
        message = (
            f"Text extracted using English OCR because OCR support for "
            f"'{requested_lang}' is not available on the server."
        )
    else:
        message = "Text extracted successfully"

    return {
        "extracted_text": extracted_text,
        "message": message,
        "ocr_language": ocr_lang_used,
        "requested_language_supported": lang_supported,
    }
