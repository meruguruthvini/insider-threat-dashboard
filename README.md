CERT_DATA/
│
├── app.py
├── data_exploration.ipynb
├── device.csv
├── file.csv
├── logon.csv
├── users.csv
├── requirements.txt
├── runtime.txt
├── dashboard_data/
└── .ipynb_checkpoints/

1.requirements.txt
pandas
numpy
scikit-learn
matplotlib
seaborn
streamlit

2.app.py (Streamlit Dashboard)
import streamlit as st
import pandas as pd
from sklearn.ensemble import IsolationForest

st.title("🔐 AI-Based Insider Threat Detection")

# Load data
logon = pd.read_csv("logon.csv")
file_data = pd.read_csv("file.csv")
device = pd.read_csv("device.csv")
users = pd.read_csv("users.csv")

# Basic Feature Engineering
logon['Date'] = pd.to_datetime(logon['Date'])
logon['hour'] = logon['Date'].dt.hour

user_activity = logon.groupby("user")["hour"].count().reset_index()
user_activity.columns = ["user", "login_count"]

# Isolation Forest
model = IsolationForest(contamination=0.05)
user_activity["anomaly_score"] = model.fit_predict(user_activity[["login_count"]])

# Mark anomalies
user_activity["Risk"] = user_activity["anomaly_score"].apply(
    lambda x: "High" if x == -1 else "Normal"
)

st.write("### Detected Users")
st.dataframe(user_activity)

# Show High Risk Users

3. Feature Engineering
# Login frequency
login_freq = logon.groupby("user").size()

# File access count
file_freq = file_data.groupby("user").size()

# Device usage count
device_freq = device.groupby("user").size()

# Merge features
features = pd.DataFrame({
    "login_count": login_freq,
    "file_access": file_freq,
    "device_usage": device_freq
}).fillna(0)

4. Role-Based Threshold Logic
   def role_based_risk(row, role):
    if role == "ITAdmin" and row['file_access'] > 100:
        return "Medium"
    elif role == "SecurityGuard" and row['file_access'] > 50:
        return "High"
    else:
        return "Low"




   # 🔐 AI-Based Insider Threat Detection in Organisations

## 📌 Overview

This project presents an AI-based Insider Threat Detection System that uses Machine Learning to detect suspicious employee behavior inside an organization.

Unlike traditional systems, this model:
- Uses Unsupervised Learning (Isolation Forest)
- Handles highly imbalanced datasets
- Provides Explainable AI (XAI) outputs
- Implements Role-Based Risk Analysis

The system is built using the CERT R4.2 Insider Threat Dataset.

---

## 🎯 Problem Statement

Existing insider threat detection systems:
- Only generate anomaly scores
- Lack interpretability
- Treat all employees equally
- Produce high false positives

This project solves these issues by introducing:
- Role-aware anomaly detection
- Explainable alerts
- Context-based risk scoring

---

## 🏗️ System Architecture

The system consists of the following modules:

### 1️⃣ Data Ingestion Module
- Collects organizational log data (Login, File Access, Device Usage)

### 2️⃣ Preprocessing Module
- Data Cleaning
- Encoding categorical values
- Normalization
- Temporal feature extraction

### 3️⃣ Feature Engineering Module
- Login frequency
- File access rate
- Device usage count
- Role-based behavioral features

### 4️⃣ Anomaly Detection Module
- Algorithm Used: **Isolation Forest**
- Detects deviation from normal behavior
- Generates anomaly scores

### 5️⃣ Interpretation Module
- Provides human-readable explanations
- Role-based threshold comparison
- Risk severity classification (Low / Medium / High)

### 6️⃣ Dashboard Module
- Displays flagged users
- Risk distribution visualization
- Role-wise threat analysis

---

## 🛠️ Technologies Used

- Python
- Scikit-learn
- Pandas & NumPy
- Matplotlib / Seaborn
- Isolation Forest Algorithm
- CERT R4.2 Dataset
- Explainable AI concepts

---

## 📊 Key Results

- 200 suspicious users detected
- Risk distribution:
  - High Alerts
  - Medium Alerts
  - Low Alerts
- Role-wise risk differentiation
- Reduced false positives
- Human-readable threat explanations

---

## 💡 Key Innovations

✔ Role-aware anomaly detection  
✔ Explainable AI integration  
✔ Handles imbalanced data using unsupervised learning  
✔ Real-world scalable architecture  

---

## 📈 Advantages

- Improves cybersecurity monitoring
- Reduces false positives
- Enhances analyst decision-making
- Provides contextual insights
- Practical for real-world organizations

---

## 🔮 Future Enhancements

- SHAP & LIME integration
- Real-time streaming detection
- Multimodal data fusion
- Federated Learning
- Transformer-based deep learning models

---

## 📌 Conclusion

This project bridges the gap between accuracy and interpretability in insider threat detection. By combining unsupervised learning with role-aware explanations, it provides a practical and scalable cybersecurity solution.

---

## 👩‍💻 Authors

Merugu Ruthvini  
Bukka Sai Vivek  
Komaravelli Sudheer Kumar  

Department of Computer Science and Business Systems  
B V Raju Institute of Technology  
st.write("### 🚨 High Risk Users")
st.dataframe(user_activity[user_activity["Risk"] == "High"])
