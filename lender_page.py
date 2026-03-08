import streamlit as st
from risk_prediction import predict_risk
from document_processing import get_all_stored_verifications
from weather_api import get_weather_data
from commodity_api import get_commodity_price, get_price_risk_signal, DEMO_PRICES
from news_sentiment import get_relevant_news, get_overall_sentiment_signal, render_news_section
from loan_backend import (
    get_all_applications, get_application_stats, update_application_status,
    update_application_risk,
)
from translations import t

CROP_OPTIONS = [
    "Wheat", "Rice", "Maize", "Cotton", "Sugarcane", "Soybean", "Groundnut",
    "Mustard", "Barley", "Potato", "Onion", "Tomato", "Jowar", "Bajra", "Coffee", "Tea",
]
CROP_CODE_MAP = {name: i + 1 for i, name in enumerate(CROP_OPTIONS)}

# Force dark-text CSS that overrides Streamlit theme
_LENDER_CSS = """
<style>
    .kpi-card {
        border-radius: 14px; padding: 22px; text-align: center;
        box-shadow: 0 2px 8px rgba(0,0,0,0.04);
        transition: transform 0.2s, box-shadow 0.2s;
        position: relative; overflow: hidden;
    }
    .kpi-card:hover { transform: translateY(-2px); box-shadow: 0 6px 20px rgba(0,0,0,0.08); }
    .kpi-card .kpi-label {
        font-size: 0.82rem; color: #64748b !important;
        font-family: 'Inter', sans-serif; font-weight: 500;
        letter-spacing: 0.02em;
    }
    .kpi-card .kpi-value {
        font-size: 1.8rem; font-weight: 800;
        font-family: 'Inter', sans-serif;
        letter-spacing: -0.02em;
    }
    .stat-box {
        border-radius: 12px; padding: 16px; text-align: center;
        box-shadow: 0 1px 4px rgba(0,0,0,0.03);
        transition: transform 0.2s;
    }
    .stat-box:hover { transform: translateY(-2px); }
    .stat-box .stat-icon { font-size: 2rem; }
    .stat-box .stat-num {
        font-weight: 800; font-size: 1.5rem; color: #1e293b !important;
        font-family: 'Inter', sans-serif;
    }
    .stat-box .stat-lbl {
        color: #64748b !important; font-size: 0.82rem;
        font-family: 'Inter', sans-serif; font-weight: 500;
    }
    .risk-box {
        border-radius: 12px; padding: 18px; text-align: center;
        box-shadow: 0 1px 4px rgba(0,0,0,0.03);
        transition: transform 0.2s;
    }
    .risk-box:hover { transform: translateY(-2px); }
    .risk-box .risk-label {
        font-size: 0.82rem; color: #64748b !important;
        font-family: 'Inter', sans-serif; font-weight: 500;
    }
    .risk-box .risk-num {
        font-size: 2rem; font-weight: 800;
        font-family: 'Inter', sans-serif;
    }
    .risk-box .risk-pct {
        font-size: 0.78rem; color: #94a3b8 !important;
        font-family: 'Inter', sans-serif;
    }
    .alert-row {
        border-radius: 12px; padding: 12px 18px; margin: 8px 0;
        transition: transform 0.15s;
        font-family: 'Inter', sans-serif;
    }
    .alert-row:hover { transform: translateX(4px); }
    .alert-row strong { color: #1e293b !important; }
    .alert-row span { color: #475569 !important; font-size: 0.88rem; }
    .price-card {
        background: #ffffff; border: 1px solid #f1f5f9;
        border-radius: 12px; padding: 14px; margin: 6px 0;
        box-shadow: 0 1px 4px rgba(0,0,0,0.03);
    }
    .price-card strong { color: #1e293b !important; }
    .price-card span { color: #475569 !important; }
</style>
"""


