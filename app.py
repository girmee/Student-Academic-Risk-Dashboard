
import streamlit as st
import pandas as pd

st.set_page_config(
    page_title="Student Academic Risk Dashboard",
    page_icon="🎓",
    layout="wide"
)

st.title("🎓 Student Academic Risk Dashboard")

st.write(
    "This dashboard monitors student academic performance "
    "and identifies students who may need academic support."
)

# Load dataset
students = pd.read_csv("students.csv")

# Calculate key metrics
total_students = len(students)

high_risk = (students["risk_level"] == "High Risk").sum()
medium_risk = (students["risk_level"] == "Medium Risk").sum()
low_risk = (students["risk_level"] == "Low Risk").sum()

# Display KPI cards
col1, col2, col3, col4 = st.columns(4)

col1.metric("Total Students", total_students)
col2.metric("High Risk", high_risk)
col3.metric("Medium Risk", medium_risk)
col4.metric("Low Risk", low_risk)
