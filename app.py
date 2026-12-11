

import streamlit as st
import numpy as np
import pandas as pd
import plotly.graph_objects as go

st.title("Magnetic Field Visualization")

st.latex(r"B_z(x,y) = 100 + x + y + 2xy")

# User inputs
nx = st.slider("Number of x points", 2, 50, 10)
ny = st.slider("Number of y points", 2, 50, 10)

# Generate coordinates
x = np.linspace(-0.25, 0.25, nx)
y = np.linspace(-0.25, 0.25, ny)

X, Y = np.meshgrid(x, y)

# Calculate magnetic field
Bz = X + Y + 100 + 2 * X * Y

# Create a data table
df = pd.DataFrame({
    "x (m)": X.flatten(),
    "y (m)": Y.flatten(),
    "Bz": Bz.flatten()
})

st.write("Total number of points:", len(df))

# Create a 3D surface plot
fig = go.Figure(
    data=[go.Surface(x=X, y=Y, z=Bz)]
)

fig.update_layout(
    title="Magnetic Field Distribution",
    scene=dict(
        xaxis_title="x (m)",
        yaxis_title="y (m)",
        zaxis_title="Bz"
    )
)

st.plotly_chart(fig)

# Display the data
st.subheader("Magnetic Field Data")
st.dataframe(df)

# Download the data
st.download_button(
    label="Download CSV",
    data=df.to_csv(index=False),
    file_name="magnetic_field.csv",
    mime="text/csv"
)
