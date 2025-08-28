# EDW Team Demo - Note De-identifier

⚠️ **FOR LOCAL USE ONLY** - A Streamlit application for automatically de-identifying personally identifiable information (PII) from clinical notes and documents.

## 🔒 Security Notice

**IMPORTANT: This application is designed for LOCAL USE ONLY**
- Never deploy this application to cloud services (AWS, Azure, GCP, Streamlit Cloud, etc.)
- Do not upload PHI or sensitive patient data to any cloud-hosted version
- Run only on local, secure machines to maintain HIPAA compliance
- Ensure your local environment meets your organization's security requirements

## Features

- Upload multiple files (.txt, .docx)
- Automatic detection and removal of PII including:
  - Names, email addresses, phone numbers
  - Dates, locations, medical license numbers
  - SSNs, credit cards, IP addresses
- Side-by-side comparison of original vs de-identified text
- Bulk download as ZIP file

## Getting Started

1. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

2. Download the spaCy English model:
   ```bash
   python -m spacy download en_core_web_sm
   ```

3. Run the Streamlit app:
   ```bash
   streamlit run app.py
   ```

4. Open your browser to `http://localhost:8501`

## Usage

1. Upload one or more text or Word documents
2. Review the de-identified versions
3. Download individual files or all files as a ZIP

## ⚠️ Important Notes

- **LOCAL USE ONLY**: Never deploy to cloud services or share PHI online
- **Review Required**: Automated de-identification should be manually reviewed for accuracy
- **HIPAA Compliance**: Use only on approved, secure local machines
- **No Guarantees**: This tool provides assistance but does not guarantee complete de-identification

## Technology

Built using Microsoft Presidio for PII detection and Streamlit for the user interface.