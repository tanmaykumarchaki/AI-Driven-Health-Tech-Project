# app.py

import streamlit as st
import requests

BASE_URL = "http://127.0.0.1:8000"

st.set_page_config(page_title="AI Health System", layout="wide")

# -------------------------------
# 🏷️ HEADER
# -------------------------------
st.title("AI Health Risk & Prescription Analyzer")

# -------------------------------
# SESSION STATE (for autofill)
# -------------------------------
if "age" not in st.session_state:
    st.session_state.age = 25
if "weight" not in st.session_state:
    st.session_state.weight = 60

# -------------------------------
# 📄 PRESCRIPTION CHAT SECTION
# -------------------------------
st.subheader("💬 Prescription Analyzer")

uploaded_file = st.file_uploader("Upload Prescription", type=["png", "jpg", "jpeg", "pdf"])

if uploaded_file:
    if st.button("📤 Analyze Prescription"):

        with st.spinner("Reading prescription..."):

            files = {"file": uploaded_file}
            response = requests.post(f"{BASE_URL}/analyze-prescription", files=files)

            if response.status_code == 200:
                data = response.json()

                # -------------------------------
                # 🧾 CHAT OUTPUT
                # -------------------------------
                st.markdown("### 🤖 AI Response")

                st.markdown("**Extracted Text:**")
                st.write(data.get("extracted_text", ""))

                st.markdown("**Insights:**")
                st.json(data.get("analysis", {}))

                # -------------------------------
                # ⚡ AUTO-FILL USER DATA
                # -------------------------------
                patient = data.get("patient_info", {})

                if "age" in patient:
                    st.session_state.age = patient["age"]

                if "weight" in patient:
                    st.session_state.weight = patient["weight"]

                st.success("✅ Fields auto-updated from prescription")

            else:
                st.error("Failed to analyze prescription")

# -------------------------------
# 💬 CHAT WITH AI
# -------------------------------
st.subheader("💬 Chat with AI")

if "chat_history" not in st.session_state:
    st.session_state.chat_history = []

user_input = st.text_input("Ask something about medicines or health:")

if st.button("Send") and user_input:
    with st.spinner("Thinking..."):

        response = requests.post(
            f"{BASE_URL}/chat",
            json={"message": user_input}
        )

        if response.status_code == 200:
            data = response.json()

            st.session_state.chat_history.append({
                "user": user_input,
                "bot": data.get("result", {})
            })
        else:
            st.error("Chat failed")

for chat in st.session_state.chat_history:
    st.markdown(f"**You:** {chat['user']}")
    st.json(chat["bot"])
# -------------------------------
# 🧾 HEALTH INPUT SECTION
# -------------------------------
st.subheader("🧾 Your Health Data")

col1, col2 = st.columns(2)

with col1:
    age = st.slider("Age", 10, 100, st.session_state.age)
    weight = st.number_input("Weight (kg)", 30, 150, st.session_state.weight)
    height = st.number_input("Height (cm)", 100, 220, 170)

with col2:
    sleep = st.slider("Sleep Hours", 3, 12, 7)
    steps = st.number_input("Daily Steps", 0, 20000, 5000)
    stress = st.slider("Stress Level", 1, 10, 5)

# BMI
bmi = weight / ((height / 100) ** 2)
st.write(f"**BMI:** {round(bmi, 2)}")

# -------------------------------
# 🚀 RISK PREDICTION
# -------------------------------
if st.button("🔍 Predict Risk"):

    payload = {
        "age": age,
        "bmi": bmi,
        "sleep": sleep,
        "steps": steps,
        "stress": stress
    }

    with st.spinner("Analyzing health risk..."):

        response = requests.post(f"{BASE_URL}/predict", json=payload)

        if response.status_code == 200:
            data = response.json()

            st.subheader("📊 Risk Score")

            risk = data.get("risk_score", 0)

            st.progress(risk / 100)
            st.metric("Risk %", f"{risk}%")

            st.subheader("🧠 Insights")
            for i in data.get("insights", []):
                st.write(f"- {i}")

            st.subheader("🧭 Recommendations")
            for r in data.get("recommendations", []):
                st.write(f"✔ {r}")

        else:
            st.error("Prediction failed")

# -------------------------------
# FOOTER
# -------------------------------
st.markdown("---")
st.caption("⚠️ Not a medical diagnosis tool")