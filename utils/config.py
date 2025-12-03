import os

# Admin credentials for simple login
ADMIN_USERNAME = "bunyamin"
ADMIN_PASSWORD = "bunyamin123"  # change this if you like

# Data file path
DATA_PATH = "StudentData.csv"

# Column names in the dataset
ACADEMIC_SCORE_COL = "u_gpa"       # column that stores academic performance score
STUDENT_NAME_COL = "StudentName"   # fallback handled if this is missing

# Behavior feature names
BEHAVIOR_COLS = [
    "tardiness",
    "chromebook_loan",
    "restroom_usage",
    "Sum Of TLR",   # will be computed automatically
]

# Environment variable for Google Gemini API
GEMINI_API_KEY = os.environ.get("GEMINI_API_KEY")
