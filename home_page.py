"""
Home / Landing Page - AgriLend AI
Professional website-style landing page.
"""

import streamlit as st
from auth import go_to_login
from translations import t, render_language_selector, init_language

_HOME_CSS = """
<style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');

    /* Hide sidebar on landing page */
    [data-testid="stSidebar"] { display: none; }
    header[data-testid="stHeader"] { background: transparent; }

    /* Full-width feel */
    [data-testid="stAppViewContainer"] > .main .block-container {
        max-width: 1140px !important;
        padding: 0 2.5rem !important;
    }

    /* ── Navbar ── */
    .nav-bar {
        display: flex;
        align-items: center;
        justify-content: space-between;
        padding: 18px 0;
        border-bottom: 1px solid #f0f0f0;
        margin-bottom: 0;
    }
    .nav-brand {
        display: flex;
        align-items: center;
        gap: 10px;
    }
    .nav-brand .nav-logo { font-size: 1.7rem; }
    .nav-brand h2 {
        font-family: 'Inter', sans-serif;
        color: #1b5e20;
        font-size: 1.35rem;
        font-weight: 800;
        margin: 0;
        letter-spacing: -0.02em;
    }
    .nav-links {
        display: flex;
        gap: 32px;
        align-items: center;
    }
    .nav-links a {
        color: #64748b;
        text-decoration: none;
        font-size: 0.88rem;
        font-weight: 500;
        font-family: 'Inter', sans-serif;
        transition: color 0.2s;
        letter-spacing: -0.01em;
    }
    .nav-links a:hover { color: #1b5e20; }

    /* ── Hero ── */
    .hero {
        display: flex;
        align-items: center;
        justify-content: space-between;
        padding: 72px 0 56px;
        gap: 48px;
    }
    .hero-text {
        flex: 1;
        max-width: 560px;
    }
    .hero-text .badge {
        display: inline-flex;
        align-items: center;
        gap: 6px;
        background: linear-gradient(135deg, #e8f5e9, #f1f8e9);
        color: #2e7d32;
        padding: 6px 16px;
        border-radius: 24px;
        font-size: 0.78rem;
        font-weight: 600;
        margin-bottom: 20px;
        font-family: 'Inter', sans-serif;
        border: 1px solid #c8e6c9;
    }
    .hero-text h1 {
        font-family: 'Inter', sans-serif;
        font-size: 3rem;
        font-weight: 800;
        color: #0f172a;
        line-height: 1.12;
        margin: 0 0 18px;
        letter-spacing: -0.035em;
    }
    .hero-text h1 span {
        background: linear-gradient(135deg, #1b5e20, #43a047);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        background-clip: text;
    }
    .hero-text p {
        color: #64748b;
        font-size: 1.05rem;
        line-height: 1.75;
        margin: 0 0 30px;
        font-family: 'Inter', sans-serif;
    }
    .hero-visual {
        flex: 0 0 400px;
        text-align: center;
    }
    .hero-visual .hero-card {
        background: linear-gradient(145deg, #e8f5e9 0%, #f1f8e9 40%, #fffde7 100%);
        border-radius: 24px;
        padding: 44px 32px;
        border: 1px solid #c8e6c9;
        box-shadow: 0 12px 40px rgba(27,94,32,0.1), 0 2px 8px rgba(0,0,0,0.04);
        position: relative;
        overflow: hidden;
    }
    .hero-visual .hero-card::before {
        content: '';
        position: absolute; top: -40px; right: -40px;
        width: 120px; height: 120px;
        background: rgba(46,125,50,0.06);
        border-radius: 50%;
    }
    .hero-visual .hero-card .hc-icon { font-size: 4.2rem; display: block; margin-bottom: 14px; }
    .hero-visual .hero-card h3 {
        font-family: 'Inter', sans-serif;
        color: #1b5e20;
        font-size: 1.2rem;
        margin: 0 0 8px;
        font-weight: 700;
    }
    .hero-visual .hero-card p {
        color: #64748b;
        font-size: 0.85rem;
        margin: 0;
        line-height: 1.5;
    }
    .hero-stats {
        display: flex;
        gap: 16px;
        margin-top: 22px;
    }
    .hero-stats .hs-item {
        background: rgba(255,255,255,0.9);
        backdrop-filter: blur(8px);
        border-radius: 12px;
        padding: 14px 16px;
        text-align: center;
        flex: 1;
        border: 1px solid #e2e8f0;
        box-shadow: 0 2px 8px rgba(0,0,0,0.04);
    }
    .hero-stats .hs-val {
        font-size: 1.25rem;
        font-weight: 800;
        color: #1b5e20;
        font-family: 'Inter', sans-serif;
        letter-spacing: -0.02em;
    }
    .hero-stats .hs-lbl {
        font-size: 0.68rem;
        color: #94a3b8;
        text-transform: uppercase;
        letter-spacing: 0.6px;
        font-weight: 500;
    }

    /* ── Section Headers ── */
    .section-header {
        text-align: center;
        margin: 64px 0 36px;
    }
    .section-header h2 {
        font-family: 'Inter', sans-serif;
        font-size: 1.9rem;
        font-weight: 800;
        color: #0f172a;
        margin: 0 0 10px;
        letter-spacing: -0.03em;
    }
    .section-header p {
        color: #64748b;
        font-size: 0.98rem;
        margin: 0;
        font-family: 'Inter', sans-serif;
    }

    /* ── Features Grid ── */
    .features-grid {
        display: grid;
        grid-template-columns: repeat(3, 1fr);
        gap: 22px;
        margin: 0 0 56px;
    }
    .feature-card {
        background: #ffffff;
        border: 1px solid #f1f5f9;
        border-radius: 16px;
        padding: 30px 24px;
        transition: transform 0.25s ease, box-shadow 0.25s ease;
        position: relative;
        overflow: hidden;
    }
    .feature-card::after {
        content: '';
        position: absolute; top: 0; left: 0; right: 0; height: 3px;
        background: linear-gradient(90deg, #1b5e20, #43a047);
        opacity: 0;
        transition: opacity 0.25s;
    }
    .feature-card:hover {
        transform: translateY(-4px);
        box-shadow: 0 12px 32px rgba(0,0,0,0.08);
    }
    .feature-card:hover::after { opacity: 1; }
    .feature-card .f-icon {
        font-size: 1.8rem;
        display: inline-flex;
        align-items: center;
        justify-content: center;
        background: linear-gradient(135deg, #e8f5e9, #f1f8e9);
        width: 54px;
        height: 54px;
        border-radius: 14px;
        margin-bottom: 16px;
    }
    .feature-card h3 {
        font-family: 'Inter', sans-serif;
        font-size: 1rem;
        font-weight: 700;
        color: #1e293b;
        margin: 0 0 8px;
    }
    .feature-card p {
        color: #64748b;
        font-size: 0.85rem;
        line-height: 1.6;
        margin: 0;
    }

    /* ── Steps ── */
    .steps-row {
        display: flex;
        justify-content: center;
        gap: 16px;
        flex-wrap: wrap;
        margin-bottom: 56px;
        position: relative;
    }
    .step-card {
        background: #ffffff;
        border: 1px solid #f1f5f9;
        border-radius: 16px;
        padding: 28px 20px;
        text-align: center;
        flex: 1;
        min-width: 155px;
        max-width: 195px;
        transition: transform 0.2s, box-shadow 0.2s;
    }
    .step-card:hover {
        transform: translateY(-3px);
        box-shadow: 0 8px 24px rgba(0,0,0,0.06);
    }
    .step-card .step-num {
        background: linear-gradient(135deg, #1b5e20, #2e7d32);
        color: white;
        width: 32px; height: 32px;
        border-radius: 50%;
        display: inline-flex;
        align-items: center;
        justify-content: center;
        font-weight: 700;
        font-size: 0.82rem;
        margin-bottom: 12px;
        box-shadow: 0 2px 8px rgba(27,94,32,0.25);
    }
    .step-card .step-icon { font-size: 1.7rem; display: block; margin-bottom: 10px; }
    .step-card h4 {
        font-family: 'Inter', sans-serif;
        font-size: 0.9rem;
        font-weight: 700;
        color: #1e293b;
        margin: 0 0 4px;
    }
    .step-card p { font-size: 0.76rem; color: #94a3b8; margin: 0; font-weight: 500; }

    /* ── Dual Cards ── */
    .dual-section {
        display: grid;
        grid-template-columns: 1fr 1fr;
        gap: 28px;
        margin-bottom: 56px;
    }
    .dual-card {
        border: 1px solid #f1f5f9;
        border-radius: 16px;
        padding: 32px 28px;
        background: #fff;
        transition: box-shadow 0.2s;
    }
    .dual-card:hover { box-shadow: 0 8px 24px rgba(0,0,0,0.05); }
    .dual-card h3 {
        font-family: 'Inter', sans-serif;
        font-size: 1.1rem;
        font-weight: 700;
        margin: 0 0 16px;
        color: #1e293b;
    }
    .dual-card ul { list-style: none; padding: 0; margin: 0; }
    .dual-card ul li {
        padding: 8px 0;
        color: #475569;
        font-size: 0.9rem;
        display: flex;
        align-items: center;
        gap: 10px;
        font-family: 'Inter', sans-serif;
    }
    .dual-card ul li::before {
        content: '\\2713';
        color: #fff;
        font-weight: 700;
        font-size: 0.65rem;
        background: #2e7d32;
        width: 20px; height: 20px;
        border-radius: 50%;
        display: inline-flex;
        align-items: center;
        justify-content: center;
        flex-shrink: 0;
    }

    /* ── CTA Section ── */
    .cta-section {
        text-align: center;
        background: linear-gradient(135deg, #0f3d12, #1b5e20, #2e7d32);
        border-radius: 20px;
        padding: 48px 36px;
        margin: 24px 0 44px;
        position: relative;
        overflow: hidden;
    }
    .cta-section::before {
        content: '';
        position: absolute; top: -60px; right: -60px;
        width: 200px; height: 200px;
        background: rgba(255,255,255,0.04);
        border-radius: 50%;
    }
    .cta-section::after {
        content: '';
        position: absolute; bottom: -40px; left: -40px;
        width: 160px; height: 160px;
        background: rgba(255,255,255,0.03);
        border-radius: 50%;
    }
    .cta-section h2 {
        color: white; font-family: 'Inter', sans-serif;
        font-size: 1.7rem; font-weight: 800; margin: 0 0 10px;
        letter-spacing: -0.02em;
        position: relative; z-index: 1;
    }
    .cta-section p {
        color: rgba(255,255,255,0.8); font-size: 0.98rem; margin: 0 0 22px;
        font-family: 'Inter', sans-serif;
        position: relative; z-index: 1;
    }

    /* ── Footer ── */
    .footer-bar {
        display: flex; justify-content: space-between; align-items: center;
        padding: 20px 0; border-top: 1px solid #f1f5f9;
        margin-top: 12px; color: #94a3b8; font-size: 0.78rem;
        font-family: 'Inter', sans-serif;
    }
    .footer-bar a { color: #94a3b8; text-decoration: none; margin-left: 18px; font-weight: 500; }
    .footer-bar a:hover { color: #1b5e20; }

    /* ── CTA Button ── */
    .home-cta-btn { display: flex; justify-content: center; }
    .home-cta-btn button {
        max-width: 280px !important;
        border-radius: 10px !important;
        padding: 0.6rem 2.2rem !important;
        font-weight: 700 !important;
        font-size: 0.92rem !important;
        letter-spacing: 0.01em !important;
        transition: all 0.25s ease !important;
    }
    .home-cta-btn button:hover {
        transform: translateY(-2px) !important;
        box-shadow: 0 8px 24px rgba(27,94,32,0.25) !important;
    }
</style>
"""


