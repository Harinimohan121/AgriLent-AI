"""
Frictionless Farmer Onboarding Assistant — AgriLend AI
A multilingual conversational assistant that guides farmers through the
loan onboarding process end-to-end with:
  - Vernacular text input (Hindi, Tamil, Telugu, English)
  - Auto-form filling from natural language
  - Document checklist with upload & verification
  - Step-by-step progress tracking
  - Bhashini API integration for language detection & translation
"""

import hashlib
import time
import streamlit as st

from translations import t, get_lang, LANGUAGES
from bhashini_api import detect_language, translate_to_english, speech_to_text
from onboarding_backend import (
    ONBOARDING_STEPS,
    DOCUMENT_CHECKLIST,
    extract_fields_from_text,
    get_onboarding_progress,
    get_overall_progress,
    get_step_prompt,
    format_field_confirmation,
    get_current_step,
)
from loan_backend import submit_application
from document_processing import REQUIRED_DOCUMENTS


# ── Session state keys ───────────────────────────────────────────────

_PREFIX = "onb_"


def _key(name):
    return f"{_PREFIX}{name}"


def _init_onboarding_state():
    """Initialize all onboarding session state."""
    defaults = {
        _key("form_data"): {},
        _key("uploaded_docs"): [],
        _key("chat_history"): [],
        _key("current_step"): "personal",
        _key("submitted"): False,
        _key("ref_id"): "",
    }
    for k, v in defaults.items():
        if k not in st.session_state:
            st.session_state[k] = v


def _reset_onboarding():
    """Clear onboarding state for a fresh start."""
    for k in list(st.session_state.keys()):
        if k.startswith(_PREFIX):
            del st.session_state[k]
    _init_onboarding_state()


# ── Main render function ─────────────────────────────────────────────

def render_onboarding_page():
    """Render the Frictionless Farmer Onboarding Assistant."""
    _init_onboarding_state()
    user = st.session_state.user_info
    lang = get_lang()

    # Auto-fill from user profile on first load
    form_data = st.session_state[_key("form_data")]
    if not form_data:
        form_data["name"] = user.get("name", "")
        form_data["phone"] = user.get("phone", "")
        form_data["state"] = user.get("state", "")
        form_data["district"] = user.get("district", "")
        st.session_state[_key("form_data")] = form_data

    # ── Header Banner ──
    st.markdown(f"""
    <div style="background: linear-gradient(135deg, #0d47a1 0%, #1565c0 50%, #1976d2 100%); color: white;
        padding: 22px 28px; border-radius: 14px; margin-bottom: 20px;
        box-shadow: 0 4px 20px rgba(13,71,161,0.2); position: relative; overflow: hidden;">
        <div style="position:absolute; top:-30px; right:-30px; width:120px; height:120px;
            background:rgba(255,255,255,0.06); border-radius:50%;"></div>
        <div style="position:absolute; bottom:-20px; left:60%; width:80px; height:80px;
            background:rgba(255,255,255,0.04); border-radius:50%;"></div>
        <h3 style="margin:0; color:white; font-family:'Inter',sans-serif; font-weight:800;
            font-size:1.25rem; letter-spacing:-0.02em;">{t('onb_title')}</h3>
        <p style="margin:6px 0 0; opacity:0.85; font-family:'Inter',sans-serif;
            font-size:0.88rem;">{t('onb_desc')}</p>
    </div>
    """, unsafe_allow_html=True)

    # Check if already submitted
    if st.session_state[_key("submitted")]:
        _render_success(lang)
        return

    # ── Layout: Left = Chat + Form | Right = Progress & Checklist ──
    col_main, col_side = st.columns([3, 1])

    with col_side:
        _render_progress_sidebar(lang)

    with col_main:
        _render_chat_interface(user, lang)
        st.divider()
        _render_step_form(user, lang)


# ── Progress sidebar ─────────────────────────────────────────────────

