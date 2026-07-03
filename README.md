# 🍽️ Restaurant Revenue Prediction Dashboard

An end-to-end Machine Learning web application that predicts **annual restaurant revenue** using business and operational features.

## 📌 Problem Statement

Restaurant owners and investors often find it difficult to estimate the potential revenue of a restaurant before starting or expanding a business. Revenue depends on multiple factors such as city, cuisine type, pricing strategy, seating capacity, marketing budget, customer engagement, and service quality.

This project uses **Machine Learning** to predict the **Annual Revenue** of a restaurant based on these business features and presents the prediction through an interactive Streamlit dashboard.

---

## 🎯 Objective

- Predict annual restaurant revenue using Machine Learning.
- Analyze important business factors affecting revenue.
- Build an interactive dashboard for users.
- Provide business insights and recommendations.
- Demonstrate an end-to-end ML workflow.

---

## 📊 Dataset Information

**Dataset Size:** 10,000 restaurant records

### Features
- City
- Cuisine_Type
- Average_Meal_Price
- Seating_Capacity
- Years_in_Business
- Google_Rating
- Social_Media_Followers
- Weekend_Reservations
- Staff_Count
- Delivery_Service
- Marketing_Budget
- Health_Inspection_Score

**Target Variable**
- Annual_Revenue

---

## 🧠 Machine Learning Pipeline

1. Data Loading
2. Exploratory Data Analysis (EDA)
3. Data Preprocessing
4. One-Hot Encoding
5. Train-Test Split
6. Model Training
7. Model Evaluation
8. Model Saving using Joblib
9. Streamlit App Development

### Models Trained
- Linear Regression
- Decision Tree Regressor
- Random Forest Regressor
- Gradient Boosting Regressor

### 🏆 Best Model

**Linear Regression**

**Model Performance**
- R² Score: **0.97**

---

## ⚙️ Tech Stack

- Python
- Pandas
- NumPy
- Scikit-learn
- Plotly
- Streamlit
- Joblib

---

## 🚀 Features

- Restaurant Revenue Prediction
- Annual, Monthly & Daily Revenue
- Business Health Score
- Smart Business Recommendations
- Interactive Charts
- Dataset Explorer
- CSV Download

---

# 🚀 How to Run This Project

## 1. Clone the Repository

```bash
git clone https://github.com/your-username/restaurant-revenue-prediction.git
```

## 2. Navigate to the Project Folder

```bash
cd restaurant-revenue-prediction
```

## 3. Create a Virtual Environment (Recommended)

### Windows

```bash
python -m venv venv
venv\Scripts\activate
```

### macOS / Linux

```bash
python3 -m venv venv
source venv/bin/activate
```

## 4. Install Dependencies

```bash
pip install -r requirements.txt
```

## 5. Run the Streamlit Application

```bash
streamlit run app.py
```

---

# 📁 Project Structure

```text
Restaurant-Revenue-Prediction/
│
├── app.py
├── train_model.py
├── restaurant_revenue_dataset_10000.csv
├── requirements.txt
├── README.md
│
├── model/
│   ├── model.pkl
│   └── feature_names.pkl
│
├── notebooks/
│   └── EDA.ipynb
```

---

## 📦 Requirements

```text
streamlit
pandas
numpy
scikit-learn
plotly
joblib
```

---

## 📈 Key Insights

- Higher Google ratings generally improve revenue.
- Marketing budget has a significant impact on business growth.
- Seating capacity influences revenue potential.
- City and cuisine type affect restaurant performance.
- Delivery service can increase revenue opportunities.

---

## 🚀 Future Improvements

- Add deep learning models.
- Deploy on AWS or Azure.
- Add real-time restaurant data integration.
- Generate downloadable PDF reports.
- Include advanced business analytics.

---

## 👨‍💻 Author

**Sejal Patole**


---

## ⭐ Support

If you like this project:

- ⭐ Star this repository
- 💼 Add it to your portfolio
- 🔗 Share it with others
