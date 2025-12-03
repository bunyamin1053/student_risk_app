import streamlit as st
import pandas as pd

from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import Pipeline
from sklearn.metrics import classification_report, accuracy_score

from .config import BEHAVIOR_COLS


@st.cache_data
def train_behavior_model(df: pd.DataFrame):
    """
    Train a behavior-based Logistic Regression model.
    Features: Grade_Level + behavior columns (Sum Of TLR is already in df).
    """
    feature_cols = ["Grade_Level"] + BEHAVIOR_COLS
    X = df[feature_cols].copy()
    y = df["Risk_Level_Code"]

    X_train, X_test, y_train, y_test = train_test_split(
        X,
        y,
        test_size=0.35,
        random_state=42,
        stratify=y,
    )

    model = Pipeline(steps=[
        ("scaler", StandardScaler()),
        ("model", LogisticRegression(max_iter=1000))
    ])

    model.fit(X_train, y_train)
    y_pred = model.predict(X_test)

    acc = accuracy_score(y_test, y_pred)
    report_dict = classification_report(
        y_test,
        y_pred,
        target_names=["Low", "Medium", "High"],
        output_dict=True
    )
    report_df = pd.DataFrame(report_dict).T

    return model, acc, report_df
