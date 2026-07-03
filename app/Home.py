import streamlit as st
from PIL import Image

# ---------------- PAGE CONFIG ----------------
st.set_page_config(
    page_title="SACCO Fraud Detection System",
    layout="wide"
)

# ---------------- COLORS ----------------
PRIMARY = "#1C2045"
ACCENT = "#FCB11A"

# ---------------- LOAD LOGO ----------------
logo = Image.open("app/ryantech_logo.png")

# ---------------- CUSTOM CSS ----------------
st.markdown(f"""
    <style>

    .main {{
        background-color: white;
    }}

    .title {{
        text-align: center;
        font-size: 40px;
        font-weight: 800;
        color: {PRIMARY};
        margin-top: 10px;
    }}

    .subtitle {{
        text-align: center;
        font-size: 18px;
        color: #555;
        margin-bottom: 10px;
        max-width: 900px;
        margin-left: auto;
        margin-right: auto;
    }}

    .description {{
        text-align: center;
        font-size: 15px;
        color: #666;
        max-width: 950px;
        margin: 0 auto 30px auto;
        line-height: 1.6;
    }}

    .card {{
        background-color: {PRIMARY};
        padding: 22px;
        border-radius: 12px;
        color: white;
        text-align: center;
        box-shadow: 0px 6px 18px rgba(0,0,0,0.15);
        height: 140px;
    }}

    .card-title {{
        color: {ACCENT};
        font-size: 16px;
        font-weight: 700;
        margin-bottom: 8px;
    }}

    /* ---------------- FOOTER FIX ---------------- */
    .footer {{
        width: 100%;
        display: flex;
        justify-content: center;
        align-items: center;
        margin-top: 60px;
        padding: 25px 0;
        font-size: 13px;
        color: #777;
        line-height: 1.8;
        text-align: center;
    }}

    </style>
""", unsafe_allow_html=True)

# ---------------- HEADER (LOGO LEFT) ----------------
col1, col2 = st.columns([1, 6])

with col1:
    st.image(logo, width=85)

with col2:
    st.markdown('<div class="title">SACCO FRAUD DETECTION SYSTEM</div>', unsafe_allow_html=True)

# ---------------- SUBTITLE ----------------
st.markdown(
    '<div class="subtitle">AI-powered fraud detection, analytics, and explainable risk intelligence</div>',
    unsafe_allow_html=True
)

# ---------------- DESCRIPTION ----------------
st.markdown("""
<div class="description">
The SACCO Fraud Detection System (SFDS) is an intelligent financial risk monitoring platform designed to detect, analyze, and explain fraudulent activities in SACCO transactions. 
It leverages machine learning models, behavioral analytics, and explainable AI to provide real-time insights that help financial institutions identify suspicious patterns early, reduce financial losses, and improve trust in digital financial operations.
</div>
""", unsafe_allow_html=True)

# ---------------- FEATURE CARDS ----------------
col1, col2, col3 = st.columns(3)

with col1:
    st.markdown(f"""
    <div class="card">
        <div class="card-title">Real-Time Detection</div>
        Detect fraudulent SACCO transactions instantly using machine learning models.
    </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown(f"""
    <div class="card">
        <div class="card-title">Analytics Dashboard</div>
        View transaction patterns, fraud trends, and system insights in real time.
    </div>
    """, unsafe_allow_html=True)

with col3:
    st.markdown(f"""
    <div class="card">
        <div class="card-title">Explainable AI</div>
        Understand why a transaction is flagged using model-driven explanations.
    </div>
    """, unsafe_allow_html=True)

# ---------------- FOOTER ----------------
st.markdown("---")

st.markdown("""
<div class="footer">
    <div>
        <strong>Ryantech Solutions Ltd: www.ryantech.co.ke .</strong><br>
               Location: Luther Plaza Ground Floor, Nyerere Road off University Way Roundabout.<br><br>
    </div>
</div>
""", unsafe_allow_html=True)