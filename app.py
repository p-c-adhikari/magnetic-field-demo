
import streamlit as st
import pandas as pd
import numpy as np
st.title("Magnetic Field Calculator")
st.header("Results")
st.subheader("Field at the selected position")

st.write("Choose a position to calculate the magnetic field.")
st.caption("Developed by :red[Prakash]")

st.markdown("**Bold text**, *italic text*, and :blue[blue text]")
st.latex(r"B_z(x,y) = 100 + x + y + 2xy")
st.divider()

from functions import calculate_bz

st.title("Magnetic Field Calculator")
%st.caption(red["Developed by Prakash"])

uploaded_file = st.file_uploader(
    "Upload CSV file", type="csv"
)

# Select the dataset
if uploaded_file is not None:

    df = pd.read_csv(uploaded_file)

    st.success("Using uploaded dataset")

else:

    # Generate default dataset
    x = np.linspace(-0.25, 0.25, 10)
    y = np.linspace(-0.25, 0.25, 10)

    X, Y = np.meshgrid(x, y)

    df = pd.DataFrame({
        "x": X.flatten(),
        "y": Y.flatten()
    })

    st.info("No file uploaded. Using default dataset.")

# Calculate Bz for either dataset
df["Bz"] = calculate_bz(df["x"], df["y"])

# Display results
st.write("Number of data points:", len(df))

st.dataframe(df)

# Download results
st.download_button(
    "Download Results",
    df.to_csv(index=False),
    file_name="results.csv",
    mime="text/csv"
)
