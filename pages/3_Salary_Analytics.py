import streamlit as st
import plotly.express as px
from utils import load_data, money, page_header

df = load_data()
page_header("DATA EXPLORATION", "Salary analytics", "Explore how salary varies across roles, education and experience.")

c1, c2 = st.columns(2)
with c1:
    roles = ["All"] + sorted(df["Job Title"].unique().tolist())
    selected_role = st.selectbox("Filter by job title", roles)
with c2:
    educations = ["All"] + sorted(df["Education Level"].unique().tolist())
    selected_education = st.selectbox("Filter by education", educations)

view = df.copy()
if selected_role != "All": view = view[view["Job Title"] == selected_role]
if selected_education != "All": view = view[view["Education Level"] == selected_education]

a, b, c = st.columns(3)
a.metric("Records in view", f"{len(view):,}")
b.metric("Average salary", money(view["Salary"].mean()) if len(view) else "—")
c.metric("Median salary", money(view["Salary"].median()) if len(view) else "—")

left, right = st.columns(2)
with left:
    fig = px.box(view, x="Education Level", y="Salary", color="Education Level",
                 title="Salary spread by education", template="plotly_dark")
    fig.update_layout(showlegend=False, paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)")
    st.plotly_chart(fig, use_container_width=True)
with right:
    exp = view.copy()
    exp["Experience band"] = (exp["Years of Experience"] // 5 * 5).astype(int).astype(str) + "+ years"
    exp_avg = exp.groupby("Experience band", as_index=False)["Salary"].mean()
    fig2 = px.bar(exp_avg, x="Experience band", y="Salary", title="Average salary by experience band",
                  template="plotly_dark")
    fig2.update_layout(paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)")
    st.plotly_chart(fig2, use_container_width=True)

top_roles = view.groupby("Job Title", as_index=False)["Salary"].agg(["mean", "count"]).reset_index()
top_roles = top_roles.sort_values("mean", ascending=False).head(15)
fig3 = px.bar(top_roles, x="mean", y="Job Title", orientation="h", color="mean",
              title="15 highest average-paying job titles in the current selection",
              labels={"mean": "Average salary (₹)"}, template="plotly_dark")
fig3.update_layout(yaxis={"categoryorder":"total ascending"},
                   paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)")
st.plotly_chart(fig3, use_container_width=True)
