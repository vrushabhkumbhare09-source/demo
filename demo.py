import streamlit as st
import numpy as np
import joblib as jb
st.title("Welcome to Salary Prediction Calculator...!")

salary_model = jb.load(r"C:\Users\VRUSHABH KUMBHARE\Downloads\Salary_Prediction_Calculator.pkl")
exp = st.number_input("Enter your experience in years (0-45):", min_value=0.0, max_value= 45.0, value= 10.0)

if st.button("Predict Salary"):
    new_data = np.array([[exp]])
    prediction = salary_model.predict(new_data)
    st.write(f"The predicted salary for {exp} years of experience is: {float(prediction[0]):.2f} INR")
    st.write("Thank you.....!")