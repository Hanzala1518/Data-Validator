import streamlit as st
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))

st.set_page_config(
    page_title="Upload - Provider Validation",
    page_icon="📤",
    layout="wide"
)

from frontend.utils.api_client import get_api_client
from frontend.components.file_uploader import (
    render_csv_uploader,
    render_pdf_uploader,
    render_job_name_input
)

if 'api_client' not in st.session_state:
    st.session_state.api_client = get_api_client()

st.title("📤 Upload Provider Data")
st.markdown("---")

job_name = render_job_name_input()

st.markdown("---")

csv_file, preview_df = render_csv_uploader()

st.markdown("---")

pdf_files = render_pdf_uploader()

st.markdown("---")

col1, col2 = st.columns([1, 1])

with col1:
    create_disabled = csv_file is None or not job_name
    
    if st.button("Create Validation Job", type="primary", disabled=create_disabled, use_container_width=True):
        with st.spinner("Creating job..."):
            try:
                result = st.session_state.api_client.create_job(
                    csv_file=csv_file,
                    pdf_files=pdf_files,
                    job_name=job_name
                )
                
                if 'error' in result:
                    st.error(f"Failed to create job: {result['error']}")
                else:
                    job_id = result.get('job_id')
                    st.session_state.job_id = job_id
                    st.success(f"Job created successfully! ID: {job_id}")
                    st.info(result.get('message', ''))
                    
            except Exception as e:
                st.error(f"Error creating job: {str(e)}")

with col2:
    start_disabled = st.session_state.get('job_id') is None
    
    if st.button("Start Processing", disabled=start_disabled, use_container_width=True):
        with st.spinner("Starting job processing..."):
            try:
                job_id = st.session_state.job_id
                result = st.session_state.api_client.start_job(job_id)
                
                if 'error' in result:
                    st.error(f"Failed to start job: {result['error']}")
                else:
                    st.success("Job processing started!")
                    st.info("Redirecting to dashboard...")
                    st.switch_page("pages/2_Dashboard.py")
                    
            except Exception as e:
                st.error(f"Error starting job: {str(e)}")

if st.session_state.get('job_id'):
    st.markdown("---")
    st.info(f"Current Job ID: {st.session_state.job_id}")