def render_lender_page():
    """Render the complete lender dashboard."""
    user = st.session_state.user_info

    st.markdown(_LENDER_CSS, unsafe_allow_html=True)

    # ── Sidebar ──
    with st.sidebar:
        st.markdown(f"### 🏦 {user['name']}")
        st.caption(f"🏢 {user.get('branch', 'N/A')} | {user.get('designation', user.get('role', 'N/A'))}")
        st.divider()

        st.markdown(f"### {t('lender_sections')}")
        section = st.radio(
            "Navigate",
            [t('lender_nav_overview'), t('lender_nav_apps'), t('lender_nav_risk'),
             t('lender_nav_docs'), t('lender_nav_market')],
            label_visibility="collapsed",
        )

        st.divider()
        st.markdown(f"### {t('lender_api_keys')}")
        st.session_state["openweather_api_key"] = st.text_input(
            "OpenWeatherMap Key", type="password", key="lw_key"
        )
        st.session_state["commodity_api_key"] = st.text_input(
            "Commodity Price Key", type="password", key="lc_key"
        )

    # ── Header ──
    st.markdown(f"""
    <div style="background: linear-gradient(135deg, #062a5e 0%, #0d47a1 50%, #1565c0 100%); color: white;
        padding: 20px 28px; border-radius: 14px; margin-bottom: 24px;
        box-shadow: 0 4px 20px rgba(13,71,161,0.2); position: relative; overflow: hidden;">
        <div style="position:absolute; top:-30px; right:-30px; width:120px; height:120px;
            background:rgba(255,255,255,0.04); border-radius:50%;"></div>
        <h3 style="margin:0; color:white; font-family:'Inter',sans-serif; font-weight:800;
            font-size:1.25rem; letter-spacing:-0.02em;">{t('lender_dashboard_title')}</h3>
        <p style="margin:6px 0 0; opacity:0.85; font-family:'Inter',sans-serif;
            font-size:0.88rem;">{t('lender_dashboard_desc')}</p>
    </div>
    """, unsafe_allow_html=True)

    if t('lender_nav_overview') in section:
        _render_overview()
    elif t('lender_nav_apps') in section:
        _render_applications()
    elif t('lender_nav_risk') in section:
        _render_risk_analyzer()
    elif t('lender_nav_docs') in section:
        _render_doc_verifications()
    elif t('lender_nav_market') in section:
        _render_market_intel()


# ═══════════════════════════════════════════════════════════════
#  OVERVIEW
# ═══════════════════════════════════════════════════════════════

def _render_overview():
    st.markdown(f"## {t('lender_overview')}")

    stats = get_application_stats()
    apps = get_all_applications()

    if stats["total"] == 0:
        st.info(t('lender_no_apps'))
        return

    # KPI Cards
    c1, c2, c3, c4 = st.columns(4)
    kpis = [
        (c1, t('lender_total_apps'), str(stats["total"]), "#1565c0", "#e3f2fd"),
        (c2, t('lender_portfolio_val'), f"₹{stats['total_amount']:,.0f}", "#2e7d32", "#e8f5e9"),
        (c3, t('lender_avg_risk'), f"{stats['avg_risk']:.1f}%", "#f57f17", "#fff3e0"),
        (c4, t('lender_high_risk_alerts'), str(stats["high_risk"]), "#c62828", "#ffebee"),
    ]
    for col, title, value, color, bg in kpis:
        with col:
            st.markdown(f"""
            <div class="kpi-card" style="background:{bg}; border-left:5px solid {color};">
                <div class="kpi-label">{title}</div>
                <div class="kpi-value" style="color:{color};">{value}</div>
            </div>""", unsafe_allow_html=True)

    st.write("")

    # Status breakdown
    c5, c6, c7 = st.columns(3)
    for col, icon, count, label, bg in [
        (c5, "📋", stats["pending"], t('lender_pending_review'), "#e3f2fd"),
        (c6, "✅", stats["approved"], t('lender_approved'), "#e8f5e9"),
        (c7, "❌", stats["rejected"], t('lender_rejected'), "#ffebee"),
    ]:
        with col:
            st.markdown(f"""
            <div class="stat-box" style="background:{bg};">
                <div class="stat-icon">{icon}</div>
                <div class="stat-num">{count}</div>
                <div class="stat-lbl">{label}</div>
            </div>""", unsafe_allow_html=True)

    st.divider()

    # Risk distribution
    st.markdown(f"### {t('lender_risk_dist')}")
    rc1, rc2, rc3 = st.columns(3)
    total = stats["total"]
    for col, emoji, count, label, color, bg in [
        (rc1, "🟢", stats["low_risk"], t('lender_low_risk'), "#2e7d32", "#e8f5e9"),
        (rc2, "🟡", stats["medium_risk"], t('lender_medium_risk'), "#f57f17", "#fff3e0"),
        (rc3, "🔴", stats["high_risk"], t('lender_high_risk'), "#c62828", "#ffebee"),
    ]:
        pct = (count / total * 100) if total else 0
        with col:
            st.markdown(f"""
            <div class="risk-box" style="background:{bg};">
                <div class="risk-label">{emoji} {label}</div>
                <div class="risk-num" style="color:{color};">{count}</div>
                <div class="risk-pct">{pct:.0f}% of portfolio</div>
            </div>""", unsafe_allow_html=True)

    st.divider()

    # Recent alerts
    st.markdown(f"### {t('lender_recent_alerts')}")
    risky = [a for a in apps if a.get("category") in ("HIGH RISK", "MEDIUM RISK")]
    if not risky:
        risk_unanalyzed = [a for a in apps if a.get("category") is None]
        if risk_unanalyzed:
            st.warning(f"⚠️ {len(risk_unanalyzed)} application(s) pending risk analysis. "
                       f"Go to **Loan Applications** to run analysis.")
        else:
            st.success(t('lender_no_alerts'))
    else:
        risky.sort(key=lambda x: x.get("risk90") or 0, reverse=True)
        for app in risky[:5]:
            is_high = app.get("category") == "HIGH RISK"
            icon = "🔴" if is_high else "🟡"
            bg = "#ffebee" if is_high else "#fff3e0"
            border_c = "#c62828" if is_high else "#f57f17"
            risk_val = app.get("risk90", "N/A")
            st.markdown(f"""
            <div class="alert-row" style="background:{bg}; border-left:4px solid {border_c};">
                {icon} <strong>{app['farmer']}</strong>
                <span>({app.get('district','')}, {app.get('state','')}) —
                {app.get('crop','')} — Risk: {risk_val}% —
                ₹{app.get('amount',0):,} — <em>{app['status']}</em></span>
            </div>""", unsafe_allow_html=True)


