import re
import streamlit as st


DEMO_NEWS = [
    {
        "title": "Wheat prices surge as drought hits major producing states",
        "source": "AgriNews India",
        "sentiment": "NEGATIVE",
        "score": -0.72,
        "tags": ["drought", "wheat", "price surge"],
        "impact": "Drought conditions may reduce wheat yield by 15-20%, increasing loan default risk for wheat farmers.",
    },
    {
        "title": "Government announces higher MSP for Kharif crops 2026",
        "source": "Economic Times",
        "sentiment": "POSITIVE",
        "score": 0.85,
        "tags": ["msp", "kharif", "government policy"],
        "impact": "Higher MSP provides income floor for farmers, reducing default probability.",
    },
    {
        "title": "Monsoon forecast: IMD predicts normal rainfall this season",
        "source": "India Meteorological Dept",
        "sentiment": "POSITIVE",
        "score": 0.68,
        "tags": ["monsoon", "rainfall", "forecast"],
        "impact": "Normal monsoon supports crop production across rain-fed agriculture regions.",
    },
    {
        "title": "Cotton pest outbreak reported in Maharashtra and Gujarat",
        "source": "Krishi Jagran",
        "sentiment": "NEGATIVE",
        "score": -0.61,
        "tags": ["cotton", "pest", "maharashtra", "gujarat"],
        "impact": "Pest damage may reduce cotton yields, affecting farmer repayment capacity in these states.",
    },
    {
        "title": "Record rice production expected in Punjab and Haryana",
        "source": "Agriculture Today",
        "sentiment": "POSITIVE",
        "score": 0.79,
        "tags": ["rice", "production", "punjab", "haryana"],
        "impact": "Strong production likely to ensure farmer income stability in these regions.",
    },
    {
        "title": "Fertilizer prices rise due to global supply chain disruptions",
        "source": "Business Standard",
        "sentiment": "NEGATIVE",
        "score": -0.55,
        "tags": ["fertilizer", "input cost", "supply chain"],
        "impact": "Higher input costs squeeze farmer margins, increasing financial stress.",
    },
    {
        "title": "Crop insurance claims surge after unseasonal hailstorm in MP",
        "source": "Financial Express",
        "sentiment": "NEGATIVE",
        "score": -0.80,
        "tags": ["hailstorm", "crop insurance", "madhya pradesh"],
        "impact": "Crop damage from hailstorm may trigger loan restructuring needs.",
    },
    {
        "title": "Digital agriculture platform launched for real-time mandi prices",
        "source": "PIB India",
        "sentiment": "POSITIVE",
        "score": 0.45,
        "tags": ["digital", "mandi", "technology"],
        "impact": "Better price transparency helps farmers get fair prices, supporting repayment ability.",
    },
]


def analyze_sentiment(text):
    """Simple keyword-based sentiment analysis for agricultural news."""
    positive_words = [
        "growth", "increase", "surge", "record", "higher", "bumper",
        "good", "strong", "favorable", "normal", "support", "boost",
        "profit", "stable", "rise", "improvement", "positive", "surplus",
        "msp", "subsidy", "relief", "benefit",
    ]
    negative_words = [
        "drought", "flood", "pest", "damage", "loss", "decline",
        "crisis", "shortage", "poor", "low", "deficit", "failure",
        "disease", "hailstorm", "cyclone", "default", "debt",
        "distress", "suicide", "unseasonal", "delay", "risk",
    ]

    text_lower = text.lower()
    words = re.findall(r'\b\w+\b', text_lower)

    pos_count = sum(1 for w in words if w in positive_words)
    neg_count = sum(1 for w in words if w in negative_words)

    total = pos_count + neg_count
    if total == 0:
        return "NEUTRAL", 0.0

    score = (pos_count - neg_count) / total
    if score > 0.2:
        return "POSITIVE", round(score, 2)
    elif score < -0.2:
        return "NEGATIVE", round(score, 2)
    return "NEUTRAL", round(score, 2)


def get_relevant_news(crop=None, state=None, district=None):
    """Filter demo news relevant to the farmer's context."""
    results = []
    search_terms = []

    if crop:
        search_terms.append(crop.lower().strip())
    if state:
        search_terms.append(state.lower().strip())
    if district:
        search_terms.append(district.lower().strip())

    for article in DEMO_NEWS:
        relevance = 0
        tags_lower = [t.lower() for t in article["tags"]]
        title_lower = article["title"].lower()
        impact_lower = article["impact"].lower()

        for term in search_terms:
            if any(term in tag for tag in tags_lower):
                relevance += 2
            if term in title_lower or term in impact_lower:
                relevance += 1

        if relevance > 0:
            results.append({**article, "relevance": relevance})

    results.sort(key=lambda x: x["relevance"], reverse=True)

    if not results:
        return DEMO_NEWS[:4]

    return results


def get_overall_sentiment_signal(news_list):
    """Compute overall sentiment signal from a list of news articles."""
    if not news_list:
        return "NEUTRAL", 0.0, "No relevant news found"

    scores = [a["score"] for a in news_list]
    avg_score = sum(scores) / len(scores)

    neg_count = sum(1 for s in scores if s < -0.3)
    neg_ratio = neg_count / len(scores)

    if avg_score < -0.3 or neg_ratio > 0.6:
        level = "NEGATIVE"
        msg = f"Predominantly negative news ({neg_count}/{len(scores)} articles) — increased caution advised"
    elif avg_score > 0.3:
        level = "POSITIVE"
        msg = "Positive news environment — favorable conditions for agriculture"
    else:
        level = "MIXED"
        msg = "Mixed news signals — standard monitoring recommended"

    return level, round(avg_score, 2), msg


def render_news_section(crop=None, state=None, district=None):
    """Render news sentiment dashboard in Streamlit."""
    news = get_relevant_news(crop, state, district)

    level, avg_score, summary = get_overall_sentiment_signal(news)

    if level == "NEGATIVE":
        st.error(f"📰 News Sentiment: {level} (score: {avg_score}) — {summary}")
    elif level == "POSITIVE":
        st.success(f"📰 News Sentiment: {level} (score: {avg_score}) — {summary}")
    else:
        st.warning(f"📰 News Sentiment: {level} (score: {avg_score}) — {summary}")

    for article in news[:5]:
        sentiment = article["sentiment"]
        emoji = "🟢" if sentiment == "POSITIVE" else "🔴" if sentiment == "NEGATIVE" else "🟡"

        with st.expander(f"{emoji} {article['title']}"):
            st.write(f"**Source:** {article['source']}")
            st.write(f"**Sentiment:** {sentiment} ({article['score']:+.2f})")
            st.write(f"**Impact Assessment:** {article['impact']}")
            st.write(f"**Tags:** {', '.join(article['tags'])}")

    st.caption("Source: Curated agricultural news analysis (demo data)")
    return {"level": level, "avg_score": avg_score, "article_count": len(news)}
