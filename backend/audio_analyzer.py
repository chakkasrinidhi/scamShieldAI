"""Local audio validation, speech-to-text transcription, and rule-based scam analysis."""

from __future__ import annotations

import io
import os
import shutil
import subprocess
import tempfile
import threading
import wave
from pathlib import Path
from typing import Any

import httpx
from fastapi import UploadFile
from fastapi.concurrency import run_in_threadpool

from detector import MAX_MESSAGE_LENGTH, analyze_message
from safety_guidance import normalize_language

MAX_AUDIO_BYTES = 10 * 1024 * 1024  # 10 MB
MAX_AUDIO_DURATION_SECONDS = 300.0  # 5 minutes
_READ_CHUNK_BYTES = 64 * 1024

ALLOWED_AUDIO_EXTENSIONS = {
    ".wav",
    ".mp3",
    ".mpeg",
    ".mpg",
    ".m4a",
    ".aac",
    ".webm",
    ".ogg",
    ".opus",
}
ALLOWED_AUDIO_MIME_TYPES = {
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
    "application/ogg",
}

_FORMAT_DEMUX_HINTS: dict[str, tuple[str | None, ...]] = {
    "wav": (None, "wav"),
    "webm": (None, "webm", "matroska"),
    "ogg": (None, "ogg"),
    "mp4": (None, "mov,mp4,m4a,3gp,3g2,mj2"),
    "aac_adts": ("aac", None),
    "mpeg_audio": (None, "mp3"),
    "mpeg_container": (None, "mpeg", "mpegts"),
}

ALLOWED_TRANSCRIPTION_LANGUAGES = {"auto", "en", "hi", "te"}
GROQ_AUDIO_TRANSCRIPTIONS_URL = "https://api.groq.com/openai/v1/audio/transcriptions"
DEFAULT_GROQ_WHISPER_MODEL = "whisper-large-v3-turbo"
GROQ_SUPPORTED_EXTENSIONS = {
    ".flac",
    ".mp3",
    ".mp4",
    ".mpeg",
    ".mpg",
    ".mpga",
    ".m4a",
    ".ogg",
    ".wav",
    ".webm",
}
_SUFFIX_MIME_TYPES: dict[str, str] = {
    ".wav": "audio/wav",
    ".mp3": "audio/mpeg",
    ".mpeg": "audio/mpeg",
    ".mpg": "audio/mpeg",
    ".mp4": "audio/mp4",
    ".m4a": "audio/mp4",
    ".ogg": "audio/ogg",
    ".webm": "audio/webm",
    ".aac": "audio/aac",
    ".flac": "audio/flac",
}
_LANGUAGE_NAME_TO_CODE: dict[str, str] = {
    "english": "en",
    "en": "en",
    "hindi": "hi",
    "hi": "hi",
    "telugu": "te",
    "te": "te",
}
DEFAULT_WHISPER_BEAM_SIZE = 5
DEFAULT_TRANSCRIPTION_INITIAL_PROMPT = "Bank account, KYC, OTP, UPI, verification."
_INITIAL_PROMPT_BY_LANGUAGE: dict[str, str] = {
    "auto": DEFAULT_TRANSCRIPTION_INITIAL_PROMPT,
    "en": DEFAULT_TRANSCRIPTION_INITIAL_PROMPT,
    "hi": "बैंक खाता, KYC, OTP, UPI, सत्यापन।",
    "te": "బ్యాంక్ ఖాతా, KYC, OTP, UPI, ధృవీకరణ.",
}
# Sensitive, padded VAD settings prevent clipping soft opening/closing words
# (e.g., "Urgent", "immediately", "today") while still suppressing pure silence.
DEFAULT_VAD_PARAMETERS: dict[str, Any] = {
    "threshold": 0.35,
    "min_speech_duration_ms": 100,
    "min_silence_duration_ms": 1000,
    "speech_pad_ms": 600,
}

