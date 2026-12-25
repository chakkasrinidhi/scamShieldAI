from __future__ import annotations

import io
import os
import wave
from unittest.mock import patch

from fastapi.testclient import TestClient
from PIL import Image

import main
from ocr import MAX_IMAGE_BYTES
from audio_analyzer import AudioServiceError, MAX_AUDIO_BYTES

client = TestClient(main.app)


def _make_png_bytes() -> bytes:
    buf = io.BytesIO()
    Image.new("RGB", (64, 32), color=(255, 255, 255)).save(buf, format="PNG")
    return buf.getvalue()


def test_health_and_root():
    root = client.get("/")
    assert root.status_code == 200
    assert root.json()["status"] == "Backend is running successfully"

    health = client.get("/health")
    assert health.status_code == 200
    assert health.json() == {"status": "healthy"}


def test_analyze_message_multilingual_and_safety_steps():
    res_en = client.post(
        "/analyze",
        json={"message": "Share OTP immediately or account will be blocked today"},
    )
    assert res_en.status_code == 200
    body_en = res_en.json()
    assert body_en["risk_level"] == "HIGH"
    assert body_en["risk_score"] >= 60
    assert len(body_en["safety_steps"]) == 5

    res_hi = client.post(
        "/analyze",
        json={
            "message": "तुरंत ओटीपी बताएं नहीं तो आपका खाता बंद हो जाएगा",
            "language": "hi",
        },
    )
    assert res_hi.status_code == 200
    body_hi = res_hi.json()
    assert body_hi["risk_level"] == "HIGH"
    assert len(body_hi["safety_steps"]) == 5

    res_te = client.post(
        "/analyze",
        json={
            "message": "వెంటనే ఓటీపీ చెప్పండి లేకపోతే మీ ఖాతా బ్లాక్ అవుతుంది",
            "language": "te",
        },
    )
    assert res_te.status_code == 200
    body_te = res_te.json()
    assert body_te["risk_level"] == "HIGH"
    assert len(body_te["safety_steps"]) == 5


def test_analyze_message_validation():
    assert client.post("/analyze", json={"message": "   "}).status_code == 422
    assert (
        client.post("/analyze", json={"message": "a" * 5001}).status_code == 422
    )


def test_analyze_url_validation_and_at_handling():
    # @ in path should NOT be flagged as credential-spoofing userinfo
    at_path = client.post(
        "/analyze-url", json={"url": "https://example.com/@username"}
    )
    assert at_path.status_code == 200
    assert at_path.json()["risk_level"] == "LOW"
    assert at_path.json()["risk_score"] == 0

    # @ in authority/userinfo MUST still be flagged
    at_userinfo = client.post(
        "/analyze-url", json={"url": "https://bank.com@evil.com/login"}
    )
    assert at_userinfo.status_code == 200
    assert at_userinfo.json()["risk_score"] >= 30
    assert len(at_userinfo.json()["safety_steps"]) == 5

    # Invalid URL should return INVALID with empty safety_steps
    invalid = client.post("/analyze-url", json={"url": "not-a-valid-domain"})
    assert invalid.status_code == 200
    assert invalid.json()["risk_level"] == "INVALID"
    assert invalid.json()["safety_steps"] == []

    # Empty / oversized URL rejected by Pydantic
    assert client.post("/analyze-url", json={"url": "   "}).status_code == 422
    assert (
        client.post("/analyze-url", json={"url": "https://a.com/" + "a" * 2048}).status_code
        == 422
    )


def test_extract_text_validation_limits_and_mocked_ocr():
    # Corrupt image -> 400
    corrupt = client.post(
        "/extract-text",
        files={"file": ("bad.png", b"not-a-real-png", "image/png")},
    )
    assert corrupt.status_code == 400

    # Empty image -> 400
    empty = client.post(
        "/extract-text",
        files={"file": ("empty.png", b"", "image/png")},
    )
    assert empty.status_code == 400

    # Oversized image (> 10 MB) -> 413
    oversized = client.post(
        "/extract-text",
        files={"file": ("huge.png", b"0" * (MAX_IMAGE_BYTES + 1), "image/png")},
    )
    assert oversized.status_code == 413

    # Valid PNG with mocked Tesseract output and installed language check
    png_bytes = _make_png_bytes()
    with (
        patch.dict(os.environ, {"OCR_SPACE_API_KEY": "", "OCR_PROVIDER": "auto"}),
        patch("ocr.pytesseract.get_languages", return_value=["eng"]),
        patch(
            "ocr.pytesseract.image_to_string",
            return_value="Share OTP immediately",
        ),
    ):
        ok_en = client.post(
            "/extract-text",
            files={"file": ("shot.png", png_bytes, "image/png")},
            data={"language": "en"},
        )
        assert ok_en.status_code == 200
        assert ok_en.json()["extracted_text"] == "Share OTP immediately"
        assert ok_en.json()["requested_language_supported"] is True

        # Requesting Telugu when only eng traineddata is installed falls back safely
        fallback_te = client.post(
            "/extract-text",
            files={"file": ("shot.png", png_bytes, "image/png")},
            data={"language": "te"},
        )
        assert fallback_te.status_code == 200
        assert fallback_te.json()["requested_language_supported"] is False
        assert fallback_te.json()["ocr_language"] == "eng"


