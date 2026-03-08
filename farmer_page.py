import streamlit as st
from document_processing import render_document_upload, get_verification_status
from loan_backend import submit_application, get_farmer_applications
from farmer_chatbot import get_bot_response
from translations import t

CROP_OPTIONS = {
    "Wheat": 1, "Rice": 2, "Maize": 3, "Cotton": 4, "Sugarcane": 5,
    "Soybean": 6, "Groundnut": 7, "Mustard": 8, "Barley": 9,
    "Potato": 10, "Onion": 11, "Tomato": 12, "Jowar": 13,
    "Bajra": 14, "Coffee": 15, "Tea": 16,
}

STATE_OPTIONS = [
    "Andhra Pradesh", "Bihar", "Chhattisgarh", "Gujarat", "Haryana",
    "Himachal Pradesh", "Jharkhand", "Karnataka", "Kerala",
    "Madhya Pradesh", "Maharashtra", "Odisha", "Punjab",
    "Rajasthan", "Tamil Nadu", "Telangana", "Uttar Pradesh",
    "Uttarakhand", "West Bengal",
]

DISTRICT_MAP = {
    "Uttar Pradesh": ["Kanpur", "Lucknow", "Varanasi", "Agra", "Allahabad", "Meerut"],
    "Maharashtra": ["Pune", "Nagpur", "Mumbai", "Nashik", "Aurangabad"],
    "Punjab": ["Ludhiana", "Amritsar", "Jalandhar", "Patiala"],
    "Karnataka": ["Bangalore", "Mysore", "Hubli", "Belgaum"],
    "Madhya Pradesh": ["Bhopal", "Indore", "Jabalpur", "Gwalior"],
    "Rajasthan": ["Jaipur", "Jodhpur", "Udaipur", "Kota"],
    "Tamil Nadu": ["Chennai", "Coimbatore", "Madurai", "Salem"],
    "Gujarat": ["Ahmedabad", "Surat", "Vadodara", "Rajkot"],
    "Bihar": ["Patna", "Gaya", "Muzaffarpur", "Bhagalpur"],
    "West Bengal": ["Kolkata", "Howrah", "Darjeeling", "Siliguri"],
    "Haryana": ["Chandigarh", "Ambala", "Karnal", "Hisar"],
    "Telangana": ["Hyderabad", "Warangal", "Nizamabad", "Karimnagar"],
    "Andhra Pradesh": ["Guntur", "Vijayawada", "Visakhapatnam", "Tirupati"],
}


def render_farmer_page():
    """Render the farmer portal — docs, details, and loan submission."""
    user = st.session_state.user_info

    # ── Sidebar ──
    with st.sidebar:
        st.markdown(f"### 🧑‍🌾 {t('farmer_welcome', name=user['name'])}")
        st.caption(f"📍 {user.get('district', 'N/A')}, {user.get('state', 'N/A')}")
        st.divider()

        section = st.radio(
            "Navigate",
            [t('farmer_nav_new'), t('farmer_nav_my'), t('onb_nav')],
            label_visibility="collapsed",
        )

    # ── Header ──
    st.markdown(f"""
    <div style="background: linear-gradient(135deg, #0f3d12 0%, #1b5e20 50%, #2e7d32 100%); color: white;
        padding: 20px 28px; border-radius: 14px; margin-bottom: 24px;
        box-shadow: 0 4px 20px rgba(27,94,32,0.2); position: relative; overflow: hidden;">
        <div style="position:absolute; top:-30px; right:-30px; width:120px; height:120px;
            background:rgba(255,255,255,0.04); border-radius:50%;"></div>
        <h3 style="margin:0; color:white; font-family:'Inter',sans-serif; font-weight:800;
            font-size:1.25rem; letter-spacing:-0.02em;">{t('farmer_portal_title')}</h3>
        <p style="margin:6px 0 0; opacity:0.85; font-family:'Inter',sans-serif;
            font-size:0.88rem;">{t('farmer_portal_desc')}</p>
    </div>
    """, unsafe_allow_html=True)

    if t('onb_nav') in section:
        from onboarding_page import render_onboarding_page
        render_onboarding_page()
    elif t('farmer_nav_new') in section:
        _render_new_application(user)
    else:
        _render_my_applications(user)

    # Floating chatbot widget (always available)
    _render_floating_chatbot(user)


