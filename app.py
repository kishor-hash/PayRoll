import streamlit as st
from pathlib import Path

st.set_page_config(
    page_title="PayRoll | Workforce Intelligence",
    page_icon="💼",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Load shared styling
css_path = Path(__file__).parent / "assets" / "style.css"
if css_path.exists():
    st.markdown(f"<style>{css_path.read_text(encoding='utf-8')}</style>", unsafe_allow_html=True)

# Sidebar brand
st.sidebar.markdown(
    """
    <div class="brand-wrap">
        <div class="brand-mark">P</div>
        <div>
            <div class="brand-name">PayRoll</div>
            <div class="brand-caption">WORKFORCE INTELLIGENCE</div>
        </div>
    </div>
    """,
    unsafe_allow_html=True
)
st.sidebar.markdown('<div class="sidebar-note">Salary intelligence platform</div>', unsafe_allow_html=True)

pages = [
    st.Page("pages/1_Dashboard.py", title="Dashboard", icon="📊", default=True),
    st.Page("pages/2_Salary_Prediction.py", title="Salary Prediction", icon="🎯"),
    st.Page("pages/3_Salary_Analytics.py", title="Salary Analytics", icon="📈"),
    st.Page("pages/4_Employee_Insights.py", title="Employee Insights", icon="👥"),
    st.Page("pages/5_Dataset_Explorer.py", title="Dataset Explorer", icon="🗃️"),
    st.Page("pages/6_Model_Performance.py", title="Model Performance", icon="🧠"),
    st.Page("pages/7_About_Project.py", title="About Project", icon="ℹ️"),
]

navigation = st.navigation(pages, position="sidebar")
navigation.run()
