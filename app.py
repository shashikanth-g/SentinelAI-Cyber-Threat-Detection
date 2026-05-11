import streamlit as st

st.set_page_config(
    page_title="SentinelAI — Enterprise SOC",
    page_icon="🛡️",
    layout="wide",
    initial_sidebar_state="expanded",
)

from utils.init_data import ensure_data, load_css
from authentication.auth import check_password

load_css()

if not check_password():
    st.stop()

ensure_data()
st.switch_page("pages/1_dashboard.py")
