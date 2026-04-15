import streamlit as st
import pickle
import os

# Load model safely
model_path = os.path.join(os.path.dirname(__file__), "model.pkl")

with open(model_path, "rb") as f:
    model = pickle.load(f)

# UI
st.title("ML Prediction App 🚀")
st.write("Enter a value to get prediction")

# Input
value = st.number_input("Enter a number", min_value=0.0)

# Button
if st.button("Predict"):
    prediction = model.predict([[value]])
    st.success(f"Prediction: {prediction[0]}")