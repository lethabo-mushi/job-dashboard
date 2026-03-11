import pandas as pd
import streamlit as st
import plotly.express as px

# Load dataset
df = pd.read_csv("jobs.csv")

st.title("Data Science Job Market Dashboard")

st.write("Explore trends in the data science job market.")

# Experience filter
experience = st.sidebar.selectbox(
    "Select Experience Level",
    df["experience_level"].unique()
)

filtered_df = df[df["experience_level"] == experience]

# Job titles chart
job_counts = filtered_df["job_title"].value_counts().head(10)

fig1 = px.bar(
    x=job_counts.values,
    y=job_counts.index,
    orientation="h",
    title="Top Job Titles"
)

st.plotly_chart(fig1)

# Salary chart
salary = filtered_df.groupby("job_title")["salary_in_usd"].mean().sort_values(ascending=False).head(10)

fig2 = px.bar(
    x=salary.values,
    y=salary.index,
    orientation="h",
    title="Highest Paying Roles"
)

st.plotly_chart(fig2)

# Show dataset
st.subheader("Dataset Preview")
st.dataframe(filtered_df.head())