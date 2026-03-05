import streamlit as st
import matplotlib.pyplot as plt
from model import get_data, plot_data, predict_price


st.title("Vehicle Price Prediction")

age = st.number_input("Enter the age of the vehicle (in years):", min_value=0)
mileage = st.number_input("Enter the mileage of the vehicle (in km):", min_value=0)
engine_size = st.number_input("Enter the engine size of the vehicle (in liters):", min_value=0.0)


if st.button("Predict Price"):
    predicted_price = predict_price(age, mileage, engine_size)
    print(predicted_price)
    st.success(f"The predicted price of the vehicle is: "+str(int(predicted_price[0])))


data = get_data()


st.pyplot(plot_data())