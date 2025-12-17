"""
🏥 UPLOAD PAGE - Data Infusion Pod
Futuristic healthcare file upload experience
"""
import streamlit as st
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))

st.set_page_config(
    page_title="Upload - Provider Validation",
    page_icon="🧬",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Import custom healthcare styles
from frontend.utils.custom_styles import (
    get_healthcare_styles, 
    get_animated_background,
    get_upload_zone_styles
)
from frontend.utils.api_client import get_api_client
from frontend.components.file_uploader import (
    render_csv_uploader,
    render_pdf_uploader,
    render_job_name_input
)

# Inject stunning healthcare styles
st.markdown(get_healthcare_styles(), unsafe_allow_html=True)
st.markdown(get_animated_background(), unsafe_allow_html=True)
st.markdown(get_upload_zone_styles(), unsafe_allow_html=True)

# Initialize API client
if 'api_client' not in st.session_state:
    st.session_state.api_client = get_api_client()

# ========================================
# 🎯 HEADER SECTION
# ========================================
st.markdown("""
<div style="text-align: center; margin-bottom: 2rem;">
    <h1 style="
        font-size: 3rem;
        background: linear-gradient(135deg, #00D4FF, #00FF88);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        margin-bottom: 0.5rem;
    ">🧬 Data Infusion Portal</h1>
    <p style="color: rgba(255,255,255,0.7); font-size: 1.1rem;">
        Upload provider data for AI-powered validation & verification
    </p>
</div>
""", unsafe_allow_html=True)

# Decorative line
st.markdown("""
<div style="
    height: 2px;
    background: linear-gradient(90deg, transparent, #00D4FF, #00FF88, #00D4FF, transparent);
    margin: 1rem 0 2rem 0;
    border-radius: 2px;
"></div>
""", unsafe_allow_html=True)

# ========================================
# 📝 JOB CONFIGURATION
# ========================================
st.markdown("""
<div style="
    display: flex;
    align-items: center;
    gap: 0.75rem;
    margin-bottom: 1rem;
">
    <span style="font-size: 1.5rem;">⚡</span>
    <span style="font-size: 1.25rem; font-weight: 600; color: white;">Mission Configuration</span>
</div>
""", unsafe_allow_html=True)

job_name = render_job_name_input()

# ========================================
# 📁 CSV UPLOAD - DATA INFUSION POD
# ========================================
st.markdown("""
<div style="
    display: flex;
    align-items: center;
    gap: 0.75rem;
    margin: 2rem 0 1rem 0;
">
    <span style="font-size: 1.5rem;">📊</span>
    <span style="font-size: 1.25rem; font-weight: 600; color: white;">Provider Data Matrix</span>
</div>
""", unsafe_allow_html=True)

# Custom upload zone header
st.markdown("""
<div class="healthcare-card" style="text-align: center; padding: 1rem;">
    <div class="upload-icon">💉</div>
    <p style="color: rgba(255,255,255,0.8); margin: 1rem 0 0 0;">
        Inject your CSV data into the validation system
    </p>
</div>
""", unsafe_allow_html=True)

csv_file, preview_df = render_csv_uploader()

# Show enhanced preview if data exists
if preview_df is not None and not preview_df.empty:
    st.markdown("""
    <div style="
        display: flex;
        align-items: center;
        gap: 0.75rem;
        margin: 1.5rem 0 1rem 0;
    ">
        <span style="font-size: 1.25rem;">🔬</span>
        <span style="font-size: 1rem; font-weight: 600; color: #00FF88;">Data Specimen Preview</span>
    </div>
    """, unsafe_allow_html=True)
    
    # Stats cards
    col1, col2, col3 = st.columns(3)
    with col1:
        st.markdown(f"""
        <div class="healthcare-card" style="text-align: center;">
            <div style="font-size: 2rem; font-weight: 700; color: #00D4FF;">{len(preview_df)}</div>
            <div style="color: rgba(255,255,255,0.7); font-size: 0.85rem;">PROVIDERS DETECTED</div>
        </div>
        """, unsafe_allow_html=True)
    with col2:
        st.markdown(f"""
        <div class="healthcare-card" style="text-align: center;">
            <div style="font-size: 2rem; font-weight: 700; color: #00FF88;">{len(preview_df.columns)}</div>
            <div style="color: rgba(255,255,255,0.7); font-size: 0.85rem;">DATA FIELDS</div>
        </div>
        """, unsafe_allow_html=True)
    with col3:
        npi_count = preview_df['npi'].notna().sum() if 'npi' in preview_df.columns else 0
        st.markdown(f"""
        <div class="healthcare-card" style="text-align: center;">
            <div style="font-size: 2rem; font-weight: 700; color: #FFB347;">{npi_count}</div>
            <div style="color: rgba(255,255,255,0.7); font-size: 0.85rem;">NPI NUMBERS</div>
        </div>
        """, unsafe_allow_html=True)

# ========================================
# 📄 PDF UPLOAD - DOCUMENT SCANNER
# ========================================
st.markdown("""
<div style="
    display: flex;
    align-items: center;
    gap: 0.75rem;
    margin: 2rem 0 1rem 0;
">
    <span style="font-size: 1.5rem;">📄</span>
    <span style="font-size: 1.25rem; font-weight: 600; color: white;">Document Archive (Optional)</span>
</div>
""", unsafe_allow_html=True)

st.markdown("""
<div class="healthcare-card" style="text-align: center; padding: 1rem; border-color: rgba(147, 51, 234, 0.3);">
    <div style="font-size: 2.5rem;">🔍</div>
    <p style="color: rgba(255,255,255,0.7); margin: 0.5rem 0 0 0; font-size: 0.9rem;">
        Upload PDFs for OCR verification • Supports credential documents
    </p>
</div>
""", unsafe_allow_html=True)

pdf_files = render_pdf_uploader()

if pdf_files:
    st.markdown(f"""
    <div style="
        background: linear-gradient(135deg, rgba(147, 51, 234, 0.2), rgba(99, 102, 241, 0.1));
        border: 1px solid rgba(147, 51, 234, 0.3);
        border-radius: 12px;
        padding: 1rem;
        margin-top: 1rem;
    ">
        <span style="color: #9333EA; font-weight: 600;">📎 {len(pdf_files)} document(s) queued for OCR</span>
    </div>
    """, unsafe_allow_html=True)

# ========================================
# 🚀 ACTION BUTTONS
# ========================================
st.markdown("""
<div style="
    height: 2px;
    background: linear-gradient(90deg, transparent, #00D4FF, #00FF88, #00D4FF, transparent);
    margin: 2rem 0;
"></div>
""", unsafe_allow_html=True)

col1, col2 = st.columns([1, 1])

with col1:
    create_and_start_disabled = csv_file is None or not job_name
    
    if st.button("🚀 Launch Validation", type="primary", disabled=create_and_start_disabled, use_container_width=True):
        with st.spinner("Initializing validation sequence..."):
            try:
                result = st.session_state.api_client.create_job(
                    csv_file=csv_file,
                    pdf_files=pdf_files,
                    job_name=job_name
                )
                
                if 'error' in result:
                    st.error(f"❌ Mission failed: {result['error']}")
                else:
                    job_id = result.get('job_id')
                    st.session_state.job_id = job_id
                    st.success(f"✅ Mission initialized! ID: {job_id[:8]}...")
                    st.info(result.get('message', ''))
                    
                    try:
                        start_result = st.session_state.api_client.start_job(job_id)
                        if 'error' in start_result:
                            st.warning(f"⚠️ Needs manual start: {start_result['error']}")
                        else:
                            st.success("🔄 Validation in progress...")
                            import time
                            time.sleep(2)
                            st.switch_page("pages/2_Dashboard.py")
                    except Exception as e:
                        st.warning(f"⚠️ {str(e)}")
            except Exception as e:
                st.error(f"❌ Error: {str(e)}")

with col2:
    manual_start_disabled = st.session_state.get('job_id') is None
    if st.button("🔧 Manual Start", disabled=manual_start_disabled, use_container_width=True):
        with st.spinner("Starting..."):
            try:
                result = st.session_state.api_client.start_job(st.session_state.job_id)
                if 'error' in result:
                    st.error(f"❌ {result['error']}")
                else:
                    st.success("✅ Started!")
                    st.switch_page("pages/2_Dashboard.py")
            except Exception as e:
                st.error(f"❌ {str(e)}")

if st.session_state.get('job_id'):
    st.markdown(f"""
    <div style="
        margin-top: 2rem;
        padding: 1rem;
        background: rgba(0, 212, 255, 0.1);
        border: 1px solid rgba(0, 212, 255, 0.3);
        border-radius: 12px;
        display: flex;
        align-items: center;
        gap: 1rem;
    ">
        <div style="width: 12px; height: 12px; background: #00FF88; border-radius: 50%; animation: pulse 2s infinite;"></div>
        <span style="color: rgba(255,255,255,0.8);">Active: <strong style="color: #00D4FF;">{st.session_state.job_id[:16]}...</strong></span>
    </div>
    """, unsafe_allow_html=True)

st.markdown("""
<div style="margin-top: 3rem; padding: 1.5rem; background: rgba(255,255,255,0.03); border-radius: 12px;">
    <div style="color: rgba(255,255,255,0.9); font-weight: 600; margin-bottom: 1rem;">💡 Pro Tips</div>
    <div style="color: rgba(255,255,255,0.7); font-size: 0.9rem;">
        <span style="color: #00D4FF;">▸</span> CSV must include: provider_id, name, address, phone<br/>
        <span style="color: #00FF88;">▸</span> NPI numbers enable registry validation<br/>
        <span style="color: #9333EA;">▸</span> PDF names should match provider IDs
    </div>
</div>
""", unsafe_allow_html=True)
