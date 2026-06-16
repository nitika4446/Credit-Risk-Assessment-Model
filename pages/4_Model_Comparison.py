import streamlit as st
import pandas as pd

st.title("🤖 Model Comparison")

metrics = pd.read_csv(
    "model_performance.csv"
)

st.dataframe(metrics)


st.bar_chart(
    metrics.set_index("Model")["Accuracy"]
)