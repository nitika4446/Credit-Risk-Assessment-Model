import streamlit as st
import pandas as pd

df = pd.read_csv("credit_risk.csv")

st.title("🏠 Overview")

col1,col2,col3,col4 = st.columns(4)

col1.metric("Applications", len(df))

col2.metric(
    "Approved Loans",
    len(df[df["Loan_Status"]=="Approved"])
)

col3.metric(
    "Rejected Loans",
    len(df[df["Loan_Status"]=="Rejected"])
)

col4.metric(
    "Avg Credit Score",
    round(df["Credit_Score"].mean())
)

st.dataframe(df.head())