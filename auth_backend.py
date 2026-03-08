"""
Authentication Backend — AgriLend AI
Handles user registration, login, and persistent storage via JSON file.
"""

import hashlib
import json
import os
import secrets
import time

DB_PATH = os.path.join(os.path.dirname(__file__), "users_db.json")

# Default seed users (created on first run)
_SEED_USERS = {
    "farmer": [
        {"username": "farmer1", "password": "farmer123", "name": "Ramesh Kumar",
         "phone": "9876543210", "state": "Uttar Pradesh", "district": "Kanpur"},
        {"username": "farmer2", "password": "farmer456", "name": "Suresh Yadav",
         "phone": "9123456789", "state": "Maharashtra", "district": "Pune"},
        {"username": "demo", "password": "demo", "name": "Demo Farmer",
         "phone": "9000000000", "state": "Uttar Pradesh", "district": "Kanpur"},
    ],
    "lender": [
        {"username": "lender1", "password": "lender123", "name": "Priya Sharma",
         "branch": "SBI Kanpur Main", "designation": "Loan Officer"},
        {"username": "admin", "password": "admin123", "name": "Rajesh Verma",
         "branch": "SBI Regional Office", "designation": "Branch Manager"},
        {"username": "demo", "password": "demo", "name": "Demo Lender",
         "branch": "AgriLend HQ", "designation": "Loan Officer"},
    ],
}


def _hash_password(password: str, salt: str) -> str:
    return hashlib.sha256(f"{salt}:{password}".encode()).hexdigest()


def _generate_salt() -> str:
    return secrets.token_hex(16)


# ─── Database helpers ────────────────────────────────────────────────

def _load_db() -> dict:
    if os.path.exists(DB_PATH):
        with open(DB_PATH, "r", encoding="utf-8") as f:
            return json.load(f)
    return _init_db()


def _save_db(db: dict) -> None:
    with open(DB_PATH, "w", encoding="utf-8") as f:
        json.dump(db, f, indent=2, ensure_ascii=False)


def _init_db() -> dict:
    """Create DB with seed users."""
    db = {"farmer": {}, "lender": {}, "sessions": {}}
    for role, users in _SEED_USERS.items():
        for u in users:
            salt = _generate_salt()
            record = {
                "password_hash": _hash_password(u["password"], salt),
                "salt": salt,
                "created_at": time.time(),
            }
            # Copy profile fields (skip username & password)
            for k, v in u.items():
                if k not in ("username", "password"):
                    record[k] = v
            db[role][u["username"]] = record
    _save_db(db)
    return db


# ─── Public API ──────────────────────────────────────────────────────

def authenticate(username: str, password: str, role: str):
    """Verify credentials. Returns user profile dict or None."""
    db = _load_db()
    role_db = db.get(role, {})
    user = role_db.get(username)
    if not user:
        return None
    if user["password_hash"] != _hash_password(password, user["salt"]):
        return None
    # Build profile (exclude sensitive fields)
    profile = {k: v for k, v in user.items() if k not in ("password_hash", "salt")}
    profile["username"] = username
    profile["role"] = role
    return profile


def register_user(username: str, password: str, role: str, profile: dict):
    """Register a new user. Returns (success, message)."""
    if not username or not password:
        return False, "Username and password are required."
    if len(password) < 4:
        return False, "Password must be at least 4 characters."
    if role not in ("farmer", "lender"):
        return False, "Invalid role."

    db = _load_db()
    if username in db.get(role, {}):
        return False, "Username already exists for this role."

    salt = _generate_salt()
    record = {
        "password_hash": _hash_password(password, salt),
        "salt": salt,
        "created_at": time.time(),
    }
    record.update(profile)

    if role not in db:
        db[role] = {}
    db[role][username] = record
    _save_db(db)
    return True, "Registration successful!"


def get_user_count(role: str = None) -> int:
    """Get number of registered users."""
    db = _load_db()
    if role:
        return len(db.get(role, {}))
    return len(db.get("farmer", {})) + len(db.get("lender", {}))


def user_exists(username: str, role: str) -> bool:
    db = _load_db()
    return username in db.get(role, {})