def _render_progress_sidebar(lang: str):
    """Show step-by-step progress and document checklist."""
    form_data = st.session_state[_key("form_data")]
    uploaded_docs = st.session_state[_key("uploaded_docs")]
    progress = get_onboarding_progress(form_data, uploaded_docs)
    overall = get_overall_progress(form_data, uploaded_docs)

    # Overall progress
    st.markdown(f"#### {t('onb_progress')}")
    st.progress(overall, text=f"{int(overall * 100)}%")

    st.markdown("---")

    # Step list
    for step in ONBOARDING_STEPS:
        step_prog = progress[step["id"]]
        current = st.session_state[_key("current_step")]
        is_current = step["id"] == current
        is_complete = step_prog["complete"]

        if is_complete:
            icon = "✅"
            color = "#2e7d32"
        elif is_current:
            icon = "▶️"
            color = "#1565c0"
        else:
            icon = "⬜"
            color = "#94a3b8"

        step_title = t(step["title_key"])
        st.markdown(
            f'<div style="padding:6px 0; color:{color}; font-family:\'Inter\',sans-serif; '
            f'font-size:0.85rem; font-weight:{"700" if is_current else "500"};">'
            f'{icon} {step["icon"]} {step_title}</div>',
            unsafe_allow_html=True,
        )

    st.markdown("---")

    # Document checklist
    st.markdown(f"#### {t('onb_checklist')}")
    for doc in DOCUMENT_CHECKLIST:
        doc_label = t(doc["label_key"])
        if doc["id"] in uploaded_docs:
            st.markdown(t("onb_doc_verified", doc=f"{doc['icon']} {doc_label}"))
        else:
            st.markdown(t("onb_doc_pending", doc=f"{doc['icon']} {doc_label}"))


# ── Chat interface ───────────────────────────────────────────────────

def _render_chat_interface(user: dict, lang: str):
    """Render the conversational input area."""
    chat_history = st.session_state[_key("chat_history")]

    # Show welcome message if no history
    if not chat_history:
        welcome = t("onb_welcome")
        _add_bot_message(welcome)
        # Show auto-fill notification
        form_data = st.session_state[_key("form_data")]
        auto_fields = [k for k, v in form_data.items() if v]
        if auto_fields:
            auto_msg = t("onb_auto_filled") + "\n"
            for f in auto_fields:
                auto_msg += f"\n- {format_field_confirmation(f, form_data[f], lang)}"
            _add_bot_message(auto_msg)
        # Show first step prompt
        current = get_current_step(form_data, st.session_state[_key("uploaded_docs")])
        st.session_state[_key("current_step")] = current
        prompt = get_step_prompt(current, lang)
        if prompt:
            _add_bot_message(prompt)

    # Render chat messages
    chat_container = st.container(height=380)
    with chat_container:
        for msg in st.session_state[_key("chat_history")]:
            if msg["role"] == "bot":
                st.markdown(f"🤖 **Assistant:**\n\n{msg['content']}")
            else:
                st.markdown(f"🧑‍🌾 **You:** {msg['content']}")

    # Voice input — real-time microphone recording
    with st.expander(t("onb_voice_btn"), expanded=False):
        st.caption(t("onb_voice_info"))

        voice_lang_options = {"en": "English", "hi": "Hindi", "ta": "Tamil", "te": "Telugu"}
        voice_lang = st.selectbox(
            "🗣️ Speak in",
            options=list(voice_lang_options.keys()),
            format_func=lambda x: voice_lang_options[x],
            index=list(voice_lang_options.keys()).index(lang) if lang in voice_lang_options else 0,
            key=_key("voice_lang"),
        )

        audio_data = st.audio_input(t("onb_voice_btn"), key=_key("mic_input"))
        if audio_data is not None:
            audio_bytes = audio_data.read()
            if audio_bytes and len(audio_bytes) > 0:
                with st.spinner("🔄 Transcribing..."):
                    transcribed = speech_to_text(audio_bytes, voice_lang)
                if transcribed:
                    st.success(f"🗣️ \"{transcribed}\"")
                    _process_user_input(transcribed.strip(), user, lang)
                    st.rerun()
                else:
                    st.warning("Could not transcribe audio. Please try again or type your response.")

    # Text input
    col_input, col_send = st.columns([5, 1])
    with col_input:
        user_input = st.text_input(
            "Message",
            key=_key("chat_input"),
            placeholder=t("onb_chat_placeholder"),
            label_visibility="collapsed",
        )
    with col_send:
        send_clicked = st.button("➤", key=_key("send_btn"), type="primary", use_container_width=True)

    if send_clicked and user_input and user_input.strip():
        _process_user_input(user_input.strip(), user, lang)
        st.rerun()


