import streamlit as st
import os
from dotenv import load_dotenv
from utils.ocr_utils import extract_text_from_file
from utils.ai_parser import extract_fields_with_ai
from utils.validator import validate_fields
import json
from datetime import datetime

# Load environment variables
load_dotenv()

# Page config
st.set_page_config(
    page_title="Smart Invoice Field Extractor",
    page_icon="📄",
    layout="wide"
)

def save_to_json(data):
    """Save extracted data to JSON file in data directory"""
    os.makedirs('data', exist_ok=True)
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    filename = f"data/invoice_{timestamp}.json"
    with open(filename, 'w') as f:
        json.dump(data, f, indent=2)
    return filename

def main():
    st.title("📄 Smart Invoice Field Extractor")
    st.subheader("Mini Cara AI clone — OCR + AI-driven field extraction for invoices.")
    
    # Initialize session state
    if 'extracted_data' not in st.session_state:
        st.session_state.extracted_data = None
    if 'validation_errors' not in st.session_state:
        st.session_state.validation_errors = []
    
    # File uploader
    uploaded_file = st.file_uploader(
        "Upload Invoice (PDF, PNG, JPG)",
        type=["pdf", "png", "jpg", "jpeg"]
    )
    
    # Extract fields button
    if st.button("🔍 Extract Fields") and uploaded_file is not None:
        with st.spinner("Processing your invoice..."):
            try:
                # Extract text using OCR
                extracted_text = extract_text_from_file(uploaded_file)
                
                # Extract fields using AI
                st.session_state.extracted_data = extract_fields_with_ai(extracted_text)
                
                # Validate fields
                st.session_state.validation_errors = validate_fields(st.session_state.extracted_data)
                
                # Save to JSON
                json_path = save_to_json(st.session_state.extracted_data)
                st.session_state.json_path = json_path
                
                st.success("✅ Fields extracted successfully!")
                
            except Exception as e:
                st.error(f"❌ An error occurred: {str(e)}")
    
    # Display extracted data
    if st.session_state.extracted_data:
        st.subheader("Extracted Fields")
        
        # Create a table from the extracted data
        data_for_display = {}
        for key, value in st.session_state.extracted_data.items():
            if value is None or value == '':
                data_for_display[f"❌ {key}"] = "MISSING"
            else:
                data_for_display[key] = value
        
        st.table(data_for_display)
        
        # Show validation errors
        if st.session_state.validation_errors:
            st.warning("⚠️ Some required fields are missing or invalid:")
            for error in st.session_state.validation_errors:
                st.error(error)
        
        # Download JSON button
        if st.button("💾 Download JSON"):
            with open(st.session_state.json_path, 'r') as f:
                json_data = json.load(f)
            st.download_button(
                label="Download JSON",
                data=json.dumps(json_data, indent=2),
                file_name=f"invoice_data_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json",
                mime="application/json"
            )

if __name__ == "__main__":
    main()
