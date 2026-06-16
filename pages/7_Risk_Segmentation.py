import streamlit as st
import pandas as pd
import plotly.express as px

st.title("📋 Risk Segmentation")

df = pd.read_csv("credit_risk.csv")

fig = px.pie(
    df,
    names="Risk_Category"
)

st.plotly_chart(fig)