# Customer Churn Prediction
## Problem Statement
Customer churn is one of the biggest challenges faced by businesses, especially in industries like telecom, banking, and subscription-based services. Churn occurs when customers stop using a company's product or service.

Losing customers not only reduces revenue but also increases the cost of acquiring new customers. Studies show that retaining existing customers is significantly cheaper than acquiring new ones.

However, identifying which customers are likely to churn is not easy, as it depends on multiple factors such as usage behavior, account details, and engagement patterns.

This project focuses on analyzing customer data and building a machine learning model to predict whether a customer is likely to churn, allowing businesses to take proactive steps to retain them.
---

## Objective
The main objective of this project is to develop a machine learning-based system that can accurately predict customer churn.

The key goals include:
- Analyze customer data to understand patterns and factors influencing churn  
- Build and train a predictive model using historical data  
- Provide a simple interface where users can input customer details  
- Generate real-time predictions to identify high-risk customers  
- Help businesses take preventive actions such as targeted offers, customer engagement, or retention strategies  

By achieving these objectives, the project aims to support data-driven decision-making and improve customer retention.
---

## Tech Stack
- Python  
- Pandas, NumPy  
- Scikit-learn  
- Streamlit  

---

## Approach
- Cleaned and preprocessed the dataset  
- Performed exploratory data analysis (EDA)  
- Applied feature engineering  
- Trained and evaluated a machine learning model  
- Deployed the model using Streamlit  

---

## Model Details
- Algorithm: Random Forest Classifier  
- Handles non-linear relationships effectively  
- Performs well on structured (tabular) data  
- Reduces overfitting compared to a single decision tree  

---

## Project Structure

customer-churn-project/
│
├── data/               
├── notebooks/          
├── model/              
├── app.py              
├── requirements.txt    
├── README.md           

---

## How to Run

1. Install dependencies:
   pip install -r requirements.txt

2. Run the application:
   streamlit run app.py

---

## Output
The application takes user input and predicts whether the customer will churn or not.

---

## Future Improvements
- Improve model accuracy with tuning  
- Add additional models for comparison  
- Improve UI of the application  
- Deploy using cloud platforms  

---

## Author
Sudarshana Govindaraddi Hanchinal
