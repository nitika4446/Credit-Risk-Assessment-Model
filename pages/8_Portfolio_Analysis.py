import streamlit as st
import pandas as pd

st.title("📉 Portfolio Analysis")

df = pd.read_csv("credit_risk.csv")

total_exposure = df["Loan_Amount"].sum()

avg_score = df["Credit_Score"].mean()

col1,col2 = st.columns(2)

col1.metric(
    "Total Exposure",
    f"${total_exposure:,.0f}"
)

col2.metric(
    "Average Credit Score",
    round(avg_score)
)