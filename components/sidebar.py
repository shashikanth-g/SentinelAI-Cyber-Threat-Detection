import streamlit as st
import random
from datetime import datetime
from utils.live_engine import init_live_engine

def create_sidebar():
    """Master Cinematic v8.0 Sidebar with Hover Glow."""
    init_live_engine()
    
    with st.sidebar:
        # ── Holographic Branding ──
        st.markdown("""
        <div style='text-align:center; padding:3.5rem 0 2.5rem'>
            <div style='font-size:3.8rem; margin-bottom:12px; filter: drop-shadow(0 0 20px var(--glow-cyan))'>🛡️</div>
            <div style='font-family:var(--font-sans); font-size:1.8rem; font-weight:900; letter-spacing:-1.5px; color:#fff; text-shadow: 0 0 25px var(--glow-cyan)'>
                SENTINEL<span style='color:var(--neon-cyan)'>AI</span>
            </div>
            <div style='font-family:var(--font-mono); font-size:0.6rem; color:var(--text-secondary); letter-spacing:5px; margin-top:8px; opacity:0.7'>MASTER_SOC_CORE</div>
        </div>
        """.replace('\n', ''), unsafe_allow_html=True)

        # ── Navigation ──
        st.page_link("pages/1_dashboard.py", label="COMMAND CENTER", icon="📊")
        st.page_link("pages/2_threats.py", label="LIVE THREAT FEED", icon="📡")
        st.page_link("pages/3_employees.py", label="IDENTITY NODES", icon="🛡️")
        st.page_link("pages/4_investigation.py", label="FORENSIC SCAN", icon="🔍")
        st.page_link("pages/5_analytics.py", label="INTEL ANALYTICS", icon="📈")
        st.page_link("pages/6_attack_sim.py", label="WARFARE SIM", icon="⚔️")

        st.markdown("<div style='height:40px'></div>", unsafe_allow_html=True)

        # ── Global Status ──
        st.markdown("<div class='section-title' style='font-size:0.55rem; padding-left:10px'>Neural Mesh Status</div>", unsafe_allow_html=True)
        st.markdown("""
        <div class='panel-card' style='background:rgba(255,255,255,0.03); padding:1.5rem; border-color:var(--border-bright)'>
            <div style='display:flex; justify-content:space-between; margin-bottom:12px'>
                <span style='font-size:0.7rem; color:var(--text-secondary)'>CORE_SYNC</span>
                <span style='font-size:0.7rem; color:var(--neon-green); font-weight:800'>STABLE</span>
            </div>
            <div style='display:flex; justify-content:space-between'>
                <span style='font-size:0.7rem; color:var(--text-secondary)'>AI_CONFIDENCE</span>
                <span style='font-size:0.7rem; color:var(--neon-cyan); font-weight:800'>98.2%</span>
            </div>
        </div>
        """.replace('\n', ''), unsafe_allow_html=True)

        st.markdown("<div style='height:30px'></div>", unsafe_allow_html=True)
        
        # ── Engine Toggle ──
        st.session_state.live_engine_active = st.toggle("Engage Autonomous Core", value=st.session_state.get("live_engine_active", True))
        
        st.markdown("<div style='height:30px'></div>", unsafe_allow_html=True)
        
        if st.button("RESET CORE DATA", width="stretch"):
            for key in ["initialized", "employees", "activities"]:
                if key in st.session_state: del st.session_state[key]
            st.rerun()
