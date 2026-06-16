import streamlit as st
import pandas as pd
import plotly.express as px

st.title("📊 Data Analysis")

df = pd.read_csv("credit_risk.csv")

st.subheader("Dataset")

st.dataframe(df.head())

fig = px.histogram(
    df,
    x="Credit_Score",
    nbins=20
)

st.plotly_chart(fig, use_container_width=True)