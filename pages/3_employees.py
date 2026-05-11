import streamlit as st
import pandas as pd
import random
from datetime import datetime
from utils.init_data import ensure_data, load_css
from components.sidebar import create_sidebar
from utils.live_engine import render_global_ticker

st.set_page_config(page_title="Identity Nodes | SentinelAI", page_icon="🛡️", layout="wide")
load_css()
ensure_data()
create_sidebar()

@st.fragment(run_every="3s")
def render_live_employees():
    render_global_ticker()
    
    # ── Master Data ──
    employees = st.session_state.employees
    
    # ── Ultimate Header ──
    st.markdown("""
    <div style='margin-bottom:2.5rem; position:relative'>
        <div class='section-title'>IDENTITY_DEFENSE_SYSTEM // MESH_NETWORK_NODES</div>
        <h1 style='font-size:3rem; margin:0; text-shadow: 0 0 30px var(--glow-cyan)'>IDENTITY NODES</h1>
    </div>
    """.replace('\n', ''), unsafe_allow_html=True)

    # ══════════════════════════════════════
    # FUNCTIONAL SEARCH & TACTICAL FILTERS
    # ══════════════════════════════════════
    c1, c2 = st.columns([3, 1])
    with c1:
        search_query = st.text_input("Search Nodes", placeholder="Search by Employee Name, ID, or Department...", key="emp_search_compact", label_visibility="collapsed")
    with c2:
        dept_opt = ["All"] + sorted(employees["department"].unique().tolist())
        sel_dept = st.selectbox("Department Filter", options=dept_opt)

    # ── Filtering Logic ──
    filtered_df = employees.copy()
    if search_query:
        q = search_query.lower()
        filtered_df = filtered_df[
            filtered_df["name"].str.lower().str.contains(q) |
            filtered_df["employee_id"].str.lower().str.contains(q) |
            filtered_df["department"].str.lower().str.contains(q)
        ]
    if sel_dept != "All":
        filtered_df = filtered_df[filtered_df["department"] == sel_dept]

    st.markdown("<div style='height:25px'></div>", unsafe_allow_html=True)

    # ══════════════════════════════════════
    # COMPACT RICH IDENTITY GRID
    # ══════════════════════════════════════
    cols = st.columns(3)
    for idx, (_, emp) in enumerate(filtered_df.iterrows()):
        col = cols[idx % 3]
        risk = emp["risk_score"]
        color = "var(--neon-red)" if risk > 70 else "var(--neon-orange)" if risk > 40 else "var(--neon-green)"
        glow = "var(--glow-red)" if risk > 70 else "rgba(255, 109, 0, 0.4)" if risk > 40 else "rgba(0, 230, 118, 0.4)"
        
        with col:
            st.markdown(f"""
            <div class='panel-card identity-node-hover' style='margin-bottom:1.5rem; padding:1.5rem; --accent-color:{color}; --glow-color:{glow}'>
                <div class='identity-scan-bar' style='background:{color}; opacity:0.3'></div>
                
                <!-- Header -->
                <div style='display:flex; align-items:center; gap:15px; margin-bottom:15px'>
                    <div class='avatar-ring' style='border-color:{color}55; width:55px; height:55px; border-radius:50%; border:2px solid; padding:3px'>
                        <img src='https://ui-avatars.com/api/?name={emp["name"].replace(" ","+")}&background=0d0d12&color={color.replace("var(--","").replace(")","")}&size=46&bold=true' style='border-radius:50%' />
                    </div>
                    <div style='flex:1'>
                        <div style='font-weight:800; color:#fff; font-size:1.1rem; line-height:1.2'>{emp["name"]}</div>
                        <div style='font-size:0.7rem; color:var(--text-secondary); font-family:var(--font-mono); opacity:0.6'>{emp["employee_id"]}</div>
                    </div>
                    <div style='text-align:right'>
                        <div style='font-family:var(--font-mono); font-size:1.4rem; font-weight:900; color:{color}'>{risk}%</div>
                        <div style='font-size:0.55rem; color:var(--text-muted); text-transform:uppercase'>RISK</div>
                    </div>
                </div>

                <!-- Trust Meter -->
                <div style='margin-bottom:15px'>
                    <div style='display:flex; justify-content:space-between; margin-bottom:5px'>
                        <span style='font-size:0.6rem; color:var(--text-muted); text-transform:uppercase'>Neural Trust</span>
                        <span style='font-size:0.6rem; color:{color}; font-weight:800'>{100-risk}%</span>
                    </div>
                    <div class='meter-bg' style='height:3px; background:rgba(255,255,255,0.05)'><div class='meter-fill' style='width:{100-risk}%; background:{color}; box-shadow: 0 0 8px {color}'></div></div>
                </div>

                <!-- COMPACT INTEL GRID -->
                <div style='display:grid; grid-template-columns:1fr 1fr; gap:10px; font-size:0.7rem; color:var(--text-secondary); border-top:1px solid rgba(255,255,255,0.05); padding-top:15px'>
                    <div>
                        <span style='color:var(--text-muted)'>DEPT:</span> {emp["department"]}
                    </div>
                    <div>
                        <span style='color:var(--text-muted)'>ROLE:</span> Senior Analyst
                    </div>
                    <div>
                        <span style='color:var(--text-muted)'>ACCESS:</span> Level_{random.randint(1,5)}
                    </div>
                    <div>
                        <span style='color:var(--text-muted)'>ACTIVE:</span> {datetime.now().strftime("%H:%M")}
                    </div>
                    <div>
                        <span style='color:var(--text-muted)'>DEVICE:</span> MacBook_Pro
                    </div>
                    <div>
                        <span style='color:var(--text-muted)'>LOC:</span> {random.choice(["RO", "UK", "UA", "US"])}
                    </div>
                    <div>
                        <span style='color:var(--text-muted)'>INCIDENTS:</span> {random.randint(0,5)}
                    </div>
                    <div>
                        <span style='color:var(--text-muted)'>CONF:</span> {random.randint(94,99)}%
                    </div>
                </div>

                <div style='margin-top:15px; display:flex; justify-content:space-between; align-items:center; border-top:1px solid rgba(255,255,255,0.05); padding-top:10px'>
                     <span style='font-size:0.6rem; color:var(--neon-cyan); font-weight:800; display:flex; align-items:center; gap:5px'>
                        <span class='dot-live' style='background:var(--neon-cyan); width:4px; height:4px'></span> AI_MONITORING
                    </span>
                    <span style='font-size:0.55rem; color:var(--text-muted); font-family:var(--font-mono)'>STATUS: ACTIVE</span>
                </div>
            </div>
            """.replace('\n', ''), unsafe_allow_html=True)

render_live_employees()
