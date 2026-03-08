"""
Farmer Chatbot — AgriLend AI
Rule-based assistant for farmer loan queries, eligibility, and guidance.
"""

import re
from loan_backend import get_farmer_applications

# ─── Knowledge Base ──────────────────────────────────────────────────

ELIGIBILITY_CRITERIA = {
    "age": "18–65 years",
    "land": "Minimum 0.5 acres of agricultural land",
    "documents": "Aadhaar Card, Land Records, Bank Statement (all verified via DigiLocker)",
    "crops": "All major crops supported: Wheat, Rice, Maize, Cotton, Sugarcane, Soybean, etc.",
    "loan_range": "₹10,000 to ₹50,00,000",
    "interest": "7%–12% per annum (varies by risk category)",
    "tenure": "6 months to 5 years",
}

_PATTERNS = [
    # Eligibility
    (r"eligib|qualify|can i (get|apply|take)|am i eligible|who can apply",
     lambda _u, _a: _eligibility_response()),
    # Documents
    (r"document|paper|aadhaar|aadhar|land record|bank statement|digilocker|upload|verify",
     lambda _u, _a: _documents_response()),
    # Interest rate
    (r"interest|rate|percent|%",
     lambda _u, _a: _interest_response()),
    # Loan amount
    (r"(how much|maximum|minimum|loan amount|limit|range)",
     lambda _u, _a: _loan_amount_response()),
    # Application status
    (r"status|track|where is|my application|my loan|pending|approved|rejected",
     lambda _u, apps: _status_response(apps)),
    # Repayment
    (r"repay|emi|installment|pay back|tenure|duration",
     lambda _u, _a: _repayment_response()),
    # Risk / score
    (r"risk|score|rating|category|low risk|high risk|medium risk",
     lambda _u, _a: _risk_response()),
    # Process / how to apply
    (r"how to apply|process|step|procedure|apply for loan",
     lambda _u, _a: _process_response()),
    # Crop specific
    (r"which crop|crop.*support|supported crop|crop list",
     lambda _u, _a: _crop_response()),
    # Contact / help
    (r"contact|help|support|phone|email|helpline|complaint",
     lambda _u, _a: _contact_response()),
    # Greeting
    (r"^(hi|hello|hey|good morning|good afternoon|good evening|namaste)",
     lambda _u, _a: "🙏 **Namaste!** Welcome to AgriLend AI support.\n\n"
                     "I can help you with:\n"
                     "- Loan **eligibility** criteria\n"
                     "- **Documents** required\n"
                     "- **Interest rates** and repayment\n"
                     "- Application **status** tracking\n"
                     "- **How to apply** for a loan\n\n"
                     "Just ask your question!"),
    # Thanks
    (r"thank|thanks|dhanyavaad",
     lambda _u, _a: "You're welcome! 😊 Feel free to ask if you have more questions."),
]


def get_bot_response(user_message, username=""):
    """Return a chatbot response for the farmer's message."""
    apps = get_farmer_applications(username) if username else []
    msg_lower = user_message.strip().lower()

    for pattern, handler in _PATTERNS:
        if re.search(pattern, msg_lower):
            return handler(msg_lower, apps)

    return _default_response()


# ─── Response Builders ───────────────────────────────────────────────

def _eligibility_response():
    return (
        "## ✅ Loan Eligibility Criteria\n\n"
        f"| Requirement | Details |\n"
        f"|---|---|\n"
        f"| **Age** | {ELIGIBILITY_CRITERIA['age']} |\n"
        f"| **Land** | {ELIGIBILITY_CRITERIA['land']} |\n"
        f"| **Documents** | {ELIGIBILITY_CRITERIA['documents']} |\n"
        f"| **Supported Crops** | {ELIGIBILITY_CRITERIA['crops']} |\n"
        f"| **Loan Range** | {ELIGIBILITY_CRITERIA['loan_range']} |\n\n"
        "📌 All documents must be verified through DigiLocker before submission."
    )


def _documents_response():
    return (
        "## 📄 Required Documents\n\n"
        "You need **3 documents**, all verified through DigiLocker:\n\n"
        "1. **Aadhaar Card** — For identity verification\n"
        "2. **Land Records** — Proof of agricultural land ownership\n"
        "3. **Bank Statement** — Financial history (last 6 months)\n\n"
        "Upload them in **Step 1** of the application form. "
        "Our system automatically checks authenticity using hash-based verification."
    )


def _interest_response():
    return (
        "## 💰 Interest Rates\n\n"
        "| Risk Category | Interest Rate | Description |\n"
        "|---|---|---|\n"
        "| 🟢 **Low Risk** | 7–8% p.a. | Strong repayment profile |\n"
        "| 🟡 **Medium Risk** | 9–10% p.a. | Moderate risk, standard terms |\n"
        "| 🔴 **High Risk** | 11–12% p.a. | Higher risk, may need collateral |\n\n"
        "The rate depends on your AI-calculated risk score based on crop, production, "
        "rainfall, weather, and market conditions."
    )


