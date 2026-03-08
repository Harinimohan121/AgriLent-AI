"""
Onboarding Backend — AgriLend AI
Handles conversational form-filling, progress tracking, and field extraction
for the Frictionless Farmer Onboarding Assistant.
"""

import re
import json
import os
import time

# ── Onboarding steps definition ──────────────────────────────────────

ONBOARDING_STEPS = [
    {
        "id": "personal",
        "title_key": "onb_step_personal",
        "icon": "👤",
        "fields": ["name", "phone", "state", "district"],
    },
    {
        "id": "crop",
        "title_key": "onb_step_crop",
        "icon": "🌾",
        "fields": ["crop", "land_acres"],
    },
    {
        "id": "loan",
        "title_key": "onb_step_loan",
        "icon": "💰",
        "fields": ["loan_amount"],
    },
    {
        "id": "documents",
        "title_key": "onb_step_documents",
        "icon": "📄",
        "fields": ["aadhaar", "land_record", "bank_statement"],
    },
    {
        "id": "review",
        "title_key": "onb_step_review",
        "icon": "✅",
        "fields": [],
    },
]

DOCUMENT_CHECKLIST = [
    {"id": "aadhaar", "label_key": "onb_doc_aadhaar", "icon": "🪪", "required": True},
    {"id": "land_record", "label_key": "onb_doc_land", "icon": "🏞️", "required": True},
    {"id": "bank_statement", "label_key": "onb_doc_bank", "icon": "🏦", "required": True},
]

# ── State name normalization ─────────────────────────────────────────

STATE_NAMES = [
    "Andhra Pradesh", "Bihar", "Chhattisgarh", "Gujarat", "Haryana",
    "Himachal Pradesh", "Jharkhand", "Karnataka", "Kerala",
    "Madhya Pradesh", "Maharashtra", "Odisha", "Punjab",
    "Rajasthan", "Tamil Nadu", "Telangana", "Uttar Pradesh",
    "Uttarakhand", "West Bengal",
]

_STATE_ALIASES = {
    "up": "Uttar Pradesh", "uttar pradesh": "Uttar Pradesh",
    "mp": "Madhya Pradesh", "madhya pradesh": "Madhya Pradesh",
    "maharashtra": "Maharashtra", "mh": "Maharashtra",
    "punjab": "Punjab", "pb": "Punjab",
    "bihar": "Bihar", "br": "Bihar",
    "karnataka": "Karnataka", "ka": "Karnataka",
    "tamil nadu": "Tamil Nadu", "tn": "Tamil Nadu",
    "telangana": "Telangana", "ts": "Telangana",
    "rajasthan": "Rajasthan", "rj": "Rajasthan",
    "gujarat": "Gujarat", "gj": "Gujarat",
    "haryana": "Haryana", "hr": "Haryana",
    "west bengal": "West Bengal", "wb": "West Bengal",
    "andhra pradesh": "Andhra Pradesh", "ap": "Andhra Pradesh",
    "odisha": "Odisha", "od": "Odisha",
    "jharkhand": "Jharkhand", "jh": "Jharkhand",
    "chhattisgarh": "Chhattisgarh", "cg": "Chhattisgarh",
    "uttarakhand": "Uttarakhand", "uk": "Uttarakhand",
    "himachal pradesh": "Himachal Pradesh", "hp": "Himachal Pradesh",
    "kerala": "Kerala", "kl": "Kerala",
}

CROP_NAMES = {
    "wheat": "Wheat", "gehun": "Wheat", "godhuma": "Wheat", "godhumalu": "Wheat",
    "rice": "Rice", "dhan": "Rice", "chawal": "Rice", "arisi": "Rice",
    "nel": "Rice", "biyyam": "Rice", "vari": "Rice",
    "maize": "Maize", "makka": "Maize", "makka cholam": "Maize", "mokkajonna": "Maize",
    "cotton": "Cotton", "kapas": "Cotton", "paruthi": "Cotton", "patti": "Cotton",
    "sugarcane": "Sugarcane", "ganna": "Sugarcane", "karumbu": "Sugarcane", "cheraku": "Sugarcane",
    "soybean": "Soybean", "soya": "Soybean",
    "groundnut": "Groundnut", "moongfali": "Groundnut",
    "mustard": "Mustard", "sarson": "Mustard",
    "barley": "Barley", "jau": "Barley",
    "potato": "Potato", "aloo": "Potato",
    "onion": "Onion", "pyaz": "Onion",
    "tomato": "Tomato", "tamatar": "Tomato",
    "jowar": "Jowar", "bajra": "Bajra",
    "coffee": "Coffee", "tea": "Tea",
}


