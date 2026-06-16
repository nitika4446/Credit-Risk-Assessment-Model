import streamlit as st
import pandas as pd
import plotly.express as px

st.title("📈 Feature Importance")

df = pd.read_csv(
    "reports/feature_importance.csv"
)

fig = px.bar(
    df,
    x="Feature",
    y="Importance"
)

st.plotly_chart(fig)