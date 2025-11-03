import streamlit as st

st.title("DNA Damage Predictor")

uploaded_file = st.file_uploader("Upload a fluorescent image", type=["jpg", "png"])

if uploaded_file is not None:
    st.image(uploaded_file, caption="Uploaded Image", use_column_width=True)
    st.write("🔬 Processing image...")
    st.success("Prediction: DNA Damage Detected ✅ (Demo Result)")
else:
    st.info("Please upload an image to start the prediction.")