def _render_new_application(user):
    """The main application form — docs + details + submit."""

    # ══════════════ STEP 1: Documents ══════════════
    st.markdown(f"## {t('farmer_step1')}")
    st.markdown(t('farmer_doc_desc'))

    verified_docs = render_document_upload()
    doc_status = get_verification_status(verified_docs)

    st.divider()
    progress = doc_status["verified_count"] / doc_status["total_required"]
    st.progress(progress, text=t('farmer_doc_progress', verified=doc_status['verified_count'], total=doc_status['total_required']))

    if doc_status["all_verified"]:
        st.success(t('farmer_all_verified'))
    else:
        pending = ", ".join(doc_status["pending"])
        st.warning(t('farmer_pending', docs=pending))

    st.divider()

    # ══════════════ STEP 2: Farmer & Crop Details ══════════════
    st.markdown(f"## {t('farmer_step2')}")

    col_left, col_right = st.columns(2)

    with col_left:
        st.markdown(f"#### {t('farmer_personal')}")
        farmer_name = st.text_input(t('farmer_full_name'), value=user.get("name", ""), key="f_name")
        farmer_phone = st.text_input(t('farmer_phone'), value=user.get("phone", ""), key="f_phone")
        default_state = user.get("state", "Uttar Pradesh")
        state_idx = STATE_OPTIONS.index(default_state) if default_state in STATE_OPTIONS else 0
        state = st.selectbox(t('farmer_state'), options=STATE_OPTIONS, index=state_idx, key="f_state")
        districts = DISTRICT_MAP.get(state, ["Other"])
        default_dist = user.get("district", districts[0])
        dist_idx = districts.index(default_dist) if default_dist in districts else 0
        district = st.selectbox(t('farmer_district'), options=districts, index=dist_idx, key="f_dist")

    with col_right:
        st.markdown(f"#### {t('farmer_crop_details')}")
        crop_name = st.selectbox(t('farmer_crop'), options=list(CROP_OPTIONS.keys()), key="f_crop")
        land_acres = st.number_input(t('farmer_land'), min_value=0.5, max_value=500.0,
                                     value=3.0, step=0.5, key="f_land")
        production = st.number_input(t('farmer_production'), min_value=0.0,
                                     max_value=100000.0, value=1000.0, step=100.0, key="f_prod")
        price = st.number_input(t('farmer_price'), min_value=0, max_value=50000,
                                value=2000, step=100, key="f_price")
        rainfall = st.number_input(t('farmer_rainfall'), min_value=0, max_value=5000,
                                   value=800, step=50, key="f_rain")
        loan_amount = st.number_input(t('farmer_loan_amount'), min_value=10000,
                                      max_value=5000000, value=200000, step=10000, key="f_loan")

    st.divider()

    # ══════════════ STEP 3: Review & Submit ══════════════
    st.markdown(f"## {t('farmer_step3')}")

    can_submit = doc_status["all_verified"] and farmer_name.strip() != ""

    if not doc_status["all_verified"]:
        st.info(t('farmer_upload_docs_first'))
    elif not farmer_name.strip():
        st.info(t('farmer_enter_name'))

    # Application summary
    if can_submit:
        st.markdown(f"""
        <div style="background:#ffffff; border:1px solid #e2e8f0; border-radius:14px; padding:20px;
            margin-bottom:18px; box-shadow:0 2px 8px rgba(0,0,0,0.04);">
            <table style="width:100%; border-collapse:collapse; font-family:'Inter',sans-serif;">
                <tr style="border-bottom:1px solid #f1f5f9;">
                    <td style="padding:10px 12px; color:#64748b; font-size:0.82rem;"><strong>👤 {t('label_farmer')}</strong></td>
                    <td style="padding:10px 12px; color:#1e293b; font-size:0.88rem;">{farmer_name}</td>
                    <td style="padding:10px 12px; color:#64748b; font-size:0.82rem;"><strong>📍 {t('label_location')}</strong></td>
                    <td style="padding:10px 12px; color:#1e293b; font-size:0.88rem;">{district}, {state}</td>
                </tr>
                <tr style="border-bottom:1px solid #f1f5f9;">
                    <td style="padding:10px 12px; color:#64748b; font-size:0.82rem;"><strong>🌱 {t('label_crop')}</strong></td>
                    <td style="padding:10px 12px; color:#1e293b; font-size:0.88rem;">{crop_name} ({land_acres} acres)</td>
                    <td style="padding:10px 12px; color:#64748b; font-size:0.82rem;"><strong>📦 {t('label_production')}</strong></td>
                    <td style="padding:10px 12px; color:#1e293b; font-size:0.88rem;">{production:,.0f} tonnes</td>
                </tr>
                <tr>
                    <td style="padding:10px 12px; color:#64748b; font-size:0.82rem;"><strong>💰 {t('label_loan_amount')}</strong></td>
                    <td style="padding:10px 12px; color:#1b5e20; font-weight:700; font-size:0.95rem;">₹{loan_amount:,}</td>
                    <td style="padding:10px 12px; color:#64748b; font-size:0.82rem;"><strong>🌧️ {t('label_rainfall')}</strong></td>
                    <td style="padding:10px 12px; color:#1e293b; font-size:0.88rem;">{rainfall} mm/year</td>
                </tr>
            </table>
        </div>
        """, unsafe_allow_html=True)

    # Check if already submitted in this session
    if st.session_state.get("loan_submitted", False):
        ref_id = st.session_state.get("loan_ref_id", "AGRI-000000")
        st.markdown(f"""
        <div style="background:linear-gradient(135deg,#e8f5e9,#f1f8e9); border:2px solid #4caf50;
            border-radius:16px; padding:28px; text-align:center;
            box-shadow:0 4px 20px rgba(76,175,80,0.15);">
            <div style="font-size:2.5rem; margin-bottom:8px;">🎉</div>
            <h2 style="color:#1b5e20; margin:0; font-family:'Inter',sans-serif;
                font-weight:800; letter-spacing:-0.02em;">{t('farmer_submitted_title')}</h2>
            <p style="font-size:1.05rem; color:#1e293b; margin:10px 0; font-family:'Inter',sans-serif;">
                Application <strong style="color:#1b5e20;">{ref_id}</strong> for <strong>₹{loan_amount:,}</strong>
            </p>
            <p style="color:#64748b; margin:8px 0 0; font-size:0.88rem;
                font-family:'Inter',sans-serif;">{t('farmer_submitted_desc')}</p>
        </div>
        """, unsafe_allow_html=True)
    elif can_submit:
        with st.form("loan_submit_form"):
            agree = st.checkbox(t('farmer_confirm_info'))
            submitted = st.form_submit_button(t('farmer_submit_btn'),
                                              use_container_width=True, type="primary")
            if submitted:
                if not agree:
                    st.error(t('farmer_check_confirm'))
                else:
                    farmer_info = {
                        "name": farmer_name,
                        "username": user.get("username", ""),
                        "phone": farmer_phone,
                        "state": state,
                        "district": district,
                    }
                    crop_details = {
                        "crop_name": crop_name,
                        "crop_code": CROP_OPTIONS[crop_name],
                        "production": production,
                        "price": price,
                        "rainfall": rainfall,
                        "land_acres": land_acres,
                        "loan_amount": loan_amount,
                    }
                    app_id, _ = submit_application(farmer_info, crop_details, doc_status)
                    st.session_state["loan_submitted"] = True
                    st.session_state["loan_ref_id"] = app_id
                    st.rerun()