def _loan_amount_response():
    return (
        "## 💵 Loan Amount Details\n\n"
        f"- **Minimum:** ₹10,000\n"
        f"- **Maximum:** ₹50,00,000\n\n"
        "The approved amount depends on:\n"
        "- Land size and location\n"
        "- Crop type and expected production\n"
        "- Your risk score (AI-assessed)\n"
        "- Document verification status\n\n"
        "Typically, loans up to **₹1,60,000 per acre** are available for major crops."
    )


def _status_response(apps):
    if not apps:
        return (
            "📂 You don't have any loan applications yet.\n\n"
            "Go to **📝 New Application** from the sidebar to submit one!"
        )
    lines = ["## 📋 Your Application Status\n"]
    for app in apps:
        status = app["status"]
        icon = "✅" if status == "Approved" else ("❌" if status == "Rejected" else "⏳")
        lines.append(
            f"- {icon} **{app['id']}** — {app.get('crop', 'N/A')} | "
            f"₹{app.get('amount', 0):,} | **{status}**"
        )
        if app.get("lender_notes"):
            lines.append(f"  - 📝 Lender Notes: _{app['lender_notes']}_")
    lines.append("\nCheck **📂 My Applications** for full details.")
    return "\n".join(lines)


def _repayment_response():
    return (
        "## 📅 Repayment Information\n\n"
        "| Feature | Details |\n"
        "|---|---|\n"
        "| **Tenure** | 6 months to 5 years |\n"
        "| **Mode** | Harvest-linked or monthly EMI |\n"
        "| **Grace Period** | Up to 3 months for crop loans |\n"
        "| **Prepayment** | Allowed without penalty |\n\n"
        "💡 **Tip:** Harvest-linked repayment aligns your payments with crop sale "
        "income, making it easier to manage cash flow."
    )


def _risk_response():
    return (
        "## 🔍 How Risk Score Works\n\n"
        "Our AI model evaluates your loan risk using:\n\n"
        "1. **Crop & Production** — Type, expected yield, land size\n"
        "2. **Weather Data** — Rainfall, drought/flood risk for your district\n"
        "3. **Market Prices** — Current commodity prices vs. MSP\n"
        "4. **News Sentiment** — Agriculture sector outlook\n\n"
        "| Risk Level | 90-Day Default* | Outcome |\n"
        "|---|---|---|\n"
        "| 🟢 Low | 0–40% | Loan recommended |\n"
        "| 🟡 Medium | 40–70% | Conditional approval |\n"
        "| 🔴 High | 70–100% | Additional review needed |\n\n"
        "*Default probability is estimated — a low probability means your loan is safer.*"
    )


def _process_response():
    return (
        "## 📝 How to Apply for a Loan\n\n"
        "**Step 1 — Upload Documents**\n"
        "Upload Aadhaar, Land Records, and Bank Statement. They are auto-verified via DigiLocker.\n\n"
        "**Step 2 — Fill Details**\n"
        "Enter your personal info, crop details, expected production, and loan amount.\n\n"
        "**Step 3 — Review & Submit**\n"
        "Review your application summary and submit. The lender receives it instantly.\n\n"
        "**After Submission:**\n"
        "- Lender reviews your application + AI risk analysis\n"
        "- You get Approved / Rejected / Under Review status\n"
        "- Track everything in **📂 My Applications**"
    )


def _crop_response():
    return (
        "## 🌱 Supported Crops\n\n"
        "We support loans for all major crops:\n\n"
        "**Cereals:** Wheat, Rice, Maize, Barley, Jowar, Bajra\n"
        "**Cash Crops:** Cotton, Sugarcane\n"
        "**Oilseeds:** Soybean, Groundnut, Mustard\n"
        "**Vegetables:** Potato, Onion, Tomato\n"
        "**Plantation:** Coffee, Tea\n\n"
        "Select your crop from the dropdown in the application form."
    )


def _contact_response():
    return (
        "## 📞 Need More Help?\n\n"
        "- **Helpline:** 1800-XXX-XXXX (toll free)\n"
        "- **Email:** support@agrilend.ai\n"
        "- **Hours:** Mon–Sat, 9 AM – 6 PM\n\n"
        "You can also check the **📂 My Applications** section for lender notes "
        "on your applications."
    )


def _default_response():
    return (
        "I'm not sure I understand that. Here are some things you can ask me:\n\n"
        "- **\"Am I eligible for a loan?\"**\n"
        "- **\"What documents do I need?\"**\n"
        "- **\"What is the interest rate?\"**\n"
        "- **\"How much loan can I get?\"**\n"
        "- **\"What is my application status?\"**\n"
        "- **\"How to apply for a loan?\"**\n"
        "- **\"How does the risk score work?\"**\n"
        "- **\"What crops are supported?\"**\n"
        "- **\"Tell me about repayment options\"**"
    )
