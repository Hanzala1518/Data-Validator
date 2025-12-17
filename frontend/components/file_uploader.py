import streamlit as st
import pandas as pd
from typing import Tuple, List, Any


def render_csv_uploader() -> Tuple[Any, pd.DataFrame]:
    st.markdown("### Upload Provider CSV")
    st.caption("Upload a CSV file containing provider information")
    
    csv_file = st.file_uploader(
        "Choose CSV file",
        type=['csv'],
        help="CSV file with columns: provider_id, name, address, phone, specialty, npi, license_number"
    )
    
    preview_df = None
    
    if csv_file is not None:
        try:
            preview_df = pd.read_csv(csv_file)
            csv_file.seek(0)
            
            st.success(f"Loaded {len(preview_df)} providers")
            
            with st.expander("Preview Data", expanded=True):
                st.dataframe(preview_df.head(10), use_container_width=True)
            
            st.markdown("**Detected Columns:**")
            st.text(", ".join(preview_df.columns.tolist()))
            
        except Exception as e:
            st.error(f"Error reading CSV: {str(e)}")
    
    return csv_file, preview_df


def render_pdf_uploader() -> List[Any]:
    st.markdown("### Upload Supporting Documents (Optional)")
    st.caption("Upload PDF files for OCR validation. Name files with provider IDs for automatic matching.")
    
    pdf_files = st.file_uploader(
        "Choose PDF files",
        type=['pdf', 'png', 'jpg', 'jpeg'],
        accept_multiple_files=True,
        help="PDF or image files containing provider credentials. Name format: <provider_id>.pdf"
    )
    
    if pdf_files:
        st.success(f"Uploaded {len(pdf_files)} document(s)")
        
        with st.expander("Uploaded Files"):
            for pdf in pdf_files:
                st.text(f"- {pdf.name} ({pdf.size / 1024:.1f} KB)")
    
    return pdf_files if pdf_files else []


def render_job_name_input() -> str:
    st.markdown("### Job Name")
    
    job_name = st.text_input(
        "Enter a name for this validation job",
        placeholder="e.g., Q4 2024 Provider Update",
        help="A descriptive name to identify this batch validation"
    )
    
    return job_name
