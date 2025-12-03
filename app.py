import streamlit as st

from utils.auth import require_login
from utils.data import load_raw_data, add_sum_of_tlr, add_risk_columns
from utils.modeling import train_behavior_model

from tabs.overview_tab import render_overview_tab
from tabs.behavior_tab import render_behavior_tab
from tabs.model_tab import render_model_tab
from tabs.ai_tab import render_ai_tab


def main():
    # Require admin login before accessing the dashboard
    require_login()

    # Load and enrich the data
    df = load_raw_data()
    df = add_sum_of_tlr(df)
    df = add_risk_columns(df)

    # Train the behavior-based model
    model, acc, report_df = train_behavior_model(df)

    # Colors for risk levels (for charts)
    risk_colors = {"Low": "tab:green", "Medium": "tab:orange", "High": "tab:red"}

    # Page header
    st.title("Student Behavior Risk Dashboard")
    st.write(
        "This application uses student behavior and grade-level information "
        "to estimate three-level academic risk labels."
    )

    # Tabs
    tab1, tab2, tab3, tab4 = st.tabs(
        ["Overview", "Behavior Analysis", "Model & Prediction", "AI Assistant"]
    )

    with tab1:
        render_overview_tab(df)

    with tab2:
        render_behavior_tab(df, risk_colors)

    with tab3:
        render_model_tab(df, model, acc, report_df)

    with tab4:
        render_ai_tab(df)


if __name__ == "__main__":
    main()
