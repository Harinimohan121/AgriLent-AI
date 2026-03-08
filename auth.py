import streamlit as st
from auth_backend import authenticate, register_user, get_user_count
from translations import t, render_language_selector, init_language

# ─── State Helpers ───────────────────────────────────────────────────

STATE_OPTIONS = [
    "Andhra Pradesh", "Bihar", "Chhattisgarh", "Gujarat", "Haryana",
    "Himachal Pradesh", "Jharkhand", "Karnataka", "Kerala",
    "Madhya Pradesh", "Maharashtra", "Odisha", "Punjab",
    "Rajasthan", "Tamil Nadu", "Telangana", "Uttar Pradesh",
    "Uttarakhand", "West Bengal",
]


def init_auth_state():
    """Initialize authentication session state."""
    defaults = {
        "authenticated": False,
        "user_info": None,
        "auth_role": None,
        "page": "home",
    }
    for k, v in defaults.items():
        if k not in st.session_state:
            st.session_state[k] = v


def logout():
    """Clear authentication state and return to home."""
    preserved = set()
    for key in list(st.session_state.keys()):
        if key not in preserved:
            del st.session_state[key]
    init_auth_state()


def go_to_login():
    st.session_state.page = "login"


def go_to_home():
    st.session_state.page = "home"


# ─── Enhanced Login Page ─────────────────────────────────────────────

