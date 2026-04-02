# app.py

import streamlit as st
import requests

# Backend API URL
BASE_URL = "http://127.0.0.1:8000"

st.set_page_config(page_title="AI Health Risk Predictor", layout="wide")

# -------------------------------
# 🏷️ TITLE
# -------------------------------

st.title("🧠 AI Health Risk Predictor")
st.markdown("Predict future health risks based on your lifestyle")

# -------------------------------
# 📥 INPUT SECTION
# -------------------------------

st.subheader("Enter Your Details")

col1, col2 = st.columns(2)

with col1:
    age = st.slider("Age", 10, 100, 25)
    weight = st.number_input("Weight (kg)", 30, 150, 60)
    height = st.number_input("Height (cm)", 100, 220, 170)
    sleep = st.slider("Sleep Hours", 3, 12, 7)

with col2:
    steps = st.number_input("Daily Steps", 0, 20000, 5000)
    stress = st.slider("Stress Level (1-10)", 1, 10, 5)
    junk_food = st.slider("Junk Food Intake (1-10)", 1, 10, 5)
    water = st.slider("Water Intake (liters/day)", 1, 6, 2)

# BMI Calculation
bmi = weight / ((height / 100) ** 2)
st.write(f"**Calculated BMI:** {round(bmi, 2)}")

# -------------------------------
# 🚀 PREDICT BUTTON
# -------------------------------

if st.button("🔍 Predict Health Risk"):
    
    payload = {
        "age": age,
        "bmi": bmi,
        "sleep": sleep,
        "steps": steps,
        "stress": stress,
        "junk_food": junk_food,
        "water": water
    }

    with st.spinner("Analyzing your health..."):
        try:
            response = requests.post(f"{BASE_URL}/predict", json=payload)

            if response.status_code != 200:
                st.error("Backend error. Check API.")
            else:
                data = response.json()

                # -------------------------------
                # 📊 OUTPUT SECTION
                # -------------------------------

                st.subheader("📊 Health Risk Score")

                risk_score = data.get("risk_score", 0)

                st.progress(risk_score / 100)
                st.write(f"**Risk Score:** {risk_score}%")

                # Risk Interpretation
                if risk_score < 30:
                    st.success("🟢 Low Risk")
                elif risk_score < 70:
                    st.warning("🟡 Moderate Risk")
                else:
                    st.error("🔴 High Risk")

                # -------------------------------
                # 🧠 INSIGHTS
                # -------------------------------

                st.subheader("🧠 Key Insights")

                for insight in data.get("insights", []):
                    st.write(f"- {insight}")

                # -------------------------------
                # 🧭 RECOMMENDATIONS
                # -------------------------------

                st.subheader("🧭 Recommendations")

                for rec in data.get("recommendations", []):
                    st.write(f"✔ {rec}")

        except Exception as e:
            st.error(f"Error: {str(e)}")