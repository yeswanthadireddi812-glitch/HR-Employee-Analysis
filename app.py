
import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(
    page_title="HR Employee Analytics",
    page_icon="📊",
    layout="wide"
)

@st.cache_data
def load_data():
    df = pd.read_csv(
        "data/processed/HR_Employee_Cleaned.csv"
    )
    df = df.loc[:, ~df.columns.str.startswith("Unnamed")]
    df["Attrition"] = df["Attrition"].astype(str).str.strip()
    return df

df = load_data()

st.title("📊 HR Employee Analytics Dashboard")
st.caption("Employee Attrition | Workforce Analysis | HR Insights")

# Sidebar filters
st.sidebar.header("Dashboard Filters")

departments = st.sidebar.multiselect(
    "Select Department",
    sorted(df["Department"].dropna().unique()),
    default=sorted(df["Department"].dropna().unique())
)

genders = st.sidebar.multiselect(
    "Select Gender",
    sorted(df["Gender"].dropna().unique()),
    default=sorted(df["Gender"].dropna().unique())
)

filtered = df[
    df["Department"].isin(departments) &
    df["Gender"].isin(genders)
].copy()

total = len(filtered)
left = (filtered["Attrition"] == "Yes").sum()
active = (filtered["Attrition"] == "No").sum()
rate = (left / total * 100) if total else 0

# KPI cards
c1, c2, c3, c4 = st.columns(4)
c1.metric("Total Employees", f"{total:,}")
c2.metric("Employees Left", f"{left:,}")
c3.metric("Active Employees", f"{active:,}")
c4.metric("Attrition Rate", f"{rate:.2f}%")

st.divider()

if filtered.empty:
    st.warning("No employees found for the selected filters.")
    st.stop()

# Department analysis
st.subheader("Department-wise Attrition")
dept = (
    filtered[filtered["Attrition"] == "Yes"]
    .groupby("Department")
    .size()
    .reset_index(name="Employees Left")
)
fig1 = px.bar(
    dept, x="Department", y="Employees Left",
    color="Department", text="Employees Left",
    title="Employees Left by Department"
)
st.plotly_chart(fig1, use_container_width=True)

# Job role analysis
st.subheader("Job Role-wise Attrition")
role = (
    filtered[filtered["Attrition"] == "Yes"]
    .groupby("Job_Role")
    .size()
    .reset_index(name="Employees Left")
    .sort_values("Employees Left", ascending=False)
)
fig2 = px.bar(
    role, x="Job_Role", y="Employees Left",
    color="Employees Left", text="Employees Left",
    title="Employees Left by Job Role"
)
st.plotly_chart(fig2, use_container_width=True)

# Gender analysis
st.subheader("Gender-wise Attrition")
gender = (
    filtered[filtered["Attrition"] == "Yes"]
    .groupby("Gender")
    .size()
    .reset_index(name="Employees Left")
)
fig3 = px.pie(
    gender, names="Gender", values="Employees Left",
    hole=0.45, title="Attrition by Gender"
)
st.plotly_chart(fig3, use_container_width=True)

# Overtime analysis
st.subheader("Overtime-wise Attrition")
overtime = (
    filtered[filtered["Attrition"] == "Yes"]
    .groupby("Overtime")
    .size()
    .reset_index(name="Employees Left")
)
fig4 = px.bar(
    overtime, x="Overtime", y="Employees Left",
    color="Overtime", text="Employees Left",
    title="Attrition by Overtime"
)
st.plotly_chart(fig4, use_container_width=True)

# Satisfaction analysis
st.subheader("Job Satisfaction Analysis")
satisfaction = (
    filtered.groupby(["Job_Satisfaction", "Attrition"])
    .size()
    .reset_index(name="Employees")
)
fig5 = px.bar(
    satisfaction, x="Job_Satisfaction", y="Employees",
    color="Attrition", barmode="group",
    title="Job Satisfaction vs Attrition"
)
st.plotly_chart(fig5, use_container_width=True)

# Salary analysis
st.subheader("Average Salary by Department")
salary = (
    filtered.groupby("Department")["Salary"]
    .mean()
    .reset_index()
)
fig6 = px.bar(
    salary, x="Department", y="Salary",
    color="Department", title="Average Salary by Department"
)
st.plotly_chart(fig6, use_container_width=True)

st.divider()
st.subheader("Employee Data Preview")
st.dataframe(filtered.head(100), use_container_width=True)

st.caption("HR Employee Analytics Project | Built with Python and Streamlit")