def normalize_state(text: str) -> str:
    """Try to match a state name from free text."""
    text_lower = text.lower().strip()
    # Direct alias match
    if text_lower in _STATE_ALIASES:
        return _STATE_ALIASES[text_lower]
    # Substring match
    for alias, state in _STATE_ALIASES.items():
        if alias in text_lower:
            return state
    return ""


def normalize_crop(text: str) -> str:
    """Try to match a crop name from free text."""
    text_lower = text.lower().strip()
    for alias, crop in CROP_NAMES.items():
        if alias in text_lower:
            return crop
    return ""


def extract_phone(text: str) -> str:
    """Extract a 10-digit Indian phone number from text."""
    match = re.search(r'(?:\+91[\s-]?)?([6-9]\d{9})\b', text.replace(" ", ""))
    return match.group(1) if match else ""


def extract_number(text: str) -> float:
    """Extract a numeric value (supports lakh/thousand notation)."""
    text_lower = text.lower().replace(",", "")
    # Handle "X lakh" notation
    match = re.search(r'(\d+(?:\.\d+)?)\s*(?:lakh|lac|laksha|latcham)', text_lower)
    if match:
        return float(match.group(1)) * 100000
    # Handle "X thousand / hazaar" notation
    match = re.search(r'(\d+(?:\.\d+)?)\s*(?:thousand|hazaar|hazar|aayiram|veyyi)', text_lower)
    if match:
        return float(match.group(1)) * 1000
    # Plain number
    match = re.search(r'(\d+(?:\.\d+)?)', text_lower)
    return float(match.group(1)) if match else 0.0


def extract_name(text: str) -> str:
    """Extract a name from text like 'my name is X' or 'I am X'."""
    patterns = [
        r"(?:my name is|i am|i'm|naam hai|mera naam|na peru|en peyar)\s+([\w]+(?:\s+[\w]+)?)",
        r"(?:name|naam|peru|peyar)\s*[:\-]\s*([\w]+(?:\s+[\w]+)?)",
    ]
    # Stop words that indicate the name part has ended
    stop_words = {"phone", "mobile", "from", "state", "district", "crop", "loan",
                  "land", "acre", "acres", "rs", "rupee", "number",
                  "hai", "he", "hoon", "hun", "se", "ka", "ki", "ke"}
    for pat in patterns:
        match = re.search(pat, text.lower().strip())
        if match:
            raw = match.group(1).strip().rstrip(".!,")
            # Trim at stop words
            words = raw.split()
            name_words = []
            for w in words:
                if w.lower().rstrip(",.:;") in stop_words:
                    break
                # Skip if it looks like a number
                if re.match(r'^\d+$', w):
                    break
                name_words.append(w)
            if name_words:
                return " ".join(w.capitalize() for w in name_words)
    return ""


def extract_fields_from_text(text: str) -> dict:
    """
    Extract all recognizable onboarding fields from free-text input.
    Returns dict of field_name -> extracted_value.
    """
    extracted = {}

    name = extract_name(text)
    if name:
        extracted["name"] = name

    phone = extract_phone(text)
    if phone:
        extracted["phone"] = phone

    state = normalize_state(text)
    if state:
        extracted["state"] = state

    crop = normalize_crop(text)
    if crop:
        extracted["crop"] = crop

    # Land acres
    land_match = re.search(
        r'(\d+(?:\.\d+)?)\s*(?:acre|acres|ekad|bigha)', text.lower()
    )
    if land_match:
        extracted["land_acres"] = float(land_match.group(1))

    # Loan amount
    loan_match = re.search(
        r'(?:loan|karz|rin|kadan|aappu)\s*(?:of|amount|ka)?\s*(?:rs\.?|₹)?\s*(\d[\d,]*(?:\.\d+)?)\s*(?:lakh|lac|laksha|latcham|thousand|hazaar|aayiram|veyyi)?',
        text.lower()
    )
    if loan_match:
        extracted["loan_amount"] = extract_number(loan_match.group(0))
    elif "loan" in text.lower() or "karz" in text.lower() or "kadan" in text.lower():
        amount = extract_number(text)
        if amount >= 10000:
            extracted["loan_amount"] = amount

    return extracted


