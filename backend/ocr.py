from __future__ import annotations

import io
import os
import shutil
from contextlib import ExitStack
from pathlib import Path

import pytesseract
from fastapi import UploadFile
from fastapi.concurrency import run_in_threadpool
from PIL import Image, ImageOps, UnidentifiedImageError

from safety_guidance import normalize_language

MAX_IMAGE_BYTES = 10 * 1024 * 1024  # 10 MB
_READ_CHUNK_BYTES = 64 * 1024
ALLOWED_IMAGE_TYPES = {"image/png", "image/jpeg", "image/jpg"}
ALLOWED_IMAGE_EXTENSIONS = {".png", ".jpg", ".jpeg"}
ALLOWED_PILLOW_FORMATS = {"PNG", "JPEG"}
DEFAULT_WINDOWS_TESSERACT = r"C:\Program Files\Tesseract-OCR\tesseract.exe"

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
    """Raised when the Tesseract OCR engine is unavailable or fails."""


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
    content_type = (file.content_type or "").lower().strip()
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


def _extract_text_sync(image_bytes: bytes, language: str = "en") -> tuple[str, str | None, bool]:
    _configure_tesseract()
    requested_lang = normalize_language(language)

    try:
        with ExitStack() as stack:
            img = stack.enter_context(Image.open(io.BytesIO(image_bytes)))
            if (img.format or "").upper() not in ALLOWED_PILLOW_FORMATS:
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

            tess_lang, lang_supported = _select_tesseract_lang(requested_lang)
            if tess_lang:
                text = pytesseract.image_to_string(prepared, lang=tess_lang).strip()
            else:
                text = pytesseract.image_to_string(prepared).strip()

            return text, tess_lang or "eng", lang_supported
    except OCRValidationError:
        raise
    except (UnidentifiedImageError, Image.DecompressionBombError, OSError) as err:
        raise OCRValidationError(
            "Invalid or corrupted image file. Please upload a valid PNG or JPG image."
        ) from err
    except pytesseract.TesseractNotFoundError as err:
        raise OCRServiceError(
            "OCR engine (Tesseract) is not installed or configured on the server."
        ) from err
    except pytesseract.TesseractError as err:
        raise OCRServiceError("OCR engine failed while processing the image.") from err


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
            f"Text extracted using English OCR because Tesseract traineddata for "
            f"'{requested_lang}' is not installed on the server."
        )
    else:
        message = "Text extracted successfully"

    return {
        "extracted_text": extracted_text,
        "message": message,
        "ocr_language": ocr_lang_used,
        "requested_language_supported": lang_supported,
    }
