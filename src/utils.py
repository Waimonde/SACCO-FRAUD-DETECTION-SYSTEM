import joblib
import json
import os

def save_object(obj, path):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    joblib.dump(obj, path)

def load_object(path):
    return joblib.load(path)

def save_json(obj, path):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w") as f:
        json.dump(obj, f)

def load_json(path):
    with open(path, "r") as f:
        return json.load(f)
