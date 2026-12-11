
import streamlit as st
import numpy as np

st.set_page_config(
    page_title="MagField Lab",
    page_icon="🧲",
    layout="wide"
)

st.title("MagField Lab")
st.caption("Interactive Magnetic Field Modeling")

# Sidebar
st.sidebar.header("Model Parameters")

n = st.sidebar.slider("Grid resolution", 2, 50, 10)
B0 = st.sidebar.number_input("Constant field", value=100.0)

# Generate coordinates
x = np.linspace(-0.25, 0.25, n)
y = np.linspace(-0.25, 0.25, n)

X, Y = np.meshgrid(x, y)

# Magnetic field
Bz = B0 + X + Y + 2 * X * Y

st.latex(r"B_z = B_0 + x + y + 2xy")

# Summary statistics
col1, col2, col3 = st.columns(3)

col1.metric("Total Points", n*n)
col2.metric("Minimum Bz", f"{Bz.min():.4f}")
col3.metric("Maximum Bz", f"{Bz.max():.4f}")

# Display results
st.divider()

st.subheader("Magnetic Field Data")
st.dataframe(Bz)

st.subheader("Field Profile")
st.line_chart({
    "y = -0.25 m": Bz[0, :],
    "y = 0.25 m": Bz[-1, :]
})

st.divider()
st.caption("Developed by Prakash Adhikari")
