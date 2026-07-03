import os

BASE_DIR = os.path.dirname(os.path.dirname(__file__))

DATA_PATH = os.path.join(BASE_DIR, "data", "synthetic_transactions.csv")
MODEL_PATH = os.path.join(BASE_DIR, "artifacts", "model.pkl")
SCALER_PATH = os.path.join(BASE_DIR, "artifacts", "scaler.pkl")
FEATURES_PATH = os.path.join(BASE_DIR, "artifacts", "feature_columns.json")

RANDOM_STATE = 42
TEST_SIZE = 0.2
