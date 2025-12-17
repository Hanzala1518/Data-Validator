"""
🏥 VALIDATION RESULTS - Holographic Data Matrix
Futuristic healthcare data visualization
"""
import streamlit as st
import os
import sys
import pandas as pd

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))

st.set_page_config(
    page_title="Validation Results - Provider Validation",
    page_icon="✅",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Import custom healthcare styles
from frontend.utils.custom_styles import (
    get_healthcare_styles,
    get_animated_background,
    get_holographic_card
)
from frontend.utils.api_client import get_api_client
from frontend.components.provider_card import render_provider_card
from frontend.utils.formatters import format_status, format_confidence

try:
    from st_aggrid import AgGrid, GridOptionsBuilder, GridUpdateMode
    AGGRID_AVAILABLE = True
except ImportError:
    AGGRID_AVAILABLE = False

# Inject stunning healthcare styles
st.markdown(get_healthcare_styles(), unsafe_allow_html=True)
st.markdown(get_animated_background(), unsafe_allow_html=True)

# Custom data matrix styles
st.markdown("""
<style>
/* Holographic data grid styling */
.data-matrix-container {
    background: linear-gradient(135deg, rgba(0, 20, 40, 0.9), rgba(0, 40, 60, 0.7));
    border: 1px solid rgba(0, 212, 255, 0.3);
    border-radius: 16px;
    padding: 1.5rem;
    margin: 1rem 0;
    position: relative;
    overflow: hidden;
}

.data-matrix-container::before {
    content: '';
    position: absolute;
    top: 0;
    left: 0;
    right: 0;
    height: 1px;
    background: linear-gradient(90deg, transparent, #00D4FF, transparent);
    animation: scanLine 2s linear infinite;
}

@keyframes scanLine {
    0% { top: 0; }
    100% { top: 100%; }
}

/* Filter controls styling */
.filter-control {
    background: rgba(255,255,255,0.05);
    border: 1px solid rgba(0, 212, 255, 0.2);
    border-radius: 12px;
    padding: 1rem;
}

/* Status badges in table */
.status-validated { color: #00FF88; }
.status-pending { color: #FFB347; }
.status-rejected { color: #FF6B6B; }
.status-qa_required { color: #9333EA; }
.status-processing { color: #00D4FF; }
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
        background: linear-gradient(135deg, #00FF88, #00D4FF);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        margin-bottom: 0.5rem;
    ">✅ Holographic Data Matrix</h1>
    <p style="color: rgba(255,255,255,0.7); font-size: 1.1rem;">
        Advanced provider validation results • Interactive data exploration
    </p>
</div>
""", unsafe_allow_html=True)

# Decorative line
st.markdown("""
<div style="
    height: 2px;
    background: linear-gradient(90deg, transparent, #00FF88, #00D4FF, #00FF88, transparent);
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
        <div style="font-size: 4rem; margin-bottom: 1rem;">📊</div>
        <h2 style="color: #FFB347; margin-bottom: 0.5rem;">No Active Mission</h2>
        <p style="color: rgba(255,255,255,0.7);">Initialize a validation job to view results</p>
    </div>
    """, unsafe_allow_html=True)
    
    if st.button("🚀 Go to Upload", type="primary", use_container_width=True):
        st.switch_page("pages/1_Upload.py")
    st.stop()

# ========================================
# 🔍 FILTER CONTROLS
# ========================================
st.markdown("""
<div style="
    display: flex;
    align-items: center;
    gap: 0.75rem;
    margin-bottom: 1rem;
">
    <span style="font-size: 1.25rem;">🔬</span>
    <span style="font-size: 1.1rem; font-weight: 600; color: white;">Data Filters</span>
</div>
""", unsafe_allow_html=True)

col1, col2 = st.columns([1, 3])

with col1:
    status_filter = st.selectbox(
        "📊 Filter by Status",
        options=["All", "validated", "qa_required", "rejected", "pending", "processing"],
        index=0
    )

with col2:
    search_term = st.text_input(
        "🔍 Search Providers",
        placeholder="Enter name, NPI, or provider ID..."
    )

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
        st.error(f"❌ Failed to load providers: {providers_data['error']}")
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
    
    # Results count badge
    st.markdown(f"""
    <div style="
        display: inline-flex;
        align-items: center;
        gap: 0.5rem;
        background: rgba(0, 212, 255, 0.1);
        border: 1px solid rgba(0, 212, 255, 0.3);
        border-radius: 30px;
        padding: 0.5rem 1.25rem;
        margin: 1rem 0;
    ">
        <span style="color: #00D4FF; font-size: 1.25rem; font-weight: 700;">{len(providers)}</span>
        <span style="color: rgba(255,255,255,0.7);">providers found</span>
    </div>
    """, unsafe_allow_html=True)
    
    if not providers:
        st.markdown("""
        <div class="healthcare-card" style="text-align: center; padding: 2rem;">
            <div style="font-size: 3rem; margin-bottom: 1rem;">🔎</div>
            <p style="color: rgba(255,255,255,0.7);">No providers match your criteria</p>
        </div>
        """, unsafe_allow_html=True)
        st.stop()
    
    # ========================================
    # 📋 DATA MATRIX TABLE
    # ========================================
    st.markdown("""
    <div style="
        display: flex;
        align-items: center;
        gap: 0.75rem;
        margin: 1.5rem 0 1rem 0;
    ">
        <span style="font-size: 1.25rem;">📋</span>
        <span style="font-size: 1.1rem; font-weight: 600; color: white;">Provider Data Matrix</span>
    </div>
    """, unsafe_allow_html=True)
    
    # Build table data
    table_data = []
    for p in providers:
        fields = p.get('validation_fields', [])
        avg_conf = 0
        if fields:
            avg_conf = sum(f.get('confidence_score', 0) for f in fields) / len(fields)
        
        status = p.get('status', '')
        status_emoji = "⏳"
        if status == 'validated':
            status_emoji = "✅"
        elif status == 'rejected':
            status_emoji = "❌"
        elif status == 'qa_required':
            status_emoji = "🔍"
        elif status == 'processing':
            status_emoji = "⚡"
        
        table_data.append({
            'ID': p.get('provider_id', ''),
            'Name': p.get('name', ''),
            'NPI': p.get('npi', '') or 'N/A',
            'Specialty': (p.get('specialty', '') or '')[:25] + ('...' if len(p.get('specialty', '') or '') > 25 else ''),
            'Status': f"{status_emoji} {status.upper()}",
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
            height=400,
            theme='alpine-dark'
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
                st.markdown("""
                <div style="
                    height: 2px;
                    background: linear-gradient(90deg, transparent, #9333EA, transparent);
                    margin: 2rem 0;
                "></div>
                """, unsafe_allow_html=True)
                
                st.markdown("""
                <div style="
                    display: flex;
                    align-items: center;
                    gap: 0.75rem;
                    margin-bottom: 1rem;
                ">
                    <span style="font-size: 1.5rem;">🔮</span>
                    <span style="font-size: 1.25rem; font-weight: 600; color: white;">Provider Details</span>
                </div>
                """, unsafe_allow_html=True)
                
                st.markdown(get_holographic_card(), unsafe_allow_html=True)
                render_provider_card(
                    selected_provider,
                    selected_provider.get('validation_fields', [])
                )
    else:
        # Fallback styled dataframe
        st.dataframe(
            df.drop(columns=['_id']),
            use_container_width=True,
            height=400,
            hide_index=True
        )
        
        st.markdown("""
        <div style="
            display: flex;
            align-items: center;
            gap: 0.75rem;
            margin: 1.5rem 0 1rem 0;
        ">
            <span style="font-size: 1.25rem;">👤</span>
            <span style="font-size: 1rem; font-weight: 600; color: white;">Select Provider for Details</span>
        </div>
        """, unsafe_allow_html=True)
        
        selected_idx = st.selectbox(
            "Choose a provider",
            options=range(len(providers)),
            format_func=lambda i: f"🏥 {providers[i].get('name', 'Unknown')} ({providers[i].get('provider_id', '')})",
            label_visibility="collapsed"
        )
        
        if selected_idx is not None:
            selected_provider = providers[selected_idx]
            
            st.markdown("""
            <div style="
                height: 2px;
                background: linear-gradient(90deg, transparent, #9333EA, transparent);
                margin: 2rem 0;
            "></div>
            """, unsafe_allow_html=True)
            
            st.markdown(get_holographic_card(), unsafe_allow_html=True)
            render_provider_card(
                selected_provider,
                selected_provider.get('validation_fields', [])
            )

except Exception as e:
    st.error(f"❌ Error loading results: {str(e)}")
