import requests
import streamlit as st


OPENWEATHER_API_KEY = ""

DISTRICT_COORDS = {
    "KANPUR": (26.45, 80.35),
    "LUCKNOW": (26.85, 80.95),
    "VARANASI": (25.32, 83.01),
    "PATNA": (25.60, 85.10),
    "JAIPUR": (26.92, 75.78),
    "BHOPAL": (23.26, 77.41),
    "NAGPUR": (21.15, 79.09),
    "PUNE": (18.52, 73.86),
    "HYDERABAD": (17.38, 78.49),
    "CHENNAI": (13.08, 80.27),
    "BANGALORE": (12.97, 77.59),
    "KOLKATA": (22.57, 88.36),
    "DELHI": (28.61, 77.21),
    "MUMBAI": (19.08, 72.88),
    "AHMEDABAD": (23.02, 72.57),
    "INDORE": (22.72, 75.86),
    "CHANDIGARH": (30.73, 76.78),
    "COIMBATORE": (11.01, 76.96),
    "GUNTUR": (16.30, 80.44),
    "MYSORE": (12.30, 76.66),
}


def get_weather_data(district, api_key=None):
    """Fetch current weather and forecast for a district."""
    key = api_key or OPENWEATHER_API_KEY
    district_upper = district.upper().strip()

    coords = DISTRICT_COORDS.get(district_upper)
    if not coords:
        return _get_demo_weather(district)

    if not key:
        return _get_demo_weather(district)

    try:
        current_url = (
            f"https://api.openweathermap.org/data/2.5/weather"
            f"?lat={coords[0]}&lon={coords[1]}&appid={key}&units=metric"
        )
        resp = requests.get(current_url, timeout=10)
        resp.raise_for_status()
        current = resp.json()

        forecast_url = (
            f"https://api.openweathermap.org/data/2.5/forecast"
            f"?lat={coords[0]}&lon={coords[1]}&appid={key}&units=metric&cnt=40"
        )
        resp2 = requests.get(forecast_url, timeout=10)
        resp2.raise_for_status()
        forecast = resp2.json()

        rain_forecast_mm = sum(
            item.get("rain", {}).get("3h", 0) for item in forecast.get("list", [])
        )

        return {
            "district": district,
            "temperature": current["main"]["temp"],
            "humidity": current["main"]["humidity"],
            "weather": current["weather"][0]["description"],
            "wind_speed": current["wind"]["speed"],
            "rain_today_mm": current.get("rain", {}).get("1h", 0),
            "rain_forecast_5day_mm": round(rain_forecast_mm, 1),
            "drought_risk": _assess_drought_risk(rain_forecast_mm, current["main"]["humidity"]),
            "flood_risk": _assess_flood_risk(rain_forecast_mm),
            "source": "OpenWeatherMap API",
        }
    except requests.RequestException:
        return _get_demo_weather(district)


def _assess_drought_risk(rain_5day_mm, humidity):
    if rain_5day_mm < 2 and humidity < 30:
        return "HIGH"
    elif rain_5day_mm < 10 and humidity < 50:
        return "MEDIUM"
    return "LOW"


def _assess_flood_risk(rain_5day_mm):
    if rain_5day_mm > 150:
        return "HIGH"
    elif rain_5day_mm > 80:
        return "MEDIUM"
    return "LOW"


def _get_demo_weather(district):
    """Return realistic demo data when API key is not configured."""
    import random
    random.seed(hash(district) % 1000)
    temp = round(random.uniform(22, 38), 1)
    humidity = random.randint(35, 85)
    rain_5day = round(random.uniform(0, 60), 1)
    return {
        "district": district,
        "temperature": temp,
        "humidity": humidity,
        "weather": random.choice(["clear sky", "few clouds", "scattered clouds", "light rain"]),
        "wind_speed": round(random.uniform(1, 8), 1),
        "rain_today_mm": round(random.uniform(0, 5), 1),
        "rain_forecast_5day_mm": rain_5day,
        "drought_risk": _assess_drought_risk(rain_5day, humidity),
        "flood_risk": _assess_flood_risk(rain_5day),
        "source": "Demo Data (add OpenWeatherMap API key for live data)",
    }


def render_weather_section(district):
    """Render weather dashboard in Streamlit."""
    api_key = st.session_state.get("openweather_api_key", "")
    data = get_weather_data(district, api_key)

    col1, col2, col3, col4 = st.columns(4)
    with col1:
        st.metric("Temperature", f"{data['temperature']}°C")
    with col2:
        st.metric("Humidity", f"{data['humidity']}%")
    with col3:
        st.metric("5-Day Rain Forecast", f"{data['rain_forecast_5day_mm']} mm")
    with col4:
        st.metric("Wind Speed", f"{data['wind_speed']} m/s")

    col5, col6 = st.columns(2)
    with col5:
        risk = data["drought_risk"]
        if risk == "HIGH":
            st.error(f"🌵 Drought Risk: {risk}")
        elif risk == "MEDIUM":
            st.warning(f"🌵 Drought Risk: {risk}")
        else:
            st.success(f"🌵 Drought Risk: {risk}")
    with col6:
        risk = data["flood_risk"]
        if risk == "HIGH":
            st.error(f"🌊 Flood Risk: {risk}")
        elif risk == "MEDIUM":
            st.warning(f"🌊 Flood Risk: {risk}")
        else:
            st.success(f"🌊 Flood Risk: {risk}")

    st.caption(f"Weather: {data['weather'].title()} | Source: {data['source']}")
    return data
