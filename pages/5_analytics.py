import streamlit as st
import plotly.graph_objects as go
import pandas as pd
import random
from utils.init_data import ensure_data, load_css
from components.sidebar import create_sidebar
from utils.live_engine import render_global_ticker

st.set_page_config(page_title="Intelligence Analytics | SentinelAI", page_icon="📈", layout="wide")
load_css()
ensure_data()
create_sidebar()

@st.fragment(run_every="5s")
def render_analytics():
    render_global_ticker()
    
    # ── Ultimate Header ──
    st.markdown("""
    <div style='margin-bottom:3rem'>
        <div class='section-title'>INTEL_ANALYTICS // HISTORICAL_RECONSTRUCTION</div>
        <h1 style='font-size:2.8rem; margin:0; text-shadow: 0 0 20px var(--glow-cyan)'>ANALYTICS COMMAND</h1>
    </div>
    """.replace('\n', ''), unsafe_allow_html=True)

    c1, c2 = st.columns(2)
    
    with c1:
        st.markdown("<div class='section-title'>📈 THREAT_RESONANCE_VOLUME [24H]</div>", unsafe_allow_html=True)
        st.markdown("<div class='panel-card' style='padding:2rem'>", unsafe_allow_html=True)
        df = pd.DataFrame({'hour': range(24), 'threats': [random.randint(10, 100) for _ in range(24)]})
        fig = go.Figure(go.Scatter(
            x=df['hour'], y=df['threats'], 
            fill='tozeroy', 
            line=dict(color='var(--neon-cyan)', width=3),
            fillcolor='rgba(0, 229, 255, 0.05)'
        ))
        fig.update_layout(
            paper_bgcolor='rgba(0,0,0,0)', plot_bgcolor='rgba(0,0,0,0)', 
            margin=dict(l=0,r=0,t=0,b=0), height=350,
            xaxis=dict(showgrid=False, color='var(--text-muted)'),
            yaxis=dict(showgrid=True, gridcolor='rgba(255,255,255,0.03)', color='var(--text-muted)')
        )
        st.plotly_chart(fig, width="stretch", config={'displayModeBar': False})
        st.markdown("</div>", unsafe_allow_html=True)

    with c2:
        st.markdown("<div class='section-title'>📊 SEVERITY_ENTROPY_MATRIX</div>", unsafe_allow_html=True)
        st.markdown("<div class='panel-card' style='padding:2rem'>", unsafe_allow_html=True)
        fig = go.Figure(go.Pie(
            labels=['Critical', 'High', 'Medium', 'Low'], 
            values=[10, 20, 40, 30], 
            hole=.75, 
            marker=dict(colors=['#ff1744', '#ff6d00', '#ffab00', '#00e5ff'], line=dict(color='var(--bg-deep)', width=4))
        ))
        fig.update_layout(
            paper_bgcolor='rgba(0,0,0,0)', showlegend=False, 
            margin=dict(l=0,r=0,t=0,b=0), height=350,
            annotations=[dict(text='SEVERITY', x=0.5, y=0.5, font_size=12, font_family='JetBrains Mono', font_color='var(--text-secondary)', showarrow=False)]
        )
        st.plotly_chart(fig, width="stretch", config={'displayModeBar': False})
        st.markdown("</div>", unsafe_allow_html=True)

render_analytics()
