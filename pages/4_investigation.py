import streamlit as st
import random
from datetime import datetime
from utils.init_data import ensure_data, load_css
from components.sidebar import create_sidebar
from utils.live_engine import render_global_ticker

st.set_page_config(page_title="Forensic Intelligence | SentinelAI", page_icon="🔍", layout="wide")
load_css()
ensure_data()
create_sidebar()

@st.fragment(run_every="5s")
def render_investigation():
    render_global_ticker()
    
    # ── Master Header ──
    st.markdown("""
    <div style='margin-bottom:3rem'>
        <div class='section-title'>FORENSIC_INTELLIGENCE // IDENTITY_RECONSTRUCTION</div>
        <h1 style='font-size:3rem; margin:0; text-shadow: 0 0 30px var(--glow-cyan)'>FORENSIC SCAN</h1>
    </div>
    """.replace('\n', ''), unsafe_allow_html=True)

    # ── Search Interface ──
    col_search, col_spacer = st.columns([2, 3])
    with col_search:
        target_name = st.text_input("Search Node ID / Name", placeholder="e.g. EMP-8234")
    
    # Autoload logic: Use search target or default to a high-risk sample
    if not target_name:
        target_name = "EMP-8234 [James Martin]"
    
    c1, c2 = st.columns([1.2, 2])
    
    with c1:
        st.markdown("<div class='section-title'>👤 IDENTITY_PROFILE</div>", unsafe_allow_html=True)
        st.markdown(f"""
        <div class='panel-card forensic-card'>
            <div class='identity-scan-bar'></div>
            <div style='display:flex; justify-content:center; margin-bottom:2rem'>
                <div class='avatar-ring' style='width:110px; height:110px; border-color:var(--neon-cyan); border-width:3px'>
                    <img src='https://ui-avatars.com/api/?name={target_name.replace(" ","+")}&background=0d0d12&color=00e5ff&size=96&bold=true' style='border-radius:50%' />
                </div>
            </div>
            
            <div style='font-size:0.65rem; color:var(--text-muted); text-transform:uppercase; letter-spacing:2px; margin-bottom:5px'>Node Identity</div>
            <div style='font-size:1.3rem; font-weight:800; color:#fff; margin-bottom:20px'>{target_name}</div>
            
            <div style='display:grid; grid-template-columns:1fr 1fr; gap:1.5rem; margin-bottom:20px'>
                <div>
                    <div style='font-size:0.6rem; color:var(--text-muted); text-transform:uppercase'>Department</div>
                    <div style='font-weight:700; font-size:0.85rem'>Neural SecOps</div>
                </div>
                <div>
                    <div style='font-size:0.6rem; color:var(--text-muted); text-transform:uppercase'>Access Level</div>
                    <div style='font-weight:700; font-size:0.85rem; color:var(--neon-cyan)'>LEVEL_5</div>
                </div>
            </div>
            
            <div style='margin-bottom:20px'>
                <div style='display:flex; justify-content:space-between; margin-bottom:8px'>
                    <span style='font-size:0.6rem; color:var(--text-muted); text-transform:uppercase'>Neural Trust Index</span>
                    <span style='font-size:0.8rem; font-weight:800; color:var(--neon-orange)'>68.4%</span>
                </div>
                <div class='meter-bg' style='height:4px'><div class='meter-fill' style='width:68%; background:var(--neon-orange)'></div></div>
            </div>

            <div style='border-top:1px solid rgba(255,255,255,0.05); padding-top:20px; font-size:0.75rem; color:var(--text-secondary); line-height:1.6'>
                <div style='margin-bottom:8px'>▶ <span style='color:var(--text-muted)'>Known Locations:</span> London, UK | Kiev, UA</div>
                <div style='margin-bottom:8px'>▶ <span style='color:var(--text-muted)'>Device Fingerprint:</span> MAC_OS_X_7.1</div>
                <div>▶ <span style='color:var(--text-muted)'>Work Baseline:</span> 09:00 - 18:00 GMT</div>
            </div>
        </div>
        """.replace('\n', ''), unsafe_allow_html=True)

    with c2:
        st.markdown("<div class='section-title'>🧠 THREAT_ANALYSIS_PANEL</div>", unsafe_allow_html=True)
        st.markdown(f"""
        <div class='panel-card forensic-card' style='height:560px'>
            <div style='font-family:var(--font-mono); font-size:0.7rem; color:var(--neon-red); margin-bottom:1.5rem'>CASE_REF: {random.randint(100000, 999999)} // ANOMALY_CONFIRMED</div>
            
            <div style='margin-bottom:2rem'>
                <div style='font-size:0.65rem; color:var(--text-muted); text-transform:uppercase; letter-spacing:2px; margin-bottom:10px'>Forensic Summary</div>
                <p style='font-size:0.95rem; color:var(--text-secondary); line-height:1.7'>
                    Automated forensic reconstruction suggests a <span style='color:var(--neon-red); font-weight:700'>session hijacking</span> event occurred 
                    between 02:14 and 02:45 GMT. Target node exhibitied lateral movement attempts targeting the global identity vault. 
                    Pattern mismatch score: <span style='color:var(--neon-red); font-weight:700'>92.4%</span>.
                </p>
            </div>

            <div style='display:grid; grid-template-columns:1fr 1fr; gap:2.5rem; margin-bottom:2rem'>
                <div>
                    <div style='font-size:0.6rem; color:var(--text-muted); text-transform:uppercase; margin-bottom:10px'>Anomaly Markers</div>
                    <div style='color:var(--neon-red); font-size:0.8rem; margin-bottom:5px'>● Impossible Travel (UA -> UK)</div>
                    <div style='color:var(--neon-orange); font-size:0.8rem'>● Midnight File Exfiltration</div>
                </div>
                <div>
                    <div style='font-size:0.6rem; color:var(--text-muted); text-transform:uppercase; margin-bottom:10px'>Recommendations</div>
                    <div style='color:var(--neon-cyan); font-size:0.8rem; margin-bottom:5px'>▶ Revoke Admin Tokens</div>
                    <div style='color:var(--neon-cyan); font-size:0.8rem'>▶ Trigger Multi-Factor Reset</div>
                </div>
            </div>

            <div style='border-top:1px solid rgba(255,255,255,0.05); padding-top:20px'>
                <div style='font-size:0.6rem; color:var(--text-muted); text-transform:uppercase; margin-bottom:15px'>File Intelligence Panel</div>
                <div style='display:grid; grid-template-columns:1fr 1fr; gap:20px'>
                    <div style='font-size:0.75rem; color:var(--text-secondary); line-height:1.6'>
                        <span style='color:var(--neon-red)'>Sensitive Files:</span><br>
                        - employee_records.db<br>
                        - finance_backup.zip<br>
                        - payroll_master.csv
                    </div>
                    <div style='font-size:0.75rem; color:var(--text-secondary); line-height:1.6'>
                        <span style='color:var(--neon-cyan)'>Data Movement:</span><br>
                        - Downloaded: 1759 MB<br>
                        - Uploaded: 4.2 MB<br>
                        - Exfil Prob: 97%
                    </div>
                </div>
            </div>
        </div>
        """.replace('\n', ''), unsafe_allow_html=True)

    st.markdown("<div style='height:30px'></div>", unsafe_allow_html=True)
    st.markdown("<div class='section-title'>📡 LIVE_FORENSIC_TERMINAL_FEED</div>", unsafe_allow_html=True)
    
    logs = [
        "[AI_CORE] Reconstructing employee activity baseline...",
        "[INFO] Comparing neural telemetry against historical sync...",
        "[ALERT] Midnight access anomaly detected for node EMP-8234.",
        "[DATA] Sensitive HR database interaction confirmed (READ_ONLY).",
        "[CRITICAL] Large data exfiltration signature confirmed (1759MB).",
        "[INFO] Cross-correlating Kiev IP with known breach datasets...",
        "[SYSTEM] Isolating identity node for forensic reconstruction."
    ]
    
    log_html = "<div class='panel-card' style='height:300px; overflow-y:auto; padding:2rem'>"
    for log in logs:
        log_html += f"<div class='intel-log'><span>[{datetime.now().strftime('%H:%M:%S')}]</span> {log}</div>"
    log_html += "</div>"
    st.markdown(log_html, unsafe_allow_html=True)

render_investigation()