def test_emergency_guidance_validation_and_languages():
    from emergency_assistant import VALID_INCIDENTS

    for incident_key in VALID_INCIDENTS:
        for lang in ("en", "hi", "te"):
            res = client.post(
                "/emergency-guidance",
                json={"incident": incident_key, "language": lang},
            )
            assert res.status_code == 200
            data = res.json()
            assert data["incident"] == incident_key
            assert data["language"] == lang
            assert data["urgency_level"] in {"LOW", "MEDIUM", "HIGH", "CRITICAL"}
            assert len(data["checklist"]) >= 4
            assert data["emergency_contacts"]["helpline"] == "1930"
            assert (
                data["emergency_contacts"]["portal_url"]
                == "https://cybercrime.gov.in/"
            )

    invalid_res = client.post(
        "/emergency-guidance",
        json={"incident": "unknown_incident", "language": "en"},
    )
    assert invalid_res.status_code == 422


def test_impact_assessment_scenarios_and_languages():
    from emergency_assistant import VALID_INCIDENTS

    by_incident = {}
    for incident_key in VALID_INCIDENTS:
        for lang in ("en", "hi", "te"):
            res = client.post(
                "/impact-assessment",
                json={"incident": incident_key, "language": lang},
            )
            assert res.status_code == 200
            data = res.json()
            assert data["incident"] == incident_key
            assert data["language"] == lang
            assert data["overall_impact_level"] in {
                "Low",
                "Medium",
                "High",
                "Critical",
            }
            assert len(data["categories"]) == 5
            assert len(data["recovery_actions"]) >= 4
            assert data["emergency_contacts"]["helpline"] == "1930"
            if lang == "en":
                by_incident[incident_key] = {
                    c["category"]: c["level"] for c in data["categories"]
                }

    # Verify scenarios receive distinct risk profiles (not identical everywhere)
    assert by_incident["received_message"]["financial_risk"] == "Low"
    assert by_incident["shared_otp"]["financial_risk"] == "Critical"
    assert by_incident["downloaded_app"]["device_security_risk"] == "Critical"
    assert by_incident["entered_password"]["account_compromise_risk"] == "High"
    assert by_incident["entered_password"]["device_security_risk"] == "Low"

    # Verify transferred_money wording & dynamic overall explanation
    tm_res = client.post(
        "/impact-assessment",
        json={"incident": "transferred_money", "language": "en"},
    ).json()
    assert tm_res["overall_impact_level"] == "Critical"
    assert (
        tm_res["overall_explanation"]
        == "Overall impact is Critical because the financial risk is Critical."
    )
    assert "confirmed" not in tm_res["compromise_status"].lower()
    assert "User-reported financial transfer" in tm_res["compromise_status"]
    assert "Financial loss reported by the user" in tm_res["categories"][0]["explanation"]
    assert tm_res["risk_summary_label"] == "CRITICAL RISK — FINANCIAL"

    assert (
        client.post(
            "/impact-assessment",
            json={"incident": "not_a_real_incident", "language": "en"},
        ).status_code
        == 422
    )


def test_pattern_intelligence_categories_tactics_and_languages():
    samples = [
        (
            "Dear Customer, your KYC expired and account will be blocked today. "
            "Share OTP 482910 immediately at http://bit.ly/kyc-fix",
            {"fake_kyc_suspension", "otp_theft", "phishing_fake_login", "impersonation", "urgency_fear"},
        ),
        (
            "Congratulations! You have won a lottery lucky draw! Pay processing fee via UPI.",
            {"lottery_prize", "upi_payment"},
        ),
        (
            "Part-time job work from home: pay registration fee for instant loan or parcel held.",
            {"fake_job", "loan_scam", "delivery_parcel"},
        ),
    ]

    for text, expected_cats in samples:
        for lang in ("en", "hi", "te"):
            res = client.post(
                "/pattern-intelligence",
                json={"message": text, "language": lang},
            )
            assert res.status_code == 200
            data = res.json()
            assert data["has_patterns"] is True
            returned_cats = {c["id"] for c in data["detected_categories"]}
            assert expected_cats.issubset(returned_cats)
            assert len(data["manipulation_tactics"]) >= 1
            for cat in data["detected_categories"]:
                assert len(cat["matched_phrases"]) >= 1
            for tactic in data["manipulation_tactics"]:
                assert len(tactic["matched_indicators"]) >= 1

    # Neutral message should return empty categories & tactics (no ungrounded results)
    clean_res = client.post(
        "/pattern-intelligence",
        json={"message": "Good morning, let us meet at 4 pm for coffee.", "language": "en"},
    )
    assert clean_res.status_code == 200
    clean_data = clean_res.json()
    assert clean_data["has_patterns"] is False
    assert clean_data["detected_categories"] == []
    assert clean_data["manipulation_tactics"] == []

    # Empty message rejected with 422
    assert client.post("/pattern-intelligence", json={"message": "   "}).status_code == 422


