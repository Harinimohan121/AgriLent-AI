import requests
import streamlit as st
import pandas as pd


COMMODITIES_API_KEY = ""

CROP_COMMODITY_MAP = {
    "wheat": "wheat",
    "rice": "rice",
    "maize": "corn",
    "corn": "corn",
    "soybean": "soybean",
    "cotton": "cotton",
    "sugarcane": "sugar",
    "sugar": "sugar",
    "coffee": "coffee",
    "tea": "tea",
    "groundnut": "peanut",
    "mustard": "rapeseed",
    "barley": "barley",
    "jowar": "sorghum",
    "bajra": "millet",
    "potato": "potato",
    "onion": "onion",
    "tomato": "tomato",
    "turmeric": "turmeric",
    "chilli": "chilli",
}

DEMO_PRICES = {
    "wheat": {"price_per_quintal": 2275, "change_30d": -2.1, "change_90d": 5.3, "msp": 2275, "trend": "STABLE"},
    "rice": {"price_per_quintal": 2203, "change_30d": 1.5, "change_90d": 3.8, "msp": 2203, "trend": "UP"},
    "corn": {"price_per_quintal": 2090, "change_30d": -4.2, "change_90d": -6.1, "msp": 2090, "trend": "DOWN"},
    "soybean": {"price_per_quintal": 4600, "change_30d": 3.1, "change_90d": 8.2, "msp": 4600, "trend": "UP"},
    "cotton": {"price_per_quintal": 7020, "change_30d": -1.8, "change_90d": 2.4, "msp": 7020, "trend": "STABLE"},
    "sugar": {"price_per_quintal": 3150, "change_30d": 0.5, "change_90d": 4.1, "msp": 3150, "trend": "STABLE"},
    "coffee": {"price_per_quintal": 9800, "change_30d": 5.2, "change_90d": 12.3, "msp": None, "trend": "UP"},
    "barley": {"price_per_quintal": 1850, "change_30d": -3.0, "change_90d": -1.2, "msp": 1850, "trend": "DOWN"},
    "potato": {"price_per_quintal": 1200, "change_30d": -8.5, "change_90d": -15.2, "msp": None, "trend": "DOWN"},
    "onion": {"price_per_quintal": 1800, "change_30d": 12.3, "change_90d": 25.0, "msp": None, "trend": "UP"},
}


def get_commodity_price(crop_name, api_key=None):
    """Fetch commodity price data for a given crop."""
    key = api_key or COMMODITIES_API_KEY
    crop_lower = crop_name.lower().strip()
    commodity = CROP_COMMODITY_MAP.get(crop_lower, crop_lower)

    if key:
        try:
            return _fetch_live_price(commodity, key)
        except Exception:
            pass

    return _get_demo_price(commodity, crop_name)


def _fetch_live_price(commodity, api_key):
    """Attempt to fetch from a commodities API."""
    url = (
        f"https://api.api-ninjas.com/v1/commodityprice"
        f"?name={commodity}"
    )
    headers = {"X-Api-Key": api_key}
    resp = requests.get(url, headers=headers, timeout=10)
    resp.raise_for_status()
    data = resp.json()

    if data:
        item = data[0] if isinstance(data, list) else data
        return {
            "commodity": commodity,
            "price_usd": item.get("price"),
            "currency": "USD",
            "source": "API-Ninjas",
        }
    raise ValueError("No data returned")


def _get_demo_price(commodity, crop_name):
    """Return realistic demo price data."""
    if commodity in DEMO_PRICES:
        info = DEMO_PRICES[commodity]
    else:
        import random
        random.seed(hash(crop_name) % 1000)
        info = {
            "price_per_quintal": random.randint(1500, 5000),
            "change_30d": round(random.uniform(-10, 10), 1),
            "change_90d": round(random.uniform(-15, 20), 1),
            "msp": None,
            "trend": random.choice(["UP", "DOWN", "STABLE"]),
        }

    return {
        "commodity": commodity,
        "crop_name": crop_name,
        "price_per_quintal_inr": info["price_per_quintal"],
        "change_30d_pct": info["change_30d"],
        "change_90d_pct": info["change_90d"],
        "msp_inr": info["msp"],
        "trend": info["trend"],
        "price_vs_msp": _price_vs_msp(info["price_per_quintal"], info["msp"]),
        "source": "Demo Data (add API key for live prices)",
    }


def _price_vs_msp(price, msp):
    if msp is None:
        return "MSP not applicable"
    diff_pct = ((price - msp) / msp) * 100
    if diff_pct > 5:
        return f"Above MSP by {diff_pct:.1f}%"
    elif diff_pct < -5:
        return f"Below MSP by {abs(diff_pct):.1f}% ⚠️"
    return "Near MSP level"


def get_price_risk_signal(price_data):
    """Determine price-based risk signal for loan assessment."""
    change_90d = price_data.get("change_90d_pct", 0)
    trend = price_data.get("trend", "STABLE")

    if change_90d < -10 or trend == "DOWN" and change_90d < -5:
        return "HIGH", "Significant price decline — farmer income at risk"
    elif change_90d < -3 or trend == "DOWN":
        return "MEDIUM", "Moderate price decline — monitor closely"
    elif change_90d > 5 and trend == "UP":
        return "LOW", "Prices rising — favorable for farmer income"
    return "LOW", "Prices stable — normal conditions"


def render_commodity_section(crop_name):
    """Render commodity price dashboard in Streamlit."""
    api_key = st.session_state.get("commodity_api_key", "")
    data = get_commodity_price(crop_name, api_key)

    col1, col2, col3 = st.columns(3)
    with col1:
        price = data.get("price_per_quintal_inr", "N/A")
        st.metric("Price (₹/quintal)", f"₹{price:,}" if isinstance(price, (int, float)) else price)
    with col2:
        change = data.get("change_30d_pct", 0)
        st.metric("30-Day Change", f"{change:+.1f}%")
    with col3:
        change90 = data.get("change_90d_pct", 0)
        st.metric("90-Day Change", f"{change90:+.1f}%")

    col4, col5 = st.columns(2)
    with col4:
        trend = data.get("trend", "N/A")
        if trend == "UP":
            st.success(f"📈 Trend: {trend}")
        elif trend == "DOWN":
            st.error(f"📉 Trend: {trend}")
        else:
            st.info(f"📊 Trend: {trend}")
    with col5:
        msp_info = data.get("price_vs_msp", "N/A")
        if "Below" in str(msp_info):
            st.warning(f"MSP Status: {msp_info}")
        else:
            st.info(f"MSP Status: {msp_info}")

    risk_level, risk_msg = get_price_risk_signal(data)
    if risk_level == "HIGH":
        st.error(f"💰 Price Risk: {risk_level} — {risk_msg}")
    elif risk_level == "MEDIUM":
        st.warning(f"💰 Price Risk: {risk_level} — {risk_msg}")
    else:
        st.success(f"💰 Price Risk: {risk_level} — {risk_msg}")

    st.caption(f"Source: {data['source']}")
    return data
