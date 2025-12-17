"""
🏥 QA QUEUE - Neural Synapse Review Station
Futuristic healthcare review interface
"""
import streamlit as st
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))

st.set_page_config(
    page_title="QA Queue - Provider Validation",
    page_icon="🧠",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Import custom healthcare styles
from frontend.utils.custom_styles import (
    get_healthcare_styles,
    get_animated_background
)
from frontend.utils.api_client import get_api_client
from frontend.utils.formatters import format_confidence, get_status_color

# Inject stunning healthcare styles
st.markdown(get_healthcare_styles(), unsafe_allow_html=True)
st.markdown(get_animated_background(), unsafe_allow_html=True)

# Custom QA Queue styles
st.markdown("""
<style>
/* Neural synapse animation */
.neural-header {
    position: relative;
    padding: 1rem 0;
}

.neural-header::before,
.neural-header::after {
    content: '';
    position: absolute;
    width: 100px;
    height: 2px;
    top: 50%;
}

.neural-header::before {
    left: 0;
    background: linear-gradient(90deg, #9333EA, transparent);
}

.neural-header::after {
    right: 0;
    background: linear-gradient(90deg, transparent, #9333EA);
}

/* QA Item Card */
.qa-item-card {
    background: linear-gradient(135deg, rgba(147, 51, 234, 0.15), rgba(99, 102, 241, 0.1));
    border: 1px solid rgba(147, 51, 234, 0.3);
    border-radius: 16px;
    padding: 1.5rem;
    margin-bottom: 1rem;
    position: relative;
    overflow: hidden;
}

.qa-item-card::before {
    content: '';
    position: absolute;
    top: 0;
    left: 0;
    right: 0;
    height: 3px;
    background: linear-gradient(90deg, #9333EA, #6366F1, #9333EA);
}

/* Field review container */
.field-review {
    background: rgba(0, 0, 0, 0.2);
    border: 1px solid rgba(255, 255, 255, 0.1);
    border-radius: 12px;
    padding: 1rem;
    margin: 0.75rem 0;
}

/* Confidence meter */
.confidence-meter {
    position: relative;
    height: 8px;
    background: rgba(255, 255, 255, 0.1);
    border-radius: 4px;
    overflow: hidden;
    margin-top: 0.5rem;
}

.confidence-fill {
    height: 100%;
    border-radius: 4px;
    transition: width 0.5s ease;
}

/* Pulse dot for items needing attention */
@keyframes attentionPulse {
    0%, 100% { transform: scale(1); opacity: 1; }
    50% { transform: scale(1.5); opacity: 0.5; }
}

.attention-dot {
    width: 12px;
    height: 12px;
    background: #FFB347;
    border-radius: 50%;
    animation: attentionPulse 2s ease-in-out infinite;
    display: inline-block;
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
        background: linear-gradient(135deg, #9333EA, #6366F1, #EC4899);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        margin-bottom: 0.5rem;
    ">🧠 Neural Synapse Review Station</h1>
    <p style="color: rgba(255,255,255,0.7); font-size: 1.1rem;">
        Human-in-the-loop quality assurance • Confidence verification
    </p>
</div>
""", unsafe_allow_html=True)

# Decorative line
st.markdown("""
<div style="
    height: 2px;
    background: linear-gradient(90deg, transparent, #9333EA, #6366F1, #9333EA, transparent);
    margin: 1rem 0 2rem 0;
"></div>
""", unsafe_allow_html=True)

job_id = st.session_state.get('job_id')

if not job_id:
    st.markdown("""
    <div style="
        text-align: center;
        padding: 3rem;
        background: linear-gradient(135deg, rgba(147, 51, 234, 0.1), rgba(99, 102, 241, 0.05));
        border: 1px solid rgba(147, 51, 234, 0.3);
        border-radius: 20px;
    ">
        <div style="font-size: 4rem; margin-bottom: 1rem;">🧠</div>
        <h2 style="color: #9333EA; margin-bottom: 0.5rem;">No Active Mission</h2>
        <p style="color: rgba(255,255,255,0.7);">Initialize a validation job to access the review queue</p>
    </div>
    """, unsafe_allow_html=True)
    
    if st.button("🚀 Go to Upload", type="primary", use_container_width=True):
        st.switch_page("pages/1_Upload.py")
    st.stop()

try:
    qa_data = st.session_state.api_client.get_qa_queue(job_id)
    
    if 'error' in qa_data:
        st.error(f"❌ Failed to load QA queue: {qa_data['error']}")
        st.stop()
    
    qa_items = qa_data.get('qa_items', [])
    
    # Queue status display
    if qa_items:
        st.markdown(f"""
        <div style="
            display: flex;
            align-items: center;
            justify-content: center;
            gap: 1rem;
            padding: 1rem 2rem;
            background: linear-gradient(135deg, rgba(255, 179, 71, 0.15), rgba(255, 140, 0, 0.1));
            border: 1px solid rgba(255, 179, 71, 0.3);
            border-radius: 50px;
            margin-bottom: 2rem;
        ">
            <div class="attention-dot"></div>
            <span style="color: #FFB347; font-size: 1.25rem; font-weight: 600;">{len(qa_items)}</span>
            <span style="color: rgba(255,255,255,0.8);">providers requiring human review</span>
        </div>
        """, unsafe_allow_html=True)
    else:
        st.markdown("""
        <div style="
            text-align: center;
            padding: 3rem;
            background: linear-gradient(135deg, rgba(0, 255, 136, 0.1), rgba(0, 212, 255, 0.05));
            border: 1px solid rgba(0, 255, 136, 0.3);
            border-radius: 20px;
            margin-bottom: 2rem;
        ">
            <div style="font-size: 4rem; margin-bottom: 1rem;">✨</div>
            <h2 style="color: #00FF88; margin-bottom: 0.5rem;">All Clear!</h2>
            <p style="color: rgba(255,255,255,0.7);">No providers require QA review at this time</p>
        </div>
        """, unsafe_allow_html=True)
        
        col1, col2 = st.columns(2)
        with col1:
            if st.button("📋 View All Results", use_container_width=True):
                st.switch_page("pages/3_Validation_Results.py")
        with col2:
            if st.button("📤 Export Data", use_container_width=True):
                st.switch_page("pages/5_Export.py")
        st.stop()
    
    # ========================================
    # 📝 QA ITEMS LIST
    # ========================================
    for i, item in enumerate(qa_items):
        provider = item.get('provider', {})
        fields_needing_review = item.get('fields_needing_review', [])
        
        # Calculate average confidence
        avg_conf = 0
        if fields_needing_review:
            avg_conf = sum(f.get('confidence_score', 0) for f in fields_needing_review) / len(fields_needing_review)
        
        conf_color = "#FF6B6B" if avg_conf < 0.5 else "#FFB347" if avg_conf < 0.8 else "#00FF88"
        
        with st.expander(
            f"🏥 {provider.get('name', 'Unknown Provider')} • ID: {provider.get('provider_id', 'N/A')} • {len(fields_needing_review)} fields",
            expanded=(i == 0)
        ):
            # Provider info header
            st.markdown(f"""
            <div style="
                background: linear-gradient(135deg, rgba(147, 51, 234, 0.1), rgba(99, 102, 241, 0.05));
                border-radius: 12px;
                padding: 1rem;
                margin-bottom: 1rem;
                display: flex;
                justify-content: space-between;
                align-items: center;
            ">
                <div>
                    <div style="color: white; font-size: 1.1rem; font-weight: 600;">{provider.get('name', 'Unknown')}</div>
                    <div style="color: rgba(255,255,255,0.6); font-size: 0.9rem; margin-top: 0.25rem;">
                        NPI: {provider.get('npi', 'N/A')} • {provider.get('specialty', 'N/A')}
                    </div>
                </div>
                <div style="text-align: right;">
                    <div style="color: {conf_color}; font-size: 1.5rem; font-weight: 700;">{avg_conf:.0%}</div>
                    <div style="color: rgba(255,255,255,0.5); font-size: 0.75rem;">AVG CONFIDENCE</div>
                </div>
            </div>
            """, unsafe_allow_html=True)
            
            col1, col2 = st.columns([3, 1])
            
            with col2:
                st.markdown("#### ⚡ Quick Actions")
                
                if st.button("✅ Approve All", key=f"approve_all_{i}", use_container_width=True):
                    approved_values = {}
                    for field in fields_needing_review:
                        approved_values[field.get('field_name', '')] = field.get('candidate_value', '')
                    
                    result = st.session_state.api_client.approve_provider(
                        provider.get('id', ''),
                        approved_values
                    )
                    
                    if 'error' not in result:
                        st.success("✅ Provider approved!")
                        st.rerun()
                    else:
                        st.error(f"❌ Failed: {result['error']}")
            
            with col1:
                if fields_needing_review:
                    st.markdown("""
                    <div style="
                        display: flex;
                        align-items: center;
                        gap: 0.5rem;
                        margin-bottom: 1rem;
                    ">
                        <span style="font-size: 1.1rem;">🔬</span>
                        <span style="font-size: 1rem; font-weight: 600; color: white;">Fields Requiring Verification</span>
                    </div>
                    """, unsafe_allow_html=True)
                    
                    approved_values = {}
                    
                    for field in fields_needing_review:
                        field_name = field.get('field_name', 'Unknown')
                        conf = field.get('confidence_score', 0)
                        conf_pct = int(conf * 100)
                        
                        # Determine confidence color
                        if conf < 0.5:
                            field_conf_color = "#FF6B6B"
                        elif conf < 0.8:
                            field_conf_color = "#FFB347"
                        else:
                            field_conf_color = "#00FF88"
                        
                        st.markdown(f"""
                        <div style="
                            background: rgba(0, 0, 0, 0.2);
                            border: 1px solid rgba(255, 255, 255, 0.1);
                            border-radius: 12px;
                            padding: 1rem;
                            margin-bottom: 0.75rem;
                        ">
                            <div style="display: flex; justify-content: space-between; align-items: center; margin-bottom: 0.5rem;">
                                <span style="color: #00D4FF; font-weight: 600; text-transform: uppercase; font-size: 0.85rem;">{field_name}</span>
                                <span style="color: {field_conf_color}; font-weight: 600;">{conf_pct}%</span>
                            </div>
                            <div style="
                                height: 4px;
                                background: rgba(255, 255, 255, 0.1);
                                border-radius: 2px;
                                overflow: hidden;
                                margin-bottom: 0.75rem;
                            ">
                                <div style="
                                    width: {conf_pct}%;
                                    height: 100%;
                                    background: linear-gradient(90deg, {field_conf_color}, {field_conf_color}88);
                                    border-radius: 2px;
                                "></div>
                            </div>
                            <div style="color: rgba(255,255,255,0.5); font-size: 0.8rem;">
                                Original: <span style="color: rgba(255,255,255,0.8);">{field.get('original_value', 'N/A')}</span>
                            </div>
                        </div>
                        """, unsafe_allow_html=True)
                        
                        candidate = field.get('candidate_value', '')
                        new_value = st.text_input(
                            f"Validated {field_name}",
                            value=candidate,
                            key=f"field_{i}_{field_name}",
                            label_visibility="collapsed"
                        )
                        approved_values[field_name] = new_value
                    
                    st.markdown("<div style='margin-top: 1rem;'></div>", unsafe_allow_html=True)
                    
                    if st.button("💾 Save & Approve", key=f"save_{i}", type="primary", use_container_width=True):
                        result = st.session_state.api_client.approve_provider(
                            provider.get('id', ''),
                            approved_values
                        )
                        
                        if 'error' not in result:
                            st.success("✅ Changes saved and provider approved!")
                            st.rerun()
                        else:
                            st.error(f"❌ Failed to save: {result['error']}")

except Exception as e:
    st.error(f"❌ Error loading QA queue: {str(e)}")
