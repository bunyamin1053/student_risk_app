import os
import streamlit as st
import pandas as pd
import google.generativeai as genai

from utils.config import GEMINI_API_KEY
from utils.data import get_student_column


def generate_ai_suggestion(row: pd.Series) -> str:
    """
    Call Google Gemini and return a short suggestion text for a single student.

    The function:
    - Reads the API key from environment/config
    - Uses a text-capable Gemini model
    - Builds a prompt from the student's behavior data
    - Returns a short, supportive suggestion for school staff
    """

    # 1) Read API key (from config or environment)
    api_key = GEMINI_API_KEY or os.environ.get("GEMINI_API_KEY")
    if not api_key:
        return "AI API key is missing. Please set GEMINI_API_KEY."

    try:
        # 2) Configure Gemini client
        genai.configure(api_key=api_key)

        # 3) Use a model that we know exists and supports generateContent
        #    (based on your list_models() output)
        model = genai.GenerativeModel("models/gemini-flash-latest")

        # 4) Build the prompt using student's behavior data
        prompt = f"""
You are an educational support assistant. 
Based on the following student behavior summary, suggest practical, supportive actions for school staff.

Student profile:
- Grade level: {int(row['Grade_Level'])}
- Risk level: {row['Risk_Level']}
- Tardiness (count): {int(row['tardiness'])}
- Device loans (count): {int(row['chromebook_loan'])}
- Restroom usage (count): {int(row['restroom_usage'])}
- Total behavior score (Sum Of TLR): {int(row['Sum Of TLR'])}

Write a short paragraph (5–7 sentences) in clear English.
Suggestions should be positive, non-punitive and focused on support.
        """

        # 5) Call the model
        response = model.generate_content(prompt)

        # 6) Return the text content (trimmed)
        return (response.text or "").strip()

    except Exception as e:
        # If anything goes wrong, return the error as text
        return f"AI error: {e}"


def render_ai_tab(df: pd.DataFrame):
    """
    Streamlit tab for AI-based suggestions using Google Gemini.

    - Lets the admin select a student
    - Shows a summary of the student's behavior and risk level
    - Calls generate_ai_suggestion() when the button is pressed
    """

    st.subheader("AI assistant")

    st.write(
        "This tab uses an external AI model to generate a short, supportive suggestion "
        "for school staff based on an individual student's behavior data and risk level."
    )

    # Detect which column is the student identifier (e.g., 'StudentName')
    student_col = get_student_column(df)

    # Student selection dropdown
    students = sorted(df[student_col].dropna().unique().tolist())
    selected_student = st.selectbox(
        "Select a student for AI-generated suggestion:",
        students,
    )

    # Get the row for the selected student
    row = df[df[student_col] == selected_student].iloc[0]

    st.markdown(f"### Selected student: **{selected_student}**")

    # Show a brief behavior summary before calling AI
    st.markdown("**Behavior summary:**")
    st.markdown(
        f"""
- Grade level: `{int(row['Grade_Level'])}`
- Risk level: `{row['Risk_Level']}`
- Tardiness: `{int(row['tardiness'])}`
- Device loans: `{int(row['chromebook_loan'])}`
- Restroom usage: `{int(row['restroom_usage'])}`
- Sum Of TLR: `{int(row['Sum Of TLR'])}`
- GPA: `{round(float(row['u_gpa']), 2)}`
        """
    )

    # Button to trigger AI suggestion
    if st.button("Generate AI suggestion"):
        suggestion = generate_ai_suggestion(row)
        st.markdown("### AI suggestion:")
        st.write(suggestion)
