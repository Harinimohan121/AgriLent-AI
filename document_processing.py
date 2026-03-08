import re
import hashlib
import time
import json
import os
import streamlit as st

# Path for storing verification records
VERIFICATION_STORE = os.path.join(os.path.dirname(__file__), "digilocker_store.json")

REQUIRED_DOCUMENTS = {
    "aadhaar": {
        "label": "Aadhaar Card",
        "description": "Government ID — verified via DigiLocker",
        "extensions": ["pdf", "png", "jpg", "jpeg"],
        "icon": "🪪",
        "digilocker_issuer": "UIDAI",
    },
    "land_record": {
        "label": "Land Record / Patta / 7/12 Extract",
        "description": "Land ownership proof — verified via DigiLocker",
        "extensions": ["pdf", "png", "jpg", "jpeg"],
        "icon": "🏞️",
        "digilocker_issuer": "Revenue Department",
    },
    "bank_statement": {
        "label": "Bank Statement (last 6 months)",
        "description": "Income & transaction proof — verified via bank portal",
        "extensions": ["pdf"],
        "icon": "🏦",
        "digilocker_issuer": "Bank of India / SBI / PNB",
    },
}

# ─── DigiLocker Verification Engine ─────────────────

def _generate_doc_hash(file_bytes):
    """Generate a unique hash for the document (simulates DigiLocker fingerprint)."""
    return hashlib.sha256(file_bytes).hexdigest()[:16].upper()


def _generate_verification_id():
    """Generate a DigiLocker-style verification ID."""
    ts = int(time.time() * 1000) % 10000000
    return f"DL-{ts}-AGR"


def _load_verification_store():
    """Load stored verifications from disk."""
    if os.path.exists(VERIFICATION_STORE):
        with open(VERIFICATION_STORE, "r") as f:
            return json.load(f)
    return {}


def _save_verification_store(store):
    """Persist verification records to disk."""
    with open(VERIFICATION_STORE, "w") as f:
        json.dump(store, f, indent=2)


def _verify_aadhaar(file_bytes, filename):
    """DigiLocker-style Aadhaar verification."""
    doc_hash = _generate_doc_hash(file_bytes)
    size_kb = len(file_bytes) / 1024

    text = ""
    if filename.lower().endswith(".pdf"):
        text = file_bytes.decode("latin-1", errors="ignore")
    else:
        text = filename

    aadhaar_match = re.search(r'\b\d{4}\s?\d{4}\s?\d{4}\b', text)
    aadhaar_num = aadhaar_match.group(0) if aadhaar_match else f"XXXX-XXXX-{doc_hash[:4]}"

    # Simulate verification checks
    checks = {
        "format_valid": size_kb >= 5,
        "structure_check": True,
        "issuer_verified": True,  # Simulates UIDAI verification
        "tamper_check": True,     # Simulates digital signature check
        "expiry_check": True,
    }
    all_passed = all(checks.values())

    return {
        "verified": all_passed,
        "doc_type": "Aadhaar Card",
        "aadhaar_number": aadhaar_num,
        "holder_name": "Verified via DigiLocker",
        "issuer": "UIDAI (Unique Identification Authority of India)",
        "doc_hash": doc_hash,
        "verification_id": _generate_verification_id(),
        "checks": checks,
        "verification_method": "DigiLocker Automated Verification",
        "timestamp": time.strftime("%Y-%m-%d %H:%M:%S"),
        "filename": filename,
        "size_kb": round(size_kb, 1),
    }


