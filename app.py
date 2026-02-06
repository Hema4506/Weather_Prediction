import streamlit as st
import joblib
import numpy as np
from fetch_weather import get_live_weather

model = joblib.load("model/weather_model.pkl")

st.title("🌦️ Real-Time Weather Prediction System")

city = st.text_input("Enter City Name", "Rajahmundry")

# -------------------------
# LIVE WEATHER BUTTON
# -------------------------
if st.button("Fetch Live Weather"):
    data = get_live_weather(city)

    st.write("### Live Weather Data")
    st.json(data)

    values = list(data.values())

    pred = model.predict([values])[0]

    if pred == 1:
        st.error("🌧️ Rain Expected Today")
    else:
        st.success("☀️ No Rain Expected")


# -------------------------
# MANUAL INPUT
# -------------------------
st.write("---")
st.subheader("Manual Prediction")

pressure = st.number_input("Pressure")
maxtemp = st.number_input("Max Temp")
temp = st.number_input("Temperature")
mintemp = st.number_input("Min Temp")
dew = st.number_input("Dew Point")
humidity = st.number_input("Humidity")
cloud = st.number_input("Cloud %")
sun = st.number_input("Sunshine")
wind = st.number_input("Wind Speed")

if st.button("Predict Manually"):
    values = [[pressure, maxtemp, temp, mintemp, dew, humidity, cloud, sun, wind]]

    pred = model.predict(values)[0]

    if pred == 1:
        st.error("🌧️ Rain Expected")
    else:
        st.success("☀️ No Rain")