# ═══════════════════════════════════════════════════════════════
#  LOAN APPLICATIONS — real-time from backend
# ═══════════════════════════════════════════════════════════════

def _render_applications():
    st.markdown(f"## {t('lender_apps_title')}")

    apps = get_all_applications()

    if not apps:
        st.info(t('lender_no_apps'))
        return

    # Filters
    fc1, fc2, fc3 = st.columns(3)
    with fc1:
        status_filter = st.selectbox("Status", ["All", "Under Review", "Approved", "Rejected"], key="l_sf")
    with fc2:
        risk_filter = st.selectbox("Risk Level",
                                   ["All", "Not Analyzed", "LOW RISK", "MEDIUM RISK", "HIGH RISK"], key="l_rf")
    with fc3:
        sort_by = st.selectbox("Sort By", ["Date (newest)", "Risk (highest)", "Amount (highest)"], key="l_sort")

    # Apply filters
    filtered = apps[:]
    if status_filter != "All":
        filtered = [a for a in filtered if a["status"] == status_filter]
    if risk_filter == "Not Analyzed":
        filtered = [a for a in filtered if a.get("category") is None]
    elif risk_filter != "All":
        filtered = [a for a in filtered if a.get("category") == risk_filter]

    if "Risk" in sort_by:
        filtered.sort(key=lambda x: x.get("risk90") or 0, reverse=True)
    elif "Amount" in sort_by:
        filtered.sort(key=lambda x: x.get("amount", 0), reverse=True)

    st.caption(f"Showing {len(filtered)} of {len(apps)} application(s)")

    for app in filtered:
        cat = app.get("category")
        risk90 = app.get("risk90")

        if cat == "HIGH RISK":
            row_icon = "🔴"
        elif cat == "MEDIUM RISK":
            row_icon = "🟡"
        elif cat == "LOW RISK":
            row_icon = "🟢"
        else:
            row_icon = "⚪"

        risk_display = f"{risk90}%" if risk90 is not None else "Not analyzed"

        with st.expander(f"{row_icon} {app['id']} — {app['farmer']} — ₹{app.get('amount',0):,}"):
            # Details
            ic1, ic2, ic3 = st.columns(3)
            with ic1:
                st.markdown(f"**Farmer:** {app['farmer']}")
                st.markdown(f"**Location:** {app.get('district','')}, {app.get('state','')}")
                st.markdown(f"**Phone:** {app.get('phone', 'N/A')}")
            with ic2:
                st.markdown(f"**Crop:** {app.get('crop','')}")
                st.markdown(f"**Land:** {app.get('land', 0)} acres")
                st.markdown(f"**Production:** {app.get('production', 0):,.0f} tonnes")
            with ic3:
                st.markdown(f"**Amount:** ₹{app.get('amount',0):,}")
                st.markdown(f"**Date:** {app.get('date','')}")
                st.markdown(f"**Docs Verified:** {'✅ Yes' if app.get('docs_verified') else '❌ No'}")

            # Risk info
            if cat:
                cat_color = "#c62828" if cat == "HIGH RISK" else "#f57f17" if cat == "MEDIUM RISK" else "#2e7d32"
                rc1, rc2, rc3, rc4 = st.columns(4)
                with rc1:
                    st.markdown(f"""
                    <div style="background:#ffffff; border:1px solid #f1f5f9; border-radius:12px;
                        padding:12px; text-align:center; box-shadow:0 1px 4px rgba(0,0,0,0.03);">
                        <div style="font-size:0.78rem; color:#64748b; font-family:'Inter',sans-serif;">30-Day Risk</div>
                        <div style="font-size:1.3rem; font-weight:800; color:#1e293b;
                            font-family:'Inter',sans-serif;">{app.get('risk30','N/A')}%</div>
                    </div>""", unsafe_allow_html=True)
                with rc2:
                    st.markdown(f"""
                    <div style="background:#ffffff; border:1px solid #f1f5f9; border-radius:12px;
                        padding:12px; text-align:center; box-shadow:0 1px 4px rgba(0,0,0,0.03);">
                        <div style="font-size:0.78rem; color:#64748b; font-family:'Inter',sans-serif;">60-Day Risk</div>
                        <div style="font-size:1.3rem; font-weight:800; color:#1e293b;
                            font-family:'Inter',sans-serif;">{app.get('risk60','N/A')}%</div>
                    </div>""", unsafe_allow_html=True)
                with rc3:
                    st.markdown(f"""
                    <div style="background:#ffffff; border:1px solid #f1f5f9; border-radius:12px;
                        padding:12px; text-align:center; box-shadow:0 1px 4px rgba(0,0,0,0.03);">
                        <div style="font-size:0.78rem; color:#64748b; font-family:'Inter',sans-serif;">90-Day Risk</div>
                        <div style="font-size:1.3rem; font-weight:800; color:{cat_color};
                            font-family:'Inter',sans-serif;">{risk90}%</div>
                    </div>""", unsafe_allow_html=True)
                with rc4:
                    st.markdown(f"""
                    <div style="background:#ffffff; border:1px solid #f1f5f9; border-radius:12px;
                        padding:12px; text-align:center; box-shadow:0 1px 4px rgba(0,0,0,0.03);">
                        <div style="font-size:0.78rem; color:#64748b; font-family:'Inter',sans-serif;">Category</div>
                        <div style="font-size:1.05rem; font-weight:800; color:{cat_color};
                            font-family:'Inter',sans-serif;">{cat}</div>
                    </div>""", unsafe_allow_html=True)
            else:
                # Run risk analysis button
                if st.button(f"🔍 Run Risk Analysis", key=f"analyze_{app['id']}",
                             use_container_width=True):
                    crop_code = CROP_CODE_MAP.get(app.get("crop", ""), 1)
                    prod = app.get("production", 1000)
                    price = app.get("price", 2000)
                    rain = app.get("rainfall", 800)
                    r30, r60, r90, cat_result, rec = predict_risk(crop_code, prod, price, rain)
                    update_application_risk(app["id"], r30, r60, r90, cat_result)
                    st.success(f"Risk analysis complete: {cat_result} ({r90}%)")
                    st.rerun()

            st.divider()

            # Action buttons
            status = app["status"]
            if status == "Under Review":
                bc1, bc2, bc3 = st.columns(3)
                with bc1:
                    if st.button(t('lender_approve'), key=f"approve_{app['id']}", use_container_width=True):
                        lender = st.session_state.user_info.get("name", "")
                        update_application_status(app["id"], "Approved", reviewed_by=lender)
                        st.success(f"Application {app['id']} approved!")
                        st.rerun()
                with bc2:
                    if st.button(t('lender_reject'), key=f"reject_{app['id']}", use_container_width=True):
                        lender = st.session_state.user_info.get("name", "")
                        update_application_status(app["id"], "Rejected", reviewed_by=lender)
                        st.error(f"Application {app['id']} rejected.")
                        st.rerun()
                with bc3:
                    if st.button(t('lender_contact'), key=f"contact_{app['id']}",
                                 use_container_width=True):
                        st.info(f"Notification sent to {app['farmer']}.")
            else:
                reviewed_by = app.get("reviewed_by", "N/A")
                reviewed_at = app.get("reviewed_at", "N/A")
                stat_color = "#2e7d32" if status == "Approved" else "#c62828"
                st.markdown(f"""
                <div style="background:#ffffff; border:1px solid #e2e8f0; border-radius:12px;
                    padding:12px 16px; border-left:4px solid {stat_color};">
                    <strong style="color:{stat_color}; font-family:'Inter',sans-serif;">{status}</strong>
                    <span style="color:#64748b; font-family:'Inter',sans-serif; font-size:0.88rem;"> — Reviewed by {reviewed_by} on {reviewed_at}</span>
                </div>""", unsafe_allow_html=True)


