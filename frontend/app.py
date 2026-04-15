import streamlit as st
import numpy as np
from utils import predict_crop, predict_yield

# ---------------- PAGE CONFIG ----------------
st.set_page_config(page_title="Smart Agriculture System", layout="centered")

# ---------------- BACKGROUND + STYLE ----------------
st.markdown("""
    <style>
    .stApp {
        background: linear-gradient(135deg, #0f2027, #203a43, #2c5364);
        color: white;
    }
    .title {
        text-align: center;
        font-size: 40px;
        font-weight: bold;
        margin-bottom: 20px;
    }
    .section {
        background-color: rgba(255,255,255,0.05);
        padding: 20px;
        border-radius: 15px;
        margin-bottom: 20px;
    }
    </style>
""", unsafe_allow_html=True)

# ---------------- TITLE ----------------
st.markdown('<div class="title">🌾 Smart Crop Recommendation & Yield Prediction</div>', unsafe_allow_html=True)

# ---------------- CROP RECOMMENDATION ----------------
st.markdown('<div class="section">', unsafe_allow_html=True)
st.header("🌱 Crop Recommendation")

N = st.number_input("Nitrogen (0 - 140 kg/ha)", min_value=0.0, max_value=140.0)
P = st.number_input("Phosphorus (0 - 145 kg/ha)", min_value=0.0, max_value=145.0)
K = st.number_input("Potassium (0 - 205 kg/ha)", min_value=0.0, max_value=205.0)

temp = st.number_input("Temperature (10°C - 45°C)", min_value=0.0, max_value=50.0)
humidity = st.number_input("Humidity (0% - 100%)", min_value=0.0, max_value=100.0)
ph = st.number_input("pH Value (0 - 14)", min_value=0.0, max_value=14.0)
rainfall = st.number_input("Rainfall (0 - 300 mm)", min_value=0.0, max_value=300.0)

if st.button("🌾 Recommend Crop"):
    data = np.array([[N, P, K, temp, humidity, ph, rainfall]])
    crop = predict_crop(data)
    st.success(f"🌱 Recommended Crop: {crop}")

st.markdown('</div>', unsafe_allow_html=True)

# ---------------- YIELD PREDICTION ----------------
st.markdown('<div class="section">', unsafe_allow_html=True)
st.header("📊 Yield Prediction")

st.write("Enter last 8 years yield values (in tons/hectare)")

past_values = st.text_input("Example: 2.1, 2.3, 2.0, 2.5, 2.2, 2.4, 2.1, 2.3")

if st.button("📈 Predict Yield"):
    try:
        values = list(map(float, past_values.split(',')))

        if len(values) != 8:
            st.error("⚠ Please enter exactly 8 values")
        else:
            pred = predict_yield(values)
            st.success(f"📊 Predicted Yield: {pred:.2f} tons/hectare")

    except:
        st.error("⚠ Invalid input format")

st.markdown('</div>', unsafe_allow_html=True)