_VOICE_AUTHENTICITY_NOTICE: dict[str, str] = {
    "en": (
        "Transcript-based analysis only: Scam Shield AI evaluates transcribed words with "
        "deterministic rules. It cannot detect AI voice cloning, deepfake audio, or verify "
        "whether a speaker is authentic."
    ),
    "hi": (
        "केवल ट्रांसक्रिप्ट-आधारित जांच: Scam Shield AI बोले गए शब्दों के टेक्स्ट की "
        "नियम-आधारित जांच करता है। यह AI वॉइस क्लोनिंग, डीपफेक ऑडियो या वक्ता की पहचान "
        "की पुष्टि नहीं कर सकता।"
    ),
    "te": (
        "కేవలం ట్రాన్స్‌క్రిప్ట్-ఆధారిత విశ్లేషణ: Scam Shield AI మాటల నుండి వచ్చిన టెక్స్ట్‌ను "
        "నియమ-ఆధారిత పద్ధతిలో పరిశీలిస్తుంది. ఇది AI వాయిస్ క్లోనింగ్, డీప్‌ఫేక్ ఆడియో లేదా "
        "మాట్లాడే వ్యక్తి నిజమైనవారో కాదో నిర్ధారించలేదు."
    ),
}

_AUDIO_DISCLAIMER: dict[str, str] = {
    "en": (
        "Automated speech-to-text and rule-based detection can make mistakes, especially with "
        "background noise or accents. A LOW risk score does not guarantee an audio message is safe."
    ),
    "hi": (
        "स्वचालित स्पीच-टू-टेक्स्ट और नियम-आधारित जांच में शोर या उच्चारण के कारण त्रुटि हो सकती है। "
        "कम जोखिम स्कोर किसी ऑडियो संदेश के सुरक्षित होने की गारंटी नहीं देता।"
    ),
    "te": (
        "బ్యాక్‌గ్రౌండ్ శబ్దం లేదా ఉచ్చారణ కారణంగా ఆటోమేటెడ్ స్పీచ్-టు-టెక్స్ట్ మరియు నియమ-ఆధారిత "
        "విశ్లేషణలో లోపాలు ఉండవచ్చు. తక్కువ ప్రమాద స్కోరు ఆడియో సురక్షితమని హామీ ఇవ్వదు."
    ),
}

_EMPTY_TRANSCRIPT_MESSAGES: dict[str, str] = {
    "en": "No intelligible speech was detected in the uploaded audio.",
    "hi": "अपलोड किए गए ऑडियो में कोई स्पष्ट बोली पहचानी नहीं जा सकी।",
    "te": "అప్‌లోడ్ చేసిన ఆడియోలో స్పష్టమైన మాటలు ఏవీ గుర్తించబడలేదు.",
}

_model_lock = threading.Lock()
_cached_model: Any = None
_cached_model_key: tuple[str, str, str] | None = None


class AudioValidationError(ValueError):
    """Raised when uploaded audio is empty, invalid, corrupt, or unsupported."""


class AudioPayloadTooLargeError(ValueError):
    """Raised when uploaded audio exceeds MAX_AUDIO_BYTES."""


class AudioServiceError(RuntimeError):
    """Raised when local transcription engine is unavailable or fails."""


def normalize_transcription_language(value: str | None) -> str:
    cleaned = (value or "auto").strip().lower()
    return cleaned if cleaned in ALLOWED_TRANSCRIPTION_LANGUAGES else "auto"


def _strip_mime_params(content_type: str | None) -> str:
    if not content_type:
        return ""
    return content_type.split(";", 1)[0].strip().lower()


