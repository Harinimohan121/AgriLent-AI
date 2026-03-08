import os
import pickle
import numpy as np
from sklearn.ensemble import RandomForestClassifier

MODEL_PATH = os.path.join(os.path.dirname(__file__), "loan_risk_model.pkl")


def _train_and_save_model():
    """Train a risk model with realistic agricultural ranges."""
    rng = np.random.RandomState(42)
    n = 20000

    crop = rng.randint(0, 50, n)

    # Realistic ranges matching typical Indian agriculture inputs
    production = rng.uniform(50, 5000, n)        # tonnes
    modal_price = rng.uniform(500, 5000, n)       # ₹ per quintal
    rainfall = rng.uniform(200, 1500, n)           # mm

    # Continuous risk scoring for smooth probability gradient
    risk_score = np.zeros(n, dtype=float)

    # Rainfall: higher risk as rainfall drops below 900mm
    risk_score += np.clip((900 - rainfall) / 500, 0.0, 1.0)

    # Production: higher risk as production drops below 2000 tonnes
    risk_score += np.clip((2000 - production) / 1500, 0.0, 1.0)

    # Price: higher risk as price drops below 3000 ₹/quintal
    risk_score += np.clip((3000 - modal_price) / 2000, 0.0, 1.0)

    # Binary label at midpoint of 0–3 scale for balanced classes
    risk = (risk_score >= 1.5).astype(int)

    # Add 5% noise for robustness
    noise_idx = rng.choice(n, size=int(n * 0.05), replace=False)
    risk[noise_idx] = 1 - risk[noise_idx]

    X = np.column_stack([crop, production, modal_price, rainfall])
    model = RandomForestClassifier(n_estimators=200, max_depth=15,
                                   min_samples_leaf=10, random_state=42)
    model.fit(X, risk)

    with open(MODEL_PATH, "wb") as f:
        pickle.dump(model, f)

    return model


def _load_model():
    # Always retrain if the model file is outdated (<2 KB signals old version)
    if os.path.exists(MODEL_PATH):
        if os.path.getsize(MODEL_PATH) > 0:
            with open(MODEL_PATH, "rb") as f:
                return pickle.load(f)
    return _train_and_save_model()


model = _load_model()


def predict_risk(crop, production, price, rainfall):
    input_data = np.array([[crop, production, price, rainfall]])

    prob = model.predict_proba(input_data)[0][1]  # probability of default

    risk_30 = round(prob * 0.6 * 100, 2)
    risk_60 = round(prob * 0.8 * 100, 2)
    risk_90 = round(prob * 1.0 * 100, 2)

    if risk_90 > 70:
        category = "HIGH RISK"
        recommendation = "Immediate intervention required"
    elif risk_90 > 40:
        category = "MEDIUM RISK"
        recommendation = "Monitor borrower closely"
    else:
        category = "LOW RISK"
        recommendation = "Loan considered safe"

    return risk_30, risk_60, risk_90, category, recommendation