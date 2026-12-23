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
# Load dataset
students = pd.read_csv("students.csv")

# Calculate overall score
students["overall_score"] = (
    students["assignment_avg"] * 0.25
    + students["midterm_score"] * 0.35
    + students["final_score"] * 0.40
).round(2)

# Classify student risk
def classify_risk(score):
    if score < 50:
        return "High Risk"
    elif score < 65:
        return "Medium Risk"
    else:
        return "Low Risk"

students["risk_level"] = students["overall_score"].apply(classify_risk)
# Calculate key metrics
total_students = len(students)

high_risk = (students["risk_level"] == "High Risk").sum()
medium_risk = (students["risk_level"] == "Medium Risk").sum()
low_risk = (students["risk_level"] == "Low Risk").sum()

# Display KPI cards
# Display KPI cards
col1, col2, col3, col4 = st.columns(4)

col1.metric("Total Students", total_students)
col2.metric("High Risk", high_risk)
col3.metric("Medium Risk", medium_risk)
col4.metric("Low Risk", low_risk)
# Risk Distribution Chart
st.subheader("Student Risk Distribution")

risk_counts = students["risk_level"].value_counts().reindex(
    ["High Risk", "Medium Risk", "Low Risk"]
)

st.bar_chart(risk_counts)
# Average Overall Score by Department
st.subheader("Average Overall Score by Department")

department_scores = students.groupby("department")["overall_score"].mean()

st.bar_chart(department_scores)
# Attendance vs Overall Score
st.subheader("Attendance vs Overall Score")

st.scatter_chart(
    students,
    x="attendance",
    y="overall_score"
)
