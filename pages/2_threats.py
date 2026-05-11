import streamlit as st
import random
from datetime import datetime
from utils.init_data import ensure_data, load_css
from components.sidebar import create_sidebar
from utils.live_engine import render_global_ticker

st.set_page_config(page_title="Intelligence Feed | SentinelAI", page_icon="🚨", layout="wide")
load_css()
ensure_data()
create_sidebar()

sev_colors = {"CRITICAL":"var(--neon-red)","HIGH":"var(--neon-orange)","MEDIUM":"var(--neon-amber)","LOW":"var(--neon-cyan)","SAFE":"var(--neon-green)"}

@st.fragment(run_every="2s")
def render_live_threats():
    render_global_ticker()
    
    activities = st.session_state.activities
    dept = st.session_state.get("selected_dept", "All")
    if dept != "All":
        activities = activities[activities["department"] == dept]

    # ── Master Header ──
    st.markdown("""
    <div style='margin-bottom:3rem'>
        <div class='section-title'>NEURAL_THREAT_STREAM // PRIORITY_INTELLIGENCE</div>
        <h1 style='font-size:3rem; margin:0; text-shadow: 0 0 30px var(--glow-cyan)'>LIVE INTELLIGENCE</h1>
    </div>
    """.replace('\n', ''), unsafe_allow_html=True)

    display = activities.head(25)
    for idx, (_, row) in enumerate(display.iterrows()):
        c = sev_colors.get(row["threat_level"], "var(--text-muted)")
        rel = f"{(datetime.now() - row['timestamp']).seconds}s ago"
        
        st.markdown(f"""
        <div class='threat-card' style='margin-bottom:1rem; border-left:4px solid {c}; padding:1.75rem; background: linear-gradient(90deg, rgba(255,255,255,0.01) 0%, transparent 100%)'>
            <div style='display:flex; justify-content:space-between; align-items:center'>
                <div style='display:flex; align-items:center; gap:25px; flex:1'>
                    <div class='avatar-ring' style='border-color:{c}55'>
                        <img src='https://ui-avatars.com/api/?name={row["employee_name"].replace(" ","+")}&background=0d0d12&color={c.replace("var(--","").replace(")","")}&size=44&bold=true' style='border-radius:50%' />
                    </div>
                    <div>
                        <div style='font-family:var(--font-mono); font-size:1.2rem; font-weight:800; color:#fff; text-shadow: 0 0 10px rgba(255,255,255,0.1)'>{row["threat_type"]}</div>
                        <div style='font-size:0.85rem; color:var(--text-secondary); margin-top:6px; line-height:1.5'>
                            <span style='color:var(--neon-cyan); font-weight:700'>NODE:</span> {row["employee_name"]} | 
                            <span style='color:var(--neon-cyan); font-weight:700'>LOC:</span> {row["location"]} | 
                            <span style='color:var(--neon-cyan); font-weight:700'>DEVICE:</span> {row["device"]}
                        </div>
                    </div>
                </div>
                <div style='text-align:right; min-width:140px'>
                    <div class='risk-hex' style='color:{c}'>{row["risk_score"]}%</div>
                    <div style='font-size:0.6rem; color:var(--text-muted); text-transform:uppercase; font-weight:700; letter-spacing:1.5px'>{rel}</div>
                </div>
            </div>
            {f"<div style='position:absolute; top:0; right:0; width:100%; height:100%; background:radial-gradient(circle at 100% 0%, {c}11 0%, transparent 50%); pointer-events:none'></div>" if row["threat_level"]=="CRITICAL" else ""}
        </div>
        """.replace('\n', ''), unsafe_allow_html=True)

render_live_threats()
