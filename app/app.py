import streamlit as st
import pickle
import numpy as np

model = pickle.load(open('../model/model.pkl', 'rb'))

st.title("🏠 House Price Prediction App")

st.write("Fill in the details below to estimate house price:")

GrLivArea = st.number_input("Living Area (sq ft)", min_value=0)
BedroomAbvGr = st.number_input("Bedrooms", min_value=0)
FullBath = st.number_input("Bathrooms", min_value=0)

if st.button("Predict"):
    features = np.array([[GrLivArea, BedroomAbvGr, FullBath]])
    prediction = model.predict(features)
    st.success(f"Estimated Price: ${prediction[0]:,.0f}")
