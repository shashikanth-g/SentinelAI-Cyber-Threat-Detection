import streamlit as st
import random
from datetime import datetime
from utils.init_data import ensure_data, load_css
from components.sidebar import create_sidebar
from utils.live_engine import render_global_ticker

st.set_page_config(page_title="Warfare Simulator | SentinelAI", page_icon="⚔️", layout="wide")
load_css()
ensure_data()
create_sidebar()

@st.fragment(run_every="2s")
def render_warfare_simulator():
    render_global_ticker()
    
    # ── Ultimate Tactical Header ──
    st.markdown(f"""
    <div class='hero-banner' style='background: rgba(25, 5, 5, 0.4); border-color:rgba(255,23,68,0.3); box-shadow: inset 0 0 100px rgba(255,23,68,0.08)'>
        <div style='position:absolute; top:0; right:0; width:60%; height:100%; background: radial-gradient(circle at 70% 50%, var(--glow-red) 0%, transparent 75%); opacity:0.15; pointer-events:none'></div>
        <div style='flex:1.6; z-index:10; position:relative'>
            <div class='section-title' style='color:var(--neon-red); text-shadow: 0 0 12px var(--glow-red)'>WARFARE_SIMULATOR // TARGET_ACQUISITION</div>
            <h1 style='font-size:3.5rem; margin:0 0 15px; color:#fff; text-shadow: 0 0 30px var(--glow-red)'>MISSION CONTROL</h1>
            <p style='color:var(--text-secondary); margin-bottom:30px; font-size:1.1rem; max-width:650px; line-height:1.7'>
                Simulating advanced cyber warfare vectors to stress-test autonomous defense responses. 
                Neural mesh will propagate risk signals globally upon payload deployment.
            </p>
            <div style='display:flex; gap:20px'>
                <span class='status-pill' style='color:var(--neon-red); border-color:rgba(255,23,68,0.5)'>
                    <span class='dot-live' style='background:var(--neon-red); box-shadow:0 0 15px var(--neon-red)'></span> BATTLE_READY
                </span>
            </div>
        </div>
        
        <div style='flex:1; display:flex; justify-content:center; align-items:center; position:relative'>
            <div class='radar-bloom' style='background: radial-gradient(circle, var(--glow-red) 0%, transparent 75%)'></div>
            <div class='radar-container'>
                <div class='radar-base' style='border-color:rgba(255,23,68,0.3)'></div>
                <div class='radar-sweep' style='background: conic-gradient(from 0deg, transparent 60deg, var(--neon-red) 360deg); animation-duration:3s'></div>
                <div class='radar-ring radar-ring-1' style='border-color:rgba(255,23,68,0.2)'></div>
                <div class='radar-ring radar-ring-2' style='border-color:rgba(255,23,68,0.1)'></div>
                <div class='radar-core' style='background:#fff; box-shadow: 0 0 20px #fff, 0 0 40px var(--neon-red), 0 0 80px var(--neon-red)'></div>
            </div>
        </div>
    </div>
    """.replace('\n', ''), unsafe_allow_html=True)

    c1, c2 = st.columns([1, 2])
    
    with c1:
        st.markdown("<div class='section-title'>⚔️ DEPLOY_PAYLOAD</div>", unsafe_allow_html=True)
        st.markdown("<div class='panel-card' style='border-color:rgba(255,23,68,0.15)'>", unsafe_allow_html=True)
        with st.form("payload_form", border=False):
            st.text_input("Target Node ID", placeholder="EMP-XXXX", help="Specify node identifier")
            st.selectbox("Attack Vector", ["Ransomware", "Data Exfiltration", "Privilege Escalation", "DDoS Node", "Credential Stuffing"])
            st.slider("Intensity", 1, 10, 5)
            if st.form_submit_button("INJECT MALWARE", width="stretch"):
                st.toast("Payload injected. Propagating signals...", icon="🔥")
        st.markdown("</div>", unsafe_allow_html=True)
    
    with c2:
        st.markdown("<div class='section-title'>📡 REAL-TIME_TACTICAL_FEED</div>", unsafe_allow_html=True)
        st.markdown(f"""
        <div class='panel-card' style='height:300px; overflow-y:auto; padding:2rem'>
            <div class='forensic-log' style='border-left-color:var(--neon-red)'><span>[{datetime.now().strftime('%H:%M:%S')}]</span> [CRITICAL] Payload initialization sequence started.</div>
            <div class='forensic-log'><span>[{datetime.now().strftime('%H:%M:%S')}]</span> [TRACE] Bypassing firewall node 7... SUCCESS.</div>
            <div class='forensic-log'><span>[{datetime.now().strftime('%H:%M:%S')}]</span> [INFO] Neural mesh reacting to anomalous signature.</div>
            <div class='forensic-log' style='opacity:0.4'><span>[{datetime.now().strftime('%H:%M:%S')}]</span> [CORE] Establishing persistent tunnel...</div>
        </div>
        """.replace('\n', ''), unsafe_allow_html=True)

render_warfare_simulator()
