
import streamlit as st
import pandas as pd

st.title("Cassava Pest and Disease Prediction Model (Guyana)")

st.markdown("""
Predict **4-week pest and disease risk** for cassava based on current **weather and insect trap counts**.
Includes key pests: **Cassava Mealybug**, **Cassava Green Mite**, **Whitefly**, and diseases: **Cassava Mosaic Disease (CMD)**, **Cassava Bacterial Blight (CBB)**, and **Root Rot**.
""")

# Load climate normals CSV
df = pd.read_csv("guyana_climate_normals_10stations.csv")

# Select station and month
station = st.selectbox("Select Station", df['station'].unique())
month = st.selectbox("Select Month", df['month'].unique())

# Filter the selected row
selected = df[(df['station'] == station) & (df['month'] == month)].iloc[0]

# Corrected slider types
temperature = st.slider("Temperature (°C)", 20.0, 40.0, float(selected['temp_C']))
humidity = st.slider("Humidity (%)", 40.0, 100.0, float(selected['humidity_percent']))
rainfall = st.slider("Rainfall (mm)", 0.0, 500.0, float(selected['rainfall_mm']))

# Trap count inputs
mealybug_count = st.slider("Cassava Mealybug Count", 0, 500, 50)
mite_count = st.slider("Cassava Green Mite Count", 0, 500, 50)
whitefly_count = st.slider("Whitefly Count", 0, 500, 50)

# Risk icons
risk_icons = {"Low": "🟢 Low", "Medium": "🟡 Medium", "High": "🔴 High"}
weeks = ["Week 1", "Week 2", "Week 3", "Week 4"]

# Risk prediction functions
def predict_mealybug_risk(count, temp, hum):
    if count > 200 and 25 <= temp <= 35 and hum < 70:
        return "High"
    elif count > 100:
        return "Medium"
    else:
        return "Low"

def predict_mite_risk(count, temp, hum):
    if count > 150 and temp > 28 and hum < 65:
        return "High"
    elif count > 75:
        return "Medium"
    else:
        return "Low"

def predict_whitefly_risk(count, temp, hum):
    if count > 150 and 25 <= temp <= 32 and hum > 60:
        return "High"
    elif count > 75:
        return "Medium"
    else:
        return "Low"

def predict_cmd_risk(wf_risk):
    return wf_risk

def predict_cbb_risk(rain, hum, temp):
    if rain > 100 and hum > 80 and 25 <= temp <= 32:
        return "High"
    elif rain > 50:
        return "Medium"
    else:
        return "Low"

def predict_root_rot_risk(rain, hum):
    if rain > 120 and hum > 85:
        return "High"
    elif rain > 60:
        return "Medium"
    else:
        return "Low"

# Calculate risks once and apply across 4 weeks
mb_risk = predict_mealybug_risk(mealybug_count, temperature, humidity)
mite_risk = predict_mite_risk(mite_count, temperature, humidity)
wf_risk = predict_whitefly_risk(whitefly_count, temperature, humidity)
cmd_risk = predict_cmd_risk(wf_risk)
cbb_risk = predict_cbb_risk(rainfall, humidity, temperature)
rr_risk = predict_root_rot_risk(rainfall, humidity)

# Build DataFrame for 4 weeks
results = []
for week in weeks:
    results.append({
        "Week": week,
        "Cassava Mealybug": risk_icons[mb_risk],
        "Cassava Green Mite": risk_icons[mite_risk],
        "Whitefly": risk_icons[wf_risk],
        "CMD": risk_icons[cmd_risk],
        "CBB": risk_icons[cbb_risk],
        "Root Rot": risk_icons[rr_risk]
    })

df_results = pd.DataFrame(results)
st.header("4-Week Cassava Pest & Disease Risk Forecast")
st.dataframe(df_results)

st.header("Risk Key")
st.markdown("""
- 🟢 Low Risk: Monitor, no immediate action.
- 🟡 Medium Risk: Increased monitoring, possible control.
- 🔴 High Risk: Immediate action recommended (chemical/biological/sanitation).
""")
