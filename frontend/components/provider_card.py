import streamlit as st
from typing import Dict, Any, List
from frontend.utils.formatters import format_confidence, format_status, get_status_color


def render_provider_card(provider: Dict[str, Any], validation_fields: List[Dict] = None):
    status = provider.get('status', 'pending')
    status_color = get_status_color(status)
    
    st.markdown(f"""
    <div style="border: 1px solid #ddd; border-radius: 8px; padding: 16px; margin-bottom: 16px;">
        <div style="display: flex; justify-content: space-between; align-items: center; margin-bottom: 12px;">
            <h3 style="margin: 0;">{provider.get('name', 'Unknown Provider')}</h3>
            <span style="background-color: {status_color}; color: white; padding: 4px 12px; border-radius: 12px; font-size: 12px;">
                {format_status(status)}
            </span>
        </div>
    </div>
    """, unsafe_allow_html=True)
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("**Provider ID:**")
        st.text(provider.get('provider_id', 'N/A'))
        
        st.markdown("**NPI:**")
        st.text(provider.get('npi', 'N/A'))
        
        st.markdown("**Phone:**")
        st.text(provider.get('phone', 'N/A'))
    
    with col2:
        st.markdown("**Specialty:**")
        st.text(provider.get('specialty', 'N/A'))
        
        st.markdown("**License:**")
        st.text(provider.get('license_number', 'N/A'))
        
        st.markdown("**Address:**")
        st.text(provider.get('address', 'N/A'))
    
    if validation_fields:
        st.markdown("---")
        st.markdown("#### Validation Details")
        
        for field in validation_fields:
            field_name = field.get('field_name', 'Unknown')
            with st.expander(f"{field_name.title()} Field"):
                fcol1, fcol2, fcol3 = st.columns([2, 2, 1])
                
                with fcol1:
                    st.markdown("**Original Value:**")
                    st.text(field.get('original_value', 'N/A') or 'N/A')
                
                with fcol2:
                    st.markdown("**Validated Value:**")
                    st.text(field.get('candidate_value', 'N/A') or 'N/A')
                
                with fcol3:
                    confidence = field.get('confidence_score', 0)
                    st.metric("Confidence", format_confidence(confidence))
                
                decision = field.get('decision', 'pending')
                decision_color = get_status_color(decision)
                st.markdown(f"""
                <span style="background-color: {decision_color}; color: white; padding: 2px 8px; border-radius: 8px; font-size: 11px;">
                    {format_status(decision)}
                </span>
                """, unsafe_allow_html=True)
                
                sources = field.get('sources_used', [])
                if sources:
                    if isinstance(sources, str):
                        import json
                        try:
                            sources = json.loads(sources)
                        except:
                            sources = [sources]
                    st.markdown(f"**Sources:** {', '.join(sources)}")


def render_provider_summary(provider: Dict[str, Any]):
    status = provider.get('status', 'pending')
    status_color = get_status_color(status)
    
    col1, col2, col3, col4 = st.columns([3, 2, 2, 1])
    
    with col1:
        st.markdown(f"**{provider.get('name', 'Unknown')}**")
        st.caption(f"ID: {provider.get('provider_id', 'N/A')}")
    
    with col2:
        st.text(provider.get('npi', 'N/A'))
    
    with col3:
        st.text(provider.get('specialty', 'N/A')[:20] if provider.get('specialty') else 'N/A')
    
    with col4:
        st.markdown(f"""
        <span style="background-color: {status_color}; color: white; padding: 2px 8px; border-radius: 8px; font-size: 11px;">
            {format_status(status)}
        </span>
        """, unsafe_allow_html=True)
