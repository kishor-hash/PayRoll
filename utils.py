from pathlib import Path
import pandas as pd
import streamlit as st

from sklearn.compose import ColumnTransformer
from sklearn.ensemble import RandomForestRegressor
from sklearn.impute import SimpleImputer
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score
from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder

ROOT = Path(__file__).resolve().parent

# First checks the CSV in the project folder. If it is not there,
# it checks the user's current Downloads location.
DATA_CANDIDATES = [
    ROOT / "Salary_Data_2000_min12LPA.csv",
    Path(r"C:\Users\T.K kishor kumar\Downloads\Salary_Data_2000_min12LPA.csv"),
]

REQUIRED_COLUMNS = [
    "Age", "Gender", "Education Level",
    "Job Title", "Years of Experience", "Salary"
]

@st.cache_data
def load_data():
    data_path = next((path for path in DATA_CANDIDATES if path.exists()), None)

    if data_path is None:
        checked = "\n".join(str(path) for path in DATA_CANDIDATES)
        raise FileNotFoundError(
            "Salary dataset not found. Put Salary_Data_2000_min12LPA.csv "
            "inside the PayRole project folder, or update DATA_CANDIDATES in utils.py.\n\n"
            f"Locations checked:\n{checked}"
        )

    df = pd.read_csv(data_path)
    df.columns = df.columns.str.strip()

    missing_columns = [col for col in REQUIRED_COLUMNS if col not in df.columns]
    if missing_columns:
        raise ValueError(f"Dataset is missing required columns: {missing_columns}")

    for col in ["Age", "Years of Experience", "Salary"]:
        df[col] = pd.to_numeric(df[col], errors="coerce")

    df = df.dropna(subset=REQUIRED_COLUMNS).copy()
    df["Gender"] = df["Gender"].astype(str).str.strip()
    df["Education Level"] = df["Education Level"].astype(str).str.strip()
    df["Job Title"] = df["Job Title"].astype(str).str.strip()

    return df

@st.cache_resource
def train_model():
    df = load_data()

    features = ["Age", "Gender", "Education Level", "Job Title", "Years of Experience"]
    target = "Salary"

    X = df[features]
    y = df[target]

    numeric_features = ["Age", "Years of Experience"]
    categorical_features = ["Gender", "Education Level", "Job Title"]

    numeric_pipeline = Pipeline([
        ("imputer", SimpleImputer(strategy="median"))
    ])

    categorical_pipeline = Pipeline([
        ("imputer", SimpleImputer(strategy="most_frequent")),
        ("onehot", OneHotEncoder(handle_unknown="ignore"))
    ])

    preprocessor = ColumnTransformer([
        ("numeric", numeric_pipeline, numeric_features),
        ("categorical", categorical_pipeline, categorical_features)
    ])

    model = Pipeline([
        ("preprocessor", preprocessor),
        ("regressor", RandomForestRegressor(
            n_estimators=350,
            min_samples_leaf=2,
            random_state=42,
            n_jobs=-1
        ))
    ])

    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42
    )

    model.fit(X_train, y_train)
    predictions = model.predict(X_test)

    metrics = {
        "mae": mean_absolute_error(y_test, predictions),
        "rmse": mean_squared_error(y_test, predictions) ** 0.5,
        "r2": r2_score(y_test, predictions),
        "y_test": y_test.reset_index(drop=True),
        "predictions": pd.Series(predictions)
    }

    return model, metrics

def money(value, decimals=0):
    return f"₹{value:,.{decimals}f}"

def page_header(eyebrow, title, subtitle):
    st.markdown(f'<div class="eyebrow">{eyebrow}</div>', unsafe_allow_html=True)
    st.markdown(f'<div class="page-title">{title}</div>', unsafe_allow_html=True)
    st.markdown(f'<div class="page-subtitle">{subtitle}</div>', unsafe_allow_html=True)

def metric_card(label, value, note=""):
    st.markdown(
        f"""
        <div class="metric-card">
            <div class="metric-label">{label}</div>
            <div class="metric-value">{value}</div>
            <div class="metric-note">{note}</div>
        </div>
        """,
        unsafe_allow_html=True
    )
