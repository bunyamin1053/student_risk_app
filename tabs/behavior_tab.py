import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Use absolute imports instead of relative imports
from utils.config import ACADEMIC_SCORE_COL, BEHAVIOR_COLS
from utils.data import get_student_column


def render_behavior_tab(df: pd.DataFrame, risk_colors: dict):
    """Show student-level comparison and behavior correlations."""
    st.subheader("Behavior analysis and student-level view")

    # ----- 2.1 Student selection & summary -----
    st.markdown("#### Select a student")

    student_col = get_student_column(df)
    selected_student = st.selectbox(
        "Student", sorted(df[student_col].unique())
    )

    student_row = df[df[student_col] == selected_student].iloc[0]
    grade_level = student_row["Grade_Level"]
    grade_group = df[df["Grade_Level"] == grade_level]

    c1, c2, c3, c4 = st.columns(4)
    with c1:
        st.metric("Grade level", int(grade_level))
    with c2:
        st.metric("Risk level", student_row["Risk_Level"])
    with c3:
        st.metric("Total behavior score", int(student_row["Sum Of TLR"]))
    with c4:
        st.metric("GPA)", round(float(student_row["u_gpa"]), 2))

    st.markdown("##### Student vs. grade-level average (behavior metrics)")

    comp_df = pd.DataFrame({
        "Student": [
            student_row["tardiness"],
            student_row["chromebook_loan"],
            student_row["restroom_usage"],
            student_row["Sum Of TLR"],
        ],
        "Grade average": [
            grade_group["tardiness"].mean(),
            grade_group["chromebook_loan"].mean(),
            grade_group["restroom_usage"].mean(),
            grade_group["Sum Of TLR"].mean(),
        ],
    }, index=["tardiness", "chromebook_loan", "restroom_usage", "Sum Of TLR"])

    st.bar_chart(comp_df)

    st.markdown("---")

    # ----- 2.2 Correlation heatmap -----
    st.markdown("#### Correlation between academic performance and behavior metrics")

    corr_df = df[[ACADEMIC_SCORE_COL] + BEHAVIOR_COLS].copy()
    corr_df = corr_df.rename(columns={ACADEMIC_SCORE_COL: "Academic_Score"})

    corr = corr_df.corr()

    fig, ax = plt.subplots(figsize=(6, 4))
    sns.heatmap(corr, annot=True, fmt=".2f", cmap="coolwarm", ax=ax)
    ax.set_title("Correlation heatmap")
    st.pyplot(fig)

    st.markdown("---")

    # ----- 2.3 Risk distribution by grade level -----
    st.markdown("#### Risk distribution by grade level")

    risk_by_grade = (
        df.groupby(["Grade_Level", "Risk_Level"])
        .size()
        .unstack(fill_value=0)
        .reindex(columns=["Low", "Medium", "High"])
        .sort_index()
    )

    st.bar_chart(risk_by_grade)
