import streamlit as st
import pickle
import numpy as np

# -----------------------------
# PAGE CONFIG
# -----------------------------
st.set_page_config(
    page_title="Weather Data Analysis and Prediction App",
    page_icon="🌦️",
    layout="wide"
)

# -----------------------------
# LOADING SCREEN
# -----------------------------
loading = st.empty()

loading.markdown("""
# 🌦️ Weather Data Analysis and Prediction App

### ⏳ Loading Application...

Please wait while the model is being initialized.
""")

model = pickle.load(open("model.pkl", "rb"))

loading.empty()

# -----------------------------
# CUSTOM CSS
# -----------------------------
st.markdown("""
<style>

/* Hide Streamlit UI Elements */
[data-testid="stToolbar"] {
    display: none;
}

.stAppDeployButton {
    display: none;
}

footer {
    display: none;
}

/* Background */
.stApp {
    background: linear-gradient(135deg, #0f172a, #1e293b);
}

/* Title */
.main-title {
    text-align: center;
    font-size: 50px;
    font-weight: bold;
    color: #38bdf8;
    margin-top: 10px;
}

.subtitle {
    text-align: center;
    color: #cbd5e1;
    font-size: 18px;
    margin-bottom: 30px;
}

/* Input Container */
.input-container {
    background-color: #1e293b;
    padding: 25px;
    border-radius: 15px;
    margin-bottom: 25px;
    border: 1px solid #334155;
}

/* Prediction Card */
.prediction-card {
    background-color: #1e293b;
    padding: 25px;
    border-radius: 20px;
    text-align: center;
    border: 2px solid #38bdf8;
    margin-top: 20px;
}

.prediction-value {
    font-size: 50px;
    font-weight: bold;
    color: #22c55e;
}

/* Button */
.stButton > button {
    width: 100%;
    height: 55px;
    font-size: 20px;
    font-weight: bold;
    border-radius: 12px;
}

</style>
""", unsafe_allow_html=True)

# -----------------------------
# TITLE
# -----------------------------
st.markdown(
    "<div class='main-title'>🌦️ Weather Data Analysis and Prediction App</div>",
    unsafe_allow_html=True
)

st.markdown(
    "<div class='subtitle'>Predict Average Temperature using Machine Learning</div>",
    unsafe_allow_html=True
)

# -----------------------------
# INPUT SECTION
# -----------------------------
st.markdown(
    "<div class='input-container'><h2>📥 Enter Weather Details</h2></div>",
    unsafe_allow_html=True
)

col1, col2 = st.columns(2)

with col1:
    tmin = st.number_input(
        "🌡️ Minimum Temperature (°C)",
        value=20.0
    )

    prcp = st.number_input(
        "🌧️ Precipitation (mm)",
        value=0.0
    )

    pres = st.number_input(
        "📊 Atmospheric Pressure",
        value=1013.0
    )

with col2:
    tmax = st.number_input(
        "☀️ Maximum Temperature (°C)",
        value=30.0
    )

    wspd = st.number_input(
        "💨 Wind Speed",
        value=10.0
    )

# -----------------------------
# INPUT SUMMARY
# -----------------------------
st.subheader("📊 Current Inputs")

m1, m2, m3 = st.columns(3)

with m1:
    st.metric("🌡️ Min Temp", f"{tmin} °C")

with m2:
    st.metric("☀️ Max Temp", f"{tmax} °C")

with m3:
    st.metric("💨 Wind Speed", f"{wspd}")

# -----------------------------
# PREDICT BUTTON
# -----------------------------
if st.button("🔮 Predict Temperature"):

    input_data = np.array([
        [tmin, tmax, prcp, wspd, pres]
    ])

    prediction = model.predict(input_data)[0]

    # Weather Condition
    if prcp > 20:
        weather = "⛈️ Heavy Rain"
    elif prcp > 5:
        weather = "🌧️ Rainy"
    elif prediction >= 35:
        weather = "🔥 Very Hot"
    elif prediction >= 25:
        weather = "☀️ Sunny & Warm"
    elif prediction >= 15:
        weather = "🌤️ Pleasant"
    elif prediction >= 5:
        weather = "🌥️ Cool"
    else:
        weather = "❄️ Cold"

    st.markdown(
        f"""
        <div class="prediction-card">
            <h2>Predicted Average Temperature</h2>
            <div class="prediction-value">
                🌡️ {prediction:.2f} °C
            </div>
            <br>
            <h3>Weather Condition: {weather}</h3>
        </div>
        """,
        unsafe_allow_html=True
    )

# -----------------------------
# MODEL INFORMATION
# -----------------------------
st.markdown("---")

st.subheader("📋 Model Information")

st.write("""
This application predicts the **Average Temperature (tavg)** using:

- 🌡️ Minimum Temperature (tmin)
- ☀️ Maximum Temperature (tmax)
- 🌧️ Precipitation (prcp)
- 💨 Wind Speed (wspd)
- 📊 Atmospheric Pressure (pres)

### Machine Learning Model
**Linear Regression**
""")

st.markdown("---")

st.caption(
    "🌦️ Weather Data Analysis & Prediction App | Built with Streamlit and Machine Learning"
)