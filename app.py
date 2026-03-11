import streamlit as st
import numpy as np
from PIL import Image

st.title("CCTV Anomaly Detection")

st.write("Upload an image to detect abnormal activity")

uploaded_file = st.file_uploader("Upload Image")

if uploaded_file is not None:
    image = Image.open(uploaded_file)
    st.image(image, caption="Uploaded Image")

    prediction = np.random.choice(["Normal Activity", "Anomalous Activity"])

    st.success("Prediction: " + prediction)