def _render_my_applications(user):
    """Show the farmer their submitted applications and statuses."""
    st.markdown(f"## {t('farmer_my_apps_title')}")

    apps = get_farmer_applications(user.get("username", ""))

    if not apps:
        st.info(t('farmer_no_apps'))
        return

    for app in apps:
        status = app["status"]
        if status == "Approved":
            stat_color = "#2e7d32"
            stat_bg = "#e8f5e9"
            stat_icon = "✅"
        elif status == "Rejected":
            stat_color = "#c62828"
            stat_bg = "#ffebee"
            stat_icon = "❌"
        else:
            stat_color = "#1565c0"
            stat_bg = "#e3f2fd"
            stat_icon = "⏳"

        st.markdown(f"""
        <div style="background:#ffffff; border:1px solid {stat_color}20; border-radius:14px;
            padding:18px 20px; margin-bottom:14px; border-left:4px solid {stat_color};
            box-shadow:0 2px 8px rgba(0,0,0,0.04); transition:box-shadow 0.2s;">
            <div style="display:flex; justify-content:space-between; align-items:center; flex-wrap:wrap;">
                <div>
                    <strong style="font-size:1.02rem; color:#1e293b; font-family:'Inter',sans-serif;">{stat_icon} {app['id']}</strong>
                    <span style="color:#94a3b8; margin-left:12px; font-size:0.82rem;">{app.get('date', '')}</span>
                </div>
                <div style="color:{stat_color}; font-weight:700; font-size:0.92rem;
                    background:{stat_bg}; padding:4px 14px; border-radius:20px;
                    font-family:'Inter',sans-serif;">{status}</div>
            </div>
            <div style="margin-top:10px; color:#475569; font-size:0.88rem; font-family:'Inter',sans-serif;">
                <strong>Crop:</strong> {app.get('crop', '')} &nbsp;|&nbsp;
                <strong>Land:</strong> {app.get('land', 0)} acres &nbsp;|&nbsp;
                <strong>Amount:</strong> <span style="color:#1b5e20; font-weight:600;">₹{app.get('amount', 0):,}</span> &nbsp;|&nbsp;
                <strong>Location:</strong> {app.get('district', '')}, {app.get('state', '')}
            </div>
        </div>
        """, unsafe_allow_html=True)

        if app.get("lender_notes"):
            st.info(t('farmer_lender_notes', notes=app['lender_notes']))


