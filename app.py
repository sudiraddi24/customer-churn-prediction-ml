import streamlit as st
import numpy as np
import pandas as pd
import joblib

# load files
model = joblib.load('churn_model.pkl')
scaler = joblib.load('scaler.pkl')
columns = joblib.load('columns.pkl')

st.title("Customer Churn Prediction")

# inputs
tenure = st.number_input("Tenure")
MonthlyCharges = st.number_input("Monthly Charges")
TotalCharges = st.number_input("Total Charges")

gender = st.selectbox("Gender", ["Female", "Male"])
SeniorCitizen = st.selectbox("Senior Citizen", ["No", "Yes"])
Partner = st.selectbox("Partner", ["No", "Yes"])
Dependents = st.selectbox("Dependents", ["No", "Yes"])
PhoneService = st.selectbox("Phone Service", ["No", "Yes"])

Contract = st.selectbox("Contract", ["Month-to-month", "One year", "Two year"])
InternetService = st.selectbox("Internet Service", ["DSL", "Fiber optic", "No"])
PaymentMethod = st.selectbox("Payment Method",
["Electronic check", "Mailed check", "Credit card (automatic)"])

# prediction
if st.button("Predict"):

    # empty input
    input_df = pd.DataFrame(np.zeros((1, len(columns))), columns=columns)

    # fill basic values
    input_df['tenure'] = tenure
    input_df['MonthlyCharges'] = MonthlyCharges
    input_df['TotalCharges'] = TotalCharges

    # binary convert
    input_df['gender_Male'] = 1 if gender == "Male" else 0
    input_df['SeniorCitizen_1'] = 1 if SeniorCitizen == "Yes" else 0
    input_df['Partner_Yes'] = 1 if Partner == "Yes" else 0
    input_df['Dependents_Yes'] = 1 if Dependents == "Yes" else 0
    input_df['PhoneService_Yes'] = 1 if PhoneService == "Yes" else 0

    # one hot
    if Contract == "One year":
        input_df['Contract_One year'] = 1
    elif Contract == "Two year":
        input_df['Contract_Two year'] = 1

    if InternetService == "Fiber optic":
        input_df['InternetService_Fiber optic'] = 1
    elif InternetService == "No":
        input_df['InternetService_No'] = 1

    if PaymentMethod == "Electronic check":
        input_df['PaymentMethod_Electronic check'] = 1
    elif PaymentMethod == "Mailed check":
        input_df['PaymentMethod_Mailed check'] = 1
    elif PaymentMethod == "Credit card (automatic)":
        input_df['PaymentMethod_Credit card (automatic)'] = 1

    # scaling
    input_df[['tenure','MonthlyCharges','TotalCharges']] = scaler.transform(
        input_df[['tenure','MonthlyCharges','TotalCharges']]
    )

    # predict
    result = model.predict(input_df)

    if result[0] == 1:
        st.write("Customer will Churn ❌")
    else:
        st.write("Customer will Stay ✅")