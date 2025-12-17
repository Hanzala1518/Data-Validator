"""
🏥 DASHBOARD - Vital Core Command Center
Futuristic healthcare metrics visualization
"""
import streamlit as st
import os
import sys
import time

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))

st.set_page_config(
    page_title="Dashboard - Provider Validation",
    page_icon="💎",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Import custom healthcare styles
from frontend.utils.custom_styles import (
    get_healthcare_styles,
    get_animated_background,
    get_vital_core_animation,
    get_heartbeat_progress,
    get_metric_card
)
from frontend.utils.api_client import get_api_client
from frontend.components.metrics_dashboard import (
    render_metrics_cards,
    render_status_pie_chart,
    render_progress_bar
)
from frontend.components.provider_card import render_provider_summary
from frontend.utils.formatters import format_status

# Inject stunning healthcare styles
st.markdown(get_healthcare_styles(), unsafe_allow_html=True)
st.markdown(get_animated_background(), unsafe_allow_html=True)

if 'api_client' not in st.session_state:
    st.session_state.api_client = get_api_client()

# ========================================
# 🎯 HEADER - Vital Core Title
# ========================================
st.markdown("""
<div style="text-align: center; margin-bottom: 2rem;">
    <h1 style="
        font-size: 3rem;
        background: linear-gradient(135deg, #00D4FF, #00FF88, #00D4FF);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        animation: shimmer 3s ease-in-out infinite;
        margin-bottom: 0.5rem;
    ">💎 Vital Core Command Center</h1>
    <p style="color: rgba(255,255,255,0.7); font-size: 1.1rem;">
        Real-time validation monitoring & analytics
    </p>
</div>

<style>
@keyframes shimmer {
    0%, 100% { filter: brightness(1); }
    50% { filter: brightness(1.2); }
}
</style>
""", unsafe_allow_html=True)

# Decorative line
st.markdown("""
<div style="
    height: 2px;
    background: linear-gradient(90deg, transparent, #00D4FF, #00FF88, #00D4FF, transparent);
    margin: 1rem 0 2rem 0;
"></div>
""", unsafe_allow_html=True)

job_id = st.session_state.get('job_id')

if not job_id:
    st.markdown("""
    <div style="
        text-align: center;
        padding: 3rem;
        background: linear-gradient(135deg, rgba(255, 179, 71, 0.1), rgba(255, 140, 0, 0.05));
        border: 1px solid rgba(255, 179, 71, 0.3);
        border-radius: 20px;
    ">
        <div style="font-size: 4rem; margin-bottom: 1rem;">🔮</div>
        <h2 style="color: #FFB347; margin-bottom: 0.5rem;">No Active Mission</h2>
        <p style="color: rgba(255,255,255,0.7);">Initialize a validation job to activate the command center</p>
    </div>
    """, unsafe_allow_html=True)
    
    if st.button("🚀 Go to Upload", type="primary", use_container_width=True):
        st.switch_page("pages/1_Upload.py")
    st.stop()

# Auto-refresh toggle with healthcare styling
col_refresh, col_spacer = st.columns([1, 3])
with col_refresh:
    auto_refresh = st.toggle("🔄 Auto-refresh", value=False)

try:
    status_data = st.session_state.api_client.get_job_status(job_id)
    
    if 'error' in status_data:
        st.error(f"❌ Failed to get job status: {status_data['error']}")
        st.stop()
    
    progress = status_data.get('progress', {})
    metrics = status_data.get('metrics', {})
    
    # ========================================
    # 🌟 VITAL CORE ORB - Central Status Display
    # ========================================
    st.markdown(get_vital_core_animation(), unsafe_allow_html=True)
    
    total = progress.get('total', 0)
    processed = progress.get('processed', 0)
    percentage = int((processed / total * 100)) if total > 0 else 0
    status = status_data.get('status', 'unknown')
    
    # Determine orb color based on status
    orb_color = "#00D4FF"  # Default blue
    if status == 'completed':
        orb_color = "#00FF88"
    elif status == 'failed':
        orb_color = "#FF6B6B"
    elif status == 'processing':
        orb_color = "#00D4FF"
    
    st.markdown(f"""
    <div class="vital-core-container">
        <div class="vital-orb" style="background: radial-gradient(circle at 30% 30%, {orb_color}, transparent);">
            <div class="vital-pulse"></div>
            <div class="orb-content">
                <div class="orb-percentage">{percentage}%</div>
                <div class="orb-label">{status.upper()}</div>
            </div>
        </div>
        <div class="orbital-ring"></div>
    </div>
    """, unsafe_allow_html=True)
    
    # Job Info Banner
    st.markdown(f"""
    <div style="
        text-align: center;
        margin: 1rem 0 2rem 0;
        padding: 1rem 2rem;
        background: rgba(255,255,255,0.05);
        border-radius: 50px;
        display: inline-block;
        width: 100%;
    ">
        <span style="color: rgba(255,255,255,0.6);">Mission:</span>
        <span style="color: #00D4FF; font-weight: 600; margin: 0 1rem;">{status_data.get('job_name', 'Unknown')}</span>
        <span style="color: rgba(255,255,255,0.4);">|</span>
        <span style="color: rgba(255,255,255,0.6); margin-left: 1rem;">ID:</span>
        <span style="color: #00FF88; font-family: monospace;">{job_id[:12]}...</span>
    </div>
    """, unsafe_allow_html=True)
    
    # ========================================
    # 📊 HEARTBEAT PROGRESS BAR
    # ========================================
    st.markdown(get_heartbeat_progress(), unsafe_allow_html=True)
    st.markdown(f"""
    <div class="heartbeat-container">
        <div class="heartbeat-bar" style="width: {percentage}%;"></div>
        <div class="heartbeat-pulse"></div>
    </div>
    <div style="display: flex; justify-content: space-between; margin-top: 0.5rem;">
        <span style="color: rgba(255,255,255,0.6); font-size: 0.85rem;">Progress</span>
        <span style="color: #00FF88; font-size: 0.85rem;">{processed} / {total} providers</span>
    </div>
    """, unsafe_allow_html=True)
    
    # ========================================
    # 🔢 ORBITING METRIC CARDS
    # ========================================
    st.markdown("""
    <div style="
        display: flex;
        align-items: center;
        gap: 0.75rem;
        margin: 2rem 0 1rem 0;
    ">
        <span style="font-size: 1.5rem;">📊</span>
        <span style="font-size: 1.25rem; font-weight: 600; color: white;">Validation Metrics</span>
    </div>
    """, unsafe_allow_html=True)
    
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.markdown(get_metric_card(
            "Total Providers",
            str(total),
            "📋",
            "#00D4FF"
        ), unsafe_allow_html=True)
    
    with col2:
        validated = metrics.get('validated', 0)
        st.markdown(get_metric_card(
            "Validated",
            str(validated),
            "✅",
            "#00FF88"
        ), unsafe_allow_html=True)
    
    with col3:
        flagged = metrics.get('flagged', 0)
        st.markdown(get_metric_card(
            "Flagged",
            str(flagged),
            "⚠️",
            "#FFB347"
        ), unsafe_allow_html=True)
    
    with col4:
        failed = metrics.get('failed', 0)
        st.markdown(get_metric_card(
            "Failed",
            str(failed),
            "❌",
            "#FF6B6B"
        ), unsafe_allow_html=True)
    
    # ========================================
    # 📈 RESULTS & PROVIDERS GRID
    # ========================================
    st.markdown("""
    <div style="
        height: 2px;
        background: linear-gradient(90deg, transparent, #00D4FF, transparent);
        margin: 2rem 0;
    "></div>
    """, unsafe_allow_html=True)
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("""
        <div style="
            display: flex;
            align-items: center;
            gap: 0.75rem;
            margin-bottom: 1rem;
        ">
            <span style="font-size: 1.25rem;">🥧</span>
            <span style="font-size: 1.1rem; font-weight: 600; color: white;">Status Distribution</span>
        </div>
        """, unsafe_allow_html=True)
        
        with st.container():
            render_status_pie_chart(metrics)
    
    with col2:
        st.markdown("""
        <div style="
            display: flex;
            align-items: center;
            gap: 0.75rem;
            margin-bottom: 1rem;
        ">
            <span style="font-size: 1.25rem;">👥</span>
            <span style="font-size: 1.1rem; font-weight: 600; color: white;">Recent Providers</span>
        </div>
        """, unsafe_allow_html=True)
        
        providers_data = st.session_state.api_client.get_job_providers(job_id, limit=5)
        
        if 'error' not in providers_data:
            providers = providers_data.get('providers', [])
            
            if providers:
                for provider in providers:
                    prov_status = provider.get('status', 'pending')
                    status_color = "#FFB347"
                    if prov_status == 'validated':
                        status_color = "#00FF88"
                    elif prov_status == 'failed':
                        status_color = "#FF6B6B"
                    
                    st.markdown(f"""
                    <div class="healthcare-card" style="margin-bottom: 0.75rem; padding: 0.75rem 1rem;">
                        <div style="display: flex; justify-content: space-between; align-items: center;">
                            <div>
                                <div style="color: white; font-weight: 500;">{provider.get('name', 'Unknown')}</div>
                                <div style="color: rgba(255,255,255,0.5); font-size: 0.8rem;">NPI: {provider.get('npi', 'N/A')}</div>
                            </div>
                            <div style="
                                background: rgba({int(status_color[1:3], 16)}, {int(status_color[3:5], 16)}, {int(status_color[5:7], 16)}, 0.2);
                                color: {status_color};
                                padding: 0.25rem 0.75rem;
                                border-radius: 20px;
                                font-size: 0.75rem;
                                text-transform: uppercase;
                            ">{prov_status}</div>
                        </div>
                    </div>
                    """, unsafe_allow_html=True)
            else:
                st.info("No providers processed yet")
        else:
            st.error(f"Failed to load providers: {providers_data['error']}")
    
    if auto_refresh and status_data.get('status') == 'processing':
        time.sleep(5)
        st.rerun()

except Exception as e:
    st.error(f"❌ Error loading dashboard: {str(e)}")

# ========================================
# 🚀 NAVIGATION BUTTONS
# ========================================
st.markdown("""
<div style="
    height: 2px;
    background: linear-gradient(90deg, transparent, #00D4FF, #00FF88, #00D4FF, transparent);
    margin: 2rem 0;
"></div>
""", unsafe_allow_html=True)

col1, col2, col3 = st.columns(3)

with col1:
    if st.button("📋 View All Results", use_container_width=True):
        st.switch_page("pages/3_Validation_Results.py")

with col2:
    if st.button("🔍 Review QA Queue", use_container_width=True):
        st.switch_page("pages/4_QA_Queue.py")

with col3:
    if st.button("📤 Export Data", use_container_width=True):
        st.switch_page("pages/5_Export.py")
