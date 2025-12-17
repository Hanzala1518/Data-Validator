"""
🏥 EXPORT - Nebula Data Generators
Futuristic healthcare export portal
"""
import streamlit as st
import os
import sys
import pandas as pd
import io

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))

st.set_page_config(
    page_title="Export - Provider Validation",
    page_icon="🌌",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Import custom healthcare styles
from frontend.utils.custom_styles import (
    get_healthcare_styles,
    get_animated_background,
    get_metric_card
)
from frontend.utils.api_client import get_api_client

# Inject stunning healthcare styles
st.markdown(get_healthcare_styles(), unsafe_allow_html=True)
st.markdown(get_animated_background(), unsafe_allow_html=True)

# Custom export page styles
st.markdown("""
<style>
/* Export card styling */
.export-card {
    background: linear-gradient(135deg, rgba(0, 212, 255, 0.1), rgba(0, 255, 136, 0.05));
    border: 2px solid rgba(0, 212, 255, 0.3);
    border-radius: 20px;
    padding: 2rem;
    text-align: center;
    transition: all 0.3s ease;
    position: relative;
    overflow: hidden;
}

.export-card:hover {
    border-color: rgba(0, 212, 255, 0.6);
    transform: translateY(-4px);
    box-shadow: 0 20px 40px rgba(0, 212, 255, 0.2);
}

.export-card::before {
    content: '';
    position: absolute;
    top: -50%;
    left: -50%;
    width: 200%;
    height: 200%;
    background: radial-gradient(circle, rgba(0, 212, 255, 0.1), transparent 60%);
    animation: rotate 10s linear infinite;
    z-index: 0;
}

@keyframes rotate {
    0% { transform: rotate(0deg); }
    100% { transform: rotate(360deg); }
}

.export-icon {
    font-size: 4rem;
    margin-bottom: 1rem;
    position: relative;
    z-index: 1;
}

.export-title {
    font-size: 1.5rem;
    font-weight: 700;
    color: white;
    margin-bottom: 0.5rem;
    position: relative;
    z-index: 1;
}

.export-desc {
    color: rgba(255, 255, 255, 0.7);
    font-size: 0.9rem;
    margin-bottom: 1.5rem;
    position: relative;
    z-index: 1;
}

/* PDF card variant */
.export-card-pdf {
    background: linear-gradient(135deg, rgba(147, 51, 234, 0.1), rgba(236, 72, 153, 0.05));
    border-color: rgba(147, 51, 234, 0.3);
}

.export-card-pdf:hover {
    border-color: rgba(147, 51, 234, 0.6);
    box-shadow: 0 20px 40px rgba(147, 51, 234, 0.2);
}

.export-card-pdf::before {
    background: radial-gradient(circle, rgba(147, 51, 234, 0.1), transparent 60%);
}

/* Data preview table styling */
.preview-header {
    display: flex;
    align-items: center;
    gap: 0.75rem;
    margin: 2rem 0 1rem 0;
}

.preview-badge {
    background: rgba(0, 212, 255, 0.1);
    border: 1px solid rgba(0, 212, 255, 0.3);
    border-radius: 30px;
    padding: 0.25rem 0.75rem;
    font-size: 0.75rem;
    color: #00D4FF;
}
</style>
""", unsafe_allow_html=True)

if 'api_client' not in st.session_state:
    st.session_state.api_client = get_api_client()

# ========================================
# 🎯 HEADER
# ========================================
st.markdown("""
<div style="text-align: center; margin-bottom: 2rem;">
    <h1 style="
        font-size: 3rem;
        background: linear-gradient(135deg, #00D4FF, #9333EA, #EC4899);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        margin-bottom: 0.5rem;
    ">🌌 Nebula Data Generators</h1>
    <p style="color: rgba(255,255,255,0.7); font-size: 1.1rem;">
        Export validated provider data in multiple formats
    </p>
</div>
""", unsafe_allow_html=True)

# Decorative line
st.markdown("""
<div style="
    height: 2px;
    background: linear-gradient(90deg, transparent, #00D4FF, #9333EA, #EC4899, transparent);
    margin: 1rem 0 2rem 0;
"></div>
""", unsafe_allow_html=True)

job_id = st.session_state.get('job_id')

if not job_id:
    st.markdown("""
    <div style="
        text-align: center;
        padding: 3rem;
        background: linear-gradient(135deg, rgba(0, 212, 255, 0.1), rgba(147, 51, 234, 0.05));
        border: 1px solid rgba(0, 212, 255, 0.3);
        border-radius: 20px;
    ">
        <div style="font-size: 4rem; margin-bottom: 1rem;">🌌</div>
        <h2 style="color: #00D4FF; margin-bottom: 0.5rem;">No Active Mission</h2>
        <p style="color: rgba(255,255,255,0.7);">Complete a validation job to export data</p>
    </div>
    """, unsafe_allow_html=True)
    
    if st.button("🚀 Go to Upload", type="primary", use_container_width=True):
        st.switch_page("pages/1_Upload.py")
    st.stop()

# ========================================
# 📊 JOB SUMMARY METRICS
# ========================================
try:
    status_data = st.session_state.api_client.get_job_status(job_id)
    
    if 'error' not in status_data:
        # Job name banner
        st.markdown(f"""
        <div style="
            text-align: center;
            padding: 1rem 2rem;
            background: rgba(255,255,255,0.05);
            border-radius: 50px;
            margin-bottom: 2rem;
        ">
            <span style="color: rgba(255,255,255,0.6);">Active Mission:</span>
            <span style="color: #00D4FF; font-weight: 600; margin-left: 0.5rem;">{status_data.get('job_name', 'Unknown')}</span>
        </div>
        """, unsafe_allow_html=True)
        
        metrics = status_data.get('metrics', {})
        progress = status_data.get('progress', {})
        
        col1, col2, col3, col4 = st.columns(4)
        
        with col1:
            st.markdown(get_metric_card(
                "Total Providers",
                str(progress.get('total', 0)),
                "📋",
                "#00D4FF"
            ), unsafe_allow_html=True)
        with col2:
            st.markdown(get_metric_card(
                "Auto-Approved",
                str(metrics.get('auto_approved', 0)),
                "✅",
                "#00FF88"
            ), unsafe_allow_html=True)
        with col3:
            st.markdown(get_metric_card(
                "QA Required",
                str(metrics.get('qa_required', 0)),
                "🔍",
                "#FFB347"
            ), unsafe_allow_html=True)
        with col4:
            st.markdown(get_metric_card(
                "Rejected",
                str(metrics.get('rejected', 0)),
                "❌",
                "#FF6B6B"
            ), unsafe_allow_html=True)

except Exception as e:
    st.warning(f"⚠️ Could not load job status: {str(e)}")

# ========================================
# 📤 EXPORT OPTIONS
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
">
    <span style="font-size: 1.5rem;">⚡</span>
    <span style="font-size: 1.25rem; font-weight: 600; color: white;">Export Generators</span>
</div>
""", unsafe_allow_html=True)

col1, col2 = st.columns(2)

with col1:
    st.markdown("""
    <div class="export-card">
        <div class="export-icon">📊</div>
        <div class="export-title">CSV Export</div>
        <div class="export-desc">Spreadsheet-ready format for data analysis tools</div>
    </div>
    """, unsafe_allow_html=True)
    
    if st.button("⬇️ Generate CSV", use_container_width=True, type="primary"):
        with st.spinner("🔄 Generating CSV export..."):
            try:
                csv_content = st.session_state.api_client.export_job(job_id, format="csv")
                
                if csv_content:
                    st.download_button(
                        label="📥 Click to Download CSV",
                        data=csv_content,
                        file_name=f"providers_export_{job_id[:8]}.csv",
                        mime="text/csv",
                        use_container_width=True
                    )
                    st.success("✅ CSV ready for download!")
                else:
                    st.error("❌ Failed to generate CSV export")
                    
            except Exception as e:
                st.error(f"❌ Export failed: {str(e)}")

with col2:
    st.markdown("""
    <div class="export-card export-card-pdf">
        <div class="export-icon">📄</div>
        <div class="export-title">PDF Report</div>
        <div class="export-desc">Formatted validation report with summaries</div>
    </div>
    """, unsafe_allow_html=True)
    
    if st.button("⬇️ Generate PDF", use_container_width=True):
        with st.spinner("🔄 Generating PDF report..."):
            try:
                pdf_content = st.session_state.api_client.export_job(job_id, format="pdf")
                
                if pdf_content:
                    st.download_button(
                        label="📥 Click to Download PDF",
                        data=pdf_content,
                        file_name=f"providers_report_{job_id[:8]}.pdf",
                        mime="application/pdf",
                        use_container_width=True
                    )
                    st.success("✅ PDF ready for download!")
                else:
                    st.error("❌ Failed to generate PDF report")
                    
            except Exception as e:
                st.error(f"❌ Export failed: {str(e)}")

# ========================================
# 👁️ DATA PREVIEW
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
    margin-bottom: 1rem;
">
    <span style="font-size: 1.5rem;">👁️</span>
    <span style="font-size: 1.25rem; font-weight: 600; color: white;">Data Preview</span>
    <span class="preview-badge">First 20 records</span>
</div>
""", unsafe_allow_html=True)

