import streamlit as st
import pandas as pd

from functions import calculate_bz

st.title("Magnetic Field Calculator")

uploaded_file = st.file_uploader(
    "Upload CSV file", type="csv"
)

if uploaded_file is not None:

    df = pd.read_csv(uploaded_file)

    df["Bz"] = calculate_bz(df["x"], df["y"])

    st.dataframe(df)

    st.download_button(
        "Download Results",
        df.to_csv(index=False),
        file_name="results.csv"
    )
