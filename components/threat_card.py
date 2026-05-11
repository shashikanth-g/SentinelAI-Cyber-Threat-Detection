import streamlit as st
from utils.helpers import format_timestamp

def render_threat_item(threat):
    level = threat["threat_level"].lower()
    ts = format_timestamp(threat["timestamp"])
    
    html = f"""
    <div class='threat-item {level}'>
        <div style='display: flex; align-items: center; flex: 1;'>
            <div style='font-family: "Fira Code", monospace; font-size: 0.85rem; color: #8892A8; width: 80px;'>
                {ts}
            </div>
            <div style='width: 90px;'>
                <span class='badge badge-{level}'>{threat["threat_level"]}</span>
            </div>
            <div style='flex: 1; margin-left: 10px;'>
                <span style='font-weight: 600;'>{threat["employee_name"]}</span>
                <span style='color: #8892A8; margin: 0 8px;'>|</span>
                <span>{threat["action"]}</span>
            </div>
        </div>
        <div style='display: flex; align-items: center;'>
            <div style='font-weight: 700; color: #1A1F3A; margin-right: 15px;'>
                {threat["risk_score"]}%
            </div>
            <a href='?page=investigation&id={threat["id"]}' style='text-decoration: none; color: #0066FF; font-size: 0.9rem; font-weight: 500;'>
                Investigate →
            </a>
        </div>
    </div>
    """
    st.markdown(html, unsafe_allow_html=True)
