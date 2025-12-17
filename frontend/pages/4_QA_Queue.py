import streamlit as st
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))

st.set_page_config(
    page_title="QA Queue - Provider Validation",
    page_icon="⚠️",
    layout="wide"
)

from frontend.utils.api_client import get_api_client
from frontend.utils.formatters import format_confidence, get_status_color

if 'api_client' not in st.session_state:
    st.session_state.api_client = get_api_client()

st.title("⚠️ QA Review Queue")
st.markdown("---")

job_id = st.session_state.get('job_id')

if not job_id:
    st.warning("No active job selected. Please upload data first.")
    if st.button("Go to Upload"):
        st.switch_page("pages/1_Upload.py")
    st.stop()

try:
    qa_data = st.session_state.api_client.get_qa_queue(job_id)
    
    if 'error' in qa_data:
        st.error(f"Failed to load QA queue: {qa_data['error']}")
        st.stop()
    
    qa_items = qa_data.get('qa_items', [])
    
    st.markdown(f"### {len(qa_items)} Providers Requiring Review")
    st.markdown("---")
    
    if not qa_items:
        st.success("No providers require QA review at this time!")
        
        col1, col2 = st.columns(2)
        with col1:
            if st.button("View All Results", use_container_width=True):
                st.switch_page("pages/3_Validation_Results.py")
        with col2:
            if st.button("Export Data", use_container_width=True):
                st.switch_page("pages/5_Export.py")
        st.stop()
    
    for i, item in enumerate(qa_items):
        provider = item.get('provider', {})
        fields_needing_review = item.get('fields_needing_review', [])
        
        with st.expander(
            f"**{provider.get('name', 'Unknown Provider')}** - ID: {provider.get('provider_id', 'N/A')}",
            expanded=(i == 0)
        ):
            col1, col2 = st.columns([2, 1])
            
            with col1:
                st.markdown("#### Provider Information")
                st.text(f"NPI: {provider.get('npi', 'N/A')}")
                st.text(f"Specialty: {provider.get('specialty', 'N/A')}")
                st.text(f"Phone: {provider.get('phone', 'N/A')}")
                st.text(f"Address: {provider.get('address', 'N/A')}")
            
            with col2:
                st.markdown("#### Quick Actions")
                
                if st.button("Approve All", key=f"approve_all_{i}", use_container_width=True):
                    approved_values = {}
                    for field in fields_needing_review:
                        approved_values[field.get('field_name', '')] = field.get('candidate_value', '')
                    
                    result = st.session_state.api_client.approve_provider(
                        provider.get('id', ''),
                        approved_values
                    )
                    
                    if 'error' not in result:
                        st.success("Provider approved!")
                        st.rerun()
                    else:
                        st.error(f"Failed to approve: {result['error']}")
            
            if fields_needing_review:
                st.markdown("---")
                st.markdown("#### Fields Requiring Review")
                
                approved_values = {}
                
                for field in fields_needing_review:
                    field_name = field.get('field_name', 'Unknown')
                    
                    st.markdown(f"**{field_name.title()}**")
                    
                    fcol1, fcol2, fcol3 = st.columns([2, 2, 1])
                    
                    with fcol1:
                        st.text(f"Original: {field.get('original_value', 'N/A')}")
                    
                    with fcol2:
                        candidate = field.get('candidate_value', '')
                        new_value = st.text_input(
                            "Validated Value",
                            value=candidate,
                            key=f"field_{i}_{field_name}",
                            label_visibility="collapsed"
                        )
                        approved_values[field_name] = new_value
                    
                    with fcol3:
                        conf = field.get('confidence_score', 0)
                        color = get_status_color('qa_required' if conf < 0.8 else 'validated')
                        st.markdown(f"""
                        <div style="text-align: center; padding: 8px;">
                            <span style="font-size: 18px; font-weight: bold;">{format_confidence(conf)}</span>
                        </div>
                        """, unsafe_allow_html=True)
                    
                    st.markdown("---")
                
                if st.button("Save Changes", key=f"save_{i}", type="primary", use_container_width=True):
                    result = st.session_state.api_client.approve_provider(
                        provider.get('id', ''),
                        approved_values
                    )
                    
                    if 'error' not in result:
                        st.success("Changes saved and provider approved!")
                        st.rerun()
                    else:
                        st.error(f"Failed to save: {result['error']}")

except Exception as e:
    st.error(f"Error loading QA queue: {str(e)}")