def _detect_magic_format(data: bytes) -> tuple[str, str] | None:
    """Inspect leading audio container/frame signatures without trusting file extension."""
    if len(data) < 12:
        return None
    if data[:4] == b"RIFF" and data[8:12] == b"WAVE":
        return "wav", ".wav"
    if data[:4] == b"\x1a\x45\xdf\xa3":
        return "webm", ".webm"
    if data[:4] == b"OggS":
        return "ogg", ".ogg"
    if data[4:8] == b"ftyp":
        return "mp4", ".m4a"
    # Raw ADTS AAC (common in mobile/WhatsApp audio): syncword 0xFFF with layer bits == 00
    if data[0] == 0xFF and (data[1] & 0xF6) == 0xF0:
        return "aac_adts", ".aac"
    # MPEG-1/2 Layer I/II/III elementary stream (ID3 tag or frame sync with non-zero layer)
    if data[:3] == b"ID3" or (
        data[0] == 0xFF and (data[1] & 0xE0) == 0xE0 and (data[1] & 0x06) != 0x00
    ):
        return "mpeg_audio", ".mp3"
    if data[:4] in (b"\x00\x00\x01\xba", b"\x00\x00\x01\xb3") or (
        len(data) > 376
        and data[0] == 0x47
        and data[188] == 0x47
        and data[376] == 0x47
    ):
        return "mpeg_container", ".mpeg"
    return None


def validate_audio_metadata(file: UploadFile) -> str:
    """Validate audio content-type or extension before reading upload chunks."""
    mime = _strip_mime_params(file.content_type)
    ext = Path(file.filename or "").suffix.lower()

    has_valid_mime = mime in ALLOWED_AUDIO_MIME_TYPES
    has_valid_ext = ext in ALLOWED_AUDIO_EXTENSIONS

    if mime and not has_valid_mime:
        if not (mime == "application/octet-stream" and has_valid_ext):
            raise AudioValidationError(
                "Unsupported audio format. Please record or upload a WAV, MP3, MPEG, M4A, AAC, WebM, or OGG/Opus file."
            )
    elif not mime and not has_valid_ext:
        raise AudioValidationError(
            "Unsupported audio format. Please record or upload a WAV, MP3, MPEG, M4A, AAC, WebM, or OGG/Opus file."
        )

    return ext


def _validate_wav_duration(audio_bytes: bytes) -> float:
    try:
        with wave.open(io.BytesIO(audio_bytes), "rb") as wav_file:
            frame_rate = wav_file.getframerate()
            frame_count = wav_file.getnframes()
            if frame_rate <= 0 or frame_count <= 0:
                raise AudioValidationError(
                    "The uploaded WAV audio has zero playable duration."
                )
            duration = frame_count / float(frame_rate)
            if duration > MAX_AUDIO_DURATION_SECONDS:
                raise AudioValidationError(
                    f"Audio is too long ({duration:.1f}s). Maximum allowed duration is {int(MAX_AUDIO_DURATION_SECONDS)} seconds."
                )
            return round(duration, 2)
    except AudioValidationError:
        raise
    except wave.Error as err:
        raise AudioValidationError(
            "Invalid or corrupted WAV audio file."
        ) from err


async def _read_bounded_audio_bytes(file: UploadFile) -> bytes:
    chunks: list[bytes] = []
    total_size = 0

    while True:
        chunk = await file.read(_READ_CHUNK_BYTES)
        if not chunk:
            break
        total_size += len(chunk)
        if total_size > MAX_AUDIO_BYTES:
            raise AudioPayloadTooLargeError(
                "Audio file is too large. Maximum allowed upload size is 10 MB."
            )
        chunks.append(chunk)

    audio_bytes = b"".join(chunks)
    if not audio_bytes:
        raise AudioValidationError("Uploaded audio file is empty.")

    return audio_bytes


def validate_audio_bytes(
    audio_bytes: bytes,
    ext: str,
    mime: str = "",
) -> tuple[str, float | None]:
    """Inspect real audio container signature rather than relying on file extension."""
    if not audio_bytes:
        raise AudioValidationError("Uploaded audio file is empty.")

    detected = _detect_magic_format(audio_bytes)
    if detected is None:
        raise AudioValidationError(
            "Unsupported or corrupted audio file. Please upload a valid WAV, MP3, MPEG, M4A, AAC, WebM, or OGG/Opus recording."
        )

    family, true_suffix = detected
    duration: float | None = None
    if family == "wav":
        duration = _validate_wav_duration(audio_bytes)

    # Always return the magic-detected container suffix so misleading extensions
    # (for example WhatsApp OGG/AAC/M4A files saved as .mpeg) never mislead decoders.
    return true_suffix, duration


