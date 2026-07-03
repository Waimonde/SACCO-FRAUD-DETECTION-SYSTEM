import streamlit as st

st.title("🧠 Fraud Insights")

st.markdown("""
### Key Fraud Patterns:
- High withdrawals (>20,000) are risky
- Agent channels show higher fraud rates
- Night transactions are suspicious
- Low balance + high withdrawal = fraud signal

---

### Model Behavior:
The Random Forest model detects behavioral patterns, not just fixed rules.
""")