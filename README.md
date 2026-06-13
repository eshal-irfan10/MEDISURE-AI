# 🏥 Medical Insurance AI

A professional Data Science and Machine Learning web application that predicts medical insurance costs based on user information such as age, BMI, smoking status, region, and number of children.

## 🚀 Features

* User Authentication (Login & Signup)
* Insurance Cost Prediction
* Risk Analysis
* Interactive Dashboard
* Analytics & Visualizations
* Prediction History
* User Profile
* CSV Report Download
* Model Performance Tracking
* SQLite Database Integration

## 🛠️ Technologies Used

* Python
* Streamlit
* Pandas
* NumPy
* Scikit-Learn
* Plotly
* SQLite
* Joblib
* Bcrypt

## 📊 Machine Learning

The project uses a Random Forest Regressor to predict insurance charges.

### Input Features

* Age
* Gender
* BMI
* Children
* Smoker Status
* Region

### Output

* Predicted Insurance Cost
* Risk Category

## 📁 Project Structure

medical-insurance-ai/

* app.py
* database.py
* auth.py
* train_model.py
* requirements.txt

data/

* insurance.csv

models/

* insurance_model.pkl

database/

* insurance.db

pages/

* Dashboard.py
* Prediction.py
* Analytics.py
* Reports.py
* Model_Performance.py
* Profile.py

## ⚙️ Installation

1. Clone the repository

```bash
git clone <repository-url>
```

2. Install dependencies

```bash
pip install -r requirements.txt
```

3. Run the application

```bash
streamlit run app.py
```

## 🎯 Future Improvements

* PDF Report Export
* Password Recovery
* Advanced Analytics
* XGBoost Integration
* Cloud Deployment
* Admin Dashboard

## 👩‍💻 Developer

Developed by Eshal as a Data Science and Machine Learning portfolio project.
