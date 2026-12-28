import streamlit as st
from utils import load_data, page_header

df = load_data()
page_header("DATA MANAGEMENT", "Dataset explorer", "Search, filter and export the records used by the model.")

f1, f2, f3 = st.columns(3)
with f1:
    search = st.text_input("Search job title", placeholder="e.g. Data Analyst")
with f2:
    education = st.selectbox("Education level", ["All"] + sorted(df["Education Level"].unique()))
with f3:
    gender = st.selectbox("Gender", ["All"] + sorted(df["Gender"].unique()))

filtered = df.copy()
if search:
    filtered = filtered[filtered["Job Title"].str.contains(search, case=False, na=False)]
if education != "All":
    filtered = filtered[filtered["Education Level"] == education]
if gender != "All":
    filtered = filtered[filtered["Gender"] == gender]

st.write(f"**{len(filtered):,}** records found")
st.dataframe(filtered, use_container_width=True, hide_index=True)
st.download_button("⬇️ Download filtered dataset", filtered.to_csv(index=False).encode("utf-8"),
                   "payrole_filtered_dataset.csv", "text/csv")
