"""
🏥 PROVIDER VALIDATION SYSTEM - Main Landing Page
Futuristic healthcare command interface
"""
import streamlit as st
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

st.set_page_config(
    page_title="Provider Validation System",
    page_icon="🧬",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Import custom healthcare styles
from frontend.utils.custom_styles import (
    get_healthcare_styles,
    get_animated_background
)
from frontend.utils.api_client import get_api_client

# Inject stunning healthcare styles
st.markdown(get_healthcare_styles(), unsafe_allow_html=True)
st.markdown(get_animated_background(), unsafe_allow_html=True)

if 'api_client' not in st.session_state:
    st.session_state.api_client = get_api_client()

if 'job_id' not in st.session_state:
    st.session_state.job_id = None

# ========================================
# 🎯 HERO HEADER
# ========================================
st.markdown("""
<div style="text-align: center; padding: 2rem 0;">
    <div style="font-size: 5rem; margin-bottom: 1rem;">🧬</div>
    <h1 style="
        font-size: 3.5rem;
        background: linear-gradient(135deg, #00D4FF, #00FF88, #9333EA, #EC4899);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        animation: gradient 5s ease-in-out infinite;
        background-size: 300% 300%;
        margin-bottom: 0.5rem;
    ">Provider Validation System</h1>
    <p style="color: rgba(255,255,255,0.7); font-size: 1.25rem; max-width: 600px; margin: 0 auto;">
        AI-powered healthcare data validation with intelligent cross-referencing
    </p>
</div>

<style>
@keyframes gradient {
    0% { background-position: 0% 50%; }
    50% { background-position: 100% 50%; }
    100% { background-position: 0% 50%; }
}
</style>
""", unsafe_allow_html=True)

# Decorative line
st.markdown("""
<div style="
    height: 2px;
    background: linear-gradient(90deg, transparent, #00D4FF, #00FF88, #9333EA, transparent);
    margin: 1rem 0 2rem 0;
"></div>
""", unsafe_allow_html=True)

# ========================================
# 🌟 FEATURE CARDS
# ========================================
st.markdown("""
<div style="
    display: flex;
    align-items: center;
    gap: 0.75rem;
    margin-bottom: 1.5rem;
    justify-content: center;
">
    <span style="font-size: 1.5rem;">⚡</span>
    <span style="font-size: 1.25rem; font-weight: 600; color: white;">Powered by AI</span>
</div>
""", unsafe_allow_html=True)

col1, col2, col3, col4 = st.columns(4)

with col1:
    st.markdown("""
    <div class="healthcare-card" style="text-align: center; padding: 1.5rem;">
        <div style="font-size: 2.5rem; margin-bottom: 0.75rem;">🏥</div>
        <div style="color: #00D4FF; font-weight: 600; margin-bottom: 0.5rem;">NPI Registry</div>
        <div style="color: rgba(255,255,255,0.6); font-size: 0.85rem;">Cross-reference with official NPI database</div>
    </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown("""
    <div class="healthcare-card" style="text-align: center; padding: 1.5rem;">
        <div style="font-size: 2.5rem; margin-bottom: 0.75rem;">🔬</div>
        <div style="color: #00FF88; font-weight: 600; margin-bottom: 0.5rem;">OCR Processing</div>
        <div style="color: rgba(255,255,255,0.6); font-size: 0.85rem;">Extract data from scanned documents</div>
    </div>
    """, unsafe_allow_html=True)

with col3:
    st.markdown("""
    <div class="healthcare-card" style="text-align: center; padding: 1.5rem;">
        <div style="font-size: 2.5rem; margin-bottom: 0.75rem;">🧠</div>
        <div style="color: #9333EA; font-weight: 600; margin-bottom: 0.5rem;">Smart Scoring</div>
        <div style="color: rgba(255,255,255,0.6); font-size: 0.85rem;">Fuzzy matching with confidence levels</div>
    </div>
    """, unsafe_allow_html=True)

with col4:
    st.markdown("""
    <div class="healthcare-card" style="text-align: center; padding: 1.5rem;">
        <div style="font-size: 2.5rem; margin-bottom: 0.75rem;">👤</div>
        <div style="color: #EC4899; font-weight: 600; margin-bottom: 0.5rem;">Human QA</div>
        <div style="color: rgba(255,255,255,0.6); font-size: 0.85rem;">Route uncertain cases for review</div>
    </div>
    """, unsafe_allow_html=True)

# ========================================
# 📋 WORKFLOW STEPS
# ========================================
st.markdown("""
<div style="
    height: 2px;
    background: linear-gradient(90deg, transparent, #00D4FF, transparent);
    margin: 2rem 0;
"></div>

<div style="
    display: flex;
    align-items: center;
    gap: 0.75rem;
    margin-bottom: 1.5rem;
    justify-content: center;
">
    <span style="font-size: 1.5rem;">🚀</span>
    <span style="font-size: 1.25rem; font-weight: 600; color: white;">Workflow</span>
</div>
""", unsafe_allow_html=True)

workflow_cols = st.columns(5)
steps = [
    ("1", "Upload", "📤", "Upload CSV & PDFs", "#00D4FF"),
    ("2", "Dashboard", "💎", "Monitor progress", "#00FF88"),
    ("3", "Results", "✅", "View validations", "#FFB347"),
    ("4", "QA Queue", "🧠", "Human review", "#9333EA"),
    ("5", "Export", "🌌", "Download data", "#EC4899")
]

for col, (num, title, icon, desc, color) in zip(workflow_cols, steps):
    with col:
        st.markdown(f"""
        <div style="
            text-align: center;
            padding: 1rem;
            position: relative;
        ">
            <div style="
                width: 50px;
                height: 50px;
                background: linear-gradient(135deg, {color}33, {color}11);
                border: 2px solid {color};
                border-radius: 50%;
                display: flex;
                align-items: center;
                justify-content: center;
                margin: 0 auto 0.75rem auto;
                font-size: 1.5rem;
            ">{icon}</div>
            <div style="color: {color}; font-weight: 600; font-size: 0.9rem;">{title}</div>
            <div style="color: rgba(255,255,255,0.5); font-size: 0.75rem; margin-top: 0.25rem;">{desc}</div>
        </div>
        """, unsafe_allow_html=True)

# ========================================
# 📊 SIDEBAR - System Status
# ========================================
st.sidebar.markdown("""
<div style="text-align: center; padding: 1rem 0;">
    <div style="font-size: 2rem;">🧬</div>
    <div style="
        font-size: 1.1rem;
        font-weight: 600;
        background: linear-gradient(135deg, #00D4FF, #00FF88);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
    ">System Status</div>
</div>
""", unsafe_allow_html=True)

with st.sidebar:
    try:
        health = st.session_state.api_client.health_check()
        
        if 'error' not in health:
            db_status = health.get('database', 'unknown')
            npi_status = health.get('npi_api', 'unknown')
            
            st.markdown(f"""
            <div style="
                background: rgba({'0, 255, 136' if db_status == 'connected' else '255, 107, 107'}, 0.1);
                border: 1px solid rgba({'0, 255, 136' if db_status == 'connected' else '255, 107, 107'}, 0.3);
                border-radius: 10px;
                padding: 0.75rem;
                margin-bottom: 0.5rem;
                display: flex;
                align-items: center;
                gap: 0.5rem;
            ">
                <div style="
                    width: 8px;
                    height: 8px;
                    background: {'#00FF88' if db_status == 'connected' else '#FF6B6B'};
                    border-radius: 50%;
                "></div>
                <span style="color: {'#00FF88' if db_status == 'connected' else '#FF6B6B'}; font-size: 0.9rem;">
                    Database: {'Connected' if db_status == 'connected' else 'Disconnected'}
                </span>
            </div>
            
            <div style="
                background: rgba({'0, 255, 136' if npi_status == 'available' else '255, 179, 71'}, 0.1);
                border: 1px solid rgba({'0, 255, 136' if npi_status == 'available' else '255, 179, 71'}, 0.3);
                border-radius: 10px;
                padding: 0.75rem;
                display: flex;
                align-items: center;
                gap: 0.5rem;
            ">
                <div style="
                    width: 8px;
                    height: 8px;
                    background: {'#00FF88' if npi_status == 'available' else '#FFB347'};
                    border-radius: 50%;
                "></div>
                <span style="color: {'#00FF88' if npi_status == 'available' else '#FFB347'}; font-size: 0.9rem;">
                    NPI API: {'Available' if npi_status == 'available' else 'Unavailable'}
                </span>
            </div>
            """, unsafe_allow_html=True)
        else:
            st.error(f"API Error: {health['error']}")
    except Exception as e:
        st.error(f"Cannot connect to API")
    
    st.markdown("<div style='margin: 1rem 0;'></div>", unsafe_allow_html=True)
    
    if st.session_state.job_id:
        st.markdown(f"""
        <div style="
            background: rgba(0, 212, 255, 0.1);
            border: 1px solid rgba(0, 212, 255, 0.3);
            border-radius: 10px;
            padding: 0.75rem;
        ">
            <div style="color: rgba(255,255,255,0.6); font-size: 0.75rem; margin-bottom: 0.25rem;">Active Job</div>
            <div style="color: #00D4FF; font-family: monospace; font-size: 0.85rem;">{st.session_state.job_id[:16]}...</div>
        </div>
        """, unsafe_allow_html=True)
        
        if st.button("🔄 Clear Job", use_container_width=True):
            st.session_state.job_id = None
            st.rerun()

# ========================================
# 🚀 QUICK ACTIONS
# ========================================
st.markdown("""
<div style="
    height: 2px;
    background: linear-gradient(90deg, transparent, #9333EA, transparent);
    margin: 2rem 0;
"></div>

<div style="
    display: flex;
    align-items: center;
    gap: 0.75rem;
    margin-bottom: 1.5rem;
    justify-content: center;
">
    <span style="font-size: 1.5rem;">⚡</span>
    <span style="font-size: 1.25rem; font-weight: 600; color: white;">Quick Actions</span>
</div>
""", unsafe_allow_html=True)

col1, col2, col3 = st.columns(3)

with col1:
    if st.button("🚀 Start New Validation", use_container_width=True, type="primary"):
        st.switch_page("pages/1_Upload.py")

with col2:
    if st.button("💎 View Dashboard", use_container_width=True):
        st.switch_page("pages/2_Dashboard.py")

with col3:
    if st.button("🧠 Review QA Queue", use_container_width=True):
        st.switch_page("pages/4_QA_Queue.py")

# Footer
st.markdown("""
<div style="
    text-align: center;
    padding: 2rem 0;
    margin-top: 3rem;
    border-top: 1px solid rgba(255,255,255,0.1);
">
    <div style="color: rgba(255,255,255,0.4); font-size: 0.85rem;">
        Provider Validation System • Powered by AI • Built with ❤️
    </div>
</div>
""", unsafe_allow_html=True)
