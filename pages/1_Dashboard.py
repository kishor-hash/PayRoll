import streamlit as st
import plotly.express as px
from utils import load_data, train_model, money, page_header, metric_card

df = load_data()
model, metrics = train_model()

page_header("OVERVIEW", "Workforce dashboard", "A consolidated view of salary patterns across the dataset.")

c1, c2, c3, c4 = st.columns(4)
with c1: metric_card("EMPLOYEE RECORDS", f"{len(df):,}", "Rows in the dataset")
with c2: metric_card("AVERAGE ANNUAL SALARY", money(df["Salary"].mean()), "Dataset average")
with c3: metric_card("MEDIAN ANNUAL SALARY", money(df["Salary"].median()), "Middle salary value")
with c4: metric_card("MODEL R² SCORE", f'{metrics["r2"]:.1%}', "Held-out test data")

st.markdown('<div class="section-heading">Salary distribution</div>', unsafe_allow_html=True)
left, right = st.columns([1.5, 1])
with left:
    fig = px.histogram(df, x="Salary", nbins=30, title="Annual salary distribution",
                       labels={"Salary": "Annual salary (₹)"}, template="plotly_dark")
    fig.update_layout(paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)",
                      margin=dict(l=10,r=10,t=50,b=10), showlegend=False)
    st.plotly_chart(fig, use_container_width=True)
with right:
    role_avg = df.groupby("Education Level", as_index=False)["Salary"].mean().sort_values("Salary")
    fig2 = px.bar(role_avg, x="Salary", y="Education Level", orientation="h",
                  title="Average salary by education", template="plotly_dark",
                  labels={"Salary": "Average annual salary (₹)"})
    fig2.update_layout(paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)",
                       margin=dict(l=10,r=10,t=50,b=10))
    st.plotly_chart(fig2, use_container_width=True)

st.markdown('<div class="section-heading">Dataset snapshot</div>', unsafe_allow_html=True)
st.dataframe(df.head(10), use_container_width=True, hide_index=True)
st.caption("Salary figures are displayed in INR because this project dataset is configured for annual INR salary values. Validate the source data before using predictions for real compensation decisions.")