# ═══════════════════════════════════════════════════════════════
#  RISK ANALYZER
# ═══════════════════════════════════════════════════════════════

def _render_risk_analyzer():
    st.markdown(f"## {t('lender_risk_analyzer')}")
    st.markdown(t('lender_risk_desc'))

    col1, col2 = st.columns(2)
    with col1:
        crop_name = st.selectbox("Crop", options=CROP_OPTIONS, key="la_crop")
        production = st.number_input("Production (tonnes)", min_value=0.0,
                                     value=1000.0, step=100.0, key="la_prod")
        district = st.text_input("District (for weather)", value="Kanpur", key="la_dist")
    with col2:
        price = st.number_input("Market Price (₹/quintal)", min_value=0,
                                value=2000, step=100, key="la_price")
        rainfall = st.number_input("Rainfall (mm)", min_value=0,
                                   value=800, step=50, key="la_rain")
        state = st.text_input("State (for news)", value="Uttar Pradesh", key="la_state")

    if st.button(t('lender_run_analysis'), key="la_btn",
                 use_container_width=True, type="primary"):
        crop_code = CROP_CODE_MAP.get(crop_name, 1)

        with st.spinner("Running AI risk engine..."):
            risk30, risk60, risk90, category, rec = predict_risk(crop_code, production, price, rainfall)

        # Risk timeline
        st.markdown("### ⏱️ Default Probability Timeline")
        c1, c2, c3 = st.columns(3)
        for col, (label, val, thresh) in zip(
            [c1, c2, c3],
            [("30-Day Risk", risk30, 40), ("60-Day Risk", risk60, 50), ("90-Day Risk", risk90, 60)]
        ):
            is_high = val > thresh
            color = "#c62828" if is_high else "#2e7d32"
            bg = "#ffebee" if is_high else "#e8f5e9"
            border = "#ef9a9a" if is_high else "#a5d6a7"
            tag = "⚠️ High" if is_high else "✅ Normal"
            with col:
                st.markdown(f"""
                <div style="background:{bg}; border-radius:14px; padding:22px;
                    text-align:center; border:1px solid {border};
                    box-shadow:0 2px 8px rgba(0,0,0,0.04); transition:transform 0.2s;">
                    <div style="font-size:0.82rem; color:#64748b; font-family:'Inter',sans-serif;
                        font-weight:500;">{label}</div>
                    <div style="font-size:2.2rem; font-weight:800; color:{color};
                        font-family:'Inter',sans-serif; letter-spacing:-0.02em;">{val}%</div>
                    <div style="font-size:0.78rem; color:#94a3b8; font-family:'Inter',sans-serif;">{tag}</div>
                </div>""", unsafe_allow_html=True)

        st.write("")
        if category == "HIGH RISK":
            st.error(f"🔴 **{category}** — {rec}")
        elif category == "MEDIUM RISK":
            st.warning(f"🟡 **{category}** — {rec}")
        else:
            st.success(f"🟢 **{category}** — {rec}")

        st.divider()

        # Multi-factor analysis
        st.markdown("### 📊 Multi-Factor Risk Summary")

        weather_data = get_weather_data(district,
                                        st.session_state.get("openweather_api_key", ""))
        drought_risk = weather_data.get("drought_risk", "N/A")
        flood_risk = weather_data.get("flood_risk", "N/A")

        price_data = get_commodity_price(crop_name,
                                         st.session_state.get("commodity_api_key", ""))
        price_risk, price_msg = get_price_risk_signal(price_data)

        news_list = get_relevant_news(crop=crop_name, state=state, district=district)
        news_level, news_score, news_msg = get_overall_sentiment_signal(news_list)

        factors = [
            ("🤖 ML Model", category),
            ("🌵 Drought", drought_risk),
            ("🌊 Flood", flood_risk),
            ("💰 Price", price_risk),
            ("📰 News", news_level),
        ]

        factor_cols = st.columns(5)
        for col, (name, level) in zip(factor_cols, factors):
            with col:
                is_bad = level in ("HIGH", "HIGH RISK", "NEGATIVE")
                is_mid = level in ("MEDIUM", "MEDIUM RISK", "MIXED")
                color = "#c62828" if is_bad else "#f57f17" if is_mid else "#2e7d32"
                bg = "#ffebee" if is_bad else "#fff3e0" if is_mid else "#e8f5e9"
                border = "#ef9a9a" if is_bad else "#ffe082" if is_mid else "#a5d6a7"
                icon = "🔴" if is_bad else "🟡" if is_mid else "🟢"
                st.markdown(f"""
                <div style="background:{bg}; border:1px solid {border}; border-radius:14px;
                    padding:16px; text-align:center; box-shadow:0 1px 4px rgba(0,0,0,0.03);
                    transition:transform 0.2s;">
                    <div style="font-size:0.78rem; color:#64748b; font-family:'Inter',sans-serif;
                        font-weight:500;">{name}</div>
                    <div style="font-size:1.3rem; font-weight:800; color:{color};
                        font-family:'Inter',sans-serif;">{icon} {level}</div>
                </div>""", unsafe_allow_html=True)

        high_count = sum(1 for _, v in factors if v in ("HIGH", "HIGH RISK", "NEGATIVE"))
        mid_count = sum(1 for _, v in factors if v in ("MEDIUM", "MEDIUM RISK", "MIXED"))
        low_count = 5 - high_count - mid_count

        st.write("")
        if high_count >= 3:
            st.error("🚨 **CRITICAL:** Multiple high-risk factors. Loan not recommended.")
        elif high_count >= 1:
            st.warning("⚠️ **CAUTION:** Some risk factors elevated. Conditional approval possible.")
        else:
            st.success("✅ All risk factors acceptable. Loan recommended for approval.")

        st.divider()

        # ── Loan Decision Summary ──
        st.markdown("### 📋 Loan Decision Summary")

        # Determine loan recommendation
        if risk90 <= 30 and high_count == 0:
            decision = "APPROVE"
            decision_color = "#2e7d32"
            decision_bg = "#e8f5e9"
            decision_icon = "✅"
            decision_text = "Loan Recommended for Approval"
            decision_detail = ("The borrower presents a low risk profile across all factors. "
                               "Repayment probability is high with minimal default concern.")
        elif risk90 <= 50 and high_count <= 1:
            decision = "CONDITIONAL APPROVE"
            decision_color = "#f57f17"
            decision_bg = "#fff3e0"
            decision_icon = "⚠️"
            decision_text = "Conditional Approval — With Safeguards"
            decision_detail = ("Moderate risk detected. Loan can be approved with conditions such as "
                               "reduced loan amount, higher interest rate, or collateral requirement.")
        elif risk90 <= 70 and high_count <= 2:
            decision = "REVIEW REQUIRED"
            decision_color = "#e65100"
            decision_bg = "#fff3e0"
            decision_icon = "🔎"
            decision_text = "Further Review Required"
            decision_detail = ("Elevated risk factors need manual assessment. Consider requesting "
                               "additional documentation, guarantor, or crop insurance proof before proceeding.")
        else:
            decision = "REJECT"
            decision_color = "#c62828"
            decision_bg = "#ffebee"
            decision_icon = "❌"
            decision_text = "Loan Not Recommended"
            decision_detail = ("High default probability across multiple factors. Loan disbursement "
                               "is not advisable under current conditions. Suggest alternative support programs.")

        st.markdown(f"""
        <div style="background:{decision_bg}; border:2px solid {decision_color}; border-radius:16px;
            padding:24px; text-align:center; margin-bottom:18px;
            box-shadow:0 4px 16px rgba(0,0,0,0.06);">
            <div style="font-size:2.2rem; margin-bottom:4px;">{decision_icon}</div>
            <div style="font-size:1.35rem; font-weight:800; color:{decision_color}; margin:4px 0;
                font-family:'Inter',sans-serif; letter-spacing:-0.02em;">
                {decision_text}
            </div>
            <div style="font-size:0.92rem; color:#475569; max-width:600px; margin:6px auto 0;
                font-family:'Inter',sans-serif; line-height:1.6;">
                {decision_detail}
            </div>
        </div>
        """, unsafe_allow_html=True)

        # ── Repayment Assessment ──
        st.markdown("### 💰 Repayment Situation Assessment")

        # Calculate repayment metrics
        expected_revenue = production * (price / 10)  # price is per quintal, production in tonnes
        repay_ratio = expected_revenue / max(price, 1)  # revenue-to-price ratio

        if risk90 <= 25:
            repay_prob = "90–95%"
            repay_label = "Very High"
            repay_color = "#2e7d32"
            repay_outlook = ("Strong repayment outlook. Farmer's expected crop revenue significantly "
                             "covers the loan obligation. Weather and market conditions are favorable.")
        elif risk90 <= 45:
            repay_prob = "75–90%"
            repay_label = "High"
            repay_color = "#388e3c"
            repay_outlook = ("Good repayment capacity. Minor risks exist but the borrower's production "
                             "and market conditions support timely repayment with standard monitoring.")
        elif risk90 <= 65:
            repay_prob = "50–75%"
            repay_label = "Moderate"
            repay_color = "#f57f17"
            repay_outlook = ("Moderate repayment capacity. External factors like weather volatility or "
                             "price fluctuations could impact repayment. Recommend closer monitoring "
                             "and possibly a structured repayment schedule.")
        elif risk90 <= 80:
            repay_prob = "25–50%"
            repay_label = "Low"
            repay_color = "#e65100"
            repay_outlook = ("Weak repayment prospects. Multiple adverse factors reduce farmer income "
                             "potential. Consider partial disbursement, crop insurance mandate, or "
                             "restructured smaller loan with milestone-based releases.")
        else:
            repay_prob = "Below 25%"
            repay_label = "Very Low"
            repay_color = "#c62828"
            repay_outlook = ("Critical repayment risk. Current conditions suggest the borrower will "
                             "likely face difficulty repaying. Debt restructuring or government subsidy "
                             "programs should be explored instead of fresh credit.")

        # Repayment cards
        rp1, rp2, rp3 = st.columns(3)
        with rp1:
            st.markdown(f"""
            <div style="background:#ffffff; border:1px solid #f1f5f9; border-radius:14px; padding:18px;
                text-align:center; border-left:4px solid {repay_color};
                box-shadow:0 2px 8px rgba(0,0,0,0.04);">
                <div style="font-size:0.82rem; color:#64748b; font-family:'Inter',sans-serif;
                    font-weight:500;">Repayment Probability</div>
                <div style="font-size:1.6rem; font-weight:800; color:{repay_color};
                    font-family:'Inter',sans-serif;">{repay_prob}</div>
            </div>""", unsafe_allow_html=True)
        with rp2:
            st.markdown(f"""
            <div style="background:#ffffff; border:1px solid #f1f5f9; border-radius:14px; padding:18px;
                text-align:center; border-left:4px solid {repay_color};
                box-shadow:0 2px 8px rgba(0,0,0,0.04);">
                <div style="font-size:0.82rem; color:#64748b; font-family:'Inter',sans-serif;
                    font-weight:500;">Repayment Capacity</div>
                <div style="font-size:1.6rem; font-weight:800; color:{repay_color};
                    font-family:'Inter',sans-serif;">{repay_label}</div>
            </div>""", unsafe_allow_html=True)
        with rp3:
            st.markdown(f"""
            <div style="background:#ffffff; border:1px solid #f1f5f9; border-radius:14px; padding:18px;
                text-align:center; border-left:4px solid #1565c0;
                box-shadow:0 2px 8px rgba(0,0,0,0.04);">
                <div style="font-size:0.82rem; color:#64748b; font-family:'Inter',sans-serif;
                    font-weight:500;">Expected Crop Revenue</div>
                <div style="font-size:1.6rem; font-weight:800; color:#1565c0;
                    font-family:'Inter',sans-serif;">₹{expected_revenue:,.0f}</div>
            </div>""", unsafe_allow_html=True)

        st.write("")
        st.markdown(f"""
        <div style="background:#ffffff; border:1px solid #e2e8f0; border-radius:14px; padding:18px;
            box-shadow:0 1px 4px rgba(0,0,0,0.03);">
            <strong style="color:#1e293b; font-family:'Inter',sans-serif; font-size:0.92rem;">📝 Repayment Outlook:</strong>
            <p style="color:#475569; margin:10px 0 0; font-family:'Inter',sans-serif;
                font-size:0.9rem; line-height:1.65;">{repay_outlook}</p>
        </div>
        """, unsafe_allow_html=True)

        # Conditions / recommendations
        st.write("")
        st.markdown("#### 📌 Recommended Conditions")
        conditions = []
        if high_count >= 2:
            conditions.append("🔴 Require crop insurance before disbursement")
            conditions.append("🔴 Limit loan to 50% of requested amount")
        if drought_risk in ("HIGH", "MEDIUM"):
            conditions.append("🌵 Mandate irrigation proof or drought-resistant crop plan")
        if flood_risk in ("HIGH", "MEDIUM"):
            conditions.append("🌊 Require flood insurance or elevated storage facility proof")
        if price_risk == "HIGH":
            conditions.append("💰 Suggest MSP-linked repayment schedule to protect against price drops")
        if news_level == "NEGATIVE":
            conditions.append("📰 Flag for quarterly review due to adverse sector news")
        if risk90 > 40:
            conditions.append("📅 Structure repayment in milestone-based installments tied to harvest")
        if not conditions:
            conditions.append("✅ No special conditions required — standard loan terms apply")

        for cond in conditions:
            st.markdown(f"- {cond}")


