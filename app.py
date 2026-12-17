import numpy as np
import pandas as pd
import streamlit as st

from functions import calculate_bz

st.title("Magnetic Field Calculator")
st.caption("Developed by :red[Prakash]")
st.latex(r"B_z(x,y) = 100 + x + y + 2xy")

uploaded_file = st.file_uploader("Upload a CSV with x and y columns", type="csv")

if uploaded_file is None:
    x = np.linspace(-0.25, 0.25, 10)
    y = np.linspace(-0.25, 0.25, 10)
    X, Y = np.meshgrid(x, y)

    df = pd.DataFrame({"x": X.ravel(), "y": Y.ravel()})
    st.info("Using the default 10 × 10 grid.")
else:
    try:
        df = pd.read_csv(uploaded_file)
    except (pd.errors.EmptyDataError, pd.errors.ParserError, UnicodeDecodeError):
        st.error("Could not read the file. Upload a nonempty CSV.")
        st.stop()

    if not {"x", "y"}.issubset(df.columns):
        st.error("The CSV must have columns named x and y.")
        st.stop()

    try:
        df["x"] = pd.to_numeric(df["x"])
        df["y"] = pd.to_numeric(df["y"])
    except ValueError:
        st.error("The x and y columns must contain numbers.")
        st.stop()

    st.success("Using your uploaded dataset.")

df["Bz"] = calculate_bz(df["x"], df["y"])

st.header("Results")
st.metric("Number of data points", len(df))
st.dataframe(df)

st.download_button(
    "Download results",
    data=df.to_csv(index=False),
    file_name="results.csv",
    mime="text/csv",
)
