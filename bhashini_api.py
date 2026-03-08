"""
Bhashini API Integration — AgriLend AI
Simulated Bhashini (https://bhashini.gov.in) APIs for:
  - Text translation (NMT)
  - Speech-to-Text (ASR)
  - Text-to-Speech (TTS)

In production, replace the simulated functions with actual Bhashini
ULCA pipeline calls using your Bhashini API key and pipeline IDs.
"""

import re

# ── Language code mapping (BCP-47 used by Bhashini) ──────────────────

BHASHINI_LANG_MAP = {
    "en": "en",
    "hi": "hi",
    "ta": "ta",
    "te": "te",
    "kn": "kn",
    "mr": "mr",
    "bn": "bn",
}

# ── Simulated phrase dictionaries for common onboarding phrases ──────

_HINDI_TO_EN = {
    "mera naam": "my name is",
    "naam": "name",
    "gaon": "village",
    "zila": "district",
    "rajya": "state",
    "fasal": "crop",
    "gehun": "wheat",
    "dhan": "rice",
    "chawal": "rice",
    "makka": "maize",
    "kapas": "cotton",
    "ganna": "sugarcane",
    "zameen": "land",
    "acre": "acres",
    "ekad": "acres",
    "karz": "loan",
    "rin": "loan",
    "barish": "rainfall",
    "phone": "phone",
    "mobile": "phone",
    "aadhaar": "aadhaar",
    "bank": "bank",
    "khata": "account",
    "uttar pradesh": "uttar pradesh",
    "maharashtra": "maharashtra",
    "punjab": "punjab",
    "bihar": "bihar",
    "karnataka": "karnataka",
    "tamil nadu": "tamil nadu",
    "telangana": "telangana",
    "rajasthan": "rajasthan",
    "madhya pradesh": "madhya pradesh",
    "gujarat": "gujarat",
    "haan": "yes",
    "nahi": "no",
    "ji": "yes",
    "theek hai": "ok",
    "aage": "next",
    "madad": "help",
    "kaise": "how",
    "kitna": "how much",
    "lakh": "lakh",
    "hazaar": "thousand",
    "saal": "year",
}

_TAMIL_TO_EN = {
    "en peyar": "my name is",
    "peyar": "name",
    "gramam": "village",
    "mavattam": "district",
    "maanilam": "state",
    "payir": "crop",
    "kodumai": "wheat",
    "arisi": "rice",
    "nel": "rice",
    "makka cholam": "maize",
    "paruthi": "cotton",
    "karumbu": "sugarcane",
    "nilam": "land",
    "thoguthy": "district",
    "kadan": "loan",
    "mazhai": "rainfall",
    "aam": "yes",
    "illai": "no",
    "sari": "ok",
    "agudhu": "ok",
    "aduthu": "next",
    "udhavi": "help",
    "eppadi": "how",
    "evvalavu": "how much",
    "latcham": "lakh",
    "aayiram": "thousand",
}

_TELUGU_TO_EN = {
    "na peru": "my name is",
    "peru": "name",
    "palli": "village",
    "jilla": "district",
    "rashtram": "state",
    "panta": "crop",
    "godhumalu": "wheat",
    "biyyam": "rice",
    "vari": "rice",
    "mokkajonna": "maize",
    "patti": "cotton",
    "cheraku": "sugarcane",
    "bhumi": "land",
    "aappu": "loan",
    "varsham": "rainfall",
    "avunu": "yes",
    "ledu": "no",
    "sarle": "ok",
    "tarvata": "next",
    "sahayam": "help",
    "ela": "how",
    "entha": "how much",
    "laksha": "lakh",
    "veyyi": "thousand",
}

_LANG_DICTS = {
    "hi": _HINDI_TO_EN,
    "ta": _TAMIL_TO_EN,
    "te": _TELUGU_TO_EN,
}


def translate_to_english(text: str, source_lang: str) -> str:
    """
    Translate text from source language to English.
    Uses simulated dictionary-based translation.
    In production, call Bhashini NMT pipeline.
    """
    if source_lang == "en":
        return text

    result = text.lower()
    phrase_dict = _LANG_DICTS.get(source_lang, {})

    # Sort by phrase length desc so longer phrases are matched first
    for phrase, english in sorted(phrase_dict.items(), key=lambda x: -len(x[0])):
        result = result.replace(phrase, english)

    return result


def translate_from_english(text: str, target_lang: str) -> str:
    """
    Translate text from English to target language.
    In production, call Bhashini NMT pipeline.
    Returns original text for simulation (UI translations handle display).
    """
    if target_lang == "en":
        return text
    # In production, this calls Bhashini NMT API
    return text


def speech_to_text(audio_bytes: bytes, source_lang: str) -> str:
    """
    Convert speech audio to text.
    Uses Google Speech Recognition as a working fallback.
    In production, replace with Bhashini ASR pipeline for better
    vernacular accuracy.

    Args:
        audio_bytes: Raw audio bytes (WAV format from st.audio_input)
        source_lang: BCP-47 language code (e.g. 'hi', 'ta', 'te', 'en')
    Returns:
        Transcribed text string, or empty string on failure.
    """
    import io
    try:
        import speech_recognition as sr
    except ImportError:
        return ""

    # Map our lang codes to Google's BCP-47 codes
    google_lang_map = {
        "en": "en-IN",
        "hi": "hi-IN",
        "ta": "ta-IN",
        "te": "te-IN",
        "kn": "kn-IN",
        "mr": "mr-IN",
        "bn": "bn-IN",
    }
    lang_code = google_lang_map.get(source_lang, "en-IN")

    recognizer = sr.Recognizer()
    try:
        audio_file = io.BytesIO(audio_bytes)
        with sr.AudioFile(audio_file) as source:
            audio_data = recognizer.record(source)
        text = recognizer.recognize_google(audio_data, language=lang_code)
        return text
    except (sr.UnknownValueError, sr.RequestError):
        return ""


def text_to_speech(text: str, target_lang: str) -> bytes:
    """
    Convert text to speech audio using Bhashini TTS.
    Simulated — returns empty bytes.
    In production, call Bhashini TTS pipeline.
    """
    # In production:
    # 1. Call Bhashini pipeline config API to get TTS serviceId
    # 2. POST text to the TTS inference endpoint
    # 3. Return the audio bytes (WAV format)
    return b""


def detect_language(text: str) -> str:
    """
    Detect the language of the input text.
    Simple heuristic based on Unicode character ranges.
    """
    # Devanagari (Hindi)
    if re.search(r'[\u0900-\u097F]', text):
        return "hi"
    # Tamil
    if re.search(r'[\u0B80-\u0BFF]', text):
        return "ta"
    # Telugu
    if re.search(r'[\u0C00-\u0C7F]', text):
        return "te"
    # Kannada
    if re.search(r'[\u0C80-\u0CFF]', text):
        return "kn"
    # Bengali
    if re.search(r'[\u0980-\u09FF]', text):
        return "bn"

    # Check if text contains known vernacular words (romanized)
    text_lower = text.lower()
    hi_score = sum(1 for w in _HINDI_TO_EN if w in text_lower)
    ta_score = sum(1 for w in _TAMIL_TO_EN if w in text_lower)
    te_score = sum(1 for w in _TELUGU_TO_EN if w in text_lower)

    max_score = max(hi_score, ta_score, te_score)
    if max_score > 0:
        if hi_score == max_score:
            return "hi"
        if ta_score == max_score:
            return "ta"
        if te_score == max_score:
            return "te"

    return "en"
