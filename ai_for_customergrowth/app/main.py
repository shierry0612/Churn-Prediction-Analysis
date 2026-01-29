from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import Dict
import joblib
import pandas as pd

app = FastAPI(title="Churn Prediction API")

# Load models 
MODELS = {
    "logistic": joblib.load("models/logistic.pkl"),
    "lightgbm": joblib.load("models/decisiontree.pkl"),
    "xgboost": joblib.load("models/xgboost.pkl")
}

FEATURES = joblib.load("models/features.pkl")

# Schemas
class PredictRequest(BaseModel):
    model: str
    features: Dict[str, float]

class CompareRequest(BaseModel):
    features: Dict[str, float]

# Utils 
def validate_features(input_features: dict):
    missing = set(FEATURES) - set(input_features.keys())
    if missing:
        raise HTTPException(
            status_code=400,
            detail=f"Missing features: {list(missing)}"
        )

# Endpoints 
@app.post("/predict")
def predict(request: PredictRequest):
    model_name = request.model
    features = request.features

    if model_name not in MODELS:
        raise HTTPException(status_code=400, detail="Invalid model name")

    validate_features(features)

    df = pd.DataFrame([features])[FEATURES]
    model = MODELS[model_name]
    prob = model.predict_proba(df)[0][1]

    return {
        "model_used": model_name,
        "churn_probability": round(float(prob), 4),
        "churn_prediction": int(prob >= 0.5)
    }

@app.post("/compare")
def compare_models(request: CompareRequest):
    validate_features(request.features)

    df = pd.DataFrame([request.features])[FEATURES]

    results = {}
    for name, model in MODELS.items():
        prob = model.predict_proba(df)[0][1]
        results[name] = round(float(prob), 4)

    return {
        "churn_probabilities": results,
        "recommended_model": max(results, key=results.get)
    }
