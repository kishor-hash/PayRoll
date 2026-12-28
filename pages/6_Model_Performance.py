import streamlit as st
import pandas as pd
import plotly.express as px
from utils import train_model, money, page_header

model, metrics = train_model()
page_header("MODEL VALIDATION", "Model performance", "Evaluation metrics from a held-out test set (20% of records).")

a, b, c = st.columns(3)
a.metric("R² score", f'{metrics["r2"]:.3f}')
b.metric("Mean absolute error", money(metrics["mae"]))
c.metric("Root mean squared error", money(metrics["rmse"]))

comparison = pd.DataFrame({
    "Actual salary": metrics["y_test"],
    "Predicted salary": metrics["predictions"]
})
fig = px.scatter(comparison, x="Actual salary", y="Predicted salary",
                 title="Actual vs predicted salary", template="plotly_dark",
                 labels={"Actual salary": "Actual annual salary (₹)",
                         "Predicted salary": "Predicted annual salary (₹)"})
fig.update_layout(paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)")
st.plotly_chart(fig, use_container_width=True)

comparison["Absolute error"] = (comparison["Actual salary"] - comparison["Predicted salary"]).abs()
st.markdown("#### Sample test predictions")
st.dataframe(comparison.head(20).style.format({
    "Actual salary": "₹{:,.0f}",
    "Predicted salary": "₹{:,.0f}",
    "Absolute error": "₹{:,.0f}"
}), use_container_width=True)

st.warning("A high R² score does not prove that predictions are fair or suitable for real hiring/pay decisions. Review data quality, representativeness and bias before real-world use.")
