import streamlit as st
from utils import page_header

page_header("PROJECT INFORMATION", "About PayRole", "A portfolio project demonstrating data analytics and machine learning.")

st.markdown("""
### Project objective
PayRole is an educational salary analytics and prediction application. It explores patterns in an employee salary dataset and uses a machine-learning regression model to estimate annual salary from selected employee attributes.

### Technology stack
- **Python** — application logic
- **Streamlit** — multi-page web interface
- **Pandas** — dataset loading and transformation
- **Scikit-learn** — preprocessing, model training and evaluation
- **Plotly** — interactive charts
- **CSS** — visual styling

### Machine-learning workflow
1. Load and validate the CSV dataset.
2. Separate input features from the salary target.
3. Encode categorical features and prepare numerical features.
4. Split records into training and test sets.
5. Train a Random Forest regression pipeline.
6. Evaluate the model using MAE, RMSE and R².
7. Use the trained pipeline to generate estimates.

### Important limitations
This application is a learning and portfolio demonstration. Predictions depend on the quality, coverage and representativeness of the supplied dataset. A dataset whose salary values have been artificially adjusted will not establish real-world salary levels. Do not use this application as the sole basis for compensation, recruitment or employment decisions.
""")
