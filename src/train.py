import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.metrics import classification_report
import json

from features import create_features
from model import get_model
from utils import save_object, save_json
from config import *

def train():
    df = pd.read_csv(DATA_PATH)

    df = create_features(df)

    X = df.drop("is_fraud", axis=1)
    y = df["is_fraud"]

    feature_columns = list(X.columns)

    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=TEST_SIZE, random_state=RANDOM_STATE
    )

    scaler = StandardScaler()
    X_train_scaled = scaler.fit_transform(X_train)
    X_test_scaled = scaler.transform(X_test)

    model = get_model()
    model.fit(X_train_scaled, y_train)

    preds = model.predict(X_test_scaled)

    print("\nMODEL PERFORMANCE:\n")
    print(classification_report(y_test, preds))

    save_object(model, MODEL_PATH)
    save_object(scaler, SCALER_PATH)
    save_json(feature_columns, FEATURES_PATH)

    print("Model training complete and artifacts saved.")

if __name__ == "__main__":
    train()
