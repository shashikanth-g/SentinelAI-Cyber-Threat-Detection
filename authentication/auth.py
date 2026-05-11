import streamlit as st
from authentication.credentials import USERS
import time

def check_password():
    """Returns `True` if the user had the correct password."""
    def password_entered():
        """Checks whether a password entered by the user is correct."""
        if (
            st.session_state["username"] in USERS
            and st.session_state["password"] == USERS[st.session_state["username"]]["password"]
        ):
            st.session_state["password_correct"] = True
            st.session_state["user_role"] = USERS[st.session_state["username"]]["role"]
            st.session_state["user_name"] = USERS[st.session_state["username"]]["name"]
            del st.session_state["password"]  # don't store password
        else:
            st.session_state["password_correct"] = False

    if "password_correct" not in st.session_state:
        st.session_state["password_correct"] = False

    if not st.session_state["password_correct"]:
        # Cyberpunk login page
        st.markdown("""
        <style>
            @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;600;700;800&family=JetBrains+Mono:wght@400;600&display=swap');
            [data-testid="stAppViewContainer"] {
                background: radial-gradient(ellipse at 50% 0%, rgba(0,229,255,0.05) 0%, #060608 60%) !important;
            }
        </style>
        <div style='text-align:center;padding:3rem 0 1rem'>
            <div style='font-size:3rem;margin-bottom:0.5rem'>🛡️</div>
            <div style='font-size:2.2rem;font-weight:800;
                 background:linear-gradient(90deg,#00e5ff,#00e676);
                 -webkit-background-clip:text;-webkit-text-fill-color:transparent;
                 letter-spacing:2px'>SENTINEL<span style='background:linear-gradient(90deg,#ff1744,#ff6d00);-webkit-background-clip:text;-webkit-text-fill-color:transparent'>AI</span></div>
            <div style='font-size:0.85rem;color:#555e70;letter-spacing:3px;
                 text-transform:uppercase;margin-top:6px'>Enterprise Security Operations Center</div>
            <div style='margin-top:1rem'>
                <span style='display:inline-flex;align-items:center;gap:6px;
                      padding:4px 14px;border-radius:20px;font-size:0.72rem;font-weight:600;
                      background:rgba(0,230,118,0.1);color:#00e676;
                      border:1px solid rgba(0,230,118,0.2);font-family:"JetBrains Mono",monospace'>
                    <span style='width:8px;height:8px;border-radius:50%;background:#00e676;
                          display:inline-block'></span>
                    SYSTEM ONLINE
                </span>
            </div>
        </div>
        """, unsafe_allow_html=True)

        col1, col2, col3 = st.columns([1.2, 1.6, 1.2])
        with col2:
            st.markdown("""
            <div style='background:rgba(14,14,20,0.75);backdrop-filter:blur(16px);
                        border:1px solid rgba(255,255,255,0.06);border-radius:12px;
                        padding:2rem;margin-top:1rem;
                        box-shadow:0 4px 24px rgba(0,0,0,0.5)'>
                <div style='font-size:0.72rem;color:#00e5ff;text-transform:uppercase;
                     letter-spacing:1.5px;margin-bottom:1rem;text-align:center'>Secure Authentication</div>
            </div>
            """, unsafe_allow_html=True)

            st.text_input("Email", key="username", placeholder="admin@sentinelai.com")
            st.text_input("Password", type="password", key="password", placeholder="Enter password")

            if st.button("🔐 SECURE LOGIN", width="stretch", on_click=password_entered):
                pass

            if "password_correct" in st.session_state and not st.session_state["password_correct"] and "username" in st.session_state and st.session_state["username"]:
                st.error("🚫 Authentication failed — invalid credentials")

            st.markdown("""
            <div style='margin-top:1.5rem;text-align:center;
                        font-size:0.75rem;color:#333;
                        font-family:"JetBrains Mono",monospace'>
                <div style='color:#555e70;margin-bottom:6px'>Demo Credentials</div>
                <div>Admin: admin@sentinelai.com / demo</div>
                <div>Analyst: analyst@sentinelai.com / demo</div>
            </div>
            """, unsafe_allow_html=True)

        return False
    else:
        return True

def logout():
    """Logs the user out."""
    for key in ["password_correct", "username", "user_role", "user_name",
                "initialized", "employees", "activities", "last_attack", "login_attempts"]:
        if key in st.session_state:
            del st.session_state[key]
    st.rerun()