def _make_wav_bytes(duration_seconds: float = 1.0, sample_rate: int = 8000) -> bytes:
    buf = io.BytesIO()
    frame_count = max(0, int(duration_seconds * sample_rate))
    with wave.open(buf, "wb") as wav_file:
        wav_file.setnchannels(1)
        wav_file.setsampwidth(2)
        wav_file.setframerate(sample_rate)
        wav_file.writeframes(b"\x00\x00" * frame_count)
    return buf.getvalue()


def test_analyze_audio_validation_cleanup_and_detector_reuse():
    # Invalid format -> 400
    invalid_type = client.post(
        "/analyze-audio",
        files={"file": ("malware.exe", b"MZ\x90\x00" + b"0" * 20, "application/octet-stream")},
    )
    assert invalid_type.status_code == 400

    # Mislabeled or fake WAV bytes -> 400
    fake_wav = client.post(
        "/analyze-audio",
        files={"file": ("fake.wav", b"not-a-real-wav-file", "audio/wav")},
    )
    assert fake_wav.status_code == 400

    # Empty audio -> 400
    empty_audio = client.post(
        "/analyze-audio",
        files={"file": ("empty.wav", b"", "audio/wav")},
    )
    assert empty_audio.status_code == 400

    # Zero-duration WAV -> 400
    zero_wav = client.post(
        "/analyze-audio",
        files={"file": ("zero.wav", _make_wav_bytes(duration_seconds=0.0), "audio/wav")},
    )
    assert zero_wav.status_code == 400

    # Excessive duration (> 300s) -> 400
    too_long = client.post(
        "/analyze-audio",
        files={"file": ("long.wav", _make_wav_bytes(duration_seconds=301.0, sample_rate=100), "audio/wav")},
    )
    assert too_long.status_code == 400

    # Oversized audio (> 10 MB) -> 413
    oversized = client.post(
        "/analyze-audio",
        files={"file": ("huge.wav", b"0" * (MAX_AUDIO_BYTES + 1), "audio/wav")},
    )
    assert oversized.status_code == 413

    valid_wav = _make_wav_bytes(duration_seconds=1.5)
    observed_temp_paths: list[str] = []

    def _mock_fail(path: str, transcription_language: str = "auto"):
        observed_temp_paths.append(path)
        assert os.path.exists(path)
        raise AudioServiceError("Simulated local Whisper failure")

    # Transcription failure -> 503 AND temp file still deleted
    with patch("audio_analyzer.transcribe_audio_path", side_effect=_mock_fail):
        fail_res = client.post(
            "/analyze-audio",
            files={"file": ("call.wav", valid_wav, "audio/wav")},
        )
        assert fail_res.status_code == 503
        assert len(observed_temp_paths) == 1
        assert not os.path.exists(observed_temp_paths[0])

    observed_temp_paths.clear()

    def _mock_empty(path: str, transcription_language: str = "auto"):
        observed_temp_paths.append(path)
        return {
            "transcript": "",
            "detected_language": "en",
            "language_probability": 0.9,
            "duration_seconds": 1.5,
            "engine": "faster-whisper",
        }

    # Empty transcript handled safely without fake detector score
    with patch("audio_analyzer.transcribe_audio_path", side_effect=_mock_empty):
        empty_tx = client.post(
            "/analyze-audio",
            files={"file": ("silent.wav", valid_wav, "audio/wav")},
            data={"language": "en", "transcription_language": "auto"},
        )
        assert empty_tx.status_code == 200
        empty_data = empty_tx.json()
        assert empty_data["transcription_status"] == "empty"
        assert empty_data["transcript"] == ""
        assert empty_data["analysis"] is None
        assert not os.path.exists(observed_temp_paths[0])

    # Successful transcription in English, Hindi, and Telugu -> passes to existing detector.py
    samples_by_lang = {
        "en": ("Share OTP immediately or your account will be blocked today", "en"),
        "hi": ("तुरंत ओटीपी बताएं नहीं तो आपका खाता बंद हो जाएगा", "hi"),
        "te": ("వెంటనే ఓటీపీ చెప్పండి లేకపోతే మీ ఖాతా బ్లాక్ అవుతుంది", "te"),
    }

    for lang, (spoken_text, detected_lang) in samples_by_lang.items():
        observed_temp_paths.clear()

        def _mock_ok(path: str, transcription_language: str = "auto", text=spoken_text, dlang=detected_lang):
            observed_temp_paths.append(path)
            assert os.path.exists(path)
            return {
                "transcript": text,
                "detected_language": dlang,
                "language_probability": 0.96,
                "duration_seconds": 1.5,
                "engine": "faster-whisper",
            }

        with patch("audio_analyzer.transcribe_audio_path", side_effect=_mock_ok):
            ok_res = client.post(
                "/analyze-audio",
                files={"file": ("scam_voice.wav", valid_wav, "audio/wav")},
                data={"language": lang, "transcription_language": lang},
            )
            assert ok_res.status_code == 200
            body = ok_res.json()
            assert body["transcription_status"] == "completed"
            assert body["transcript"] == spoken_text
            assert body["detected_language"] == detected_lang
            assert body["analysis"] is not None
            assert body["analysis"]["risk_level"] == "HIGH"
            assert body["analysis"]["risk_score"] >= 60
            assert len(body["analysis"]["safety_steps"]) == 5
            assert body["analysis"]["pattern_report"]["has_patterns"] is True
            assert "cannot detect" in body["voice_authenticity_notice"].lower() or lang != "en"
            assert not os.path.exists(observed_temp_paths[0])


