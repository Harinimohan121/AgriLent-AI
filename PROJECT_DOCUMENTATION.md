# 🌾 AgriLend AI — Complete Project Documentation

> **AI-Powered Agricultural Credit Risk Monitoring Platform**
>
> A comprehensive Streamlit-based web application that leverages machine learning, real-time weather intelligence, commodity market analytics, news sentiment analysis, and automated document verification to transform agricultural lending decisions.

---

## 📑 Table of Contents

1. [Project Overview](#1-project-overview)
2. [Tech Stack & Dependencies](#2-tech-stack--dependencies)
3. [System Architecture](#3-system-architecture)
4. [Workflow Architecture](#4-workflow-architecture)
5. [Module-by-Module Documentation](#5-module-by-module-documentation)
   - [app.py — Application Entry Point](#51-apppy--application-entry-point)
   - [home_page.py — Landing Page](#52-home_pagepy--landing-page)
   - [auth.py — Authentication UI](#53-authpy--authentication-ui)
   - [auth_backend.py — Authentication Backend](#54-auth_backendpy--authentication-backend)
   - [farmer_page.py — Farmer Portal](#55-farmer_pagepy--farmer-portal)
   - [farmer_chatbot.py — AI Chatbot Engine](#56-farmer_chatbotpy--ai-chatbot-engine)
   - [lender_page.py — Lender Dashboard](#57-lender_pagepy--lender-dashboard)
   - [loan_backend.py — Loan Data Management](#58-loan_backendpy--loan-data-management)
   - [risk_prediction.py — ML Risk Engine](#59-risk_predictionpy--ml-risk-engine)
   - [document_processing.py — DigiLocker Verification](#510-document_processingpy--digilocker-verification)
   - [weather_api.py — Weather Intelligence](#511-weather_apipy--weather-intelligence)
   - [commodity_api.py — Commodity Market Analytics](#512-commodity_apipy--commodity-market-analytics)
   - [news_sentiment.py — News Sentiment Analysis](#513-news_sentimentpy--news-sentiment-analysis)
6. [Data Flow Diagrams](#6-data-flow-diagrams)
7. [Database Schema](#7-database-schema)
8. [ML Model Details](#8-ml-model-details)
9. [API Integrations](#9-api-integrations)
10. [Security Architecture](#10-security-architecture)
11. [File Structure](#11-file-structure)
12. [Setup & Running](#12-setup--running)

---

## 1. Project Overview

**AgriLend AI** is a dual-portal platform connecting **farmers** seeking agricultural credit with **lenders** making data-driven lending decisions. The platform addresses two core challenges in Indian agricultural lending:

| Challenge | Solution |
|-----------|----------|
| Farmers lack transparent access to credit | Simple one-page application + AI chatbot guidance |
| Lenders cannot accurately assess agri-loan risk | Multi-factor AI risk scoring (ML + weather + market + news) |

### Key Features

| Feature | Description |
|---------|-------------|
| 🤖 **AI Risk Prediction** | RandomForest ML model predicts default probability at 30/60/90-day horizons |
| 🌦️ **Weather Intelligence** | Real-time OpenWeatherMap integration with drought & flood risk assessment |
| 📊 **Commodity Tracking** | Live market prices vs MSP benchmarks with trend & volatility signals |
| 📰 **News Sentiment** | AI-driven sentiment analysis of agriculture news for sector outlook |
| 📄 **DigiLocker Verification** | SHA-256 hash-based document tamper detection and issuer verification |
| 💬 **Smart Assistant** | Rule-based chatbot for farmer eligibility guidance & application tracking |
| 👨‍🌾 **Farmer Portal** | Document upload, crop details, loan application submission & tracking |
| 🏦 **Lender Dashboard** | Portfolio overview, risk analyzer, application management, market intel |

---

## 2. Tech Stack & Dependencies

### Core Framework
| Technology | Purpose |
|-----------|---------|
| **Python 3.9** | Runtime environment |
| **Streamlit** | Web framework (layout="wide", page config) |
| **scikit-learn** | RandomForestClassifier for risk prediction |
| **NumPy** | Numerical computations & training data generation |
| **Pandas** | Data manipulation for commodity analytics |
| **Requests** | HTTP client for external API calls |

### External APIs
| API | Provider | Purpose |
|-----|----------|---------|
| Weather Data | OpenWeatherMap | Current weather + 5-day forecast |
| Commodity Prices | API-Ninjas | Real-time crop price data |

### Configuration
| File | Purpose |
|------|---------|
| `.streamlit/config.toml` | Streamlit theme (green agricultural palette) |
| `requirements.txt` | Python package dependencies |

### Theme Configuration (`.streamlit/config.toml`)
```toml
[theme]
primaryColor = "#2e7d32"          # Green — agricultural branding
backgroundColor = "#f9faf5"       # Warm off-white
secondaryBackgroundColor = "#e8f5e9"  # Light green
textColor = "#1a1a1a"             # Near-black
font = "sans serif"
```

---

## 3. System Architecture

### High-Level Architecture Diagram

```
┌─────────────────────────────────────────────────────────────────┐
│                        STREAMLIT FRONTEND                       │
│  ┌──────────┐   ┌──────────────┐   ┌────────────────────────┐  │
│  │ Landing   │   │ Auth (Login/ │   │ Role-Based Portals     │  │
│  │ Page      │──▶│ Register)    │──▶│  ┌─────────┐ ┌──────┐ │  │
│  │           │   │              │   │  │ Farmer  │ │Lender│ │  │
│  └──────────┘   └──────────────┘   │  │ Portal  │ │Dashb.│ │  │
│                                     │  └─────────┘ └──────┘ │  │
│                                     └────────────────────────┘  │
├─────────────────────────────────────────────────────────────────┤
│                       BUSINESS LOGIC LAYER                      │
│  ┌────────────┐ ┌───────────┐ ┌───────────┐ ┌──────────────┐   │
│  │ Auth       │ │ Loan      │ │ Document  │ │ Farmer       │   │
│  │ Backend    │ │ Backend   │ │ Processing│ │ Chatbot      │   │
│  └────────────┘ └───────────┘ └───────────┘ └──────────────┘   │
├─────────────────────────────────────────────────────────────────┤
│                      AI / ANALYTICS LAYER                       │
│  ┌────────────┐ ┌───────────┐ ┌───────────┐ ┌──────────────┐   │
│  │ Risk       │ │ Weather   │ │ Commodity │ │ News         │   │
│  │ Prediction │ │ API       │ │ API       │ │ Sentiment    │   │
│  │ (ML Model) │ │           │ │           │ │              │   │
│  └────────────┘ └───────────┘ └───────────┘ └──────────────┘   │
├─────────────────────────────────────────────────────────────────┤
│                       DATA / STORAGE LAYER                      │
│  ┌─────────────┐ ┌─────────────────────┐ ┌──────────────────┐  │
│  │ users_db    │ │ loan_applications   │ │ digilocker_store │  │
│  │ .json       │ │ .json               │ │ .json            │  │
│  └─────────────┘ └─────────────────────┘ └──────────────────┘  │
│  ┌────────────────┐                                             │
│  │ loan_risk_model│                                             │
│  │ .pkl           │                                             │
│  └────────────────┘                                             │
└─────────────────────────────────────────────────────────────────┘
```

### Module Dependency Graph

```
app.py
├── home_page.py ──────────── auth.py (go_to_login)
├── auth.py ───────────────── auth_backend.py
├── farmer_page.py
│   ├── document_processing.py
│   ├── loan_backend.py
│   └── farmer_chatbot.py ── loan_backend.py
└── lender_page.py
    ├── risk_prediction.py
    ├── document_processing.py
    ├── weather_api.py
    ├── commodity_api.py
    ├── news_sentiment.py
    └── loan_backend.py
```

---

## 4. Workflow Architecture

### 4.1 Application Routing Flow

```
User visits site
    │
    ▼
┌─────────────────┐
│ app.py (Router)  │
│ init_auth_state()│
└────────┬────────┘
         │
    ┌────┴─────────────────────────────┐
    │       session_state check         │
    ├───────────────┬──────────────────┤
    │               │                  │
    ▼               ▼                  ▼
authenticated?   page=="login"?     else
    │               │                  │
    ▼               ▼                  ▼
role check      render_login_page  render_home_page
    │
    ├── farmer ──▶ render_farmer_page()
    └── lender ──▶ render_lender_page()
```

### 4.2 Authentication Workflow

```
render_login_page()
    │
    ├── Brand Header (🌾 AgriLend AI)
    ├── ← Back to Home button
    │
    ├── Tab: 🧑‍🌾 Farmer ─────────────────────────┐
    │   ├── Sub-tab: 🔑 Login                     │
    │   │   ├── Username / Password fields         │
    │   │   ├── "Sign In as Farmer" button         │
    │   │   └── authenticate(user, pass, "farmer") │
    │   │       ├── ✅ → set session_state → rerun │
    │   │       └── ❌ → show error                │
    │   └── Sub-tab: 📝 Register                   │
    │       ├── Username / Full Name / Password     │
    │       ├── Phone / State / District            │
    │       └── register_user() → success/fail      │
    │                                               │
    └── Tab: 🏦 Lender ────────────────────────────┘
        ├── Sub-tab: 🔑 Login (same flow)
        └── Sub-tab: 📝 Register
            ├── Username / Full Name / Password
            └── Branch / Designation
```

### 4.3 Farmer Loan Application Workflow

```
render_farmer_page()
    │
    ├── Sidebar: "📋 New Application" / "📊 My Applications"
    ├── Floating Chatbot (sidebar toggle)
    │
    └── 📋 New Application (3 Steps)
        │
        ├── STEP 1: Document Upload ──────────────────────┐
        │   ├── Aadhaar Card upload & DigiLocker verify    │
        │   ├── Land Record upload & DigiLocker verify     │
        │   └── Bank Statement upload & DigiLocker verify  │
        │       ├── SHA-256 hash generated                 │
        │       ├── Format validation                      │
        │       ├── Issuer verification (simulated)        │
        │       └── Tamper check (hash comparison)         │
        │                                                  │
        ├── STEP 2: Farmer & Crop Details ────────────────┘
        │   ├── Farmer: Age, State, District
        │   ├── Crop: Type (dropdown), Area (acres)
        │   ├── Financial: Loan Amount (₹), Production,
        │   │              Price, Annual Rainfall
        │   └── All fields validate before proceeding
        │
        └── STEP 3: Review & Submit ──────────────────────┐
            ├── Summary display of all entered data        │
            ├── Document verification status check         │
            ├── submit_application() → loan_backend.py     │
            │   ├── Generate App ID: "AGRI-2026-{ts}"      │
            │   ├── Store in loan_applications.json        │
            │   └── Return (app_id, application_dict)      │
            └── Show success with App ID                   │
```

### 4.4 Lender Risk Analysis Workflow

```
render_lender_page()
    │
    ├── Sidebar: 5 Navigation Sections
    │
    ├── 📊 Portfolio Overview ──────────────────────────┐
    │   ├── KPI Metrics: Total Apps, Value, Avg Risk     │
    │   ├── Status Breakdown (Pending/Approved/Rejected) │
    │   ├── Risk Distribution (HIGH/MEDIUM/LOW)          │
    │   └── Recent Alerts (high-risk flagged apps)       │
    │                                                    │
    ├── 📋 Loan Applications ──────────────────────────┘
    │   ├── Filter: Status, Risk Level, Sort Order
    │   ├── Application Cards with details
    │   └── Actions: Approve / Reject / Contact
    │       └── update_application_status() → JSON
    │
    ├── 🤖 AI Risk Analyzer ──── CORE FEATURE ─────────┐
    │   │                                               │
    │   ├── Input: Select Crop, Production, Price,       │
    │   │         Rainfall, District                     │
    │   │                                               │
    │   ├── Multi-Factor Analysis:                       │
    │   │   ├── 🌦️ Weather Factor                       │
    │   │   │   └── get_weather_data(district)           │
    │   │   │       ├── Temperature, Humidity            │
    │   │   │       ├── Drought Risk Assessment          │
    │   │   │       └── Flood Risk Assessment            │
    │   │   │                                            │
    │   │   ├── 📊 Commodity Factor                      │
    │   │   │   └── get_commodity_price(crop)            │
    │   │   │       ├── Current Price vs MSP             │
    │   │   │       ├── 30/90-day Price Trends           │
    │   │   │       └── Price Risk Signal                │
    │   │   │                                            │
    │   │   ├── 📰 News Sentiment Factor                 │
    │   │   │   └── get_relevant_news(crop, state)       │
    │   │   │       ├── Keyword Sentiment Scoring        │
    │   │   │       └── Sector Outlook Signal            │
    │   │   │                                            │
    │   │   └── 🤖 ML Model Prediction                   │
    │   │       └── predict_risk(crop, prod, price, rain)│
    │   │           ├── RandomForest (200 trees)         │
    │   │           ├── 30-day risk = prob × 0.6         │
    │   │           ├── 60-day risk = prob × 0.8         │
    │   │           ├── 90-day risk = prob × 1.0         │
    │   │           └── Category: LOW/MEDIUM/HIGH        │
    │   │                                                │
    │   ├── Loan Decision Summary ──────────────────────┘
    │   │   ├── Composite Risk Score
    │   │   ├── Recommendation (Approve/Caution/Reject)
    │   │   └── Repayment Assessment
    │   │
    │   └── update_application_risk() → save to JSON
    │
    ├── 📄 Document Verifications ──────────────────────
    │   └── All stored DigiLocker verification records
    │       with status, hash, issuer, timestamp
    │
    └── 📈 Market Intelligence ─────────────────────────
        ├── Commodity Price Dashboard
        └── News Sentiment Dashboard
```

### 4.5 Chatbot Interaction Flow

```
_render_floating_chatbot()
    │
    ├── Sidebar Toggle: "💬 AgriLend Assistant"
    │
    └── Chat Container (when toggled ON)
        ├── Quick Question Buttons:
        │   ├── "Am I eligible?"
        │   ├── "Required documents"
        │   ├── "My application status"
        │   └── "Interest rates"
        │
        ├── Text Input: "Ask anything..."
        │
        └── get_bot_response(message, username)
            │
            ├── Pattern Matching (regex):
            │   ├── eligib|qualify|can i → _eligibility_response()
            │   ├── document|paper|aadhaar → _documents_response()
            │   ├── interest|rate|percent → _interest_response()
            │   ├── how much|loan amount → _loan_amount_response()
            │   ├── status|track|my app → _status_response(apps)
            │   │                          └── get_farmer_applications()
            │   ├── repay|emi|installment → _repayment_response()
            │   ├── risk|score|rating → _risk_response()
            │   ├── process|how to|steps → _process_response()
            │   ├── crop|which crop → _crop_response()
            │   ├── contact|help|support → _contact_response()
            │   ├── hello|hi|hey → greeting response
            │   └── (no match) → _default_response()
            │
            └── Returns Markdown-formatted response
```

---

## 5. Module-by-Module Documentation

### 5.1 `app.py` — Application Entry Point

| Property | Value |
|----------|-------|
| **Lines** | ~48 |
| **Purpose** | Main entry point, routing, global styling |

**Imports:**
- `auth.py` → `render_login_page`, `init_auth_state`, `logout`
- `home_page.py` → `render_home_page`
- `farmer_page.py` → `render_farmer_page`
- `lender_page.py` → `render_lender_page`

**Page Config:**
```python
st.set_page_config(page_title="AgriLend AI", layout="wide", page_icon="🌾")
```

**Routing Logic:**
| Condition | Action |
|-----------|--------|
| `authenticated == True` and `role == "farmer"` | `render_farmer_page()` |
| `authenticated == True` and `role == "lender"` | `render_lender_page()` |
| `page == "login"` | `render_login_page()` |
| Default | `render_home_page()` |

---

### 5.2 `home_page.py` — Landing Page

| Property | Value |
|----------|-------|
| **Lines** | ~290 |
| **Purpose** | Professional website-style landing page |

**Sections Rendered:**
1. **Navbar** — Brand logo + navigation links (Features, How It Works, About)
2. **Hero Section** — Left text ("Smarter Agri Loans, Powered by AI") + right visual card with stats (99.2% Accuracy, 5K+ Farmers, ₹50Cr Processed)
3. **"Get Started" CTA** — Routes to login page
4. **Features Grid** — 6 feature cards (AI Risk, Weather, Commodity, News, DigiLocker, Smart Assistant)
5. **How It Works** — 5 step cards (Register → Upload Docs → AI Analysis → Risk Report → Get Funded)
6. **"Built For" Section** — Dual cards for Farmers vs Lenders with feature lists
7. **CTA Section** — Green gradient banner with Login/Register button
8. **Footer** — Copyright + technology links

**Styling:** Custom CSS with Inter font, 1100px max-width, responsive grid layouts, hover animations.

---

### 5.3 `auth.py` — Authentication UI

| Property | Value |
|----------|-------|
| **Lines** | ~385 |
| **Purpose** | Centered login/register UI with role-based tabs |

**Functions:**

| Function | Description |
|----------|-------------|
| `init_auth_state()` | Initializes session: `authenticated`, `user_info`, `auth_role`, `page` |
| `logout()` | Clears all session state, reinitializes auth |
| `go_to_login()` | Sets `page = "login"` |
| `go_to_home()` | Sets `page = "home"` |
| `render_login_page()` | Main login UI (brand → back button → role tabs → demo badge) |
| `_render_role_section(role)` | Login/Register sub-tabs for given role |
| `_render_login_form(role, icon, label)` | Username + Password form with validation |
| `_render_register_form(role, icon, label)` | Full registration form with role-specific fields |

**Registration Fields by Role:**

| Field | Farmer | Lender |
|-------|--------|--------|
| Username | ✅ | ✅ |
| Full Name | ✅ | ✅ |
| Password | ✅ | ✅ |
| Confirm Password | ✅ | ✅ |
| Phone Number | ✅ | — |
| State | ✅ (dropdown, 19 states) | — |
| District | ✅ | — |
| Branch / Organization | — | ✅ |
| Designation | — | ✅ (dropdown) |

**UI Design:** Compact centered card (370px), hidden sidebar, Inter font, green theme, no tab border lines.

---

### 5.4 `auth_backend.py` — Authentication Backend

| Property | Value |
|----------|-------|
| **Lines** | ~139 |
| **Purpose** | Persistent JSON-based user authentication |
| **Storage** | `users_db.json` |

**Security:**
- **Password Hashing:** SHA-256 with per-user salt (`salt:password` → hash)
- **Salt Generation:** `secrets.token_hex(16)` — 16-byte random hex salt
- **Validation:** Username length (3-30), password length (≥4), duplicate check

**Functions:**

| Function | Signature | Returns |
|----------|-----------|---------|
| `_hash_password` | `(password, salt)` | `str` (SHA-256 hex digest) |
| `_generate_salt` | `()` | `str` (16-byte hex) |
| `_load_db` / `_save_db` | `() / (db)` | `dict` / `None` |
| `authenticate` | `(username, password, role)` | `dict` (user profile) or `None` |
| `register_user` | `(username, password, role, profile)` | `(bool, str)` |
| `get_user_count` | `(role=None)` | `int` |
| `user_exists` | `(username, role)` | `bool` |

**Seed Demo Users (auto-created on first run):**

| Username | Role | Password |
|----------|------|----------|
| `demo` | farmer | `demo` |
| `ravi_kumar` | farmer | `pass123` |
| `sunita_devi` | farmer | `pass123` |
| `demo` | lender | `demo` |
| `hdfc_officer` | lender | `pass123` |
| `sbi_manager` | lender | `pass123` |

---

### 5.5 `farmer_page.py` — Farmer Portal

| Property | Value |
|----------|-------|
| **Lines** | ~490 |
| **Purpose** | Farmer loan application & tracking portal |

**Features:**
- **Sidebar Navigation:** "📋 New Application" / "📊 My Applications"
- **Floating Chatbot:** Sidebar toggle widget with chat history
- **3-Step Application Form:**
  1. Document Upload (Aadhaar, Land Record, Bank Statement)
  2. Farmer & Crop Details (age, state, district, crop, area, loan amount, production, price, rainfall)
  3. Review & Submit

**Constants:**
- `CROP_OPTIONS` — 16 crop types (Wheat, Rice, Maize, Soybean, Cotton, Sugarcane, Groundnut, Mustard, Gram/Chana, Tur/Arhar, Moong, Urad, Potato, Onion, Tomato, Banana)
- `STATE_OPTIONS` — 19 Indian states
- `DISTRICT_MAP` — State → districts mapping

**Functions:**

| Function | Description |
|----------|-------------|
| `render_farmer_page()` | Main page renderer with sidebar nav + floating chatbot |
| `_render_new_application(user)` | 3-step application form |
| `_render_my_applications(user)` | Application list with status tracking |
| `_render_floating_chatbot(user)` | Sidebar chat widget |
| `_add_chat(user, question)` | Appends Q&A to chat history |

---

### 5.6 `farmer_chatbot.py` — AI Chatbot Engine

| Property | Value |
|----------|-------|
| **Lines** | ~288 |
| **Purpose** | Rule-based agricultural loan chatbot |

**Pattern → Handler Mapping:**

| Regex Pattern | Handler | Topic |
|--------------|---------|-------|
| `eligib\|qualify\|can i (get\|apply)` | `_eligibility_response()` | Eligibility criteria |
| `document\|paper\|aadhaar\|land record` | `_documents_response()` | Required documents |
| `interest\|rate\|percent` | `_interest_response()` | Interest rates by risk |
| `how much\|loan amount\|maximum\|minimum` | `_loan_amount_response()` | Loan limits |
| `status\|track\|my application` | `_status_response(apps)` | Application tracking |
| `repay\|emi\|installment` | `_repayment_response()` | Repayment terms |
| `risk\|score\|rating` | `_risk_response()` | Risk scoring explanation |
| `process\|how to\|steps` | `_process_response()` | Application steps |
| `crop\|which crop` | `_crop_response()` | Supported crops |
| `contact\|help\|support` | `_contact_response()` | Helpline info |
| `hello\|hi\|hey\|good` | (inline greeting) | Greetings |
| *(no match)* | `_default_response()` | Fallback with suggestions |

**Eligibility Criteria (returned by chatbot):**
- Age: 18–65 years
- Land: Minimum 0.5 acres
- Documents: Aadhaar, Land Record, Bank Statement
- Crops: All 16 supported crop types
- Loan Range: ₹25,000 – ₹10,00,000
- Interest: 7% – 12% p.a. (based on risk)
- Tenure: 12 – 60 months

---

### 5.7 `lender_page.py` — Lender Dashboard

| Property | Value |
|----------|-------|
| **Lines** | ~705 |
| **Purpose** | Comprehensive lender analytics & decision platform |

**5 Dashboard Sections:**

#### Section 1: Portfolio Overview (`_render_overview`)
- **KPI Cards:** Total Applications, Total Loan Value (₹), Average Risk Score, High-Risk Alerts
- **Status Breakdown:** Pending / Approved / Rejected counts with progress bars
- **Risk Distribution:** HIGH / MEDIUM / LOW counts with visual indicators
- **Recent Alerts:** Table of high-risk flagged applications

#### Section 2: Loan Applications (`_render_applications`)
- **Filters:** Status (All/Pending/Approved/Rejected), Risk Level (All/HIGH/MEDIUM/LOW), Sort (Newest/Oldest/Amount/Risk)
- **Application Cards:** Farmer details, crop info, loan amount, risk category
- **Actions:** Approve ✅ / Reject ❌ / Contact 📞 buttons → `update_application_status()`

#### Section 3: AI Risk Analyzer (`_render_risk_analyzer`) — *Core Feature*
- **Input Parameters:** Crop (dropdown), Production (tonnes), Price (₹/quintal), Rainfall (mm), District
- **Multi-Factor Analysis:**
  - Weather intelligence → drought/flood risk
  - Commodity price analysis → price trend risk
  - News sentiment analysis → sector outlook
  - ML model prediction → default probability
- **Output:**
  - Risk scores: 30-day, 60-day, 90-day
  - Risk category: LOW (0–40%) / MEDIUM (40–70%) / HIGH (70–100%)
  - Loan Decision Summary with repayment assessment
  - Recommendation: Approve / Approve with Conditions / Reject

#### Section 4: Document Verifications (`_render_doc_verifications`)
- All stored DigiLocker verification records
- Stats: Total verified, by document type, verification success rate

#### Section 5: Market Intelligence (`_render_market_intel`)
- Commodity Price Dashboard (price, MSP, trends)
- News Sentiment Dashboard (articles, sentiment scores)

**Constants:**
- `CROP_OPTIONS` — 16 crops
- `CROP_CODE_MAP` — Crop name → numeric code (1–16) for ML model

---

### 5.8 `loan_backend.py` — Loan Data Management

| Property | Value |
|----------|-------|
| **Lines** | ~114 |
| **Purpose** | CRUD operations for loan applications |
| **Storage** | `loan_applications.json` |

**Application Schema:**
```json
{
  "app_id": "AGRI-2026-1709856000",
  "farmer_username": "ravi_kumar",
  "farmer_name": "Ravi Kumar",
  "submitted_at": "2026-03-08T01:18:00",
  "status": "Pending",
  "farmer_info": { "age": 35, "state": "...", "district": "..." },
  "crop_details": { "crop": "Wheat", "area": 5.0, "loan_amount": 100000, ... },
  "doc_status": { "verified_count": 3, "all_verified": true, ... },
  "risk_analysis": null
}
```

**Functions:**

| Function | Returns | Description |
|----------|---------|-------------|
| `submit_application(farmer_info, crop_details, doc_status)` | `(app_id, app_dict)` | Creates application record |
| `get_all_applications()` | `list` | All applications (date desc) |
| `get_application(app_id)` | `dict` or `None` | Single application lookup |
| `update_application_status(app_id, status, reviewed_by, notes)` | `bool` | Approve/Reject with notes |
| `update_application_risk(app_id, risk30, risk60, risk90, category)` | `bool` | Store AI risk analysis |
| `get_farmer_applications(username)` | `list` | Farmer's own apps (date desc) |
| `get_application_stats()` | `dict` | Aggregated portfolio stats |

---

### 5.9 `risk_prediction.py` — ML Risk Engine

| Property | Value |
|----------|-------|
| **Lines** | ~89 |
| **Purpose** | Train & serve RandomForest risk prediction model |
| **Model File** | `loan_risk_model.pkl` |

**Model Configuration:**

| Parameter | Value |
|-----------|-------|
| Algorithm | RandomForestClassifier |
| Estimators | 200 trees |
| Max Depth | 15 |
| Min Samples Leaf | 10 |
| Training Samples | 20,000 synthetic records |
| Random State | 42 |

**Training Data Ranges (realistic Indian agriculture):**

| Feature | Min | Max | Unit |
|---------|-----|-----|------|
| Crop Code | 1 | 16 | categorical |
| Production | 50 | 5,000 | tonnes |
| Price | 500 | 5,000 | ₹/quintal |
| Rainfall | 200 | 1,500 | mm |

**Risk Scoring Formula:**
```
rain_score  = clip((900 - rainfall) / 700, 0, 1)      # Low rain → high risk
prod_score  = clip((2000 - production) / 1950, 0, 1)   # Low production → high risk
price_score = clip((3000 - price) / 2500, 0, 1)        # Low price → high risk

combined = 0.35 × rain_score + 0.35 × prod_score + 0.30 × price_score + noise
label = 1 if combined > 0.5 else 0
```

**Risk Output:**
```
probability = model.predict_proba(features)[0][1]
risk_30 = probability × 0.6
risk_60 = probability × 0.8
risk_90 = probability × 1.0
```

**Risk Categories:**

| Range | Category | Recommendation |
|-------|----------|----------------|
| 0 – 40% | 🟢 LOW | Approve — low default risk |
| 40 – 70% | 🟡 MEDIUM | Caution — moderate risk, additional review recommended |
| 70 – 100% | 🔴 HIGH | High risk — consider rejection or additional collateral |

---

### 5.10 `document_processing.py` — DigiLocker Verification

| Property | Value |
|----------|-------|
| **Lines** | ~372 |
| **Purpose** | Document upload, verification & tamper detection |
| **Storage** | `digilocker_store.json` |

**Required Documents:**

| Document | Format | Issuer | Verification |
|----------|--------|--------|--------------|
| Aadhaar Card | PDF/JPG/PNG (5KB–10MB) | UIDAI | DigiLocker API (simulated) |
| Land Record | PDF/JPG/PNG (5KB–10MB) | Revenue Department | State Land Portal (simulated) |
| Bank Statement | PDF/JPG/PNG (5KB–10MB) | Bank | Bank Portal (simulated) |

**Verification Pipeline:**
```
Upload File
    │
    ├── Format Validation (size, extension)
    ├── SHA-256 Hash Generation (first 16 chars)
    ├── Structure Check (simulated)
    ├── Issuer Verification (simulated: UIDAI / Revenue / Bank)
    ├── Tamper Detection (hash comparison)
    ├── Digital Signature Check (simulated)
    └── Expiry Validation (simulated)
    │
    ▼
Verification Result:
    ├── verification_id: "DL-{timestamp}-AGR"
    ├── status: "VERIFIED" / "FAILED"
    ├── doc_hash: SHA-256 (16 chars)
    ├── checks: { format, structure, issuer, tamper, signature, expiry }
    └── Stored in digilocker_store.json
```

---

### 5.11 `weather_api.py` — Weather Intelligence

| Property | Value |
|----------|-------|
| **Lines** | ~118 |
| **Purpose** | Weather data + drought/flood risk assessment |

**API Endpoints:**
- Current Weather: `api.openweathermap.org/data/2.5/weather`
- 5-Day Forecast: `api.openweathermap.org/data/2.5/forecast`

**Supported Districts:** 20+ Indian districts with pre-configured coordinates (Guntur, Warangal, Nashik, Pune, Jaipur, Indore, Ludhiana, Coimbatore, etc.)

**Risk Assessment:**

| Risk Type | HIGH | MEDIUM | LOW |
|-----------|------|--------|-----|
| **Drought** | Rain < 2mm AND Humidity < 30% | Rain < 10mm OR Humidity < 45% | Otherwise |
| **Flood** | Rain > 150mm (5-day) | Rain > 80mm (5-day) | Otherwise |

**Fallback:** Demo weather data seeded by district name hash when API key unavailable.

---

### 5.12 `commodity_api.py` — Commodity Market Analytics

| Property | Value |
|----------|-------|
| **Lines** | ~161 |
| **Purpose** | Crop price tracking vs MSP with trend analysis |

**API:** API-Ninjas Commodity Price endpoint

**Demo Price Data (10 commodities):**

| Commodity | Price (₹/q) | MSP (₹/q) | 30d Change | Trend |
|-----------|-------------|-----------|------------|-------|
| Wheat | 2,275 | 2,125 | +3.2% | UP |
| Rice | 2,183 | 2,183 | -1.5% | STABLE |
| Cotton | 6,620 | 6,620 | -8.3% | DOWN |
| Soybean | 4,600 | 4,600 | +5.1% | UP |
| Sugarcane | 315 | 315 | +1.8% | STABLE |

**Price Risk Classification:**

| Signal | Condition |
|--------|-----------|
| 🔴 HIGH | 30d change < -10% OR (trend DOWN AND change < -5%) |
| 🟡 MEDIUM | 30d change < -3% OR trend DOWN |
| 🟢 LOW | 30d change > +5% AND trend UP, or stable |

---

### 5.13 `news_sentiment.py` — News Sentiment Analysis

| Property | Value |
|----------|-------|
| **Lines** | ~217 |
| **Purpose** | Agriculture news sentiment scoring & filtering |

**Sentiment Keywords:**

| Category | Keywords |
|----------|----------|
| **Positive** | growth, increase, surge, record, favorable, boost, msp, subsidy, relief, profit |
| **Negative** | drought, flood, pest, damage, loss, decline, disease, hailstorm, default, debt, distress |

**Scoring:** `score = (positive_count - negative_count) / total_words`

| Score Range | Classification |
|-------------|----------------|
| > 0.2 | 🟢 POSITIVE |
| < -0.2 | 🔴 NEGATIVE |
| -0.2 to 0.2 | 🟡 NEUTRAL |

**8 Demo News Articles:** Covering drought impact, MSP announcements, monsoon forecasts, pest outbreaks, record production, fertilizer prices, hailstorm damage, digital agriculture.

---

## 6. Data Flow Diagrams

### Farmer → Lender Data Flow

```
FARMER PORTAL                    DATA STORE                    LENDER DASHBOARD
─────────────                    ──────────                    ────────────────
Upload Docs ─────────────┐
                         │
Verify via DigiLocker ───┤
                         ▼
                    digilocker_store.json ──────────▶ Doc Verifications
                         │
Fill Crop Details ───────┤
                         ▼
Submit Application ─────▶ loan_applications.json ──▶ Application List
                                    │                      │
                                    │               Run Risk Analyzer
                                    │                      │
                                    │     ┌────────────────┘
                                    │     ▼
                                    │  ┌──────────────┐
                                    │  │ Weather API  │──┐
                                    │  │ Commodity API│──┤
                                    │  │ News Sentim. │──┤──▶ Multi-Factor Score
                                    │  │ ML Model     │──┘
                                    │  └──────────────┘
                                    │         │
                                    ◀─────────┘
                              risk_analysis stored
                                    │
Track Application Status ◀──────────┘──────────▶ Approve / Reject
```

---

## 7. Database Schema

### `users_db.json`
```json
{
  "farmers": {
    "<username>": {
      "salt": "<hex>",
      "password_hash": "<sha256>",
      "role": "farmer",
      "created_at": "<timestamp>",
      "profile": {
        "name": "...",
        "phone": "...",
        "state": "...",
        "district": "..."
      }
    }
  },
  "lenders": {
    "<username>": {
      "salt": "<hex>",
      "password_hash": "<sha256>",
      "role": "lender",
      "created_at": "<timestamp>",
      "profile": {
        "name": "...",
        "branch": "...",
        "designation": "..."
      }
    }
  }
}
```

### `loan_applications.json`
```json
{
  "applications": {
    "<app_id>": {
      "app_id": "AGRI-2026-1709856000",
      "farmer_username": "...",
      "farmer_name": "...",
      "submitted_at": "ISO-8601",
      "status": "Pending | Approved | Rejected | Under Review",
      "farmer_info": { "age", "state", "district" },
      "crop_details": { "crop", "crop_code", "area_acres", "loan_amount", "production", "price", "rainfall" },
      "doc_status": { "total_required", "verified_count", "all_verified", "documents": {...} },
      "risk_analysis": {
        "risk_30": 0.0-1.0,
        "risk_60": 0.0-1.0,
        "risk_90": 0.0-1.0,
        "category": "LOW | MEDIUM | HIGH",
        "analyzed_at": "ISO-8601"
      },
      "reviewed_by": "...",
      "review_notes": "...",
      "reviewed_at": "ISO-8601"
    }
  }
}
```

### `digilocker_store.json`
```json
{
  "<verification_id>": {
    "doc_type": "Aadhaar | Land Record | Bank Statement",
    "filename": "...",
    "doc_hash": "<sha256_16chars>",
    "verification_id": "DL-<timestamp>-AGR",
    "status": "VERIFIED | FAILED",
    "verified_at": "ISO-8601",
    "issuer": "UIDAI | Revenue Department | Bank",
    "checks": {
      "format": true,
      "structure": true,
      "issuer": true,
      "tamper": true,
      "signature": true,
      "expiry": true
    }
  }
}
```

---

## 8. ML Model Details

### Training Pipeline

```
Generate 20,000 synthetic samples
    │
    ├── crop_code:  randint(1, 16)
    ├── production: uniform(50, 5000) tonnes
    ├── price:      uniform(500, 5000) ₹/quintal
    └── rainfall:   uniform(200, 1500) mm
    │
    ▼
Compute Risk Label (continuous scoring):
    rain_score  = clip((900 - rainfall) / 700, 0, 1)
    prod_score  = clip((2000 - production) / 1950, 0, 1)
    price_score = clip((3000 - price) / 2500, 0, 1)
    combined    = 0.35 × rain + 0.35 × prod + 0.30 × price + noise
    label       = 1 (default) if combined > 0.5, else 0 (safe)
    │
    ▼
Train RandomForestClassifier(
    n_estimators=200,
    max_depth=15,
    min_samples_leaf=10,
    random_state=42
)
    │
    ▼
Save to loan_risk_model.pkl (auto-retrain if missing)
```

### Inference Pipeline

```
Input: (crop_code, production, price, rainfall)
    │
    ▼
model.predict_proba() → probability of class 1 (default)
    │
    ├── risk_30 = probability × 0.6
    ├── risk_60 = probability × 0.8
    └── risk_90 = probability × 1.0
    │
    ▼
Category Assignment:
    0%  – 40%  → 🟢 LOW    → "Approve"
    40% – 70%  → 🟡 MEDIUM → "Caution — review recommended"
    70% – 100% → 🔴 HIGH   → "Reject or require collateral"
```

---

## 9. API Integrations

### OpenWeatherMap (Weather)

| Endpoint | Purpose | Parameters |
|----------|---------|------------|
| `/data/2.5/weather` | Current conditions | lat, lon, appid, units=metric |
| `/data/2.5/forecast` | 5-day forecast (3h intervals) | lat, lon, appid, units=metric, cnt=40 |

**Fallback:** District-seeded deterministic demo data when API key is unavailable.

### API-Ninjas (Commodity Prices)

| Endpoint | Purpose | Parameters |
|----------|---------|------------|
| `/v1/commodityprice` | Live commodity pricing | name (e.g., "wheat") |

**Fallback:** Hardcoded `DEMO_PRICES` dictionary with 10 major Indian agricultural commodities.

---

## 10. Security Architecture

| Layer | Implementation |
|-------|----------------|
| **Password Storage** | SHA-256 hashed with per-user 16-byte random salt |
| **Salt Generation** | `secrets.token_hex(16)` — cryptographically secure |
| **Document Integrity** | SHA-256 hash for tamper detection |
| **Session Management** | Streamlit session_state (server-side, non-persistent) |
| **Input Validation** | Username (3-30 chars), password (≥4 chars), form field checks |
| **Role Isolation** | Separate farmer/lender namespaces in user DB and routing |
| **API Keys** | User-provided at runtime (not hardcoded in source) |

---

## 11. File Structure

```
agri-loan-ai-project/
│
├── .streamlit/
│   └── config.toml              # Theme configuration
│
├── app.py                       # Entry point & router (~48 lines)
├── home_page.py                 # Landing page UI (~290 lines)
├── auth.py                      # Login/Register UI (~385 lines)
├── auth_backend.py              # User authentication backend (~139 lines)
│
├── farmer_page.py               # Farmer portal (~490 lines)
├── farmer_chatbot.py            # AI chatbot engine (~288 lines)
│
├── lender_page.py               # Lender dashboard (~705 lines)
│
├── loan_backend.py              # Loan CRUD operations (~114 lines)
├── risk_prediction.py           # ML risk model (~89 lines)
├── document_processing.py       # DigiLocker verification (~372 lines)
├── weather_api.py               # Weather intelligence (~118 lines)
├── commodity_api.py             # Commodity analytics (~161 lines)
├── news_sentiment.py            # News sentiment analysis (~217 lines)
│
├── requirements.txt             # Python dependencies
├── AgriLend_AI_Hackathon.ipynb  # Jupyter notebook (development)
│
├── users_db.json                # User database (generated)
├── loan_applications.json       # Loan records (generated)
├── digilocker_store.json        # Verification records (generated)
└── loan_risk_model.pkl          # Trained ML model (generated)
```

**Total Source Code:** ~3,666 lines across 13 Python modules

---

## 12. Setup & Running

### Prerequisites
- Python 3.9+
- pip (Python package manager)

### Installation

```bash
# Clone or navigate to project directory
cd agri-loan-ai-project

# Create virtual environment
python -m venv .venv

# Activate (Windows)
.venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt
```

### Running the Application

```bash
streamlit run app.py
```

The application launches at `http://localhost:8501`.

### Demo Credentials

| Username | Password | Role |
|----------|----------|------|
| `demo` | `demo` | Farmer |
| `demo` | `demo` | Lender |
| `ravi_kumar` | `pass123` | Farmer |
| `hdfc_officer` | `pass123` | Lender |

### Generated Files (auto-created on first run)
- `users_db.json` — seeded with demo users
- `loan_applications.json` — empty, populated when farmers apply
- `digilocker_store.json` — empty, populated on document upload
- `loan_risk_model.pkl` — trained ML model (~2MB)

---

> **Built for the AI Hackathon 2026** | AgriLend AI — Transforming Agricultural Credit with Artificial Intelligence
