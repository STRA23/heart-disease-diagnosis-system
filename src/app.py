import streamlit as st
import pandas as pd
import joblib

model = joblib.load("heart_model.pkl")

st.set_page_config(
    page_title="Heart Disease Diagnosis System",
    page_icon="❤️",
    layout="wide"
)

st.title("❤️ Heart Disease Diagnosis System")
st.subheader("Decision Tree Classifier")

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

    input_data = pd.DataFrame([{
        'age': age,
        'sex': 1 if sex == "Male" else 0,
        'dataset': 0,
        'cp': 1 if cp == "asymptomatic" else 0,
        'trestbps': bp,
        'chol': chol,
        'fbs': 0,
        'restecg': 0,
        'thalch': thalch,
        'exang': 1 if exang == "True" else 0,
        'oldpeak': oldpeak,
        'slope': 0,
        'ca': ca,
        'thal': 1 if thal == "reversable defect" else 0
    }])

    prediction = model.predict(input_data)[0]

    probability = model.predict_proba(
        input_data
    )[0]

    confidence = max(probability) * 100

    st.metric(
        "Prediction Confidence",
        f"{confidence:.2f}%"
    )

    if prediction == 1:
        st.error("❤️ HEART DISEASE DETECTED")
    else:
        st.success("✅ NO HEART DISEASE DETECTED")

st.markdown("---")

col1, col2, col3, col4 = st.columns(4)

col1.metric("Accuracy", "76.09%")
col2.metric("Precision", "81.55%")
col3.metric("Recall", "77.06%")
col4.metric("F1 Score", "79.25%")