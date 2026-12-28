import streamlit as st
import pandas as pd
from utils import load_data, train_model, money, page_header

df = load_data()
model, metrics = train_model()

page_header("MACHINE LEARNING", "Salary prediction", "Estimate annual salary from an employee profile.")

with st.form("prediction_form"):
    a, b = st.columns(2)
    with a:
        age = st.slider("Age", 18, 70, 30)
        gender = st.selectbox("Gender", sorted(df["Gender"].unique()))
        education = st.selectbox("Education level", sorted(df["Education Level"].unique()))
    with b:
        max_exp = max(0, min(50, age - 18))
        experience = st.slider("Years of experience", 0.0, float(max_exp), min(5.0, float(max_exp)), 0.5)
        job = st.selectbox("Job title", sorted(df["Job Title"].unique()))
    submitted = st.form_submit_button("✨ Generate salary estimate", use_container_width=True)

if submitted:
    profile = pd.DataFrame([{
        "Age": age,
        "Gender": gender,
        "Education Level": education,
        "Job Title": job,
        "Years of Experience": experience
    }])
    estimate = float(model.predict(profile)[0])
    st.markdown(
        f'<div class="result-panel"><div class="result-label">Estimated annual salary</div>'
        f'<div class="result-value">{money(estimate)}</div>'
        f'<div class="result-caption">Model estimate based on the supplied dataset and selected profile</div></div>',
        unsafe_allow_html=True
    )
    low, high = max(0, estimate - metrics["mae"]), estimate + metrics["mae"]
    st.info(f"Indicative error band using test MAE: {money(low)} – {money(high)}. This is not a guaranteed salary range.")
    report = profile.copy()
    report["Predicted Annual Salary"] = round(estimate, 2)
    st.download_button("Download prediction as CSV", report.to_csv(index=False).encode("utf-8"),
                       "payrole_prediction.csv", "text/csv", use_container_width=True)

st.caption("Predictions are estimates, not offers or guarantees. The model reflects patterns and limitations in the supplied dataset.")
