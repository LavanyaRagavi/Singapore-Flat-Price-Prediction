import streamlit as st
import joblib
import numpy as np
import pandas as pd

# ---------------- Load Model & Encoders ----------------
model = joblib.load("FlatPricePred_model.joblib")
label_encoders = joblib.load("label_encoders.joblib")

st.set_page_config(page_title="Singapore Resale Price Predictor", layout="wide")

st.title("🏠 Singapore Flat Resale Price Prediction")
st.write("Enter the flat details to get the predicted resale price.")

# ---------------- Input UI ----------------
col1, col2 = st.columns(2)

with col1:
    town = st.selectbox("Town", label_encoders['town'].classes_)
    flat_type = st.selectbox("Flat Type", label_encoders['flat_type'].classes_)
    street_name = st.selectbox("Street Name", label_encoders['street_name'].classes_)
    storey_range = st.selectbox("Storey Range", label_encoders['storey_range'].classes_)

with col2:
    floor_area_sqm = st.number_input("Floor Area (sqm)", min_value=20.0, max_value=200.0, value=90.0)
    flat_model = st.selectbox("Flat Model", label_encoders['flat_model'].classes_)
    lease_commence_date = st.number_input("Lease Commencement Year", min_value=1960, max_value=2025, value=2000)
    year = st.slider("Resale Year", 1990, 2025, 2020)

# ---------------- Prediction ----------------
if st.button("Predict Price 💰"):

    # Encode all categorical fields using saved LabelEncoders
    input_data = {
        'town': label_encoders['town'].transform([town])[0],
        'flat_type': label_encoders['flat_type'].transform([flat_type])[0],
        'street_name': label_encoders['street_name'].transform([street_name])[0],
        'storey_range': label_encoders['storey_range'].transform([storey_range])[0],
        'floor_area_sqm': floor_area_sqm,
        'flat_model': label_encoders['flat_model'].transform([flat_model])[0],
        'lease_commence_date': lease_commence_date,
        'year': year
    }

    final_df = pd.DataFrame([input_data])

    # Predict
    prediction = model.predict(final_df)[0]

    st.success(f"🏡 **Estimated Resale Price:** SGD {prediction:,.0f}")
