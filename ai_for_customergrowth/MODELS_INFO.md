## Saved Models

All trained machine learning models are stored in the `models/` directory and used for churn prediction inference via FastAPI.

---

## 1. **logistic.pkl**
- **Type**: Logistic Regression Classifier  
- **Purpose**: Baseline churn prediction model  
- **Strengths**:
  - High interpretability
  - Stable and well-calibrated probabilities
- **Input Features**:
  - Recency
  - Frequency
  - Monetary
  - freq_recent
  - freq_past
  - freq_trend
- **Output**:
  - Churn probability (range 0–1)
  - Binary churn prediction (0 = non-churn, 1 = churn)

---

## 2. **decisiontree.pkl**
- **Type**: Decision Tree Classifier  
- **Purpose**: Rule-based churn prediction and pattern discovery  
- **Strengths**:
  - Captures non-linear relationships
  - Easy to visualize and explain decision paths
- **Input Features**:
  - Recency
  - Frequency
  - Monetary
  - freq_recent
  - freq_past
  - freq_trend
- **Output**:
  - Churn probability
  - Binary churn prediction

---

## 3. **xgboost.pkl**
- **Type**: XGBoost Gradient Boosting Classifier  
- **Purpose**: High-performance churn prediction model  
- **Strengths**:
  - Handles complex feature interactions
  - Strong performance on imbalanced churn data
- **Input Features**:
  - Recency
  - Frequency
  - Monetary
  - freq_recent
  - freq_past
  - freq_trend
- **Output**:
  - Churn probability
  - Binary churn prediction

---

## Feature File

### **features.pkl**
- Stores the ordered list of features used during model training
- Ensures consistency between training and inference
- Used by the API to validate input schema

---

## Loading Models

```python
import joblib

models_dir = "models"

logistic_model = joblib.load(f"{models_dir}/logistic.pkl")
decision_tree_model = joblib.load(f"{models_dir}/decisiontree.pkl")
xgboost_model = joblib.load(f"{models_dir}/xgboost.pkl")
features = joblib.load(f"{models_dir}/features.pkl")
```

## Feature Description

### All models rely on the same 6 engineered customer behavior features:

- Recency – Days since the customer’s last transaction

- Frequency – Total number of transactions

- Monetary – Total transaction value

- freq_recent – Transactions in the most recent period

- freq_past – Transactions in an earlier historical period

- freq_trend – Change in activity (freq_recent − freq_past)

### Prediction Setup

- Observation Point: Fixed snapshot date used to compute features

- Prediction Horizon: Next 60 days

- Churn Definition: No transaction during the prediction window

### Model Selection Strategy

- Logistic Regression: Baseline, explainable, stakeholder-friendly

- Decision Tree: Rule discovery and non-linear behavior analysis

- XGBoost: Final production candidate with best predictive performance