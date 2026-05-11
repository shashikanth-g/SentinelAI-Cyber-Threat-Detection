import streamlit as st
import pandas as pd
import random
from datetime import datetime

def init_live_engine():
    """Initialize session state for the autonomous live engine."""
    if "live_engine_active" not in st.session_state:
        st.session_state.live_engine_active = True
    if "ai_reasoning_log" not in st.session_state:
        st.session_state.ai_reasoning_log = []
    if "live_map_arcs" not in st.session_state:
        st.session_state.live_map_arcs = []

def run_live_tick():
    """Generate a single frame of live intelligence data."""
    if not st.session_state.get("live_engine_active", True):
        return

    # Add new reasoning log
    reasons = [
        "Analyzing lateral movement patterns across mesh node EMP-1284.",
        "Detected anomalous token usage signature from geo-location Bucharest.",
        "Cross-correlating identity node risk with global threat propagation.",
        "Neural defense mesh reacting to suspicious privilege escalation attempt.",
        "Establishing persistent forensic tunnel for deep packet inspection.",
        "Comparing behavioral baseline for user Martin James against current telemetry."
    ]
    if random.random() > 0.7:
        st.session_state.ai_reasoning_log.insert(0, random.choice(reasons))
        if len(st.session_state.ai_reasoning_log) > 50:
            st.session_state.ai_reasoning_log = st.session_state.ai_reasoning_log[:50]

    # Generate map arc
    if random.random() > 0.8:
        new_arc = {
            "start_lat": random.uniform(-60, 60), "start_lon": random.uniform(-180, 180),
            "end_lat": random.uniform(-60, 60), "end_lon": random.uniform(-180, 180),
            "color": random.choice(["#ff1744", "#00e5ff", "#ffab00"])
        }
        st.session_state.live_map_arcs.append(new_arc)
        if len(st.session_state.live_map_arcs) > 20:
            st.session_state.live_map_arcs.pop(0)

def render_global_ticker():
    """Restored Premium Holographic LIVE ALERT STREAM."""
    alerts = [
        ("CRITICAL", "ACTIVE BREACH ATTEMPT - NODE EMP-7234", "#ff1744"),
        ("HIGH", "ANOMALOUS LOGIN DETECTED - BUCHAREST, RO", "#ff6d00"),
        ("MEDIUM", "AI ANOMALY - LATERAL MOVEMENT DETECTED", "#ffab00"),
        ("LIVE", "NEURAL MESH SYNCHRONIZATION OPTIMAL", "#00e5ff"),
        ("WARNING", "TOKEN HIJACKING SIGNATURE IDENTIFIED", "#ff1744"),
        ("INFO", "IDENTITY NODE RE-VERIFICATION IN PROGRESS", "#00e5ff")
    ]
    
    ticker_content = ""
    # Duplicate for smooth infinite scroll
    for _ in range(2):
        for type, msg, color in alerts:
            ticker_content += f"""
            <div class='ticker-item'>
                <div class='alert-capsule' style='border-color:{color}44'>
                    <span class='alert-dot' style='color:{color}'></span>
                    <span style='color:{color}; font-size:0.65rem'>[{type}]</span>
                    <span style='margin-left:8px'>{msg}</span>
                </div>
                <span style='opacity:0.2; color:var(--neon-cyan)'> // </span>
            </div>
            """

    st.markdown(f"""
    <div class='ticker-container'>
        <div class='ticker-wrap'>
            {ticker_content}
        </div>
    </div>
    """.replace('\n', ''), unsafe_allow_html=True)
