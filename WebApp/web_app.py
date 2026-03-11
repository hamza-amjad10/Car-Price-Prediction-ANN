import streamlit as st
import requests

st.title("Car Price Prediction App")

name = st.text_input("Car Name", value="Maruti")
year = st.slider("Year", min_value=1983, max_value=2025, value=2013)
km_driven = st.number_input("KM Driven", min_value=1, max_value=2000000, value=10000)
seller_type = st.selectbox("Seller Type", ["Individual", "Dealer", "Trustmark Dealer"])
fuel = st.selectbox("Fuel Type", ["Petrol", "Diesel", "CNG", "LPG"])
transmission = st.selectbox("Transmission", ["Manual", "Automatic"])
owner = st.selectbox("Owner", ["First Owner", "Second Owner", "Third Owner", "Fourth & Above Owner", "Test Drive Car"])
mileage = st.number_input("Mileage", min_value=0.1, max_value=30.0, value=20.1)
engine = st.number_input("Engine (CC)", min_value=1.0, max_value=4000.0, value=1200.0)
max_power = st.number_input("Max Power (bhp)", min_value=1.0, max_value=700.0, value=74.0)
seats = st.number_input("Seats", min_value=1, max_value=10, value=4)

if st.button("predict"):
    data = {
        "name": name, "year": year, "km_driven": km_driven,
        "seller_type": seller_type, "fuel": fuel, "transmission": transmission,
        "owner": owner, "mileage": mileage, "engine": engine,
        "max_power": max_power, "seats": seats
    }
    response=requests.post(url="http://127.0.0.1:8000/predict",json=data)
    result=response.json()
    st.success(f"Predicted Car Price: ₹ {result['predicted_price']}")