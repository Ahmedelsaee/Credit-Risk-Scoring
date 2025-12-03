# Credit Risk Prediction

This repository contain the a **Credit Risk Prediction system** project that predicts whether a client's credit risk is **Good** or **Bad**.

## Overview
1) The notebook includes:
- Data loading and preprocessing 
- Data Analysis and Exploratory.   
- Model training   
- Model evaluation and performance metrics 
2) Backend: 
- **Flask API** serving a trained ML model. 
3) Frontend: 
- **Streamlit GUI** for interactive user input.

## Project Structure  
project/
│
├─ backend/
│   ├─ app.py                      
│   ├─ xgboost_credit_risk_model.pkl 
│
├─ frontend/
│   └─ app_streamlit.py           
│
├─ requirements.txt
└─ README.md

## Features
- Predict credit risk based on client details:
  - Age
  - Sex
  - Job
  - Housing
  - Saving accounts
  - Checking account
  - Credit amount
  - Duration
- Returns a simple **Good Credit / Bad Credit** result.
- User-friendly interactive GUI.

## Model Details
- **Libraries:** pandas, Matplotlib, Seaborn, Sklearn, xgboost, mlflow.
- **Metrics:**  Accuracy, Precision, Recall, F1 score, Confusion Matrix.
- **Selected Model:** XGBClassifier
- **Training Accuracy:** ~ 76%
- **Testing Accuracy:** ~ 71%


## Results
The model achieved good performance and classifies the clients details in Good or Bad Credit Risk.