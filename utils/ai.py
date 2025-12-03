from typing import Optional

from .config import GEMINI_API_KEY
import google.generativeai as genai


def get_gemini_client():
    """
    Configure and return a Gemini client.
    Raises an error if the API key is missing.
    """
    if not GEMINI_API_KEY:
        raise RuntimeError(
            "GEMINI_API_KEY environment variable is not set. "
            "Please set it before running the app."
        )
    genai.configure(api_key=GEMINI_API_KEY)
    return genai.GenerativeModel("gemini-1.5-flash")


def generate_student_suggestion(row) -> str:
    """
    Use Gemini to generate a short suggestion text for a given student row.
    'row' is a pandas Series with risk level and behavior metrics.
    """
    model = get_gemini_client()

    prompt = f"""
You are an educational support assistant. 
You receive student behavior data and a risk level.
Based on this information, suggest practical, supportive interventions for school staff.

Student profile:
- Grade level: {int(row['Grade_Level'])}
- Risk level: {row['Risk_Level']}
- Tardiness (count): {int(row['tardiness'])}
- Device loans (count): {int(row['chromebook_loan'])}
- Restroom usage (count): {int(row['restroom_usage'])}
- Total behavior score (Sum Of TLR): {int(row['Sum Of TLR'])}

Write a short paragraph (5–7 sentences) with concrete, positive and non-punitive suggestions.
Keep the language professional but easy to understand for teachers.
    """

    response = model.generate_content(prompt)
    return response.text.strip()
