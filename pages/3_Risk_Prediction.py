import streamlit as st
import pandas as pd
import joblib

st.title("🔍 Risk Prediction")

age = st.number_input("Age",18,80,30)

income = st.number_input(
    "Annual Income",
    10000,
    500000,
    50000
)

credit_score = st.slider(
    "Credit Score",
    300,
    850,
    650
)

loan_amount = st.number_input(
    "Loan Amount",
    1000,
    100000,
    10000
)

if st.button("Predict"):

    model = joblib.load(
        "models/random_forest.pkl"
    )

    input_df = pd.DataFrame({
        "Age":[age],
        "Annual_Income":[income],
        "Credit_Score":[credit_score],
        "Loan_Amount":[loan_amount]
    })

    pred = model.predict(input_df)[0]

    prob = model.predict_proba(
        input_df
    )[0][1]

    st.success(f"Prediction: {pred}")

    st.info(f"Default Probability: {prob:.2%}")