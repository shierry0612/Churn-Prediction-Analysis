# Churn Prediction for Customer Growth

End-to-end Machine Learning project for **customer churn prediction**, built for customer retention and campaign optimization use cases.

---

## 1. Business Problem

Customer churn directly impacts revenue and marketing efficiency.  
This project aims to:

- Predict **probability of customer churn** in the next time window
- Support **targeted retention campaigns**
- Compare multiple ML models and deploy them as a production-ready API

---

## 2. Data Description

### Input data
- `transactions.csv`: customer transaction history
- `customers.csv`: customer-level information

### Target
- **Churn (binary classification)**  
Customer is labeled as churned if they have **no transactions in the next 60 days** after snapshot date.

---

## 3. Feature Engineering

Features are computed **before prediction point (T)**.

### RFM Features
- **Recency**: Days since last transaction
- **Frequency**: Number of transactions
- **Monetary**: Total transaction amount

### Behavioral Trend
- `freq_recent`: Transactions in last 60 days before T
- `freq_past`: Transactions before that
- `freq_trend`: freq_recent − freq_past

---

## 4. Models

Three classification models are trained and compared:

| Model | Purpose |
|------|--------|
| Logistic Regression | Baseline, interpretable |
| Decision Tree | Simple non-linear baseline |
| XGBoost | High-performance boosting model |

### Evaluation Metric
- ROC-AUC

All trained models are saved as `.pkl` files and served via API.

---

## 5. Model Serving (FastAPI)

A FastAPI service is implemented to support:

### Endpoints

#### `POST /predict`
Predict churn probability using a selected model.

Request body:
```json
{
  "model": "xgboost",
  "features": {
    "Recency": 30,
    "Frequency": 5,
    "Monetary": 1200000,
    "freq_recent": 3,
    "freq_past": 1,
    "freq_trend": 2
  }
}
```

RESPONSE:

```json
{
  "model_used": "xgboost",
  "churn_probability": 0.6761,
  "churn_prediction": 1
}
```
---

## 6. Project Structure
```
ai_for_customergrowth/
│
├── app/
│   └── main.py
│
├── models/
│   ├── logistic.pkl
│   ├── decisiontree.pkl
│   ├── xgboost.pkl
│   └── features.pkl
│
├── examples/
│   └── examples.json
│
├── project.ipynb
├── requirements.txt
└── README.md
```
---

## 7. How to Run
### Install dependencies
```powershell
pip install -r requirements.txt
```

### Run API
```powershell
uvicorn app.main:app --reload
```

### Open Swagger UI
http://127.0.0.1:8000/docs

## 8. Key Highlights

End-to-end ML pipeline

Feature engineering with business logic

Multi-model comparison

Production-style API deployment

Clean and interview-ready project structure

