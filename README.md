# 🏠 House Price Prediction

A Machine Learning project that predicts house prices using multiple regression algorithms and provides an interactive web interface using Streamlit.

## 📌 Project Overview

The goal of this project is to predict the price of a house based on its features.

The target variable is:

- `Price`

The project includes:

- Data loading
- Exploratory Data Analysis (EDA)
- Data cleaning
- Data preprocessing
- Train-test splitting
- Multiple machine learning models
- Model comparison
- Model evaluation
- Best model selection
- Model saving using `.pkl`
- Streamlit web application

---

## 📊 Machine Learning Models

The following regression models are trained and compared:

1. Linear Regression
2. Decision Tree Regressor
3. Random Forest Regressor
4. K-Nearest Neighbors Regressor
5. Support Vector Regressor

The models are evaluated using:

- R² Score
- Mean Absolute Error (MAE)
- Root Mean Squared Error (RMSE)

The model with the best R² score is selected as the final model.

---

## 📁 Project Structure

```text
House_Prediction/
│
├── app.py
├── house_data(1).csv
├── best_house_price_model.pkl
├── requirements.txt
└── README.md
