import streamlit as st
from auth import render_login_page, init_auth_state, logout
from home_page import render_home_page
from farmer_page import render_farmer_page
from lender_page import render_lender_page
from onboarding_page import render_onboarding_page
from translations import init_language, render_language_selector, t

# ── Page Config ──
st.set_page_config(page_title="AgriLend AI", layout="wide", page_icon="🌾")

# ── Custom Styling ──
st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');

    /* ── Global typography ── */
    html, body, [class*="css"] {
        font-family: 'Inter', -apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif !important;
    }

    .block-container { padding-top: 1.2rem; }

    /* ── Metric cards ── */
    div[data-testid="stMetric"] {
        background: #ffffff; padding: 14px 16px; border-radius: 10px;
        border: 1px solid #eaeef3; box-shadow: 0 1px 3px rgba(0,0,0,0.04);
    }
    div[data-testid="stMetric"] label { font-size: 0.82rem !important; color: #64748b !important; }

    /* ── Buttons polish ── */
    .stButton > button {
        font-family: 'Inter', sans-serif !important;
        font-weight: 600 !important;
        border-radius: 8px !important;
        transition: all 0.2s ease !important;
        letter-spacing: 0.01em !important;
    }
    .stButton > button:hover { transform: translateY(-1px); box-shadow: 0 4px 12px rgba(0,0,0,0.12) !important; }
    .stButton > button[kind="primary"],
    .stButton > button[data-testid="stBaseButton-primary"] {
        background: linear-gradient(135deg, #1b5e20 0%, #2e7d32 100%) !important;
        border: none !important;
        color: white !important;
    }

    /* ── Inputs ── */
    div[data-testid="stTextInput"] input,
    div[data-testid="stNumberInput"] input {
        border-radius: 8px !important;
        border: 1.5px solid #e2e8f0 !important;
        transition: border-color 0.2s, box-shadow 0.2s !important;
        font-family: 'Inter', sans-serif !important;
    }
    div[data-testid="stTextInput"] input:focus,
    div[data-testid="stNumberInput"] input:focus {
        border-color: #2e7d32 !important;
        box-shadow: 0 0 0 3px rgba(46,125,50,0.1) !important;
    }

    /* ── Labels ── */
    div[data-testid="stTextInput"] label,
    div[data-testid="stNumberInput"] label,
    div[data-testid="stSelectbox"] label {
        font-family: 'Inter', sans-serif !important;
        font-weight: 500 !important;
        font-size: 0.82rem !important;
        color: #475569 !important;
    }

    /* ── Selectbox ── */
    div[data-testid="stSelectbox"] [data-baseweb="select"] > div {
        border-radius: 8px !important;
        border: 1.5px solid #e2e8f0 !important;
    }

    /* ── Sidebar polish ── */
    [data-testid="stSidebar"] {
        background: linear-gradient(180deg, #fafbfc 0%, #f1f5f9 100%) !important;
        border-right: 1px solid #e2e8f0 !important;
    }
    [data-testid="stSidebar"] [data-testid="stMarkdownContainer"] h3 {
        font-family: 'Inter', sans-serif !important;
        font-size: 0.95rem !important;
        font-weight: 700 !important;
        letter-spacing: -0.01em !important;
    }
    [data-testid="stSidebar"] .stRadio label {
        font-family: 'Inter', sans-serif !important;
        font-weight: 500 !important;
        font-size: 0.88rem !important;
        padding: 6px 2px !important;
        transition: color 0.15s !important;
    }

    /* ── Expander ── */
    details[data-testid="stExpander"] {
        border: 1px solid #e2e8f0 !important;
        border-radius: 10px !important;
        background: #fff !important;
        box-shadow: 0 1px 2px rgba(0,0,0,0.03) !important;
    }
    details[data-testid="stExpander"] summary {
        font-family: 'Inter', sans-serif !important;
        font-weight: 600 !important;
    }

    /* ── Progress bar ── */
    .stProgress > div > div > div {
        background: linear-gradient(90deg, #1b5e20, #43a047) !important;
        border-radius: 8px !important;
    }

    /* ── Tabs ── */
    .stTabs [data-baseweb="tab-list"] { gap: 4px; }
    .stTabs [data-baseweb="tab"] {
        font-family: 'Inter', sans-serif !important;
        font-weight: 500 !important;
        border-radius: 8px 8px 0 0 !important;
        font-size: 0.85rem !important;
    }

    /* ── Divider ── */
    hr { border-color: #f1f5f9 !important; }

    /* ── Form container ── */
    div[data-testid="stForm"] {
        border-radius: 12px !important;
        border: 1px solid #e2e8f0 !important;
        padding: 1.2rem !important;
    }

    /* ── Info / Success / Warning / Error alert boxes ── */
    div[data-testid="stAlert"] {
        border-radius: 10px !important;
        font-family: 'Inter', sans-serif !important;
        font-size: 0.88rem !important;
    }

    /* ── Checkbox ── */
    .stCheckbox label span {
        font-family: 'Inter', sans-serif !important;
        font-size: 0.85rem !important;
    }

    /* ── Scrollbar ── */
    ::-webkit-scrollbar { width: 6px; }
    ::-webkit-scrollbar-track { background: transparent; }
    ::-webkit-scrollbar-thumb { background: #cbd5e1; border-radius: 8px; }
    ::-webkit-scrollbar-thumb:hover { background: #94a3b8; }
</style>
""", unsafe_allow_html=True)

# ── Language & Auth State ──
init_language()
init_auth_state()

# ── Sidebar: Language selector + Logout ──
if st.session_state.authenticated:
    with st.sidebar:
        render_language_selector()
        st.divider()
        if st.button(t("logout"), use_container_width=True):
            logout()
            st.rerun()

# ── Routing ──
if st.session_state.authenticated:
    # Authenticated — route to role-specific page
    if st.session_state.auth_role == "farmer":
        render_farmer_page()
    elif st.session_state.auth_role == "lender":
        render_lender_page()
elif st.session_state.get("page") == "login":
    # Login / Register page
    render_login_page()
else:
    # Home / Landing page
    render_home_page()