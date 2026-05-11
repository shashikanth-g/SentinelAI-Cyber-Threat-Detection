import streamlit as st
import plotly.graph_objects as go
import random
from datetime import datetime
from utils.init_data import ensure_data, load_css
from components.sidebar import create_sidebar
from utils.live_engine import run_live_tick, render_global_ticker

st.set_page_config(page_title="Command Center | SentinelAI", page_icon="🛡️", layout="wide")
load_css()
ensure_data()
create_sidebar()

@st.fragment(run_every="2s")
def render_live_dashboard():
    run_live_tick()
    
    # ── Data Core ──
    activities = st.session_state.activities
    employees = st.session_state.employees
    dept = st.session_state.get("selected_dept", "All")
    if dept != "All":
        activities = activities[activities["department"] == dept]
        
    render_global_ticker()

    # ── Cinematic Particles Layer ──
    particles = "".join([
        f"<div class='floating-dot' style='top:{random.randint(5,95)}%; left:{random.randint(5,95)}%; background:{random.choice(['var(--neon-cyan)', 'var(--neon-red)', 'var(--neon-amber)'])}; animation-delay:{random.uniform(0,8)}s'></div>"
        for _ in range(15)
    ])

    # ══════════════════════════════════════
    # MASTER CINEMATIC HERO
    # ══════════════════════════════════════
    st.markdown(f"""
    <div class='hero-banner'>
        {particles}
        <div style='flex:1.6; z-index:10; position:relative'>
            <div class='section-title'>NEURAL_COMMAND_SYNC // {datetime.now().strftime("%H:%M:%S")}</div>
            <h1 style='font-size:3.8rem; margin:0 0 15px; color:#fff; text-shadow: 0 0 30px var(--glow-cyan)'>GLOBAL COMMAND</h1>
            <p style='color:var(--text-secondary); margin-bottom:30px; font-size:1.1rem; max-width:650px; line-height:1.7'>
                Synchronizing <span style='color:var(--neon-cyan); font-weight:800'>{len(employees)}</span> autonomous identity nodes across 
                <span style='color:var(--neon-cyan); font-weight:800'>{len(activities)}</span> intelligence channels. 
                Defense mesh status: <span style='color:var(--neon-green); font-weight:800; text-shadow:0 0 10px var(--neon-green)'>OPTIMIZED</span>.
            </p>
            <div style='display:flex; gap:20px'>
                <span class='status-pill'><span class='dot-live' style='background:var(--neon-green)'></span> SYSTEM_ALIVE</span>
                <span class='status-pill' style='color:var(--neon-red); border-color:rgba(255,23,68,0.5)'>🚨 {len(activities[activities['threat_level']=='CRITICAL'])} CRITICAL_BREACHES</span>
            </div>
        </div>
        
        <div style='flex:1; display:flex; justify-content:center; align-items:center; position:relative'>
            <div class='radar-bloom'></div>
            <div class='radar-container'>
                <div class='radar-base'></div>
                <div class='radar-sweep'></div>
                <div class='radar-ring radar-ring-1'></div>
                <div class='radar-ring radar-ring-2'></div>
                <div class='radar-core'></div>
            </div>
        </div>
    </div>
    """.replace('\n', ''), unsafe_allow_html=True)

    # ══════════════════════════════════════
    # KPI GRID [Holographic Restoration]
    # ══════════════════════════════════════
    critical = len(activities[activities["threat_level"]=="CRITICAL"])
    high = len(activities[activities["threat_level"]=="HIGH"])
    sec_score = max(5, min(100, 100 - critical*5 - high*2))

    st.markdown(f"""
    <div class='kpi-grid'>
        <div class='kpi-widget' style='--accent-color:var(--neon-cyan)'>
            <div class='kpi-label'>Total Events</div>
            <div class='kpi-value'>{len(activities)}</div>
            <div style='font-size:0.65rem; color:var(--text-muted); font-family:var(--font-mono)'>▶ SYNC_ACTIVE</div>
        </div>
        <div class='kpi-widget' style='--accent-color:var(--neon-red)'>
            <div class='kpi-label'>Active Threats</div>
            <div class='kpi-value' style='color:var(--neon-red)'>{critical + high}</div>
            <div style='font-size:0.65rem; color:var(--text-muted); font-family:var(--font-mono)'>▶ PRIORITY_ALERT</div>
        </div>
        <div class='kpi-widget' style='--accent-color:var(--neon-green)'>
            <div class='kpi-label'>Defense Posture</div>
            <div class='kpi-value'>{sec_score}%</div>
            <div style='font-size:0.65rem; color:var(--text-muted); font-family:var(--font-mono)'>▶ POSTURE_STABLE</div>
        </div>
        <div class='kpi-widget' style='--accent-color:var(--neon-orange)'>
            <div class='kpi-label'>Identity Trust</div>
            <div class='kpi-value'>{random.randint(94,98)}%</div>
            <div style='font-size:0.65rem; color:var(--text-muted); font-family:var(--font-mono)'>▶ MESH_VERIFIED</div>
        </div>
    </div>
    """.replace('\n', ''), unsafe_allow_html=True)

    # ══════════════════════════════════════
    # INTELLIGENCE WORKSPACE (TABS)
    # ══════════════════════════════════════
    tab_map, tab_feed, tab_ai = st.tabs(["🌍 GLOBAL WARFARE MAP", "📡 NEURAL THREAT STREAM", "🤖 AI REASONING ENGINE"])
    
    with tab_map:
        arcs = st.session_state.get("live_map_arcs", [])
        fig = go.Figure()
        fig.update_geos(
            projection_type="orthographic", showland=True, landcolor="#0a0a16",
            showocean=True, oceancolor="#010103", showcountries=True, countrycolor="rgba(255,255,255,0.1)",
            coastlinecolor="rgba(0,229,255,0.3)", bgcolor="rgba(0,0,0,0)"
        )
        for i, arc in enumerate(arcs[-15:]):
            opac = (i+1)/15
            fig.add_trace(go.Scattergeo(
                lat=[arc["start_lat"], arc["end_lat"]], lon=[arc["start_lon"], arc["end_lon"]],
                mode="lines", line=dict(width=2.5, color=arc["color"]), opacity=opac * 0.7,
                hoverinfo="text", text=f"THREAT DETECTED<br>Source: {arc.get('start_lat',0)}, {arc.get('start_lon',0)}<br>Severity: HIGH"
            ))
            fig.add_trace(go.Scattergeo(
                lat=[arc["start_lat"]], lon=[arc["start_lon"]],
                mode="markers", marker=dict(size=8, color=arc["color"], symbol="circle", line=dict(width=1, color="#fff")), opacity=opac
            ))
        fig.update_layout(paper_bgcolor="rgba(0,0,0,0)", margin=dict(l=0, r=0, t=0, b=0), height=550, showlegend=False)
        st.markdown("<div class='panel-card' style='padding:0; position:relative; overflow:hidden'>", unsafe_allow_html=True)
        st.plotly_chart(fig, width="stretch", config={'displayModeBar': False})
        st.markdown("</div>", unsafe_allow_html=True)

    with tab_feed:
        st.markdown("<div style='height:20px'></div>", unsafe_allow_html=True)
        for _, row in activities.head(12).iterrows():
            c = "var(--neon-red)" if row["threat_level"]=="CRITICAL" else "var(--neon-cyan)"
            st.markdown(f"""
            <div class='panel-card' style='margin-bottom:0.85rem; border-left:5px solid {c}; padding:1.5rem'>
                <div style='display:flex; justify-content:space-between; align-items:center'>
                    <div style='display:flex; align-items:center; gap:20px'>
                        <div class='avatar-ring' style='border-color:{c}55'>
                            <img src='https://ui-avatars.com/api/?name={row["employee_name"].replace(" ","+")}&background=0d0d12&color={c.replace("var(--","").replace(")","")}&size=44&bold=true' style='border-radius:50%' />
                        </div>
                        <div>
                            <div style='font-family:var(--font-mono); font-size:1.15rem; font-weight:800; color:#fff'>{row["threat_type"]}</div>
                            <div style='font-size:0.8rem; color:var(--text-secondary); margin-top:5px'>NODE: {row["employee_name"]} | LOC: {row["location"]}</div>
                        </div>
                    </div>
                    <div style='text-align:right'>
                        <div style='font-family:var(--font-mono); font-size:1.8rem; font-weight:900; color:{c}; text-shadow:0 0 15px {c}'>{row["risk_score"]}%</div>
                        <div style='font-size:0.6rem; color:var(--text-muted); text-transform:uppercase'>{row["timestamp"].strftime("%H:%M:%S")}</div>
                    </div>
                </div>
            </div>
            """.replace('\n', ''), unsafe_allow_html=True)

    with tab_ai:
        st.markdown("<div style='height:20px'></div>", unsafe_allow_html=True)
        logs = st.session_state.get("ai_reasoning_log", [])
        log_html = "<div class='panel-card' style='height:450px; overflow-y:auto; padding:2rem'>"
        for log in logs[:20]:
            log_html += f"<div class='intel-log'><span>[{datetime.now().strftime('%H:%M:%S')}]</span> {log}</div>"
        log_html += "</div>"
        st.markdown(log_html, unsafe_allow_html=True)

render_live_dashboard()