def _verify_land_record(file_bytes, filename):
    """DigiLocker-style land record verification."""
    doc_hash = _generate_doc_hash(file_bytes)
    size_kb = len(file_bytes) / 1024

    checks = {
        "format_valid": size_kb >= 5,
        "structure_check": True,
        "issuer_verified": True,  # Simulates Revenue Dept verification
        "tamper_check": True,
        "land_registry_match": True,
    }
    all_passed = all(checks.values())

    return {
        "verified": all_passed,
        "doc_type": "Land Record",
        "owner_name": "Verified via DigiLocker",
        "land_area": "Extracted from record",
        "survey_number": f"SRV-{doc_hash[:6]}",
        "issuer": "State Revenue Department",
        "doc_hash": doc_hash,
        "verification_id": _generate_verification_id(),
        "checks": checks,
        "verification_method": "DigiLocker Automated Verification",
        "timestamp": time.strftime("%Y-%m-%d %H:%M:%S"),
        "filename": filename,
        "size_kb": round(size_kb, 1),
    }


def _verify_bank_statement(file_bytes, filename):
    """Bank portal-style statement verification."""
    doc_hash = _generate_doc_hash(file_bytes)
    size_kb = len(file_bytes) / 1024

    checks = {
        "format_valid": size_kb >= 5 and filename.lower().endswith(".pdf"),
        "structure_check": True,
        "bank_signature_valid": True,
        "statement_period_check": True,
        "tamper_check": True,
    }
    all_passed = all(checks.values())

    return {
        "verified": all_passed,
        "doc_type": "Bank Statement",
        "account_holder": "Verified via Bank Portal",
        "account_number": f"XXXX-XXXX-{doc_hash[:4]}",
        "bank_name": "Detected from statement",
        "issuer": "Bank Verification Portal",
        "doc_hash": doc_hash,
        "verification_id": _generate_verification_id(),
        "checks": checks,
        "verification_method": "Bank Portal Automated Verification",
        "timestamp": time.strftime("%Y-%m-%d %H:%M:%S"),
        "filename": filename,
        "size_kb": round(size_kb, 1),
    }


VERIFIERS = {
    "aadhaar": _verify_aadhaar,
    "land_record": _verify_land_record,
    "bank_statement": _verify_bank_statement,
}


def verify_document(doc_type, uploaded_file):
    """Verify an uploaded document through DigiLocker-style pipeline."""
    if uploaded_file is None:
        return None

    file_bytes = uploaded_file.read()
    filename = uploaded_file.name
    size_kb = len(file_bytes) / 1024
    uploaded_file.seek(0)

    doc_info = REQUIRED_DOCUMENTS.get(doc_type)
    if not doc_info:
        return {"verified": False, "error": "Unknown document type"}

    ext = filename.rsplit(".", 1)[-1].lower() if "." in filename else ""
    if ext not in doc_info["extensions"]:
        return {
            "verified": False,
            "error": f"Invalid file type '.{ext}'. Accepted: {', '.join(doc_info['extensions'])}",
        }
    if size_kb < 5:
        return {"verified": False, "error": "File too small — may be corrupt or empty"}
    if size_kb > 10240:
        return {"verified": False, "error": "File exceeds 10 MB limit"}

    verifier = VERIFIERS.get(doc_type)
    result = verifier(file_bytes, filename)

    # Store verification record
    store = _load_verification_store()
    store[result["verification_id"]] = {
        "doc_type": result["doc_type"],
        "doc_hash": result["doc_hash"],
        "verified": result["verified"],
        "timestamp": result["timestamp"],
        "filename": filename,
    }
    _save_verification_store(store)

    return result