# ═══════════════════════════════════════════════════════════════
#  FLOATING CHATBOT WIDGET
# ═══════════════════════════════════════════════════════════════

def _render_floating_chatbot(user):
    """Render a floating chat icon + expandable chat panel."""

    # Toggle state
    if "chat_open" not in st.session_state:
        st.session_state.chat_open = False
    if "chat_messages" not in st.session_state:
        st.session_state.chat_messages = []

    # Floating button (always visible via CSS)
    st.markdown("""
    <style>
        .floating-chat-btn {
            position: fixed;
            bottom: 28px;
            right: 28px;
            z-index: 9999;
            width: 58px;
            height: 58px;
            border-radius: 50%;
            background: linear-gradient(135deg, #0f3d12, #1b5e20, #2e7d32);
            color: white;
            font-size: 1.6rem;
            border: none;
            cursor: pointer;
            box-shadow: 0 4px 20px rgba(27,94,32,0.3);
            display: flex;
            align-items: center;
            justify-content: center;
            transition: transform 0.2s, box-shadow 0.2s;
        }
        .floating-chat-btn:hover {
            transform: scale(1.1);
            box-shadow: 0 6px 24px rgba(27,94,32,0.4);
        }
    </style>
    """, unsafe_allow_html=True)

    # Use an expander styled as a chat panel in the sidebar
    with st.sidebar:
        st.divider()
        chat_toggle = st.toggle(t('chat_title'), key="chat_toggle_btn",
                                value=st.session_state.chat_open)
        st.session_state.chat_open = chat_toggle

        if chat_toggle:
            st.markdown("---")
            st.markdown(f"""
            <div style="background:linear-gradient(135deg,#0d47a1,#1565c0,#1976d2);
                color:white; padding:12px 16px; border-radius:12px; margin-bottom:12px;
                box-shadow:0 2px 12px rgba(13,71,161,0.2);">
                <strong style="font-family:'Inter',sans-serif; font-size:0.92rem;">{t('chat_header')}</strong><br>
                <span style="font-size:0.78rem; opacity:0.85; font-family:'Inter',sans-serif;">{t('chat_subtitle')}</span>
            </div>
            """, unsafe_allow_html=True)

            # Chat history
            chat_container = st.container(height=320)
            with chat_container:
                if not st.session_state.chat_messages:
                    st.markdown(t('chat_welcome'))
                for msg in st.session_state.chat_messages:
                    role_icon = "🤖" if msg["role"] == "assistant" else "🧑‍🌾"
                    if msg["role"] == "user":
                        st.markdown(f"**{role_icon} You:** {msg['content']}")
                    else:
                        st.markdown(f"**{role_icon} Bot:**")
                        st.markdown(msg["content"])

            # Quick buttons
            q1, q2 = st.columns(2)
            with q1:
                if st.button(t('chat_eligibility'), key="fq1", use_container_width=True):
                    _add_chat(user, "Am I eligible for a loan?")
                    st.rerun()
            with q2:
                if st.button(t('chat_documents'), key="fq2", use_container_width=True):
                    _add_chat(user, "What documents do I need?")
                    st.rerun()
            q3, q4 = st.columns(2)
            with q3:
                if st.button(t('chat_rates'), key="fq3", use_container_width=True):
                    _add_chat(user, "What is the interest rate?")
                    st.rerun()
            with q4:
                if st.button(t('chat_status'), key="fq4", use_container_width=True):
                    _add_chat(user, "What is my application status?")
                    st.rerun()

            # Text input
            user_q = st.text_input("Type your question...", key="chat_input_box",
                                   label_visibility="collapsed",
                                   placeholder=t('chat_placeholder'))
            if user_q:
                _add_chat(user, user_q)
                st.rerun()


def _add_chat(user, question):
    """Add a question + response to chat history."""
    if "chat_messages" not in st.session_state:
        st.session_state.chat_messages = []
    st.session_state.chat_messages.append({"role": "user", "content": question})
    username = user.get("username", "")
    response = get_bot_response(question, username)
    st.session_state.chat_messages.append({"role": "assistant", "content": response})
