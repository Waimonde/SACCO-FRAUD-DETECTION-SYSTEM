import shap
import numpy as np

def explain_model(model, X_sample):
    explainer = shap.TreeExplainer(model)
    shap_values = explainer.shap_values(X_sample)

    return shap_values

def get_top_features(model, feature_names):
    importances = model.feature_importances_
    return sorted(
        zip(feature_names, importances),
        key=lambda x: x[1],
        reverse=True
    )
