import streamlit as st
import plotly.express as px
import plotly.graph_objects as go
from typing import Dict, Any


def render_metrics_cards(metrics: Dict[str, int], total: int, processed: int):
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.metric(
            label="Total Providers",
            value=total
        )
    
    with col2:
        st.metric(
            label="Processed",
            value=processed,
            delta=f"{(processed/total*100):.0f}%" if total > 0 else "0%"
        )
    
    with col3:
        st.metric(
            label="Auto-Approved",
            value=metrics.get('auto_approved', 0)
        )
    
    with col4:
        st.metric(
            label="QA Required",
            value=metrics.get('qa_required', 0)
        )


def render_status_pie_chart(metrics: Dict[str, int]):
    labels = ['Auto-Approved', 'QA Required', 'Rejected']
    values = [
        metrics.get('auto_approved', 0),
        metrics.get('qa_required', 0),
        metrics.get('rejected', 0)
    ]
    
    if sum(values) == 0:
        st.info("No data to display yet")
        return
    
    colors = ['#4CAF50', '#FF9800', '#F44336']
    
    fig = go.Figure(data=[go.Pie(
        labels=labels,
        values=values,
        hole=0.4,
        marker_colors=colors,
        textinfo='label+percent',
        textposition='outside'
    )])
    
    fig.update_layout(
        title="Validation Results Distribution",
        showlegend=True,
        legend=dict(orientation="h", yanchor="bottom", y=-0.1, xanchor="center", x=0.5),
        height=350,
        margin=dict(t=50, b=50, l=20, r=20)
    )
    
    st.plotly_chart(fig, use_container_width=True)


def render_progress_bar(progress: Dict[str, Any]):
    total = progress.get('total', 0)
    processed = progress.get('processed', 0)
    percentage = progress.get('percentage', 0)
    
    st.markdown("### Processing Progress")
    
    st.progress(percentage / 100 if percentage <= 100 else 1.0)
    st.caption(f"{processed} of {total} providers processed ({percentage:.1f}%)")


def render_confidence_histogram(providers: list):
    if not providers:
        st.info("No provider data available")
        return
    
    confidences = []
    for p in providers:
        fields = p.get('validation_fields', [])
        if fields:
            avg_conf = sum(f.get('confidence_score', 0) for f in fields) / len(fields)
            confidences.append(avg_conf * 100)
    
    if not confidences:
        st.info("No confidence data available")
        return
    
    fig = px.histogram(
        x=confidences,
        nbins=20,
        labels={'x': 'Confidence Score (%)', 'y': 'Count'},
        title='Confidence Score Distribution'
    )
    
    fig.update_layout(
        showlegend=False,
        height=300,
        margin=dict(t=50, b=50, l=50, r=20)
    )
    
    st.plotly_chart(fig, use_container_width=True)