_LOGIN_CSS = """
<style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');

    /* Hide chrome */
    header[data-testid="stHeader"] { background: transparent !important; }
    [data-testid="stSidebar"] { display: none !important; }
    [data-testid="stDecoration"] { display: none !important; }
    #MainMenu { display: none !important; }
    footer { display: none !important; }

    /* Background pattern */
    [data-testid="stAppViewContainer"] > .main {
        display: flex !important;
        justify-content: center !important;
        align-items: center !important;
        min-height: 100vh !important;
        background: linear-gradient(135deg, #f8faf8 0%, #f0f7f0 50%, #fafbfa 100%) !important;
    }

    /* Force narrow centred column */
    section.main > div.block-container,
    [data-testid="stAppViewContainer"] .block-container,
    [data-testid="stAppViewBlockContainer"] {
        max-width: 390px !important;
        width: 390px !important;
        padding: 1.2rem 1rem !important;
        margin: 0 auto !important;
    }

    /* Brand */
    .auth-brand { text-align: center; margin-bottom: 14px; }
    .auth-brand .logo {
        font-size: 2.4rem;
        display: inline-block;
        background: linear-gradient(135deg, #e8f5e9, #f1f8e9);
        width: 64px; height: 64px; line-height: 64px;
        border-radius: 18px;
        border: 1px solid #c8e6c9;
        box-shadow: 0 4px 16px rgba(27,94,32,0.1);
        margin-bottom: 8px;
    }
    .auth-brand h1 {
        font-family: 'Inter', sans-serif;
        color: #1b5e20;
        font-size: 1.35rem;
        font-weight: 800;
        margin: 0;
        letter-spacing: -0.02em;
    }
    .auth-brand p {
        color: #94a3b8;
        font-size: 0.76rem;
        margin: 4px 0 0;
        font-family: 'Inter', sans-serif;
    }

    /* ── Tabs ── */
    .stTabs [data-baseweb="tab-list"] {
        justify-content: center;
        gap: 0;
        border-bottom: none !important;
        box-shadow: none !important;
        background: #f1f5f9;
        border-radius: 10px;
        padding: 3px;
    }
    .stTabs [data-baseweb="tab-border"],
    .stTabs [data-baseweb="tab-highlight"] {
        display: none !important;
    }
    .stTabs [data-baseweb="tab"] {
        padding: 6px 18px;
        font-size: 0.8rem;
        font-weight: 600;
        font-family: 'Inter', sans-serif;
        border-bottom: none;
        border-radius: 8px;
        transition: all 0.2s;
        color: #64748b;
    }
    .stTabs [data-baseweb="tab"][aria-selected="true"] {
        background: #fff;
        color: #1b5e20;
        box-shadow: 0 1px 4px rgba(0,0,0,0.08);
    }
    .stTabs [role="tablist"]::after,
    .stTabs [role="tablist"]::before {
        display: none !important;
    }

    /* Card header */
    .auth-card {
        background: #fff;
        border: 1px solid #f1f5f9;
        border-radius: 14px;
        padding: 16px 18px 12px;
        box-shadow: 0 2px 12px rgba(0,0,0,0.04);
        margin-bottom: 8px;
    }
    .auth-card-header h3 {
        font-family: 'Inter', sans-serif;
        font-size: 0.92rem;
        font-weight: 700;
        color: #1e293b;
        margin: 0;
    }
    .auth-card-header p {
        color: #94a3b8;
        font-size: 0.72rem;
        margin: 2px 0 6px;
        font-family: 'Inter', sans-serif;
    }

    /* Form: transparent, compact */
    div[data-testid="stForm"] {
        background: transparent !important;
        border: none !important;
        padding: 0 !important;
    }
    div[data-testid="stForm"] [data-testid="stTextInput"],
    div[data-testid="stForm"] [data-testid="stSelectbox"] {
        margin-bottom: -10px;
    }
    div[data-testid="stForm"] label {
        font-size: 0.76rem !important;
        font-weight: 500 !important;
        color: #64748b !important;
        font-family: 'Inter', sans-serif !important;
    }
    div[data-testid="stForm"] input {
        padding: 0.38rem 0.6rem !important;
        font-size: 0.82rem !important;
        border-radius: 8px !important;
        border: 1.5px solid #e2e8f0 !important;
        transition: border-color 0.2s, box-shadow 0.2s !important;
    }
    div[data-testid="stForm"] input:focus {
        border-color: #2e7d32 !important;
        box-shadow: 0 0 0 3px rgba(46,125,50,0.1) !important;
    }
    div[data-testid="stForm"] [data-baseweb="select"] {
        font-size: 0.82rem !important;
    }

    /* Submit button */
    div[data-testid="stForm"] button[kind="primaryFormSubmit"],
    div[data-testid="stForm"] button[type="submit"] {
        width: 100% !important;
        max-width: 200px !important;
        margin: 10px auto 2px !important;
        display: block !important;
        border-radius: 10px !important;
        padding: 0.42rem 1rem !important;
        font-weight: 700 !important;
        font-size: 0.82rem !important;
        background: linear-gradient(135deg, #1b5e20, #2e7d32) !important;
        border: none !important;
        color: white !important;
        transition: all 0.2s ease !important;
        letter-spacing: 0.01em !important;
    }
    div[data-testid="stForm"] button[kind="primaryFormSubmit"]:hover,
    div[data-testid="stForm"] button[type="submit"]:hover {
        transform: translateY(-1px) !important;
        box-shadow: 0 4px 16px rgba(27,94,32,0.25) !important;
    }

    /* Demo badge */
    .demo-badge {
        background: linear-gradient(135deg, #f1f8e9, #e8f5e9);
        border: 1px solid #c8e6c9;
        border-radius: 12px;
        padding: 10px 14px;
        text-align: center;
        font-size: 0.72rem;
        color: #33691e;
        margin-top: 10px;
        font-family: 'Inter', sans-serif;
    }
    .demo-badge strong { color: #1b5e20; }
    .demo-badge code {
        background: rgba(27,94,32,0.08);
        padding: 1px 6px;
        border-radius: 4px;
        font-size: 0.72rem;
    }

    /* Back link */
    .auth-back { text-align: center; margin-bottom: 10px; }
    .auth-back button {
        background: none !important;
        border: none !important;
        color: #94a3b8 !important;
        font-size: 0.76rem !important;
        padding: 2px 8px !important;
        font-family: 'Inter', sans-serif !important;
        transition: color 0.2s !important;
    }
    .auth-back button:hover { color: #1b5e20 !important; }
</style>
"""


def render_login_page():
    """Render the enhanced login page with login + register tabs."""
    init_auth_state()
    init_language()
    if st.session_state.authenticated:
        return True

    st.markdown(_LOGIN_CSS, unsafe_allow_html=True)

    # Language selector
    _, lang_col = st.columns([3, 1])
    with lang_col:
        render_language_selector()

    # Brand header
    st.markdown(f"""
    <div class="auth-brand">
        <div class="logo">🌾</div>
        <h1>AgriLend AI</h1>
        <p>{t('auth_subtitle')}</p>
    </div>
    """, unsafe_allow_html=True)

    # Back to home
    st.markdown('<div class="auth-back">', unsafe_allow_html=True)
    if st.button(t('auth_back_home'), key="back_home"):
        go_to_home()
        st.rerun()
    st.markdown('</div>', unsafe_allow_html=True)

    # Role tabs
    tab_farmer, tab_lender = st.tabs([t('auth_farmer_tab'), t('auth_lender_tab')])

    with tab_farmer:
        _render_role_section("farmer")

    with tab_lender:
        _render_role_section("lender")

    # Demo credentials
    st.markdown(f"""
    <div class="demo-badge">
        <strong>{t('auth_demo_title')}</strong><br>
        Username: <code>demo</code> &nbsp;|&nbsp; Password: <code>demo</code>
        &nbsp;(works for both farmer &amp; lender)
    </div>
    """, unsafe_allow_html=True)

    return False