def _get_whisper_model() -> Any:
    """Lazy-load faster-whisper local model using environment configuration."""
    global _cached_model, _cached_model_key

    try:
        from faster_whisper import WhisperModel
    except ImportError as err:
        raise AudioServiceError(
            "Audio transcription is not configured on the server. "
            "Set GROQ_API_KEY in server environment variables for cloud Whisper transcription, "
            "or install 'faster-whisper' for local transcription."
        ) from err

    model_size = os.getenv("WHISPER_MODEL_SIZE", "base").strip() or "base"
    device = os.getenv("WHISPER_DEVICE", "cpu").strip() or "cpu"
    compute_type = os.getenv("WHISPER_COMPUTE_TYPE", "int8").strip() or "int8"
    local_only = os.getenv("WHISPER_LOCAL_FILES_ONLY", "").strip().lower() in {
        "1",
        "true",
        "yes",
    }
    cache_key = (model_size, device, compute_type)

    with _model_lock:
        if _cached_model is not None and _cached_model_key == cache_key:
            return _cached_model

        try:
            _cached_model = WhisperModel(
                model_size,
                device=device,
                compute_type=compute_type,
                local_files_only=local_only,
            )
            _cached_model_key = cache_key
            return _cached_model
        except Exception as err:
            raise AudioServiceError(
                f"Failed to load local Whisper model '{model_size}'. "
                "Verify model availability or network access for initial model setup."
            ) from err


def _decode_bytes_with_pyav_to_wav(
    audio_bytes: bytes,
    format_hint: str | None = None,
) -> tuple[str, float, str]:
    """Decode audio bytes from memory with PyAV and write a 16 kHz mono PCM WAV."""
    import av

    target_rate = 16000
    max_samples = int(MAX_AUDIO_DURATION_SECONDS * target_rate)
    total_samples = 0
    wav_path: str | None = None

    try:
        open_kwargs = {"format": format_hint} if format_hint else {}
        with av.open(io.BytesIO(audio_bytes), **open_kwargs) as container:
            audio_streams = [s for s in container.streams if s.type == "audio"]
            if not audio_streams:
                raise AudioValidationError(
                    "Uploaded file does not contain a playable audio stream."
                )

            codec_name = (
                getattr(audio_streams[0].codec_context, "name", None) or "unknown"
            )
            resampler = av.AudioResampler(
                format="s16",
                layout="mono",
                rate=target_rate,
            )

            with tempfile.NamedTemporaryFile(
                prefix="scam_shield_norm_",
                suffix=".wav",
                delete=False,
            ) as out_file:
                wav_path = out_file.name

            with wave.open(wav_path, "wb") as wav_out:
                wav_out.setnchannels(1)
                wav_out.setsampwidth(2)
                wav_out.setframerate(target_rate)

                try:
                    for frame in container.decode(audio=0):
                        for resampled in resampler.resample(frame):
                            pcm_bytes = resampled.to_ndarray().tobytes()
                            if not pcm_bytes:
                                continue
                            total_samples += len(pcm_bytes) // 2
                            if total_samples > max_samples:
                                raise AudioValidationError(
                                    f"Audio exceeds the maximum allowed duration of {int(MAX_AUDIO_DURATION_SECONDS)} seconds."
                                )
                            wav_out.writeframes(pcm_bytes)
                except AudioValidationError:
                    raise
                except Exception:
                    # Some mobile/WhatsApp streams end with a truncated trailing frame;
                    # fail if no audio was decoded, otherwise preserve valid decoded frames.
                    if total_samples == 0:
                        raise

                for flushed in resampler.resample(None):
                    pcm_bytes = flushed.to_ndarray().tobytes()
                    if pcm_bytes:
                        total_samples += len(pcm_bytes) // 2
                        if total_samples > max_samples:
                            raise AudioValidationError(
                                f"Audio exceeds the maximum allowed duration of {int(MAX_AUDIO_DURATION_SECONDS)} seconds."
                            )
                        wav_out.writeframes(pcm_bytes)

        if total_samples <= 0:
            raise AudioValidationError(
                "Uploaded audio file contains zero playable audio samples."
            )

        return wav_path, round(total_samples / float(target_rate), 2), codec_name
    except Exception:
        if wav_path:
            try:
                os.unlink(wav_path)
            except FileNotFoundError:
                pass
        raise