def test_analyze_audio_mpeg_and_mpg_validation_and_cleanup():
    # Real-world WhatsApp & MPEG byte signatures (including WhatsApp .mpeg files that
    # actually wrap OGG/Opus, MP4/M4A, ADTS AAC, MP3, or MPEG Program Streams)
    mpeg_id3_bytes = b"ID3\x03\x00\x00\x00\x00\x00\x00" + b"\xff\xfb\x90\x00" * 16
    mpeg_ps_bytes = b"\x00\x00\x01\xba\x44\x00\x04\x00\x04\x01\x01\x89\xc3\xf8" + b"\x00" * 32
    whatsapp_ogg_opus = b"OggS\x00\x02" + b"\x00" * 20 + b"OpusHead" + b"\x00" * 16
    whatsapp_m4a = b"\x00\x00\x00\x18ftypM4A \x00\x00\x00\x00isom" + b"\x00" * 16
    whatsapp_adts_aac = b"\xff\xf1\x50\x80\x02\x1f\xfc" + b"\x00" * 16

    # Invalid / non-audio bytes disguised with .mpeg extension -> 400
    invalid_mpeg = client.post(
        "/analyze-audio",
        files={"file": ("corrupt.mpeg", b"not-valid-mpeg-content", "audio/mpeg")},
    )
    assert invalid_mpeg.status_code == 400

    # Image bytes disguised with .mpeg extension -> 400
    png_as_mpeg = client.post(
        "/analyze-audio",
        files={"file": ("image.mpeg", _make_png_bytes(), "audio/mpeg")},
    )
    assert png_as_mpeg.status_code == 400

    # Oversized .mpeg (> 10 MB) -> 413
    oversized_mpeg = client.post(
        "/analyze-audio",
        files={"file": ("huge.mpeg", b"ID3" + b"0" * MAX_AUDIO_BYTES, "audio/mpeg")},
    )
    assert oversized_mpeg.status_code == 413

    # Content-based format detection ignores misleading .mpeg extensions and routes to true decoder suffix
    valid_cases = [
        ("voice.mpeg", mpeg_id3_bytes, "audio/mpeg", ".mp3"),
        ("stream.mpg", mpeg_ps_bytes, "video/mpeg", ".mpeg"),
        ("whatsapp_ogg.mpeg", whatsapp_ogg_opus, "audio/mpeg", ".ogg"),
        ("whatsapp_m4a.mpeg", whatsapp_m4a, "audio/mpeg", ".m4a"),
        ("whatsapp_aac.mpeg", whatsapp_adts_aac, "audio/mpeg", ".aac"),
        ("whatsapp_wav.mpeg", _make_wav_bytes(), "audio/mpeg", ".wav"),
        ("clip.opus", whatsapp_ogg_opus, "audio/opus", ".ogg"),
    ]
    for filename, payload_bytes, mime, expected_suffix in valid_cases:
        observed_paths: list[str] = []

        def _mock_mpeg_tx(path: str, transcription_language: str = "auto", suffix=expected_suffix):
            observed_paths.append(path)
            assert os.path.exists(path)
            assert path.endswith(suffix)
            return {
                "transcript": "Your bank KYC expired. Share OTP immediately.",
                "detected_language": "en",
                "language_probability": 0.94,
                "duration_seconds": 3.2,
                "engine": "faster-whisper",
            }

        with patch("audio_analyzer.transcribe_audio_path", side_effect=_mock_mpeg_tx):
            res = client.post(
                "/analyze-audio",
                files={"file": (filename, payload_bytes, mime)},
                data={"language": "en", "transcription_language": "en"},
            )
            assert res.status_code == 200
            data = res.json()
            assert data["transcription_status"] == "completed"
            assert data["analysis"]["risk_level"] == "HIGH"
            assert len(data["analysis"]["safety_steps"]) == 5
            assert len(observed_paths) == 1
            assert not os.path.exists(observed_paths[0])

    # Exception during MPEG decoding cleans temporary file cleanly -> 400
    failed_paths: list[str] = []
    from audio_analyzer import AudioValidationError

    def _mock_bad_mpeg_decode(path: str, transcription_language: str = "auto"):
        failed_paths.append(path)
        assert os.path.exists(path)
        raise AudioValidationError("Corrupt MPEG audio stream")

    with patch("audio_analyzer.transcribe_audio_path", side_effect=_mock_bad_mpeg_decode):
        err_res = client.post(
            "/analyze-audio",
            files={"file": ("bad_stream.mpeg", mpeg_ps_bytes, "audio/mpeg")},
        )
        assert err_res.status_code == 400
        assert len(failed_paths) == 1
        assert not os.path.exists(failed_paths[0])


