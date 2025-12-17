import streamlit as st
import os
import sys
import pandas as pd
import io

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))

st.set_page_config(
    page_title="Export - Provider Validation",
    page_icon="📥",
    layout="wide"
)

from frontend.utils.api_client import get_api_client

if 'api_client' not in st.session_state:
    st.session_state.api_client = get_api_client()

st.title("📥 Export Validated Data")
st.markdown("---")

job_id = st.session_state.get('job_id')

if not job_id:
    st.warning("No active job selected. Please upload data first.")
    if st.button("Go to Upload"):
        st.switch_page("pages/1_Upload.py")
    st.stop()

try:
    status_data = st.session_state.api_client.get_job_status(job_id)
    
    if 'error' not in status_data:
        st.markdown(f"### Job: {status_data.get('job_name', 'Unknown')}")
        
        metrics = status_data.get('metrics', {})
        progress = status_data.get('progress', {})
        
        col1, col2, col3, col4 = st.columns(4)
        
        with col1:
            st.metric("Total Providers", progress.get('total', 0))
        with col2:
            st.metric("Auto-Approved", metrics.get('auto_approved', 0))
        with col3:
            st.metric("QA Required", metrics.get('qa_required', 0))
        with col4:
            st.metric("Rejected", metrics.get('rejected', 0))
        
        st.markdown("---")

except Exception as e:
    st.warning(f"Could not load job status: {str(e)}")

st.markdown("### Export Options")

col1, col2 = st.columns(2)

with col1:
    st.markdown("#### CSV Export")
    st.markdown("Export all validated provider data in CSV format for spreadsheet applications.")
    
    if st.button("Download CSV", use_container_width=True, type="primary"):
        with st.spinner("Generating CSV export..."):
            try:
                csv_content = st.session_state.api_client.export_job(job_id, format="csv")
                
                if csv_content:
                    st.download_button(
                        label="Click to Download",
                        data=csv_content,
                        file_name=f"providers_export_{job_id[:8]}.csv",
                        mime="text/csv",
                        use_container_width=True
                    )
                else:
                    st.error("Failed to generate CSV export")
                    
            except Exception as e:
                st.error(f"Export failed: {str(e)}")

with col2:
    st.markdown("#### PDF Report")
    st.markdown("Generate a formatted PDF report with validation summary and provider details.")
    
    if st.button("Download PDF", use_container_width=True):
        with st.spinner("Generating PDF report..."):
            try:
                pdf_content = st.session_state.api_client.export_job(job_id, format="pdf")
                
                if pdf_content:
                    st.download_button(
                        label="Click to Download",
                        data=pdf_content,
                        file_name=f"providers_report_{job_id[:8]}.pdf",
                        mime="application/pdf",
                        use_container_width=True
                    )
                else:
                    st.error("Failed to generate PDF report")
                    
            except Exception as e:
                st.error(f"Export failed: {str(e)}")

st.markdown("---")
st.markdown("### Data Preview")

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
                
                preview_data.append({
                    'Provider ID': p.get('provider_id', ''),
                    'Name': p.get('name', ''),
                    'Validated Name': field_map.get('name', p.get('name', '')),
                    'NPI': p.get('npi', ''),
                    'Phone': p.get('phone', ''),
                    'Status': p.get('status', ''),
                })
            
            df = pd.DataFrame(preview_data)
            st.dataframe(df, use_container_width=True)
        else:
            st.info("No provider data available for preview")
    else:
        st.error(f"Failed to load preview: {providers_data['error']}")

except Exception as e:
    st.error(f"Error loading preview: {str(e)}")