def _normalize_with_ffmpeg_cli(source_path: str) -> tuple[str, float]:
    """Fallback normalization using local ffmpeg CLI if installed on PATH."""
    ffmpeg_cmd = shutil.which("ffmpeg")
    if not ffmpeg_cmd:
        raise AudioValidationError(
            "Unable to decode this audio file. Please try WAV, MP3, M4A, or OGG format."
        )

    with tempfile.NamedTemporaryFile(
        prefix="scam_shield_ff_",
        suffix=".wav",
        delete=False,
    ) as out_file:
        out_wav_path = out_file.name

    try:
        proc = subprocess.run(
            [
                ffmpeg_cmd,
                "-y",
                "-i",
                source_path,
                "-vn",
                "-ac",
                "1",
                "-ar",
                "16000",
                "-f",
                "wav",
                out_wav_path,
            ],
            capture_output=True,
            timeout=30,
            check=False,
        )
        if proc.returncode != 0:
            raise AudioValidationError(
                "Invalid or corrupted audio file that could not be decoded."
            )
        with open(out_wav_path, "rb") as f:
            wav_bytes = f.read()
        duration = _validate_wav_duration(wav_bytes)
        return out_wav_path, duration
    except AudioValidationError:
        try:
            os.unlink(out_wav_path)
        except FileNotFoundError:
            pass
        raise
    except Exception as err:
        try:
            os.unlink(out_wav_path)
        except FileNotFoundError:
            pass
        raise AudioValidationError(
            "Invalid or corrupted audio file that could not be decoded."
        ) from err


def _normalize_audio_to_wav(source_path: str) -> tuple[str, float | None]:
    """Normalize uploaded non-WAV audio via content-probed PyAV (or ffmpeg fallback)."""
    with open(source_path, "rb") as f:
        raw_bytes = f.read()

    detected = _detect_magic_format(raw_bytes)
    family = detected[0] if detected else None
    hints = _FORMAT_DEMUX_HINTS.get(family or "", (None,))

    try:
        import av  # noqa: F401
        has_pyav = True
    except ImportError:
        has_pyav = False

    if has_pyav:
        last_err: Exception | None = None
        for hint in hints:
            try:
                wav_path, duration, _codec = _decode_bytes_with_pyav_to_wav(
                    raw_bytes,
                    format_hint=hint,
                )
                return wav_path, duration
            except AudioValidationError as val_err:
                if "zero playable audio" in str(val_err) or "exceeds the maximum" in str(val_err) or "does not contain a playable audio" in str(val_err):
                    raise
                last_err = val_err
            except Exception as err:
                last_err = err

        if shutil.which("ffmpeg"):
            return _normalize_with_ffmpeg_cli(source_path)

        raise AudioValidationError(
            "Unable to decode this audio file. If it is a corrupted or unsupported voice recording, try converting it to WAV or MP3."
        ) from last_err

    if shutil.which("ffmpeg"):
        return _normalize_with_ffmpeg_cli(source_path)

    # Last-resort fallback for minimal environments without PyAV/ffmpeg when the
    # source is already a valid 16 kHz mono 16-bit PCM WAV file.
    if family == "wav":
        try:
            with wave.open(io.BytesIO(raw_bytes), "rb") as src_wav:
                if (
                    src_wav.getframerate() == 16000
                    and src_wav.getnchannels() == 1
                    and src_wav.getsampwidth() == 2
                ):
                    duration = _validate_wav_duration(raw_bytes)
                    with tempfile.NamedTemporaryFile(
                        prefix="scam_shield_norm_",
                        suffix=".wav",
                        delete=False,
                    ) as out_file:
                        out_file.write(raw_bytes)
                        return out_file.name, duration
        except wave.Error as err:
            raise AudioValidationError("Invalid or corrupted WAV audio file.") from err

    raise AudioServiceError(
        "No local audio decoder (PyAV / ffmpeg) is installed on the server."
    )