def test_scoring_consistency_acronyms_variants_and_no_duplicate_inflation():
    # K.Y.C., K Y C, and KYC variants must produce identical scores
    kyc_variants = [
        "Your KYC has expired and your account has been suspended.",
        "Your K.Y.C. has expired and your account has been suspended.",
        "Your K Y C has expired, and your account has been suspended!",
    ]
    kyc_scores = []
    for msg in kyc_variants:
        res = client.post("/analyze", json={"message": msg, "language": "en"})
        assert res.status_code == 200
        data = res.json()
        kyc_scores.append(data["risk_score"])
        assert data["risk_level"] == "MEDIUM"
        cat_ids = {c["id"] for c in data["pattern_report"]["detected_categories"]}
        assert "fake_kyc_suspension" in cat_ids
    assert kyc_scores == [50, 50, 50]

    # Spoken KYC / block / hyphenated urgency variants match consistently (25 + 25 + 15 = 65)
    spoken_variants = [
        "Urgent! Update the K.Y.C. or your account is blocked within twenty-four hours.",
        "Urgent: update the KYC, your account has been blocked within 24 hours.",
        "URGENT - KYC is expired and account is blocked; act within twenty four hours.",
    ]
    for msg in spoken_variants:
        res = client.post("/analyze", json={"message": msg, "language": "en"})
        assert res.status_code == 200
        assert res.json()["risk_score"] == 65
        assert res.json()["risk_level"] == "HIGH"

    # O.T.P., O T P, and OTP + U.P.I. and UPI parity
    otp_variants = [
        "Please share OTP 482910",
        "Please share O.T.P. 482910",
        "Please share O T P, 482910.",
    ]
    for msg in otp_variants:
        res = client.post("/analyze", json={"message": msg, "language": "en"})
        assert res.status_code == 200
        assert res.json()["risk_score"] == 50  # OTP theft (35) + code rule (15)
        assert res.json()["risk_level"] == "MEDIUM"

    upi_dotted = client.post(
        "/analyze", json={"message": "U.P.I. payment required now", "language": "en"}
    )
    upi_plain = client.post(
        "/analyze", json={"message": "UPI payment required now", "language": "en"}
    )
    assert upi_dotted.json()["risk_score"] == upi_plain.json()["risk_score"] == 30

    # Genuine OTP theft + URL + urgency scores higher and preserves URL detection
    otp_with_url = client.post(
        "/analyze",
        json={
            "message": "Share O.T.P. 739201 immediately at https://fake-bank.example.com/kyc-update",
            "language": "en",
        },
    )
    assert otp_with_url.status_code == 200
    assert (
        otp_with_url.json()["risk_score"] == 100
    )  # 35 (OTP) + 25 (KYC from /kyc-update) + 15 (urgency) + 20 (URL) + 15 (code) = 110 -> capped at 100
    assert otp_with_url.json()["risk_level"] == "HIGH"

    # Duplicate phrases inside one category must NOT inflate score
    dup_threat = client.post(
        "/analyze",
        json={
            "message": (
                "Account is blocked. Account has been blocked. "
                "Account will be blocked. Account suspended. Account has been suspended."
            ),
            "language": "en",
        },
    )
    assert dup_threat.status_code == 200
    assert dup_threat.json()["risk_score"] == 25
    assert dup_threat.json()["risk_level"] == "LOW"

    dup_kyc = client.post(
        "/analyze",
        json={
            "message": (
                "Update your KYC. Update the KYC. KYC expired. "
                "KYC is expired. KYC has expired. Complete KYC."
            ),
            "language": "en",
        },
    )
    assert dup_kyc.status_code == 200
    assert dup_kyc.json()["risk_score"] == 25
    assert dup_kyc.json()["risk_level"] == "LOW"

    # Harmless messages mentioning U.P.I. / O.T.P. / twenty four hours stay LOW
    harmless_messages = [
        "Hello, I sent the U.P.I. receipt for lunch. Let us meet tomorrow.",
        "Always keep your O.T.P. private inside the official bank app.",
        "Let us review the notes in twenty four hours.",
    ]
    for msg in harmless_messages:
        res = client.post("/analyze", json={"message": msg, "language": "en"})
        assert res.status_code == 200
        assert res.json()["risk_level"] == "LOW"
        assert res.json()["risk_score"] < 30

    # Multilingual English, Hindi, and Telugu matching with punctuation
    multilingual_high = [
        ("en", "Urgent: update the K.Y.C. and share O.T.P. 482910 or account is blocked."),
        ("hi", "तुरंत केवाईसी अपडेट करें, नहीं तो खाता बंद हो जाएगा।"),
        ("te", "వెంటనే కేవైసీ అప్‌డేట్ చేయండి, లేకపోతే ఖాతా బ్లాక్ అవుతుంది."),
    ]
    for lang, msg in multilingual_high:
        res = client.post("/analyze", json={"message": msg, "language": lang})
        assert res.status_code == 200
        assert res.json()["risk_score"] >= 65
        assert res.json()["risk_level"] == "HIGH"