def get_onboarding_progress(form_data: dict, uploaded_docs: list) -> dict:
    """
    Calculate onboarding progress.
    Returns {step_id: {complete: bool, filled_fields: [...], missing_fields: [...]}}
    """
    progress = {}

    for step in ONBOARDING_STEPS:
        if step["id"] == "review":
            all_done = all(
                progress.get(s["id"], {}).get("complete", False)
                for s in ONBOARDING_STEPS if s["id"] != "review"
            )
            progress["review"] = {"complete": all_done, "filled_fields": [], "missing_fields": []}
            continue

        filled = []
        missing = []
        for field in step["fields"]:
            if step["id"] == "documents":
                if field in uploaded_docs:
                    filled.append(field)
                else:
                    missing.append(field)
            else:
                val = form_data.get(field)
                if val and str(val).strip():
                    filled.append(field)
                else:
                    missing.append(field)

        progress[step["id"]] = {
            "complete": len(missing) == 0,
            "filled_fields": filled,
            "missing_fields": missing,
        }

    return progress


def get_overall_progress(form_data: dict, uploaded_docs: list) -> float:
    """Return overall progress as a float 0.0 – 1.0."""
    total_fields = 0
    filled_fields = 0

    for step in ONBOARDING_STEPS:
        if step["id"] == "review":
            continue
        for field in step["fields"]:
            total_fields += 1
            if step["id"] == "documents":
                if field in uploaded_docs:
                    filled_fields += 1
            else:
                val = form_data.get(field)
                if val and str(val).strip():
                    filled_fields += 1

    return filled_fields / total_fields if total_fields > 0 else 0.0


# ── Conversational prompts per step ──────────────────────────────────

STEP_PROMPTS = {
    "personal": {
        "en": "Let's start with your basic details. Please tell me your **full name**, **phone number**, **state**, and **district**.\n\nYou can type naturally, like: *\"My name is Ramesh Kumar, phone 9876543210, from Kanpur, Uttar Pradesh\"*",
        "hi": "चलिए आपकी बुनियादी जानकारी से शुरू करते हैं। कृपया अपना **पूरा नाम**, **फोन नंबर**, **राज्य** और **जिला** बताएं।\n\nआप सामान्य रूप से लिख सकते हैं, जैसे: *\"मेरा नाम रमेश कुमार है, फोन 9876543210, कानपुर उत्तर प्रदेश से\"*",
        "ta": "உங்கள் அடிப்படை விவரங்களிலிருந்து ஆரம்பிக்கலாம். உங்கள் **முழு பெயர்**, **தொலைபேசி எண்**, **மாநிலம்** மற்றும் **மாவட்டம்** சொல்லுங்கள்.\n\nநீங்கள் இயல்பாக எழுதலாம்: *\"என் பெயர் ரமேஷ் குமார், போன் 9876543210, கோயம்புத்தூர், தமிழ்நாடு\"*",
        "te": "మీ ప్రాథమిక వివరాలతో ప్రారంభిద్దాం. దయచేసి మీ **పూర్తి పేరు**, **ఫోన్ నంబర్**, **రాష్ట్రం** మరియు **జిల్లా** చెప్పండి.\n\nమీరు సహజంగా టైప్ చేయవచ్చు: *\"నా పేరు రమేష్ కుమార్, ఫోన్ 9876543210, హైదరాబాద్, తెలంగాణ\"*",
    },
    "crop": {
        "en": "Now tell me about your farming. What **crop** do you grow and how much **land** (in acres) do you have?",
        "hi": "अब अपनी खेती के बारे में बताएं। आप कौन सी **फसल** उगाते हैं और कितनी **जमीन** (एकड़ में) है?",
        "ta": "இப்போது உங்கள் விவசாயத்தைப் பற்றி சொல்லுங்கள்.  என்ன **பயிர்** பயிரிடுகிறீர்கள், எவ்வளவு **நிலம்** (ஏக்கரில்) உள்ளது?",
        "te": "ఇప్పుడు మీ వ్యవసాయం గురించి చెప్పండి. మీరు ఏ **పంట** పండిస్తారు మరియు ఎంత **భూమి** (ఎకరాల్లో) ఉంది?",
    },
    "loan": {
        "en": "How much **loan amount** (in ₹) do you need? You can say something like *\"I need 2 lakh\"* or *\"loan of ₹150000\"*.",
        "hi": "आपको कितनी **ऋण राशि** (₹ में) चाहिए? आप कुछ ऐसे कह सकते हैं *\"मुझे 2 लाख चाहिए\"* या *\"1,50,000 का कर्ज\"*।",
        "ta": "உங்களுக்கு எவ்வளவு **கடன் தொகை** (₹) தேவை? *\"எனக்கு 2 லட்சம் வேண்டும்\"* என்று சொல்லலாம்.",
        "te": "మీకు ఎంత **అప్పు మొత్తం** (₹లో) కావాలి? *\"నాకు 2 లక్షలు కావాలి\"* అని చెప్పవచ్చు.",
    },
    "documents": {
        "en": "Now let's handle your documents. Please upload the following:\n- 🪪 **Aadhaar Card**\n- 🏞️ **Land Record**\n- 🏦 **Bank Statement**\n\nUse the upload buttons below.",
        "hi": "अब अपने दस्तावेज़ अपलोड करें:\n- 🪪 **आधार कार्ड**\n- 🏞️ **भूमि रिकॉर्ड**\n- 🏦 **बैंक स्टेटमेंट**\n\nनीचे दिए गए बटन का उपयोग करें।",
        "ta": "இப்போது உங்கள் ஆவணங்களை பதிவேற்றுங்கள்:\n- 🪪 **ஆதார் அட்டை**\n- 🏞️ **நிலப் பதிவு**\n- 🏦 **வங்கி அறிக்கை**\n\nகீழே உள்ள பொத்தான்களைப் பயன்படுத்தவும்.",
        "te": "ఇప్పుడు మీ పత్రాలను అప్‌లోడ్ చేయండి:\n- 🪪 **ఆధార్ కార్డ్**\n- 🏞️ **భూమి రికార్డ్**\n- 🏦 **బ్యాంక్ స్టేట్‌మెంట్**\n\nదిగువ బటన్లను ఉపయోగించండి.",
    },
    "review": {
        "en": "🎉 All details are filled! Please review your information below and submit your application.",
        "hi": "🎉 सभी विवरण भर दिए गए हैं! कृपया नीचे अपनी जानकारी की समीक्षा करें और आवेदन जमा करें।",
        "ta": "🎉 அனைத்து விவரங்களும் நிரப்பப்பட்டன! கீழே உங்கள் தகவலை மதிப்பாய்வு செய்து விண்ணப்பத்தை சமர்ப்பிக்கவும்.",
        "te": "🎉 అన్ని వివరాలు నింపబడ్డాయి! దయచేసి దిగువన మీ సమాచారాన్ని సమీక్షించి దరఖాస్తు సమర్పించండి.",
    },
}

