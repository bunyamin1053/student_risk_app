import streamlit as st
from .config import ADMIN_USERNAME, ADMIN_PASSWORD


def require_login():
    """Simple admin login screen. Stops the app if not authenticated."""
    if "authenticated" not in st.session_state:
        st.session_state.authenticated = False

    if not st.session_state.authenticated:
        st.title("Admin Login")

        username = st.text_input("Username")
        password = st.text_input("Password", type="password")

        if st.button("Login"):
            if username == ADMIN_USERNAME and password == ADMIN_PASSWORD:
                st.session_state.authenticated = True
                st.success("Login successful. You can access the dashboard now.")
            else:
                st.error("Invalid username or password.")

        # Stop rendering the rest of the app until the user logs in
        st.stop()
