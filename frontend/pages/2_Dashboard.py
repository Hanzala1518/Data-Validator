import streamlit as st
import os
import sys
import time

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))

st.set_page_config(
    page_title="Dashboard - Provider Validation",
    page_icon="📊",
    layout="wide"
)

from frontend.utils.api_client import get_api_client
from frontend.components.metrics_dashboard import (
    render_metrics_cards,
    render_status_pie_chart,
    render_progress_bar
)
from frontend.components.provider_card import render_provider_summary
from frontend.utils.formatters import format_status

if 'api_client' not in st.session_state:
    st.session_state.api_client = get_api_client()

st.title("📊 Validation Dashboard")
st.markdown("---")

job_id = st.session_state.get('job_id')

if not job_id:
    st.warning("No active job selected. Please upload data first.")
    if st.button("Go to Upload"):
        st.switch_page("pages/1_Upload.py")
    st.stop()

auto_refresh = st.checkbox("Auto-refresh (every 5 seconds)", value=False)

try:
    status_data = st.session_state.api_client.get_job_status(job_id)
    
    if 'error' in status_data:
        st.error(f"Failed to get job status: {status_data['error']}")
        st.stop()
    
    st.markdown(f"### Job: {status_data.get('job_name', 'Unknown')}")
    st.caption(f"Status: {format_status(status_data.get('status', 'unknown'))}")
    
    st.markdown("---")
    
    progress = status_data.get('progress', {})
    metrics = status_data.get('metrics', {})
    
    render_progress_bar(progress)
    
    st.markdown("---")
    
    render_metrics_cards(
        metrics=metrics,
        total=progress.get('total', 0),
        processed=progress.get('processed', 0)
    )
    
    st.markdown("---")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("### Validation Results")
        render_status_pie_chart(metrics)
    
    with col2:
        st.markdown("### Recent Providers")
        
        providers_data = st.session_state.api_client.get_job_providers(job_id, limit=5)
        
        if 'error' not in providers_data:
            providers = providers_data.get('providers', [])
            
            if providers:
                for provider in providers:
                    with st.container():
                        render_provider_summary(provider)
                        st.markdown("---")
            else:
                st.info("No providers processed yet")
        else:
            st.error(f"Failed to load providers: {providers_data['error']}")
    
    if auto_refresh and status_data.get('status') == 'processing':
        time.sleep(5)
        st.rerun()

except Exception as e:
    st.error(f"Error loading dashboard: {str(e)}")

st.markdown("---")

col1, col2, col3 = st.columns(3)

with col1:
    if st.button("View All Results", use_container_width=True):
        st.switch_page("pages/3_Validation_Results.py")

with col2:
    if st.button("Review QA Queue", use_container_width=True):
        st.switch_page("pages/4_QA_Queue.py")

with col3:
    if st.button("Export Data", use_container_width=True):
        st.switch_page("pages/5_Export.py")
