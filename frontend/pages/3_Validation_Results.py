import streamlit as st
import os
import sys
import pandas as pd

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))

st.set_page_config(
    page_title="Validation Results - Provider Validation",
    page_icon="✅",
    layout="wide"
)

from frontend.utils.api_client import get_api_client
from frontend.components.provider_card import render_provider_card
from frontend.utils.formatters import format_status, format_confidence

try:
    from st_aggrid import AgGrid, GridOptionsBuilder, GridUpdateMode
    AGGRID_AVAILABLE = True
except ImportError:
    AGGRID_AVAILABLE = False

if 'api_client' not in st.session_state:
    st.session_state.api_client = get_api_client()

st.title("✅ Validation Results")
st.markdown("---")

job_id = st.session_state.get('job_id')

if not job_id:
    st.warning("No active job selected. Please upload data first.")
    if st.button("Go to Upload"):
        st.switch_page("pages/1_Upload.py")
    st.stop()

col1, col2 = st.columns([1, 3])

with col1:
    status_filter = st.selectbox(
        "Filter by Status",
        options=["All", "validated", "qa_required", "rejected", "pending", "processing"],
        index=0
    )

with col2:
    search_term = st.text_input("Search by name or NPI", placeholder="Enter search term...")

try:
    params = {"limit": 100, "offset": 0}
    if status_filter != "All":
        params["status"] = status_filter
    
    providers_data = st.session_state.api_client.get_job_providers(
        job_id,
        limit=params["limit"],
        offset=params["offset"],
        status=params.get("status")
    )
    
    if 'error' in providers_data:
        st.error(f"Failed to load providers: {providers_data['error']}")
        st.stop()
    
    providers = providers_data.get('providers', [])
    
    if search_term:
        search_lower = search_term.lower()
        providers = [
            p for p in providers
            if search_lower in p.get('name', '').lower() or
               search_lower in p.get('npi', '').lower() or
               search_lower in p.get('provider_id', '').lower()
        ]
    
    st.markdown(f"**Showing {len(providers)} providers**")
    st.markdown("---")
    
    if not providers:
        st.info("No providers found matching your criteria")
        st.stop()
    
    table_data = []
    for p in providers:
        fields = p.get('validation_fields', [])
        avg_conf = 0
        if fields:
            avg_conf = sum(f.get('confidence_score', 0) for f in fields) / len(fields)
        
        table_data.append({
            'ID': p.get('provider_id', ''),
            'Name': p.get('name', ''),
            'NPI': p.get('npi', ''),
            'Specialty': p.get('specialty', '')[:30] if p.get('specialty') else '',
            'Status': format_status(p.get('status', '')),
            'Confidence': f"{avg_conf:.0%}",
            '_id': p.get('id', '')
        })
    
    df = pd.DataFrame(table_data)
    
    if AGGRID_AVAILABLE:
        gb = GridOptionsBuilder.from_dataframe(df.drop(columns=['_id']))
        gb.configure_selection(selection_mode='single', use_checkbox=True)
        gb.configure_pagination(paginationAutoPageSize=True)
        gb.configure_default_column(filterable=True, sorteable=True)
        grid_options = gb.build()
        
        grid_response = AgGrid(
            df.drop(columns=['_id']),
            gridOptions=grid_options,
            update_mode=GridUpdateMode.SELECTION_CHANGED,
            fit_columns_on_grid_load=True,
            height=400
        )
        
        selected_rows = grid_response['selected_rows']
        
        if selected_rows is not None and len(selected_rows) > 0:
            selected_row = selected_rows.iloc[0] if hasattr(selected_rows, 'iloc') else selected_rows[0]
            selected_id = selected_row.get('ID', '')
            
            selected_provider = next(
                (p for p in providers if p.get('provider_id') == selected_id),
                None
            )
            
            if selected_provider:
                st.markdown("---")
                st.markdown("### Provider Details")
                render_provider_card(
                    selected_provider,
                    selected_provider.get('validation_fields', [])
                )
    else:
        st.dataframe(df.drop(columns=['_id']), use_container_width=True, height=400)
        
        selected_idx = st.selectbox(
            "Select a provider to view details",
            options=range(len(providers)),
            format_func=lambda i: f"{providers[i].get('name', 'Unknown')} ({providers[i].get('provider_id', '')})"
        )
        
        if selected_idx is not None:
            selected_provider = providers[selected_idx]
            st.markdown("---")
            st.markdown("### Provider Details")
            render_provider_card(
                selected_provider,
                selected_provider.get('validation_fields', [])
            )

except Exception as e:
    st.error(f"Error loading results: {str(e)}")