def _process_user_input(text: str, user: dict, lang: str):
    """Process user's conversational input and extract fields."""
    _add_user_message(text)

    # Detect language
    detected = detect_language(text)
    lang_name = LANGUAGES.get(detected, LANGUAGES.get(lang, "English"))

    # Translate to English for processing if needed
    if detected != "en":
        english_text = translate_to_english(text, detected)
        _add_bot_message(t("onb_language_detected", lang=lang_name))
    else:
        english_text = text

    # Extract fields from both original and translated text
    extracted = extract_fields_from_text(text)
    if detected != "en":
        extracted_en = extract_fields_from_text(english_text)
        # Merge (original text extraction takes priority for names)
        for k, v in extracted_en.items():
            if k not in extracted:
                extracted[k] = v

    form_data = st.session_state[_key("form_data")]
    uploaded_docs = st.session_state[_key("uploaded_docs")]

    if extracted:
        # Update form data
        for k, v in extracted.items():
            form_data[k] = v
        st.session_state[_key("form_data")] = form_data

        # Confirmation message
        confirm_msg = t("onb_extracted") + "\n"
        for k, v in extracted.items():
            confirm_msg += f"\n- {format_field_confirmation(k, v, lang)}"
        _add_bot_message(confirm_msg)

        # Check if current step is now complete
        current = st.session_state[_key("current_step")]
        progress = get_onboarding_progress(form_data, uploaded_docs)
        if progress[current]["complete"]:
            _add_bot_message(t("onb_step_complete"))
            # Move to next step
            next_step = get_current_step(form_data, uploaded_docs)
            st.session_state[_key("current_step")] = next_step
            prompt = get_step_prompt(next_step, lang)
            if prompt:
                _add_bot_message(prompt)
        else:
            # Tell user what's still needed
            missing = progress[current]["missing_fields"]
            field_names = ", ".join(t(f"onb_field_{f}") for f in missing)
            _add_bot_message(t("onb_ask_more", fields=field_names))
    else:
        # Couldn't extract — give helpful guidance
        current = st.session_state[_key("current_step")]
        prompt = get_step_prompt(current, lang)
        _add_bot_message(f"I couldn't understand that. Let me help:\n\n{prompt}")


def _add_bot_message(content: str):
    st.session_state[_key("chat_history")].append({"role": "bot", "content": content})


def _add_user_message(content: str):
    st.session_state[_key("chat_history")].append({"role": "user", "content": content})


# ── Step-specific form (auto-filled + manual editable) ───────────────

def _render_step_form(user: dict, lang: str):
    """Render the current step's form with auto-filled values."""
    form_data = st.session_state[_key("form_data")]
    uploaded_docs = st.session_state[_key("uploaded_docs")]
    current_step = st.session_state[_key("current_step")]

    if current_step == "personal":
        _render_personal_form(form_data, lang)
    elif current_step == "crop":
        _render_crop_form(form_data, lang)
    elif current_step == "loan":
        _render_loan_form(form_data, lang)
    elif current_step == "documents":
        _render_document_form(uploaded_docs, lang)
    elif current_step == "review":
        _render_review_form(form_data, uploaded_docs, user, lang)


def _render_personal_form(form_data: dict, lang: str):
    """Personal details form with auto-fill."""
    st.markdown(f"### 👤 {t('onb_step_personal')}")

    c1, c2 = st.columns(2)
    with c1:
        name = st.text_input(t("onb_field_name"), value=form_data.get("name", ""), key=_key("f_name"))
        state = st.text_input(t("onb_field_state"), value=form_data.get("state", ""), key=_key("f_state"))
    with c2:
        phone = st.text_input(t("onb_field_phone"), value=form_data.get("phone", ""), key=_key("f_phone"))
        district = st.text_input(t("onb_field_district"), value=form_data.get("district", ""), key=_key("f_district"))

    if st.button(f"➡️ {t('onb_step_crop')}", key=_key("next_personal"), type="primary"):
        form_data["name"] = name
        form_data["phone"] = phone
        form_data["state"] = state
        form_data["district"] = district
        st.session_state[_key("form_data")] = form_data
        st.session_state[_key("current_step")] = "crop"
        _add_bot_message(t("onb_step_complete"))
        prompt = get_step_prompt("crop", lang)
        if prompt:
            _add_bot_message(prompt)
        st.rerun()


