import streamlit as st
import pandas as pd

from .config import DATA_PATH, ACADEMIC_SCORE_COL, BEHAVIOR_COLS, STUDENT_NAME_COL


@st.cache_data
def load_raw_data() -> pd.DataFrame:
    """Load the CSV file and return the raw dataframe."""
    df = pd.read_csv(DATA_PATH)
    return df


def add_sum_of_tlr(df: pd.DataFrame) -> pd.DataFrame:
    """
    Compute Sum Of TLR = tardiness + chromebook_loan + restroom_usage.
    This column is created automatically and not entered manually by the user.
    """
    df = df.copy()
    required_cols = {"tardiness", "chromebook_loan", "restroom_usage"}
    if required_cols.issubset(df.columns):
        df["Sum Of TLR"] = (
            df["tardiness"].fillna(0)
            + df["chromebook_loan"].fillna(0)
            + df["restroom_usage"].fillna(0)
        )
    return df


def add_risk_columns(df: pd.DataFrame) -> pd.DataFrame:
    """
    Add a 3-level risk label (Low, Medium, High) based on the academic score column,
    and a numeric code for modeling.
    """
    df = df.copy()

    def assign_risk_level(score):
        if score < 3.1:
            return "High"
        elif score < 3.6:
            return "Medium"
        else:
            return "Low"

    df["Risk_Level"] = df[ACADEMIC_SCORE_COL].apply(assign_risk_level)

    risk_map = {"Low": 0, "Medium": 1, "High": 2}
    df["Risk_Level_Code"] = df["Risk_Level"].map(risk_map)
    return df


def get_student_column(df: pd.DataFrame) -> str:
    """
    Return the column name to use as 'student identifier'.
    Default is STUDENT_NAME_COL if it exists, otherwise the first column.
    """
    if STUDENT_NAME_COL in df.columns:
        return STUDENT_NAME_COL
    return df.columns[0]