# ═══════════════════════════════════════════════════════════════
#  DOCUMENT VERIFICATIONS
# ═══════════════════════════════════════════════════════════════

def _render_doc_verifications():
    st.markdown("## 📄 Farmer Document Verification Records")
    st.markdown("View all documents uploaded and verified by farmers via the DigiLocker integration pipeline.")

    store = get_all_stored_verifications()

    if not store:
        st.info("📭 No document verifications recorded yet. Records will appear here "
                "when farmers upload and verify their documents during the loan application process.")

        st.markdown("---")
        st.markdown("### How Document Verification Works")
        st.markdown("""
        <div style="background:#f5f5f5; border-radius:10px; padding:20px;">
            <table style="width:100%; border-collapse:collapse;">
                <tr style="border-bottom:1px solid #e0e0e0;">
                    <td style="padding:12px; color:#333;"><strong>📋 Step</strong></td>
                    <td style="padding:12px; color:#333;"><strong>Description</strong></td>
                </tr>
                <tr style="border-bottom:1px solid #e0e0e0;">
                    <td style="padding:10px; color:#1565c0; font-weight:bold;">1. Upload</td>
                    <td style="padding:10px; color:#333;">Farmer uploads Aadhaar, Land Record, and Bank Statement</td>
                </tr>
                <tr style="border-bottom:1px solid #e0e0e0;">
                    <td style="padding:10px; color:#1565c0; font-weight:bold;">2. Format Check</td>
                    <td style="padding:10px; color:#333;">File type, size, and structure validation</td>
                </tr>
                <tr style="border-bottom:1px solid #e0e0e0;">
                    <td style="padding:10px; color:#1565c0; font-weight:bold;">3. Issuer Verify</td>
                    <td style="padding:10px; color:#333;">Cross-verified with UIDAI / Revenue Dept / Bank portal</td>
                </tr>
                <tr style="border-bottom:1px solid #e0e0e0;">
                    <td style="padding:10px; color:#1565c0; font-weight:bold;">4. Tamper Check</td>
                    <td style="padding:10px; color:#333;">SHA-256 hash fingerprint and digital signature validation</td>
                </tr>
                <tr>
                    <td style="padding:10px; color:#1565c0; font-weight:bold;">5. Store</td>
                    <td style="padding:10px; color:#333;">Verification ID and hash stored in DigiLocker ledger</td>
                </tr>
            </table>
        </div>
        """, unsafe_allow_html=True)
        return

    # Summary
    total = len(store)
    verified_count = sum(1 for r in store.values() if r.get("verified"))
    failed_count = total - verified_count
    sc1, sc2, sc3 = st.columns(3)
    for col, lbl, val, bg, color in [
        (sc1, "Total Documents", total, "#e3f2fd", "#1565c0"),
        (sc2, "Verified", verified_count, "#e8f5e9", "#2e7d32"),
        (sc3, "Failed", failed_count, "#ffebee", "#c62828"),
    ]:
        with col:
            st.markdown(f"""
            <div style="background:{bg}; border-radius:8px; padding:14px; text-align:center;
                border-left:4px solid {color};">
                <div style="font-size:0.85rem; color:#555;">{lbl}</div>
                <div style="font-size:1.5rem; font-weight:bold; color:{color};">{val}</div>
            </div>""", unsafe_allow_html=True)

    st.divider()

    for vid, rec in store.items():
        is_ok = rec.get("verified", False)
        icon = "✅" if is_ok else "❌"
        bg = "#e8f5e9" if is_ok else "#ffebee"
        border = "#a5d6a7" if is_ok else "#ef9a9a"
        status_text = "Verified" if is_ok else "Failed"

        st.markdown(f"""
        <div style="background:{bg}; border:1px solid {border}; border-radius:8px;
            padding:12px 16px; margin:6px 0;">
            <div style="display:flex; justify-content:space-between; align-items:center; flex-wrap:wrap;">
                <div>
                    {icon} <strong style="color:#333;">{vid}</strong>
                    <span style="color:#555;"> — {rec.get('doc_type', 'Unknown')}</span>
                </div>
                <span style="color:#333; font-size:0.85rem;">{rec.get('timestamp', '')}</span>
            </div>
            <div style="margin-top:6px; font-size:0.85rem; color:#555;">
                File: <strong style="color:#333;">{rec.get('filename', 'N/A')}</strong> &nbsp;|&nbsp;
                Hash: <code style="color:#333;">{rec.get('doc_hash', 'N/A')}</code> &nbsp;|&nbsp;
                Status: <strong style="color:{'#2e7d32' if is_ok else '#c62828'};">{status_text}</strong>
            </div>
        </div>""", unsafe_allow_html=True)