def test_text_and_audio_same_transcript_identical_score_and_whisper_config():
    transcript = (
        "Urgent! Your K.Y.C. has expired, account is blocked. "
        "Update the K Y C within twenty-four hours."
    )
    text_res = client.post(
        "/analyze", json={"message": transcript, "language": "en"}
    )
    assert text_res.status_code == 200
    text_body = text_res.json()

    valid_wav = _make_wav_bytes(duration_seconds=1.5, sample_rate=16000)
    with patch(
        "audio_analyzer.transcribe_audio_path",
        return_value={
            "transcript": transcript,
            "detected_language": "en",
            "language_probability": 0.95,
            "duration_seconds": 1.5,
            "engine": "faster-whisper",
        },
    ):
        audio_res = client.post(
            "/analyze-audio",
            files={"file": ("voice.wav", valid_wav, "audio/wav")},
            data={"language": "en", "transcription_language": "en"},
        )
    assert audio_res.status_code == 200
    audio_analysis = audio_res.json()["analysis"]
    assert audio_analysis["risk_score"] == text_body["risk_score"] == 65
    assert audio_analysis["risk_level"] == text_body["risk_level"] == "HIGH"
    assert audio_analysis["reasons"] == text_body["reasons"]

    # Verify Whisper transcription settings (beam_size=5, padded VAD, neutral prompt, WAV normalization)
    import tempfile
    from types import SimpleNamespace
    import audio_analyzer

    captured_calls: list[dict[str, object]] = []

    class _FakeWhisperModel:
        def transcribe(self, audio_path, **kwargs):
            captured_calls.append({"audio_path": audio_path, "exists": os.path.exists(audio_path), **kwargs})
            return (
                [SimpleNamespace(text="Your K.Y.C. is expired, account is blocked.")],
                SimpleNamespace(language="en", language_probability=0.92, duration=1.5),
            )

    with tempfile.NamedTemporaryFile(suffix=".wav", delete=False) as tmp_wav:
        tmp_wav.write(valid_wav)
        tmp_wav_path = tmp_wav.name

    try:
        with (
            patch.dict(os.environ, {"GROQ_API_KEY": "", "TRANSCRIPTION_PROVIDER": "auto"}),
            patch("audio_analyzer._get_whisper_model", return_value=_FakeWhisperModel()),
        ):
            tx = audio_analyzer.transcribe_audio_path(
                tmp_wav_path, transcription_language="auto"
            )
    finally:
        if os.path.exists(tmp_wav_path):
            os.unlink(tmp_wav_path)

    assert len(captured_calls) == 1
    call = captured_calls[0]
    assert call["exists"] is True
    assert str(call["audio_path"]).endswith(".wav")
    assert not os.path.exists(str(call["audio_path"]))  # normalized WAV cleaned up
    assert call["beam_size"] == 5
    assert call["vad_filter"] is True
    assert call["vad_parameters"] == audio_analyzer.DEFAULT_VAD_PARAMETERS
    assert call["condition_on_previous_text"] is False
    assert call["language"] is None
    prompt_lower = str(call["initial_prompt"]).lower()
    for term in ("kyc", "otp", "upi", "bank account"):
        assert term in prompt_lower
    assert tx["detected_language"] == "en"
    assert tx["transcript"] == "Your K.Y.C. is expired, account is blocked."


def test_emergency_help_options_distinct_and_multilingual():
    from emergency_assistant import VALID_HELP_NEEDS

    assert len(VALID_HELP_NEEDS) == 8

    for lang in ("en", "hi", "te"):
        step_signatures = set()
        titles = set()
        for need in VALID_HELP_NEEDS:
            res = client.post(
                "/emergency-help",
                json={"need": need, "language": lang},
            )
            assert res.status_code == 200
            data = res.json()
            assert data["need"] == need
            assert data["language"] == lang
            assert data["urgency_level"] in {"MEDIUM", "HIGH", "CRITICAL"}
            assert len(data["steps"]) >= 4
            assert data["urgent_banner"]
            assert data["safety_warning"]
            assert data["emergency_contacts"]["helpline"] == "1930"
            assert (
                data["emergency_contacts"]["portal_url"]
                == "https://cybercrime.gov.in/"
            )
            titles.add(data["title"])
            step_signatures.add(tuple(s["title"] for s in data["steps"]))

        # Every option must have unique title & step plan (no generic duplication)
        assert len(titles) == 8
        assert len(step_signatures) == 8

    # Verify option-specific actionable content in English
    card_res = client.post(
        "/emergency-help", json={"need": "block_card", "language": "en"}
    ).json()
    assert any("card" in step["title"].lower() for step in card_res["steps"])

    app_res = client.post(
        "/emergency-help", json={"need": "remove_suspicious_app", "language": "en"}
    ).json()
    joined_app = " ".join(s["title"].lower() for s in app_res["steps"])
    assert "internet" in joined_app
    assert "uninstall" in joined_app

    phone_res = client.post(
        "/emergency-help", json={"need": "secure_phone", "language": "en"}
    ).json()
    joined_phone = " ".join(s["title"].lower() for s in phone_res["steps"])
    assert "accessibility" in joined_phone
    assert "operating system" in joined_phone

    # Invalid help option -> 422
    assert (
        client.post(
            "/emergency-help", json={"need": "invalid_need", "language": "en"}
        ).status_code
        == 422
    )