def _render_crop_form(form_data: dict, lang: str):
    """Crop & land form."""
    st.markdown(f"### 🌾 {t('onb_step_crop')}")

    from farmer_page import CROP_OPTIONS
    crop_list = list(CROP_OPTIONS.keys())
    current_crop = form_data.get("crop", "Wheat")
    crop_idx = crop_list.index(current_crop) if current_crop in crop_list else 0

    crop = st.selectbox(t("onb_field_crop"), options=crop_list, index=crop_idx, key=_key("f_crop"))
    land = st.number_input(
        t("onb_field_land"), min_value=0.5, max_value=500.0,
        value=float(form_data.get("land_acres", 3.0)), step=0.5, key=_key("f_land")
    )

    if st.button(f"➡️ {t('onb_step_loan')}", key=_key("next_crop"), type="primary"):
        form_data["crop"] = crop
        form_data["land_acres"] = land
        st.session_state[_key("form_data")] = form_data
        st.session_state[_key("current_step")] = "loan"
        _add_bot_message(t("onb_step_complete"))
        prompt = get_step_prompt("loan", lang)
        if prompt:
            _add_bot_message(prompt)
        st.rerun()


def _render_loan_form(form_data: dict, lang: str):
    """Loan amount form."""
    st.markdown(f"### 💰 {t('onb_step_loan')}")

    loan = st.number_input(
        t("onb_field_loan"), min_value=10000, max_value=5000000,
        value=int(form_data.get("loan_amount", 200000)), step=10000, key=_key("f_loan")
    )

    if st.button(f"➡️ {t('onb_step_documents')}", key=_key("next_loan"), type="primary"):
        form_data["loan_amount"] = loan
        st.session_state[_key("form_data")] = form_data
        st.session_state[_key("current_step")] = "documents"
        _add_bot_message(t("onb_step_complete"))
        prompt = get_step_prompt("documents", lang)
        if prompt:
            _add_bot_message(prompt)
        st.rerun()


def _render_document_form(uploaded_docs: list, lang: str):
    """Document upload form with verification simulation."""
    st.markdown(f"### 📄 {t('onb_step_documents')}")

    for doc in DOCUMENT_CHECKLIST:
        doc_label = t(doc["label_key"])
        if doc["id"] in uploaded_docs:
            st.success(t("onb_doc_verified", doc=f"{doc['icon']} {doc_label}"))
        else:
            uploaded = st.file_uploader(
                t("onb_doc_upload", doc=f"{doc['icon']} {doc_label}"),
                type=["pdf", "png", "jpg", "jpeg"],
                key=_key(f"doc_{doc['id']}"),
            )
            if uploaded:
                # Simulate DigiLocker verification
                file_bytes = uploaded.read()
                doc_hash = hashlib.sha256(file_bytes).hexdigest()[:16].upper()
                uploaded_docs.append(doc["id"])
                st.session_state[_key("uploaded_docs")] = uploaded_docs
                _add_bot_message(
                    t("onb_doc_verified", doc=f"{doc['icon']} {doc_label}")
                    + f"\n\n🔐 Hash: `{doc_hash}`"
                )
                st.rerun()

    all_uploaded = all(d["id"] in uploaded_docs for d in DOCUMENT_CHECKLIST)
    if all_uploaded:
        if st.button(f"➡️ {t('onb_step_review')}", key=_key("next_docs"), type="primary"):
            st.session_state[_key("current_step")] = "review"
            _add_bot_message(t("onb_step_complete"))
            prompt = get_step_prompt("review", lang)
            if prompt:
                _add_bot_message(prompt)
            st.rerun()


