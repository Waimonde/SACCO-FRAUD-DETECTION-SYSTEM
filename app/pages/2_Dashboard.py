import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

st.title("📊 Fraud Analytics Dashboard")

df = pd.read_csv("data/synthetic_transactions.csv")

st.subheader("Dataset Preview")
st.write(df.head())

st.subheader("Fraud Distribution")

fig, ax = plt.subplots()
df["is_fraud"].value_counts().plot(kind="bar", ax=ax)
ax.set_xticklabels(["Not Fraud", "Fraud"])
st.pyplot(fig)

st.subheader("Transaction Amount Distribution")

fig2, ax2 = plt.subplots()
ax2.hist(df["amount"], bins=30)
st.pyplot(fig2)