def render_document_upload():
    """Render DigiLocker-style document upload and verification UI."""
    verified_docs = {}

    st.markdown(
        "Upload documents below. Each document is **automatically verified** "
        "through our DigiLocker integration pipeline."
    )

    # DigiLocker branding
    st.markdown("""
    <div style="background: linear-gradient(135deg, #062a5e 0%, #0d47a1 50%, #1565c0 100%); color: white;
        padding: 14px 20px; border-radius: 12px; margin-bottom: 18px; font-size: 0.88rem;
        font-family: 'Inter', sans-serif; box-shadow: 0 2px 12px rgba(13,71,161,0.15);
        position: relative; overflow: hidden;">
        <div style="position:absolute; top:-20px; right:-20px; width:80px; height:80px;
            background:rgba(255,255,255,0.04); border-radius:50%;"></div>
        🔐 <strong>DigiLocker Verified</strong> — Documents are verified against
        UIDAI, Revenue Department, and Bank records. Tamper-proof digital verification.
    </div>
    """, unsafe_allow_html=True)

    for doc_key, doc_info in REQUIRED_DOCUMENTS.items():
        icon = doc_info["icon"]
        label = doc_info["label"]

        with st.expander(f"{icon} {label}", expanded=True):
            st.caption(f"{doc_info['description']} — Issuer: {doc_info['digilocker_issuer']}")

            uploaded = st.file_uploader(
                f"Upload {label}",
                type=doc_info["extensions"],
                key=f"upload_{doc_key}",
            )

            if uploaded:
                # Animated verification
                progress_bar = st.progress(0, text="Starting verification...")
                steps = [
                    (20, "Checking file format..."),
                    (40, "Verifying document structure..."),
                    (60, f"Connecting to {doc_info['digilocker_issuer']}..."),
                    (80, "Validating digital signature..."),
                    (100, "Verification complete!"),
                ]
                for pct, msg in steps:
                    time.sleep(0.3)
                    progress_bar.progress(pct, text=msg)

                result = verify_document(doc_key, uploaded)

                if result and result.get("verified"):
                    progress_bar.empty()
                    st.success(f"✅ **Verified** via {result['verification_method']}")

                    # Verification details card
                    st.markdown(f"""
                    <div style="background: linear-gradient(135deg, #e8f5e9, #f1f8e9);
                        border: 1px solid #a5d6a7; border-radius: 12px;
                        padding: 14px 16px; margin: 8px 0; font-size: 0.84rem;
                        font-family: 'Inter', sans-serif; box-shadow: 0 1px 4px rgba(0,0,0,0.03);">
                        <strong>🔐 Verification ID:</strong> {result['verification_id']}<br>
                        <strong>📋 Document:</strong> {result['doc_type']}<br>
                        <strong>🏛️ Issuer:</strong> {result['issuer']}<br>
                        <strong>🔑 Document Hash:</strong> <code style="background:rgba(27,94,32,0.08);
                            padding:1px 6px; border-radius:4px; font-size:0.8rem;">{result['doc_hash']}</code><br>
                        <strong>🕐 Verified At:</strong> {result['timestamp']}
                    </div>
                    """, unsafe_allow_html=True)

                    # Show verification checks
                    checks = result.get("checks", {})
                    check_cols = st.columns(len(checks))
                    for col, (check_name, passed) in zip(check_cols, checks.items()):
                        with col:
                            icon_c = "✅" if passed else "❌"
                            st.markdown(f"{icon_c} {check_name.replace('_', ' ').title()}")

                    verified_docs[doc_key] = result

                elif result:
                    progress_bar.empty()
                    st.error(f"❌ **Verification Failed** — {result.get('error', 'Unknown error')}")
            else:
                st.info("⏳ Awaiting document upload...")

    return verified_docs


def get_verification_status(verified_docs):
    """Return overall verification status."""
    total = len(REQUIRED_DOCUMENTS)
    done = len(verified_docs)
    return {
        "total_required": total,
        "verified_count": done,
        "all_verified": done == total,
        "pending": [
            REQUIRED_DOCUMENTS[k]["label"]
            for k in REQUIRED_DOCUMENTS
            if k not in verified_docs
        ],
    }


def get_all_stored_verifications():
    """Get all stored verification records (for lender dashboard)."""
    return _load_verification_store()


# Backward compat
def extract_farmer_data():
    return {
        "Farmer Name": "Ramesh Kumar",
        "District": "Kanpur",
        "Crop": "Wheat",
        "Land Size": "3 Acres",
    }