def _normalize_detected_language(raw_language: Any, requested: str) -> str:
    if isinstance(raw_language, str) and raw_language.strip():
        cleaned = raw_language.strip().lower()
        return _LANGUAGE_NAME_TO_CODE.get(cleaned, cleaned)
    return requested if requested != "auto" else "unknown"


def _transcribe_with_groq_sync(
    audio_path: str,
    transcription_language: str = "auto",
) -> dict[str, Any]:
    """Transcribe audio via Groq Cloud Whisper API using GROQ_API_KEY."""
    api_key = os.getenv("GROQ_API_KEY", "").strip()
    if not api_key:
        raise AudioServiceError(
            "Cloud transcription requires GROQ_API_KEY in server environment variables."
        )

    model_name = (
        os.getenv("GROQ_WHISPER_MODEL", DEFAULT_GROQ_WHISPER_MODEL).strip()
        or DEFAULT_GROQ_WHISPER_MODEL
    )
    endpoint = (
        os.getenv("GROQ_API_URL", GROQ_AUDIO_TRANSCRIPTIONS_URL).strip()
        or GROQ_AUDIO_TRANSCRIPTIONS_URL
    )
    initial_prompt = _INITIAL_PROMPT_BY_LANGUAGE.get(
        transcription_language,
        DEFAULT_TRANSCRIPTION_INITIAL_PROMPT,
    )

    upload_path = audio_path
    upload_suffix = Path(audio_path).suffix.lower() or ".wav"
    normalized_wav_path: str | None = None
    normalized_duration: float | None = None

    try:
        if upload_suffix not in GROQ_SUPPORTED_EXTENSIONS:
            try:
                normalized_wav_path, normalized_duration = _normalize_audio_to_wav(
                    audio_path
                )
                upload_path = normalized_wav_path
                upload_suffix = ".wav"
            except AudioServiceError as err:
                raise AudioValidationError(
                    "This raw audio codec requires local conversion before cloud transcription. "
                    "Please upload WAV, MP3, M4A, OGG/Opus, WebM, or MPEG."
                ) from err

        with open(upload_path, "rb") as audio_handle:
            upload_bytes = audio_handle.read()
    finally:
        if normalized_wav_path:
            try:
                os.unlink(normalized_wav_path)
            except FileNotFoundError:
                pass

    mime_type = _SUFFIX_MIME_TYPES.get(upload_suffix, "application/octet-stream")
    form_data: dict[str, str] = {
        "model": model_name,
        "response_format": "verbose_json",
        "temperature": "0",
        "prompt": initial_prompt,
    }
    if transcription_language != "auto":
        form_data["language"] = transcription_language

    try:
        response = httpx.post(
            endpoint,
            headers={"Authorization": f"Bearer {api_key}"},
            files={"file": (f"audio{upload_suffix}", upload_bytes, mime_type)},
            data=form_data,
            timeout=45.0,
        )
    except httpx.TimeoutException as err:
        raise AudioServiceError(
            "Cloud audio transcription timed out. Please try a shorter recording or retry."
        ) from err
    except httpx.RequestError as err:
        raise AudioServiceError(
            "Unable to reach the cloud speech-to-text service. Please try again shortly."
        ) from err

    payload: dict[str, Any] = {}
    try:
        parsed_json = response.json()
        if isinstance(parsed_json, dict):
            payload = parsed_json
    except ValueError:
        payload = {}

    if response.status_code in {401, 403}:
        raise AudioServiceError(
            "Cloud transcription authentication failed. Verify GROQ_API_KEY in server environment variables."
        )
    if response.status_code == 413:
        raise AudioPayloadTooLargeError(
            "Audio file exceeds the cloud transcription service size limit."
        )
    if response.status_code == 429:
        raise AudioServiceError(
            "Cloud speech-to-text service is temporarily rate-limited. Please try again shortly."
        )
    if response.status_code in {400, 422}:
        err_obj = payload.get("error")
        err_msg = (
            err_obj.get("message")
            if isinstance(err_obj, dict)
            else None
        )
        raise AudioValidationError(
            err_msg
            or "Invalid or unsupported audio recording could not be transcribed."
        )
    if response.status_code >= 400:
        raise AudioServiceError(
            f"Cloud speech-to-text service returned HTTP {response.status_code}."
        )

    transcript = str(payload.get("text") or "").strip()
    detected_language = _normalize_detected_language(
        payload.get("language"), transcription_language
    )
    duration_raw = payload.get("duration")
    try:
        duration_seconds = (
            round(float(duration_raw), 2)
            if duration_raw is not None
            else normalized_duration
        )
    except (TypeError, ValueError):
        duration_seconds = normalized_duration

    if duration_seconds is not None and duration_seconds > MAX_AUDIO_DURATION_SECONDS:
        raise AudioValidationError(
            f"Audio is too long ({duration_seconds:.1f}s). Maximum allowed duration is {int(MAX_AUDIO_DURATION_SECONDS)} seconds."
        )

    return {
        "transcript": transcript,
        "detected_language": detected_language,
        "language_probability": None,
        "duration_seconds": duration_seconds,
        "engine": f"groq-{model_name}",
    }


