
import streamlit as st
import numpy as np

st.title("Magnetic Field")

# Generate coordinates
x = np.linspace(-0.25, 0.25, 10)
y = np.linspace(-0.25, 0.25, 10)

X, Y = np.meshgrid(x, y)

# Calculate magnetic field
Bz = 100 + X + Y + 2 * X * Y

# Display results
st.write("x =", x)
st.write("y =", y)
st.write("Bz =", Bz)