def _render_role_section(role):
    """Render login + register for a role."""
    icon = "🧑‍🌾" if role == "farmer" else "🏦"
    label = t('auth_farmer_tab').strip() if role == "farmer" else t('auth_lender_tab').strip()

    login_tab, register_tab = st.tabs([t('auth_login'), t('auth_register')])

    with login_tab:
        _render_login_form(role, icon, label)

    with register_tab:
        _render_register_form(role, icon, label)


def _render_login_form(role, icon, label):
    role_label = label.split()[-1] if label else role
    st.markdown(f"""
    <div class="auth-card">
        <div class="auth-card-header">
            <h3>{icon} {role_label} {t('auth_login').replace('🔑 ', '')}</h3>
            <p>{t('auth_enter_creds', role=role_label.lower())}</p>
        </div>
    </div>
    """, unsafe_allow_html=True)

    with st.form(f"login_form_{role}"):
        username = st.text_input(t('auth_username'), key=f"login_user_{role}",
                                 placeholder=t('auth_username'))
        password = st.text_input(t('auth_password'), type="password", key=f"login_pass_{role}",
                                 placeholder=t('auth_password'))

        submitted = st.form_submit_button(t('auth_sign_in', label=role_label),
                                          type="primary")
        if submitted:
            if not username or not password:
                st.error(t('auth_enter_both'))
                return
            user_info = authenticate(username.strip(), password, role)
            if user_info:
                st.session_state.authenticated = True
                st.session_state.user_info = user_info
                st.session_state.auth_role = role
                st.rerun()
            else:
                st.error(t('auth_invalid'))


def _render_register_form(role, icon, label):
    role_label = label.split()[-1] if label else role
    st.markdown(f"""
    <div class="auth-card">
        <div class="auth-card-header">
            <h3>{icon} {t('auth_create_account', label=role_label)}</h3>
            <p>{t('auth_fill_details')}</p>
        </div>
    </div>
    """, unsafe_allow_html=True)

    with st.form(f"register_form_{role}"):

        reg_user = st.text_input(t('auth_choose_username'), key=f"reg_user_{role}",
                                 placeholder=t('auth_choose_username'))
        reg_name = st.text_input(t('auth_full_name'), key=f"reg_name_{role}",
                                 placeholder=t('auth_full_name'))
        reg_pass = st.text_input(t('auth_password'), type="password", key=f"reg_pass_{role}",
                                 placeholder=t('auth_password'))
        reg_pass2 = st.text_input(t('auth_confirm_password'), type="password", key=f"reg_pass2_{role}",
                                  placeholder=t('auth_confirm_password'))

        # Role-specific fields
        if role == "farmer":
            reg_phone = st.text_input(t('auth_phone'), key=f"reg_phone_{role}",
                                      placeholder=t('auth_phone'))
            reg_state = st.selectbox(t('auth_state'), STATE_OPTIONS, key=f"reg_state_{role}")
            reg_district = st.text_input(t('auth_district'), key=f"reg_district_{role}",
                                         placeholder=t('auth_district'))
        else:
            reg_branch = st.text_input(t('auth_branch'), key=f"reg_branch_{role}",
                                       placeholder=t('auth_branch'))
            reg_designation = st.selectbox(t('auth_designation'), ["Loan Officer", "Branch Manager",
                                           "Credit Analyst", "Regional Head"],
                                           key=f"reg_desg_{role}")

        submitted = st.form_submit_button(t('auth_create_account', label=role_label),
                                          type="primary")
        if submitted:
            if not reg_user or not reg_name or not reg_pass:
                st.error(t('auth_fill_required'))
                return
            if reg_pass != reg_pass2:
                st.error(t('auth_pass_mismatch'))
                return

            profile = {"name": reg_name}
            if role == "farmer":
                profile.update({"phone": reg_phone, "state": reg_state, "district": reg_district})
            else:
                profile.update({"branch": reg_branch, "designation": reg_designation})

            ok, msg = register_user(reg_user.strip(), reg_pass, role, profile)
            if ok:
                st.success(f"✅ {msg} You can now login with your credentials.")
            else:
                st.error(f"❌ {msg}")