# ═══════════════════════════════════════════════════════════════
#  MARKET INTELLIGENCE
# ═══════════════════════════════════════════════════════════════

def _render_market_intel():
    st.markdown("## 📰 Agricultural Market Intelligence")

    # Crop price overview
    st.markdown("### 💰 Crop Price Overview")
    crop_cols = st.columns(3)
    for i, (crop, info) in enumerate(DEMO_PRICES.items()):
        with crop_cols[i % 3]:
            trend_icon = "📈" if info["trend"] == "UP" else "📉" if info["trend"] == "DOWN" else "📊"
            border_color = "#4caf50" if info["trend"] == "UP" else "#f44336" if info["trend"] == "DOWN" else "#9e9e9e"
            change_color = "#c62828" if info["change_90d"] < -5 else "#2e7d32" if info["change_90d"] > 5 else "#555"
            st.markdown(f"""
            <div class="price-card" style="border-left:3px solid {border_color};">
                <strong>{crop.title()}</strong> {trend_icon}<br>
                <span style="color:#333;">₹{info['price_per_quintal']:,}/quintal</span><br>
                <span style="color:{change_color};">90d: {info['change_90d']:+.1f}%</span>
            </div>""", unsafe_allow_html=True)

    st.divider()

    # News section
    st.markdown("### 📰 Agricultural News & Sentiment")
    render_news_section()