def test_cors_allows_deployed_vercel_frontend_and_blocks_unknown_origins():
    vercel_origin = "https://scam-shield-ai-two-alpha.vercel.app"
    preview_origin = "https://scam-shield-ai-preview-123.vercel.app"
    blocked_origin = "https://untrusted-site.example.com"

    # Preflight OPTIONS for JSON /analyze
    preflight = client.options(
        "/analyze",
        headers={
            "Origin": vercel_origin,
            "Access-Control-Request-Method": "POST",
            "Access-Control-Request-Headers": "content-type",
        },
    )
    assert preflight.status_code == 200
    assert preflight.headers.get("access-control-allow-origin") == vercel_origin

    # Actual POST /analyze from deployed Vercel frontend
    post_res = client.post(
        "/analyze",
        headers={"Origin": vercel_origin},
        json={"message": "Share OTP immediately", "language": "en"},
    )
    assert post_res.status_code == 200
    assert post_res.headers.get("access-control-allow-origin") == vercel_origin

    # Actual POST /extract-text from deployed Vercel frontend (mocked OCR)
    png_bytes = _make_png_bytes()
    with (
        patch("ocr.pytesseract.get_languages", return_value=["eng"]),
        patch("ocr.pytesseract.image_to_string", return_value="Share OTP immediately"),
    ):
        ocr_res = client.post(
            "/extract-text",
            headers={"Origin": vercel_origin},
            files={"file": ("shot.png", png_bytes, "image/png")},
            data={"language": "en"},
        )
    assert ocr_res.status_code == 200
    assert ocr_res.headers.get("access-control-allow-origin") == vercel_origin

    # Vercel preview origin for this project is allowed
    preview_preflight = client.options(
        "/analyze",
        headers={
            "Origin": preview_origin,
            "Access-Control-Request-Method": "POST",
        },
    )
    assert preview_preflight.status_code == 200
    assert (
        preview_preflight.headers.get("access-control-allow-origin") == preview_origin
    )

    # Untrusted origin is rejected
    blocked_preflight = client.options(
        "/analyze",
        headers={
            "Origin": blocked_origin,
            "Access-Control-Request-Method": "POST",
        },
    )
    assert blocked_preflight.status_code == 400
    assert "access-control-allow-origin" not in blocked_preflight.headers

    # Unhandled 500 exceptions still carry CORS headers so browsers show server error, not Failed to fetch
    err_client = TestClient(main.app, raise_server_exceptions=False)
    with patch("main.analyze_message", side_effect=RuntimeError("boom")):
        err_res = err_client.post(
            "/analyze",
            headers={"Origin": vercel_origin},
            json={"message": "Share OTP immediately", "language": "en"},
        )
    assert err_res.status_code == 500
    assert err_res.headers.get("access-control-allow-origin") == vercel_origin
    assert err_res.json()["detail"] == "Internal server error while processing the request."


def test_cloud_groq_whisper_transcription_and_error_handling():
    from types import SimpleNamespace

    valid_wav = _make_wav_bytes(duration_seconds=1.5, sample_rate=16000)
    captured_requests: list[dict] = []

    def _mock_groq_ok(url, headers=None, files=None, data=None, timeout=None):
        captured_requests.append(
            {"url": url, "headers": headers, "files": files, "data": data}
        )
        return SimpleNamespace(
            status_code=200,
            json=lambda: {
                "text": "Urgent: your K.Y.C. has expired, share O.T.P. 482910.",
                "language": "english",
                "duration": 2.4,
            },
        )

    with (
        patch.dict(
            os.environ,
            {"GROQ_API_KEY": "test-groq-key", "TRANSCRIPTION_PROVIDER": "auto"},
        ),
        patch("audio_analyzer.httpx.post", side_effect=_mock_groq_ok),
    ):
        res = client.post(
            "/analyze-audio",
            files={"file": ("voice.wav", valid_wav, "audio/wav")},
            data={"language": "en", "transcription_language": "auto"},
        )

    assert res.status_code == 200
    body = res.json()
    assert body["transcription_status"] == "completed"
    assert body["detected_language"] == "en"
    assert body["duration_seconds"] == 2.4
    assert body["engine"].startswith("groq-")
    assert body["analysis"]["risk_score"] >= 60
    assert body["analysis"]["risk_level"] == "HIGH"
    assert len(captured_requests) == 1
    assert captured_requests[0]["headers"]["Authorization"] == "Bearer test-groq-key"

    # Excessively long audio reported by Groq (> 300s) -> 400
    with (
        patch.dict(os.environ, {"GROQ_API_KEY": "test-groq-key"}),
        patch(
            "audio_analyzer.httpx.post",
            return_value=SimpleNamespace(
                status_code=200,
                json=lambda: {"text": "Long audio", "language": "en", "duration": 350.0},
            ),
        ),
    ):
        long_res = client.post(
            "/analyze-audio",
            files={"file": ("voice.wav", valid_wav, "audio/wav")},
        )
    assert long_res.status_code == 400

    # Cloud API auth failure -> 503 without leaking secrets
    with (
        patch.dict(os.environ, {"GROQ_API_KEY": "secret-groq-key"}),
        patch(
            "audio_analyzer.httpx.post",
            return_value=SimpleNamespace(status_code=401, json=lambda: {}),
        ),
    ):
        auth_err = client.post(
            "/analyze-audio",
            files={"file": ("voice.wav", valid_wav, "audio/wav")},
        )
    assert auth_err.status_code == 503
    assert "secret-groq-key" not in auth_err.json()["detail"]

    # Missing key when TRANSCRIPTION_PROVIDER=groq -> 503
    with patch.dict(
        os.environ, {"GROQ_API_KEY": "", "TRANSCRIPTION_PROVIDER": "groq"}
    ):
        missing_key = client.post(
            "/analyze-audio",
            files={"file": ("voice.wav", valid_wav, "audio/wav")},
        )
    assert missing_key.status_code == 503


