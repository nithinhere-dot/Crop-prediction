import streamlit as st
import joblib
import pandas as pd

# Load model
model = joblib.load('crop_recommendation_model.pkl')

# App UI
st.title("🌱 AI Crop Recommender (SDG 2 & 13)")

n = st.number_input("Nitrogen (N)", 0, 140)
p = st.number_input("Phosphorus (P)", 0, 140)
k = st.number_input("Potassium (K)", 0, 210)
temp = st.number_input("Temperature (°C)", 10.0, 50.0)
humidity = st.number_input("Humidity (%)", 10.0, 100.0)
ph = st.number_input("Soil pH", 3.0, 10.0)
rainfall = st.number_input("Rainfall (mm)", 0.0, 300.0)

if st.button("Predict Crop"):
    features = pd.DataFrame([[n, p, k, temp, humidity, ph, rainfall]],
            columns=['N', 'P', 'K', 'temperature', 'humidity', 'ph', 'rainfall'])
    
    result = model.predict(features)
    st.success(f"🌾 Recommended Crop: **{result[0].capitalize()}**")
