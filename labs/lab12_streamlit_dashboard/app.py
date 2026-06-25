"""Lab 12: Simple Streamlit research dashboard.

Run with:
    streamlit run app.py
"""

import streamlit as st
import pandas as pd

st.set_page_config(page_title="AIRCAC Research Dashboard", layout="wide")
st.title("AIRCAC Simple Research Dashboard")
st.write("Upload a CSV file or use the included sample data.")

uploaded = st.file_uploader("Choose a CSV file", type=["csv"])

if uploaded is not None:
    df = pd.read_csv(uploaded)
else:
    df = pd.read_csv("dashboard_data.csv")
    st.info("Using included sample file: dashboard_data.csv")

st.subheader("Dataset overview")
st.write(f"Rows: {len(df):,}")
st.write(f"Columns: {len(df.columns):,}")
st.dataframe(df.head(20))

st.subheader("Missing values")
st.dataframe(df.isna().sum().rename("missing_count"))

numeric_cols = df.select_dtypes(include="number").columns.tolist()
if numeric_cols:
    col = st.selectbox("Select a numeric column", numeric_cols)
    st.bar_chart(df[col].dropna())
else:
    st.warning("No numeric columns were found for a quick chart.")