FIELD_CONFIRMATION = {
    "name": {"en": "Name: **{val}**", "hi": "नाम: **{val}**", "ta": "பெயர்: **{val}**", "te": "పేరు: **{val}**"},
    "phone": {"en": "Phone: **{val}**", "hi": "फ़ोन: **{val}**", "ta": "தொலைபேசி: **{val}**", "te": "ఫోన్: **{val}**"},
    "state": {"en": "State: **{val}**", "hi": "राज्य: **{val}**", "ta": "மாநிலம்: **{val}**", "te": "రాష్ట్రం: **{val}**"},
    "district": {"en": "District: **{val}**", "hi": "ज़िला: **{val}**", "ta": "மாவட்டம்: **{val}**", "te": "జిల్లా: **{val}**"},
    "crop": {"en": "Crop: **{val}**", "hi": "फ़सल: **{val}**", "ta": "பயிர்: **{val}**", "te": "పంట: **{val}**"},
    "land_acres": {"en": "Land: **{val} acres**", "hi": "ज़मीन: **{val} एकड़**", "ta": "நிலம்: **{val} ஏக்கர்**", "te": "భూమి: **{val} ఎకరాలు**"},
    "loan_amount": {"en": "Loan: **₹{val:,.0f}**", "hi": "ऋण: **₹{val:,.0f}**", "ta": "கடன்: **₹{val:,.0f}**", "te": "అప్పు: **₹{val:,.0f}**"},
}


def get_step_prompt(step_id: str, lang: str) -> str:
    """Get the conversational prompt for a step in the given language."""
    prompts = STEP_PROMPTS.get(step_id, {})
    return prompts.get(lang, prompts.get("en", ""))


def format_field_confirmation(field: str, value, lang: str) -> str:
    """Format a field confirmation message."""
    templates = FIELD_CONFIRMATION.get(field, {})
    template = templates.get(lang, templates.get("en", f"{field}: **{{val}}**"))
    try:
        return template.format(val=value)
    except (ValueError, KeyError):
        return f"{field}: **{value}**"


def get_current_step(form_data: dict, uploaded_docs: list) -> str:
    """Determine which step the user should be on based on filled data."""
    progress = get_onboarding_progress(form_data, uploaded_docs)
    for step in ONBOARDING_STEPS:
        if not progress[step["id"]]["complete"]:
            return step["id"]
    return "review"
