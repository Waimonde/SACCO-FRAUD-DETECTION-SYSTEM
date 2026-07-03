import streamlit as st
import requests

st.title("🔍 Fraud Checker")

amount = st.number_input("Transaction Amount")
txn_type = st.selectbox("Transaction Type", ["deposit", "withdrawal", "loan", "transfer"])
channel = st.selectbox("Channel", ["mobile", "branch", "agent"])
balance_before = st.number_input("Balance Before")

if st.button("Predict Fraud"):
    payload = {
        "member_id": 1001,
        "amount": amount,
        "txn_type": txn_type,
        "channel": channel,
        "balance_before": balance_before,
        "timestamp": "2024-01-01 10:00:00"
    }

    try:
        response = requests.post("http://127.0.0.1:8000/predict", json=payload)
        result = response.json()

        st.success("Prediction Complete")

        st.metric("Fraud Prediction", result["fraud_prediction"])
        st.metric("Fraud Probability", round(result["fraud_probability"], 4))

    except Exception as e:
        st.error(f"API Error: {e}")