def _render_review_form(form_data: dict, uploaded_docs: list, user: dict, lang: str):
    """Review all details and submit."""
    st.markdown(f"### {t('onb_review_title')}")

    # Summary card
    st.markdown(f"""
    <div style="background:#ffffff; border:1px solid #e2e8f0; border-radius:14px; padding:20px;
        margin-bottom:18px; box-shadow:0 2px 8px rgba(0,0,0,0.04);">
        <table style="width:100%; border-collapse:collapse; font-family:'Inter',sans-serif;">
            <tr style="border-bottom:1px solid #f1f5f9;">
                <td style="padding:10px 12px; color:#64748b; font-size:0.82rem;"><strong>👤 {t('onb_field_name')}</strong></td>
                <td style="padding:10px 12px; color:#1e293b; font-size:0.88rem;">{form_data.get('name', '—')}</td>
                <td style="padding:10px 12px; color:#64748b; font-size:0.82rem;"><strong>📞 {t('onb_field_phone')}</strong></td>
                <td style="padding:10px 12px; color:#1e293b; font-size:0.88rem;">{form_data.get('phone', '—')}</td>
            </tr>
            <tr style="border-bottom:1px solid #f1f5f9;">
                <td style="padding:10px 12px; color:#64748b; font-size:0.82rem;"><strong>📍 {t('onb_field_state')}</strong></td>
                <td style="padding:10px 12px; color:#1e293b; font-size:0.88rem;">{form_data.get('state', '—')}</td>
                <td style="padding:10px 12px; color:#64748b; font-size:0.82rem;"><strong>📍 {t('onb_field_district')}</strong></td>
                <td style="padding:10px 12px; color:#1e293b; font-size:0.88rem;">{form_data.get('district', '—')}</td>
            </tr>
            <tr style="border-bottom:1px solid #f1f5f9;">
                <td style="padding:10px 12px; color:#64748b; font-size:0.82rem;"><strong>🌾 {t('onb_field_crop')}</strong></td>
                <td style="padding:10px 12px; color:#1e293b; font-size:0.88rem;">{form_data.get('crop', '—')}</td>
                <td style="padding:10px 12px; color:#64748b; font-size:0.82rem;"><strong>🏞️ {t('onb_field_land')}</strong></td>
                <td style="padding:10px 12px; color:#1e293b; font-size:0.88rem;">{form_data.get('land_acres', '—')} acres</td>
            </tr>
            <tr>
                <td style="padding:10px 12px; color:#64748b; font-size:0.82rem;"><strong>💰 {t('onb_field_loan')}</strong></td>
                <td colspan="3" style="padding:10px 12px; color:#1b5e20; font-weight:700; font-size:0.95rem;">₹{form_data.get('loan_amount', 0):,.0f}</td>
            </tr>
        </table>
    </div>
    """, unsafe_allow_html=True)

    # Document status
    for doc in DOCUMENT_CHECKLIST:
        doc_label = t(doc["label_key"])
        if doc["id"] in uploaded_docs:
            st.success(t("onb_doc_verified", doc=f"{doc['icon']} {doc_label}"))

    with st.form(_key("submit_form")):
        agree = st.checkbox(t("onb_confirm_details"))
        submitted = st.form_submit_button(t("onb_submit_btn"), use_container_width=True, type="primary")

        if submitted:
            if not agree:
                st.error(t("farmer_check_confirm"))
            else:
                _submit_onboarding(form_data, uploaded_docs, user)
                st.rerun()


def _submit_onboarding(form_data: dict, uploaded_docs: list, user: dict):
    """Submit the onboarding application."""
    from farmer_page import CROP_OPTIONS

    farmer_info = {
        "name": form_data.get("name", ""),
        "username": user.get("username", ""),
        "phone": form_data.get("phone", ""),
        "state": form_data.get("state", ""),
        "district": form_data.get("district", ""),
    }
    crop_name = form_data.get("crop", "Wheat")
    crop_details = {
        "crop_name": crop_name,
        "crop_code": CROP_OPTIONS.get(crop_name, 1),
        "production": 1000.0,
        "price": 2000,
        "rainfall": 800,
        "land_acres": form_data.get("land_acres", 3.0),
        "loan_amount": form_data.get("loan_amount", 200000),
    }
    doc_status = {
        "all_verified": len(uploaded_docs) >= 3,
        "verified_count": len(uploaded_docs),
        "total_required": 3,
        "pending": [],
    }
    app_id, _ = submit_application(farmer_info, crop_details, doc_status)
    st.session_state[_key("submitted")] = True
    st.session_state[_key("ref_id")] = app_id


# ── Success screen ───────────────────────────────────────────────────

def _render_success(lang: str):
    """Show submission success screen."""
    ref_id = st.session_state[_key("ref_id")]

    st.markdown(f"""
    <div style="background:linear-gradient(135deg,#e8f5e9,#f1f8e9); border:2px solid #4caf50;
        border-radius:16px; padding:36px; text-align:center;
        box-shadow:0 4px 20px rgba(76,175,80,0.15); margin:20px 0;">
        <div style="font-size:3rem; margin-bottom:12px;">🎉</div>
        <h2 style="color:#1b5e20; margin:0; font-family:'Inter',sans-serif;
            font-weight:800; letter-spacing:-0.02em; font-size:1.35rem;">
            {t('onb_submitted', ref_id=ref_id)}
        </h2>
    </div>
    """, unsafe_allow_html=True)

    if st.button(t("onb_restart"), type="primary", use_container_width=True):
        _reset_onboarding()
        st.rerun()