def _transcribe_with_local_whisper_sync(
    audio_path: str,
    transcription_language: str = "auto",
) -> dict[str, Any]:
    """Run local faster-whisper transcription against an existing temporary file path."""
    model = _get_whisper_model()
    lang_arg = None if transcription_language == "auto" else transcription_language
    normalized_wav_path: str | None = None
    normalized_duration: float | None = None

    try:
        # Normalize all formats (including WAV, MP3, OGG/Opus, M4A, MPEG) into
        # a uniform 16 kHz mono 16-bit PCM WAV before transcription.
        normalized_wav_path, normalized_duration = _normalize_audio_to_wav(
            audio_path
        )
        path_for_whisper = normalized_wav_path
        initial_prompt = _INITIAL_PROMPT_BY_LANGUAGE.get(
            transcription_language,
            DEFAULT_TRANSCRIPTION_INITIAL_PROMPT,
        )

        segments, info = model.transcribe(
            path_for_whisper,
            language=lang_arg,
            beam_size=DEFAULT_WHISPER_BEAM_SIZE,
            vad_filter=True,
            vad_parameters=DEFAULT_VAD_PARAMETERS,
            initial_prompt=initial_prompt,
            condition_on_previous_text=False,
        )
        transcript_parts: list[str] = []
        for segment in segments:
            text = (getattr(segment, "text", "") or "").strip()
            if text:
                transcript_parts.append(text)
    except (AudioValidationError, AudioServiceError):
        raise
    except Exception as err:
        raise AudioServiceError(
            "Audio transcription failed while decoding or transcribing the recording."
        ) from err
    finally:
        if normalized_wav_path:
            try:
                os.unlink(normalized_wav_path)
            except FileNotFoundError:
                pass

    transcript = " ".join(transcript_parts).strip()
    detected_language = _normalize_detected_language(
        getattr(info, "language", None), transcription_language
    )
    lang_prob_raw = getattr(info, "language_probability", None)
    language_probability = (
        round(float(lang_prob_raw), 2) if lang_prob_raw is not None else None
    )
    duration_raw = getattr(info, "duration", None)
    duration_seconds = (
        round(float(duration_raw), 2)
        if duration_raw is not None
        else normalized_duration
    )

    if duration_seconds is not None and duration_seconds > MAX_AUDIO_DURATION_SECONDS:
        raise AudioValidationError(
            f"Audio is too long ({duration_seconds:.1f}s). Maximum allowed duration is {int(MAX_AUDIO_DURATION_SECONDS)} seconds."
        )

    return {
        "transcript": transcript,
        "detected_language": detected_language,
        "language_probability": language_probability,
        "duration_seconds": duration_seconds,
        "engine": "faster-whisper",
    }


