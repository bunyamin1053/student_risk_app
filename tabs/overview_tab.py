import streamlit as st
import pandas as pd


def render_overview_tab(df: pd.DataFrame):
    """Show basic statistics and risk distribution."""
    st.subheader("Dataset summary")

    col1, col2, col3, col4 = st.columns(4)
    with col1:
        st.metric("Total students", len(df))
    with col2:
        st.metric("Low risk", int((df["Risk_Level"] == "Low").sum()))
    with col3:
        st.metric("Medium risk", int((df["Risk_Level"] == "Medium").sum()))
    with col4:
        st.metric("High risk", int((df["Risk_Level"] == "High").sum()))

    st.markdown("### Sample of the dataset")
    st.dataframe(df.head())

    st.markdown("### Risk level distribution")
    risk_counts = df["Risk_Level"].value_counts().reindex(["Low", "Medium", "High"])
    st.bar_chart(risk_counts)