try:
    providers_data = st.session_state.api_client.get_job_providers(job_id, limit=20)
    
    if 'error' not in providers_data:
        providers = providers_data.get('providers', [])
        
        if providers:
            preview_data = []
            for p in providers:
                fields = p.get('validation_fields', [])
                
                field_map = {}
                for f in fields:
                    field_map[f.get('field_name', '')] = f.get('candidate_value', '')
                
                status = p.get('status', '')
                status_emoji = "✅" if status == 'validated' else "⏳" if status == 'pending' else "❌" if status == 'rejected' else "🔍"
                
                preview_data.append({
                    '🆔 ID': p.get('provider_id', ''),
                    '👤 Name': p.get('name', ''),
                    '✓ Validated': field_map.get('name', p.get('name', '')),
                    '🏥 NPI': p.get('npi', '') or 'N/A',
                    '📞 Phone': p.get('phone', '') or 'N/A',
                    '📊 Status': f"{status_emoji} {status.upper()}"
                })
            
            df = pd.DataFrame(preview_data)
            st.dataframe(df, use_container_width=True, hide_index=True, height=400)
        else:
            st.markdown("""
            <div class="healthcare-card" style="text-align: center; padding: 2rem;">
                <div style="font-size: 3rem; margin-bottom: 1rem;">📭</div>
                <p style="color: rgba(255,255,255,0.7);">No provider data available for preview</p>
            </div>
            """, unsafe_allow_html=True)
    else:
        st.error(f"❌ Failed to load preview: {providers_data['error']}")

except Exception as e:
    st.error(f"❌ Error loading preview: {str(e)}")
