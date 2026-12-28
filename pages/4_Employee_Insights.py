import streamlit as st
import plotly.express as px
from utils import load_data, money, page_header

df = load_data()
page_header("PEOPLE ANALYTICS", "Employee insights", "Understand the workforce profile represented in the dataset.")

c1, c2, c3 = st.columns(3)
c1.metric("Average age", f'{df["Age"].mean():.1f} years')
c2.metric("Average experience", f'{df["Years of Experience"].mean():.1f} years')
c3.metric("Unique job titles", f'{df["Job Title"].nunique():,}')

left, right = st.columns(2)
with left:
    gender_counts = df["Gender"].value_counts().rename_axis("Gender").reset_index(name="Employees")
    fig = px.pie(gender_counts, names="Gender", values="Employees", hole=0.55,
                 title="Gender composition", template="plotly_dark")
    fig.update_layout(paper_bgcolor="rgba(0,0,0,0)")
    st.plotly_chart(fig, use_container_width=True)
with right:
    fig2 = px.scatter(df, x="Years of Experience", y="Salary", color="Education Level",
                      hover_data=["Age", "Job Title"], title="Experience vs annual salary",
                      template="plotly_dark")
    fig2.update_layout(paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)")
    st.plotly_chart(fig2, use_container_width=True)

st.markdown("#### Job title representation")
job_counts = df["Job Title"].value_counts().head(20).reset_index()
job_counts.columns = ["Job Title", "Employee records"]
st.dataframe(job_counts, use_container_width=True, hide_index=True)
