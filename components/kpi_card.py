import streamlit as st

def render_kpi_card(title, value, subtitle=None, trend=None, is_dark=False):
    card_class = "sentinel-card-dark" if is_dark else "sentinel-card"
    
    html = f"<div class='{card_class}'>"
    html += f"<div style='color: {'#8892A8' if is_dark else '#8892A8'}; font-size: 0.9rem; font-weight: 600; margin-bottom: 8px;'>{title.upper()}</div>"
    html += f"<div style='font-size: 2.5rem; font-weight: 700; margin-bottom: 4px;'>{value}</div>"
    
    if subtitle or trend:
        html += "<div style='display: flex; align-items: center; justify-content: space-between; font-size: 0.85rem;'>"
        if subtitle:
            html += f"<span style='color: {'#8892A8' if is_dark else '#8892A8'};'>{subtitle}</span>"
        if trend:
            trend_color = "#10B981" if trend.startswith("+") else "#DC2626"
            html += f"<span style='color: {trend_color}; font-weight: 600;'>{trend}</span>"
        html += "</div>"
        
    html += "</div>"
    
    st.markdown(html, unsafe_allow_html=True)