def transcribe_audio_path(
    audio_path: str,
    transcription_language: str = "auto",
) -> dict[str, Any]:
    """Transcribe validated audio using Groq Whisper (when configured) or local faster-whisper."""
    provider = os.getenv("TRANSCRIPTION_PROVIDER", "auto").strip().lower()
    has_groq_key = bool(os.getenv("GROQ_API_KEY", "").strip())

    if provider == "groq":
        return _transcribe_with_groq_sync(
            audio_path, transcription_language=transcription_language
        )
    if provider == "local":
        return _transcribe_with_local_whisper_sync(
            audio_path, transcription_language=transcription_language
        )
    if has_groq_key:
        return _transcribe_with_groq_sync(
            audio_path, transcription_language=transcription_language
        )
    return _transcribe_with_local_whisper_sync(
        audio_path, transcription_language=transcription_language
    )


def _process_audio_bytes_sync(
    audio_bytes: bytes,
    suffix: str,
    wav_duration: float | None,
    ui_language: str,
    transcription_language: str,
) -> dict[str, Any]:
    """Write validated audio to a temp file, transcribe, analyze, and always delete temp file."""
    temp_path: str | None = None
    try:
        with tempfile.NamedTemporaryFile(
            prefix="scam_shield_audio_",
            suffix=suffix,
            delete=False,
        ) as temp_file:
            temp_file.write(audio_bytes)
            temp_path = temp_file.name

        tx_result = transcribe_audio_path(
            temp_path,
            transcription_language=transcription_language,
        )
    finally:
        if temp_path:
            try:
                os.unlink(temp_path)
            except FileNotFoundError:
                pass

    transcript = tx_result["transcript"]
    duration_seconds = (
        tx_result["duration_seconds"]
        if tx_result["duration_seconds"] is not None
        else wav_duration
    )

    if not transcript:
        return {
            "transcription_status": "empty",
            "status_message": _EMPTY_TRANSCRIPT_MESSAGES[ui_language],
            "transcript": "",
            "transcript_truncated": False,
            "requested_language": ui_language,
            "language_mode": transcription_language,
            "detected_language": tx_result["detected_language"],
            "language_probability": tx_result["language_probability"],
            "duration_seconds": duration_seconds,
            "engine": tx_result["engine"],
            "analysis": None,
            "disclaimer": _AUDIO_DISCLAIMER[ui_language],
            "voice_authenticity_notice": _VOICE_AUTHENTICITY_NOTICE[ui_language],
        }

    transcript_truncated = len(transcript) > MAX_MESSAGE_LENGTH
    text_for_detector = transcript[:MAX_MESSAGE_LENGTH].strip()
    analysis = analyze_message(text_for_detector, language=ui_language)

    return {
        "transcription_status": "completed",
        "status_message": "Transcription and rule-based scam analysis completed.",
        "transcript": transcript,
        "transcript_truncated": transcript_truncated,
        "requested_language": ui_language,
        "language_mode": transcription_language,
        "detected_language": tx_result["detected_language"],
        "language_probability": tx_result["language_probability"],
        "duration_seconds": duration_seconds,
        "engine": tx_result["engine"],
        "analysis": analysis,
        "disclaimer": _AUDIO_DISCLAIMER[ui_language],
        "voice_authenticity_notice": _VOICE_AUTHENTICITY_NOTICE[ui_language],
    }


async def analyze_audio_upload(
    file: UploadFile,
    language: str = "en",
    transcription_language: str = "auto",
) -> dict[str, Any]:
    """Validate audio upload, run local STT in threadpool, and analyze via detector.py."""
    ext = validate_audio_metadata(file)
    audio_bytes = await _read_bounded_audio_bytes(file)
    detected_ext, wav_duration = validate_audio_bytes(
        audio_bytes,
        ext=ext,
        mime=_strip_mime_params(file.content_type),
    )

    ui_lang = normalize_language(language)
    tx_lang = normalize_transcription_language(transcription_language)

    return await run_in_threadpool(
        _process_audio_bytes_sync,
        audio_bytes,
        detected_ext,
        wav_duration,
        ui_lang,
        tx_lang,
    )
