"""
Shared initializer – every page calls ensure_data() at the top
so session_state is always populated regardless of which page
the user lands on first.
"""
import streamlit as st
from mock_data.generators import generate_employees, generate_activities, roll_up_employee_risk


def ensure_data():
    """Populate st.session_state with mock data if not already present."""
    if "initialized" not in st.session_state:
        employees = generate_employees(50)
        activities = generate_activities(employees, 300)
        employees = roll_up_employee_risk(employees, activities)

        st.session_state.employees = employees
        st.session_state.activities = activities
        st.session_state.initialized = True


def load_css():
    """Inject main.css into the page."""
    try:
        import pathlib, os
        css_path = pathlib.Path(__file__).resolve().parent.parent / "styles" / "main.css"
        st.markdown(f"<style>{css_path.read_text(encoding='utf-8')}</style>", unsafe_allow_html=True)
    except Exception as e:
        st.error(f"CSS Loading Error: {e}")