def test_cloud_ocr_space_compression_language_and_tesseract_not_found_error():
    from types import SimpleNamespace
    import pytesseract

    # 1. Missing local Tesseract must return 503 (NOT 400 corrupt image!)
    png_bytes = _make_png_bytes()
    with (
        patch.dict(os.environ, {"OCR_SPACE_API_KEY": "", "OCR_PROVIDER": "tesseract"}),
        patch("ocr.pytesseract.get_languages", return_value=["eng"]),
        patch(
            "ocr.pytesseract.image_to_string",
            side_effect=pytesseract.TesseractNotFoundError(),
        ),
    ):
        missing_tess = client.post(
            "/extract-text",
            files={"file": ("shot.png", png_bytes, "image/png")},
            data={"language": "en"},
        )
    assert missing_tess.status_code == 503

    # 2. OCR.space English extraction preserves exact response keys
    with (
        patch.dict(
            os.environ,
            {"OCR_SPACE_API_KEY": "test-ocr-key", "OCR_PROVIDER": "ocrspace"},
        ),
        patch(
            "ocr.httpx.post",
            return_value=SimpleNamespace(
                status_code=200,
                json=lambda: {
                    "IsErroredOnProcessing": False,
                    "ParsedResults": [{"ParsedText": "Share OTP immediately"}],
                },
            ),
        ),
    ):
        ok_res = client.post(
            "/extract-text",
            files={"file": ("shot.png", png_bytes, "image/png")},
            data={"language": "en"},
        )
    assert ok_res.status_code == 200
    assert ok_res.json() == {
        "extracted_text": "Share OTP immediately",
        "message": "Text extracted successfully",
        "ocr_language": "eng",
        "requested_language_supported": True,
    }

    # 3. Large PNG (> 950 KB, < 10 MB) is automatically compressed under OCR.space 1 MB cap
    import ocr as ocr_module

    noise = os.urandom(900 * 900 * 3)
    large_img = Image.frombytes("RGB", (900, 900), noise)
    large_buf = io.BytesIO()
    large_img.save(large_buf, format="PNG")
    large_png_bytes = large_buf.getvalue()
    assert len(large_png_bytes) > ocr_module._OCR_SPACE_MAX_PAYLOAD_BYTES

    uploaded_sizes: list[int] = []

    def _capture_ocr_upload(url, headers=None, files=None, data=None, timeout=None):
        uploaded_sizes.append(len(files["file"][1]))
        return SimpleNamespace(
            status_code=200,
            json=lambda: {
                "IsErroredOnProcessing": False,
                "ParsedResults": [{"ParsedText": "Compressed screenshot text"}],
            },
        )

    with (
        patch.dict(os.environ, {"OCR_SPACE_API_KEY": "test-ocr-key", "OCR_PROVIDER": "ocrspace"}),
        patch("ocr.httpx.post", side_effect=_capture_ocr_upload),
    ):
        comp_res = client.post(
            "/extract-text",
            files={"file": ("large.png", large_png_bytes, "image/png")},
            data={"language": "en"},
        )
    assert comp_res.status_code == 200
    assert comp_res.json()["extracted_text"] == "Compressed screenshot text"
    assert uploaded_sizes[0] <= ocr_module._OCR_SPACE_MAX_PAYLOAD_BYTES

    # 4. Hindi Engine 3 fallback to English Engine 2 when Engine 3 fails cleanly
    engine_calls: list[str] = []

    def _mock_engine3_fallback(url, headers=None, files=None, data=None, timeout=None):
        engine_calls.append(data["OCREngine"])
        if data["OCREngine"] == "3":
            return SimpleNamespace(
                status_code=200,
                json=lambda: {"IsErroredOnProcessing": True, "ErrorMessage": ["Engine 3 busy"]},
            )
        return SimpleNamespace(
            status_code=200,
            json=lambda: {
                "IsErroredOnProcessing": False,
                "ParsedResults": [{"ParsedText": "Fallback English OCR"}],
            },
        )

    with (
        patch.dict(os.environ, {"OCR_SPACE_API_KEY": "test-ocr-key", "OCR_PROVIDER": "ocrspace"}),
        patch("ocr.httpx.post", side_effect=_mock_engine3_fallback),
    ):
        hi_fb = client.post(
            "/extract-text",
            files={"file": ("shot.png", png_bytes, "image/png")},
            data={"language": "hi"},
        )
    assert hi_fb.status_code == 200
    assert engine_calls == ["3", "2"]
    assert hi_fb.json()["requested_language_supported"] is False
    assert hi_fb.json()["ocr_language"] == "eng"
