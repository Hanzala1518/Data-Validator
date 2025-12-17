import streamlit as st
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

st.set_page_config(
    page_title="Provider Validation System",
    page_icon="🏥",
    layout="wide",
    initial_sidebar_state="expanded"
)

from frontend.utils.api_client import get_api_client

if 'api_client' not in st.session_state:
    st.session_state.api_client = get_api_client()

if 'job_id' not in st.session_state:
    st.session_state.job_id = None

st.title("Provider Data Validation System")
st.markdown("---")

st.markdown("""
### Welcome to the Provider Data Validation System

This AI-powered system helps you validate healthcare provider directory data by:

- **NPI Registry Validation**: Cross-references provider information with the official NPI Registry
- **OCR Document Processing**: Extracts and validates data from scanned PDF documents
- **Confidence-Based Scoring**: Uses fuzzy matching and weighted scoring for accurate validation
- **Human-in-the-Loop QA**: Routes uncertain cases to human reviewers for final approval

### Getting Started

1. **Upload** - Upload your provider CSV file and any supporting PDF documents
2. **Dashboard** - Monitor processing progress and view real-time metrics
3. **Validation Results** - Review validated provider data with confidence scores
4. **QA Queue** - Approve or modify providers that require human review
5. **Export** - Download validated data in CSV or PDF format
""")

st.sidebar.title("Navigation")

with st.sidebar:
    st.markdown("---")
    st.markdown("### System Status")
    
    try:
        health = st.session_state.api_client.health_check()
        
        if 'error' not in health:
            db_status = health.get('database', 'unknown')
            npi_status = health.get('npi_api', 'unknown')
            
            if db_status == 'connected':
                st.success("Database: Connected")
            else:
                st.error("Database: Disconnected")
            
            if npi_status == 'available':
                st.success("NPI API: Available")
            else:
                st.warning("NPI API: Unavailable")
        else:
            st.error(f"API Error: {health['error']}")
    except Exception as e:
        st.error(f"Cannot connect to API: {str(e)}")
    
    st.markdown("---")
    
    if st.session_state.job_id:
        st.info(f"Active Job: {st.session_state.job_id[:8]}...")
        if st.button("Clear Job"):
            st.session_state.job_id = None
            st.rerun()

st.markdown("---")
st.markdown("### Quick Actions")

col1, col2, col3 = st.columns(3)

with col1:
    if st.button("Start New Validation", use_container_width=True):
        st.switch_page("pages/1_Upload.py")

with col2:
    if st.button("View Dashboard", use_container_width=True):
        st.switch_page("pages/2_Dashboard.py")

with col3:
    if st.button("Review QA Queue", use_container_width=True):
        st.switch_page("pages/4_QA_Queue.py")
