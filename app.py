import streamlit as st
import pandas as pd
import io
import zipfile
from typing import List, Dict
from presidio_analyzer import AnalyzerEngine
from presidio_anonymizer import AnonymizerEngine
from docx import Document

st.set_page_config(
    page_title="Note De-identifier",
    page_icon="🔒",
    layout="wide"
)

# Security warning banner
st.error("⚠️ **SECURITY WARNING**: This application is for LOCAL USE ONLY. Do not deploy to cloud services or share PHI/sensitive data online. Run locally to protect patient privacy and comply with HIPAA regulations.")

class NoteDeidentifier:
    def __init__(self):
        self.analyzer = AnalyzerEngine()
        self.anonymizer = AnonymizerEngine()
    
    def analyze_text(self, text: str) -> List[Dict]:
        results = self.analyzer.analyze(
            text=text,
            entities=[
                "PERSON", "EMAIL_ADDRESS", "PHONE_NUMBER", 
                "DATE_TIME", "LOCATION", "MEDICAL_LICENSE",
                "US_SSN", "CREDIT_CARD", "IP_ADDRESS"
            ],
            language='en'
        )
        return results
    
    def anonymize_text(self, text: str) -> str:
        analyzer_results = self.analyze_text(text)
        anonymized_result = self.anonymizer.anonymize(
            text=text,
            analyzer_results=analyzer_results
        )
        return anonymized_result.text

def read_file_content(uploaded_file) -> str:
    if uploaded_file.type == "text/plain":
        return str(uploaded_file.read(), "utf-8")
    elif uploaded_file.type == "application/vnd.openxmlformats-officedocument.wordprocessingml.document":
        doc = Document(uploaded_file)
        return "\n".join([paragraph.text for paragraph in doc.paragraphs])
    else:
        st.error(f"Unsupported file type: {uploaded_file.type}")
        return ""

def main():
    st.title("🔒 Note De-identifier")
    st.markdown("Upload clinical notes or documents to automatically remove personally identifiable information (PII).")
    
    deidentifier = NoteDeidentifier()
    
    uploaded_files = st.file_uploader(
        "Choose files to de-identify",
        type=['txt', 'docx'],
        accept_multiple_files=True,
        help="Supported formats: .txt, .docx"
    )
    
    if uploaded_files:
        st.subheader(f"Processing {len(uploaded_files)} file(s)")
        
        processed_files = []
        
        for uploaded_file in uploaded_files:
            with st.expander(f"📄 {uploaded_file.name}"):
                content = read_file_content(uploaded_file)
                
                if content:
                    col1, col2 = st.columns(2)
                    
                    with col1:
                        st.markdown("**Original Text:**")
                        st.text_area("", content, height=300, key=f"original_{uploaded_file.name}")
                    
                    with col2:
                        st.markdown("**De-identified Text:**")
                        with st.spinner("De-identifying..."):
                            deidentified_content = deidentifier.anonymize_text(content)
                        st.text_area("", deidentified_content, height=300, key=f"deidentified_{uploaded_file.name}")
                    
                    processed_files.append({
                        'filename': uploaded_file.name,
                        'original': content,
                        'deidentified': deidentified_content
                    })
        
        if processed_files:
            st.subheader("📥 Download Results")
            
            if len(processed_files) == 1:
                file_data = processed_files[0]
                st.download_button(
                    label=f"Download {file_data['filename']} (De-identified)",
                    data=file_data['deidentified'],
                    file_name=f"deidentified_{file_data['filename']}",
                    mime="text/plain"
                )
            else:
                zip_buffer = io.BytesIO()
                with zipfile.ZipFile(zip_buffer, 'w', zipfile.ZIP_DEFLATED) as zip_file:
                    for file_data in processed_files:
                        zip_file.writestr(
                            f"deidentified_{file_data['filename']}", 
                            file_data['deidentified']
                        )
                
                st.download_button(
                    label="Download All De-identified Files (ZIP)",
                    data=zip_buffer.getvalue(),
                    file_name="deidentified_notes.zip",
                    mime="application/zip"
                )
    
    st.sidebar.markdown("## ⚠️ Security Notice")
    st.sidebar.error("**LOCAL USE ONLY** - Never deploy to cloud or share PHI online")
    
    st.sidebar.markdown("## ℹ️ About")
    st.sidebar.markdown(
        """
        This tool automatically detects and removes:
        - Names (PERSON)
        - Email addresses
        - Phone numbers
        - Dates and times
        - Locations
        - Medical license numbers
        - Social Security Numbers
        - Credit card numbers
        - IP addresses
        
        **Important:** 
        - This tool provides automated de-identification but should be reviewed for accuracy
        - For PHI/HIPAA compliance, use only on local machines
        - Never upload sensitive data to cloud-hosted versions
        """
    )

if __name__ == "__main__":
    main()