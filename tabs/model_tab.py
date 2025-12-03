import streamlit as st
import pandas as pd

from utils.config import BEHAVIOR_COLS



def render_model_tab(df: pd.DataFrame, model, acc: float, report_df: pd.DataFrame):
    """Show model metrics and allow the user to try new student inputs."""
    st.subheader("Behavior-based risk model (Logistic Regression)")

    col_a, col_b = st.columns([1, 2])
    with col_a:
        st.metric("Test accuracy", f"{acc:.2%}")
    

    st.markdown("---")
    st.subheader("Try a new student")

    c1, c2, c3 = st.columns(3)

    with c1:
        grade = st.selectbox("Grade level", sorted(df["Grade_Level"].unique()))
        tardiness = st.number_input("Tardiness (count)", min_value=0, step=1)
    with c2:
        chromebook_loan = st.number_input("Device loans (count)", min_value=0, step=1)
        restroom_usage = st.number_input("Restroom usage (count)", min_value=0, step=1)
    with c3:
        # Sum Of TLR is calculated automatically
        st.write("Sum Of TLR is calculated automatically from the inputs above.")
        sum_tlr_display = tardiness + chromebook_loan + restroom_usage
        st.metric("Calculated Sum Of TLR", sum_tlr_display)

    if st.button("Predict risk level"):
        sum_tlr = tardiness + chromebook_loan + restroom_usage

        new_data = pd.DataFrame([{
            "Grade_Level": grade,
            "tardiness": tardiness,
            "chromebook_loan": chromebook_loan,
            "restroom_usage": restroom_usage,
            "Sum Of TLR": sum_tlr,
        }])

        pred_code = model.predict(new_data)[0]
        inv_map = {0: "Low", 1: "Medium", 2: "High"}
        pred_label = inv_map[pred_code]

        if pred_label == "High":
            st.error(f"Predicted risk level: **{pred_label}**")
        elif pred_label == "Medium":
            st.warning(f"Predicted risk level: **{pred_label}**")
        else:
            st.success(f"Predicted risk level: **{pred_label}**")
