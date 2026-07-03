from fastapi import FastAPI
import pandas as pd

from src.utils import load_object, load_json
from src.config import MODEL_PATH, SCALER_PATH, FEATURES_PATH
from src.features import create_features

app = FastAPI(title="SACCO Fraud Detection API")

model = load_object(MODEL_PATH)
scaler = load_object(SCALER_PATH)
feature_columns = load_json(FEATURES_PATH)

@app.post("/predict")
def predict(data: dict):

    df = pd.DataFrame([data])
    df = create_features(df)

    # align columns
    for col in feature_columns:
        if col not in df.columns:
            df[col] = 0

    df = df[feature_columns]

    X = scaler.transform(df)
    pred = model.predict(X)[0]
    prob = model.predict_proba(X)[0][1]

    return {
        "fraud_prediction": int(pred),
        "fraud_probability": float(prob)
    }
