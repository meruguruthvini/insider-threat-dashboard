import streamlit as st
import pandas as pd
import plotly.express as px
import os

# -----------------------------
# PAGE CONFIG
# -----------------------------
st.set_page_config(
    page_title="AI-Based Insider Threat Detection",
    page_icon="🔐",
    layout="wide"
)

# -----------------------------
# LOAD DATA
# -----------------------------
DATA_PATH = "dashboard_data/insider_alerts.csv"

if not os.path.exists(DATA_PATH):
    st.error("❌ insider_alerts.csv not found. Please generate it first.")
    st.stop()

data = pd.read_csv(DATA_PATH)

# Ensure alert levels are ordered
alert_order = ["LOW ALERT", "MEDIUM ALERT", "HIGH ALERT"]
data["alert_level"] = pd.Categorical(
    data["alert_level"], categories=alert_order, ordered=True
)

# -----------------------------
# HEADER
# -----------------------------
st.title("🔐 AI-Based Insider Threat Detection Dashboard")
st.markdown("Monitoring insider risks using **AI-driven behavioral analysis**")

# -----------------------------
# METRICS
# -----------------------------
total_users = len(data)
high_count = (data["alert_level"] == "HIGH ALERT").sum()
medium_count = (data["alert_level"] == "MEDIUM ALERT").sum()
low_count = (data["alert_level"] == "LOW ALERT").sum()

col1, col2, col3, col4 = st.columns(4)
col1.metric("Total Suspicious Users", total_users)
col2.metric("High Alerts", high_count)
col3.metric("Medium Alerts", medium_count)
col4.metric("Low Alerts", low_count)

st.divider()

# -----------------------------
# ALERT FILTER
# -----------------------------
st.subheader("🎯 Filter by Alert Level")

selected_alert = st.selectbox(
    "Select Alert Severity",
    ["ALL", "LOW ALERT", "MEDIUM ALERT", "HIGH ALERT"]
)

if selected_alert == "ALL":
    filtered_data = data.copy()
else:
    filtered_data = data[data["alert_level"] == selected_alert]

# -----------------------------
# PIE CHART (ALERT DISTRIBUTION)
# -----------------------------
st.subheader("📊 Alert Distribution")

alert_counts = (
    data["alert_level"]
    .value_counts()
    .reindex(alert_order, fill_value=0)
    .reset_index()
)
alert_counts.columns = ["alert_level", "count"]

pie_fig = px.pie(
    alert_counts,
    names="alert_level",
    values="count",
    color="alert_level",
    color_discrete_map={
        "LOW ALERT": "green",
        "MEDIUM ALERT": "orange",
        "HIGH ALERT": "red"
    }
)
st.plotly_chart(pie_fig, use_container_width=True)

# -----------------------------
# ROLE-WISE RISK CHART (NEW)
# -----------------------------
st.subheader("🏷️ Role-wise Risk Analysis")

role_risk = (
    data[data["alert_level"] != "LOW ALERT"]
    .groupby("role")
    .size()
    .sort_values(ascending=False)
    .reset_index(name="risk_count")
)

if not role_risk.empty:
    role_fig = px.bar(
        role_risk,
        x="role",
        y="risk_count",
        color="risk_count",
        title="Roles with Higher Insider Risk",
        color_continuous_scale="Reds"
    )
    st.plotly_chart(role_fig, use_container_width=True)
else:
    st.info("No Medium or High alerts for role-wise analysis.")

# -----------------------------
# EXPLAINABLE AI JUSTIFICATION (NEW)
# -----------------------------
st.subheader("🧠 Explainable AI – Why These Users Were Flagged")

st.markdown("""
**How AI made decisions:**
- 📈 Compared user behavior against organization-wide baselines
- 🧮 Detected deviations using anomaly detection (Isolation Forest)
- 🔍 Identified behavioral reasons behind each alert
""")

justification_table = filtered_data[[
    "user",
    "role",
    "anomaly_score",
    "alert_level",
    "role_explanation"
]].copy()

st.dataframe(justification_table, use_container_width=True)

# -----------------------------
# ALERT TABLE WITH COLOR CODING
# -----------------------------
st.subheader("🚨 Insider Threat Alerts")

display_cols = [
    "user",
    "role",
    "anomaly_score",
    "alert_level",
    "role_explanation"
]

def highlight_alert(row):
    if row["alert_level"] == "HIGH ALERT":
        return ["background-color: #ffcccc; color: black"] * len(row)
    elif row["alert_level"] == "MEDIUM ALERT":
        return ["background-color: #fff2cc; color: black"] * len(row)
    else:
        return ["background-color: #e6ffe6; color: black"] * len(row)

styled_table = (
    filtered_data[display_cols]
    .style
    .apply(highlight_alert, axis=1)
)

st.dataframe(styled_table, use_container_width=True)

# -----------------------------
# FOOTER
# -----------------------------
st.markdown("---")
st.caption("© AI-Based Insider Threat Detection | Academic Project")