def render_home_page():
    """Render the professional landing page."""
    init_language()
    st.markdown(_HOME_CSS, unsafe_allow_html=True)

    # Language selector for non-authenticated landing page
    with st.container():
        _, lang_col = st.columns([5, 1])
        with lang_col:
            render_language_selector()

    # Navbar
    st.markdown(f"""
    <div class="nav-bar">
        <div class="nav-brand">
            <span class="nav-logo">&#127806;</span>
            <h2>AgriLend AI</h2>
        </div>
        <div class="nav-links">
            <a href="#features">{t('home_features')}</a>
            <a href="#how-it-works">{t('home_how_it_works')}</a>
            <a href="#about">{t('home_about')}</a>
        </div>
    </div>
    """, unsafe_allow_html=True)

    # Hero
    st.markdown(f"""
    <div class="hero">
        <div class="hero-text">
            <span class="badge">{t('home_badge')}</span>
            <h1>{t('home_hero_title')}</h1>
            <p>{t('home_hero_desc')}</p>
        </div>
        <div class="hero-visual">
            <div class="hero-card">
                <span class="hc-icon">&#127806;</span>
                <h3>{t('home_risk_scoring')}</h3>
                <p>{t('home_risk_desc')}</p>
            </div>
            <div class="hero-stats">
                <div class="hs-item"><div class="hs-val">99.2%</div><div class="hs-lbl">{t('home_accuracy')}</div></div>
                <div class="hs-item"><div class="hs-val">5K+</div><div class="hs-lbl">{t('home_farmers')}</div></div>
                <div class="hs-item"><div class="hs-val">&#8377;50Cr</div><div class="hs-lbl">{t('home_processed')}</div></div>
            </div>
        </div>
    </div>
    """, unsafe_allow_html=True)

    # Get Started
    st.markdown('<div class="home-cta-btn">', unsafe_allow_html=True)
    if st.button(t('home_get_started'), type="primary", key="get_started"):
        go_to_login()
        st.rerun()
    st.markdown('</div>', unsafe_allow_html=True)

    # Features
    st.markdown(f"""
    <div id="features"></div>
    <div class="section-header">
        <h2>{t('home_everything_you_need')}</h2>
        <p>{t('home_everything_desc')}</p>
    </div>
    <div class="features-grid">
        <div class="feature-card">
            <span class="f-icon">&#129302;</span>
            <h3>{t('home_ai_risk')}</h3>
            <p>{t('home_ai_risk_desc')}</p>
        </div>
        <div class="feature-card">
            <span class="f-icon">&#127782;&#65039;</span>
            <h3>{t('home_weather')}</h3>
            <p>{t('home_weather_desc')}</p>
        </div>
        <div class="feature-card">
            <span class="f-icon">&#128202;</span>
            <h3>{t('home_commodity')}</h3>
            <p>{t('home_commodity_desc')}</p>
        </div>
        <div class="feature-card">
            <span class="f-icon">&#128240;</span>
            <h3>{t('home_news')}</h3>
            <p>{t('home_news_desc')}</p>
        </div>
        <div class="feature-card">
            <span class="f-icon">&#128196;</span>
            <h3>{t('home_digilocker')}</h3>
            <p>{t('home_digilocker_desc')}</p>
        </div>
        <div class="feature-card">
            <span class="f-icon">&#128172;</span>
            <h3>{t('home_assistant')}</h3>
            <p>{t('home_assistant_desc')}</p>
        </div>
    </div>
    """, unsafe_allow_html=True)

    # How It Works
    st.markdown(f"""
    <div id="how-it-works"></div>
    <div class="section-header">
        <h2>{t('home_how_title')}</h2>
        <p>{t('home_how_desc')}</p>
    </div>
    <div class="steps-row">
        <div class="step-card">
            <div class="step-num">1</div>
            <span class="step-icon">&#128100;</span>
            <h4>{t('home_step_register')}</h4>
            <p>{t('home_step_register_desc')}</p>
        </div>
        <div class="step-card">
            <div class="step-num">2</div>
            <span class="step-icon">&#128196;</span>
            <h4>{t('home_step_upload')}</h4>
            <p>{t('home_step_upload_desc')}</p>
        </div>
        <div class="step-card">
            <div class="step-num">3</div>
            <span class="step-icon">&#129302;</span>
            <h4>{t('home_step_ai')}</h4>
            <p>{t('home_step_ai_desc')}</p>
        </div>
        <div class="step-card">
            <div class="step-num">4</div>
            <span class="step-icon">&#128203;</span>
            <h4>{t('home_step_risk')}</h4>
            <p>{t('home_step_risk_desc')}</p>
        </div>
        <div class="step-card">
            <div class="step-num">5</div>
            <span class="step-icon">&#9989;</span>
            <h4>{t('home_step_funded')}</h4>
            <p>{t('home_step_funded_desc')}</p>
        </div>
    </div>
    """, unsafe_allow_html=True)

    # For Whom
    st.markdown(f"""
    <div id="about"></div>
    <div class="section-header">
        <h2>{t('home_built_for')}</h2>
        <p>{t('home_built_desc')}</p>
    </div>
    <div class="dual-section">
        <div class="dual-card" style="border-left: 4px solid #2e7d32;">
            <h3>&#129489;&#8205;&#127806; {t('home_for_farmers')}</h3>
            <ul>
                <li>{t('home_farmer_f1')}</li>
                <li>{t('home_farmer_f2')}</li>
                <li>{t('home_farmer_f3')}</li>
                <li>{t('home_farmer_f4')}</li>
                <li>{t('home_farmer_f5')}</li>
            </ul>
        </div>
        <div class="dual-card" style="border-left: 4px solid #1565c0;">
            <h3>&#127974; {t('home_for_lenders')}</h3>
            <ul>
                <li>{t('home_lender_f1')}</li>
                <li>{t('home_lender_f2')}</li>
                <li>{t('home_lender_f3')}</li>
                <li>{t('home_lender_f4')}</li>
                <li>{t('home_lender_f5')}</li>
            </ul>
        </div>
    </div>
    """, unsafe_allow_html=True)

    # CTA Section
    st.markdown(f"""
    <div class="cta-section">
        <h2>{t('home_cta_title')}</h2>
        <p>{t('home_cta_desc')}</p>
    </div>
    """, unsafe_allow_html=True)

    st.markdown('<div class="home-cta-btn">', unsafe_allow_html=True)
    if st.button(t('home_login_register'), type="primary", key="cta_login"):
        go_to_login()
        st.rerun()
    st.markdown('</div>', unsafe_allow_html=True)

    # Footer
    st.markdown("""
    <div class="footer-bar">
        <span>&copy; 2026 AgriLend AI &mdash; Built for the AI Hackathon</span>
        <span>
            <a href="#">Powered by ML</a>
            <a href="#">OpenWeatherMap</a>
            <a href="#">DigiLocker</a>
        </span>
    </div>
    """, unsafe_allow_html=True)
