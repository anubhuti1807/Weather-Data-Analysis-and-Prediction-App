# 🌦️ Weather Data Analysis and Prediction App

## 📌 Overview

The Weather Data Analysis and Prediction App is a Machine Learning project that analyzes historical weather data and predicts the average temperature based on weather parameters.

The project combines data preprocessing, machine learning, and a Streamlit web application to provide an interactive temperature prediction system.

---

## 🚀 Features

- Historical weather data analysis
- Data cleaning and preprocessing
- Missing value handling
- Temperature prediction using Machine Learning
- Interactive Streamlit web interface
- Weather condition detection
- Professional dashboard UI

---

## 🛠️ Technologies Used

- Python
- Pandas
- NumPy
- Scikit-learn
- Streamlit
- Pickle

---

## 📂 Project Structure

weather-data-analysis-and-prediction/
│
├── .streamlit/
│   └── config.toml
│
├── data/
│   └── weather.csv
│
├── app.py
├── train.py
├── model.pkl
├── requirements.txt
└── README.md

---

## 📊 Dataset

The dataset contains historical weather information such as:

- Date/Time
- Average Temperature (tavg)
- Minimum Temperature (tmin)
- Maximum Temperature (tmax)
- Precipitation (prcp)
- Wind Speed (wspd)
- Atmospheric Pressure (pres)

After preprocessing, all weather records were combined into:

data/weather.csv

---

## 🤖 Machine Learning Model

### Algorithm Used

Linear Regression

### Input Features

- Minimum Temperature (tmin)
- Maximum Temperature (tmax)
- Precipitation (prcp)
- Wind Speed (wspd)
- Pressure (pres)

### Target Variable

- Average Temperature (tavg)

---

## ⚙️ Installation

### 1. Clone Repository

```bash
git clone <your-repository-url>
```

### 2. Install Dependencies

```bash
pip install -r requirements.txt
```

or

```bash
python -m pip install pandas numpy scikit-learn streamlit
```

---

## 🏋️ Train the Model

Run:

```bash
python train.py
```

This will:

- Load weather dataset
- Handle missing values
- Train the machine learning model
- Save the trained model as:

model.pkl

---

## 🌐 Run the Application

Start the Streamlit application:

```bash
python -m streamlit run app.py
```

## 📈 Application Workflow

1. Load historical weather dataset
2. Clean and preprocess data
3. Train machine learning model
4. Save trained model
5. Accept user weather inputs
6. Predict average temperature
7. Display weather condition and result

---

## 🌤️ Weather Conditions

The application classifies weather based on predicted temperature and precipitation:

- ⛈️ Heavy Rain
- 🌧️ Rainy
- ☀️ Sunny & Warm
- 🌤️ Pleasant
- 🌥️ Cool
- ❄️ Cold
- 🔥 Very Hot

---

## 🎯 Future Enhancements

- Random Forest Regression
- Interactive Weather Charts
- Weather Trend Analysis
- Real-Time Weather API Integration
- Cloud Deployment
- Advanced Forecasting Models

---

