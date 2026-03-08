"""
Loan Applications Backend — AgriLend AI
Handles loan application submission (by farmers) and review (by lenders).
Stores applications persistently in a JSON file.
"""

import json
import os
import time

DB_PATH = os.path.join(os.path.dirname(__file__), "loan_applications.json")


def _load_db():
    if os.path.exists(DB_PATH):
        with open(DB_PATH, "r", encoding="utf-8") as f:
            return json.load(f)
    return {}


def _save_db(db):
    with open(DB_PATH, "w", encoding="utf-8") as f:
        json.dump(db, f, indent=2, ensure_ascii=False)


def _generate_app_id():
    ts = int(time.time() * 1000) % 100000
    return f"AGRI-2026-{ts:05d}"


def submit_application(farmer_info, crop_details, doc_status):
    """
    Submit a new loan application from a farmer.
    Returns (app_id, application_dict).
    """
    app_id = _generate_app_id()

    application = {
        "id": app_id,
        "status": "Under Review",
        "submitted_at": time.strftime("%Y-%m-%d %H:%M:%S"),
        "date": time.strftime("%Y-%m-%d"),

        # Farmer info
        "farmer": farmer_info.get("name", ""),
        "username": farmer_info.get("username", ""),
        "phone": farmer_info.get("phone", ""),
        "state": farmer_info.get("state", ""),
        "district": farmer_info.get("district", ""),

        # Crop & loan details
        "crop": crop_details.get("crop_name", ""),
        "production": crop_details.get("production", 0),
        "price": crop_details.get("price", 0),
        "rainfall": crop_details.get("rainfall", 0),
        "land": crop_details.get("land_acres", 0),
        "amount": crop_details.get("loan_amount", 0),

        # Docs
        "docs_verified": doc_status.get("all_verified", False),
        "docs_count": doc_status.get("verified_count", 0),

        # Risk (computed by lender later, or set to None)
        "risk30": None,
        "risk60": None,
        "risk90": None,
        "category": None,

        # Lender review fields
        "reviewed_by": None,
        "reviewed_at": None,
        "lender_notes": None,
    }

    db = _load_db()
    db[app_id] = application
    _save_db(db)

    return app_id, application


def get_all_applications():
    """Get all applications as a list, sorted by date descending."""
    db = _load_db()
    apps = list(db.values())
    apps.sort(key=lambda x: x.get("submitted_at", ""), reverse=True)
    return apps


def get_application(app_id):
    """Get a single application by ID."""
    db = _load_db()
    return db.get(app_id)


def update_application_status(app_id, status, reviewed_by=None, notes=None):
    """Update application status (Approved / Rejected / Under Review)."""
    db = _load_db()
    if app_id not in db:
        return False
    db[app_id]["status"] = status
    db[app_id]["reviewed_by"] = reviewed_by
    db[app_id]["reviewed_at"] = time.strftime("%Y-%m-%d %H:%M:%S")
    if notes:
        db[app_id]["lender_notes"] = notes
    _save_db(db)
    return True


def update_application_risk(app_id, risk30, risk60, risk90, category):
    """Store risk analysis results on an application."""
    db = _load_db()
    if app_id not in db:
        return False
    db[app_id]["risk30"] = risk30
    db[app_id]["risk60"] = risk60
    db[app_id]["risk90"] = risk90
    db[app_id]["category"] = category
    _save_db(db)
    return True


def get_farmer_applications(username):
    """Get all applications submitted by a specific farmer."""
    db = _load_db()
    apps = [a for a in db.values() if a.get("username") == username]
    apps.sort(key=lambda x: x.get("submitted_at", ""), reverse=True)
    return apps


def get_application_stats():
    """Return aggregate stats for the lender overview."""
    apps = get_all_applications()
    total = len(apps)
    if total == 0:
        return {
            "total": 0, "total_amount": 0, "pending": 0, "approved": 0,
            "rejected": 0, "avg_risk": 0, "high_risk": 0, "low_risk": 0, "medium_risk": 0,
        }
    return {
        "total": total,
        "total_amount": sum(a.get("amount", 0) for a in apps),
        "pending": sum(1 for a in apps if a["status"] == "Under Review"),
        "approved": sum(1 for a in apps if a["status"] == "Approved"),
        "rejected": sum(1 for a in apps if a["status"] == "Rejected"),
        "avg_risk": _safe_avg([a["risk90"] for a in apps if a.get("risk90") is not None]),
        "high_risk": sum(1 for a in apps if a.get("category") == "HIGH RISK"),
        "medium_risk": sum(1 for a in apps if a.get("category") == "MEDIUM RISK"),
        "low_risk": sum(1 for a in apps if a.get("category") == "LOW RISK"),
    }


def _safe_avg(values):
    if not values:
        return 0
    return round(sum(values) / len(values), 1)
