import streamlit as st

st.set_page_config(
    page_title="Heart Disease Diagnosis System",
    page_icon="❤️",
    layout="wide"
)

st.title("❤️ Heart Disease Diagnosis System")
st.subheader("Rule-Based Classifier")

st.sidebar.header("Patient Information")

age = st.sidebar.number_input("Age", 1, 120, 50)
chol = st.sidebar.number_input("Cholesterol", 50, 600, 200)
bp = st.sidebar.number_input("Blood Pressure", 50, 250, 120)
thalch = st.sidebar.number_input("Maximum Heart Rate", 50, 250, 150)

exang = st.sidebar.selectbox(
    "Exercise Induced Angina",
    ["False", "True"]
)

oldpeak = st.sidebar.number_input(
    "Oldpeak",
    0.0,
    10.0,
    1.0
)

cp = st.sidebar.selectbox(
    "Chest Pain Type",
    ["other", "asymptomatic"]
)

sex = st.sidebar.selectbox(
    "Gender",
    ["Female", "Male"]
)

ca = st.sidebar.number_input(
    "Major Vessels (CA)",
    0,
    4,
    0
)

thal = st.sidebar.selectbox(
    "Thal",
    ["other", "reversable defect"]
)

if st.button("Predict Disease"):

    score = 0

    if age > 55:
        score += 1

    if chol > 240:
        score += 1

    if bp > 140:
        score += 1

    if thalch < 140:
        score += 1

    if exang == "True":
        score += 1

    if oldpeak > 2:
        score += 1

    if cp == "asymptomatic":
        score += 1

    if sex == "Male":
        score += 1

    if ca >= 2:
        score += 1

    if thal == "reversable defect":
        score += 1

    st.metric("Risk Score", f"{score}/10")

    if score >= 4:
        st.error("❤️ HEART DISEASE DETECTED")
    else:
        st.success("✅ NO HEART DISEASE")

st.markdown("---")

col1, col2, col3, col4 = st.columns(4)

col1.metric("Accuracy", "78.80%")
col2.metric("Precision", "86.46%")
col3.metric("Recall", "76.15%")
col4.metric("F1 Score", "80.98%")

st.markdown("---")

