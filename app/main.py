import streamlit as st
import os

from utils.logger import logger
from utils.config import MAX_FILE_SIZE_MB

def main():
    st.set_page_config(page_title="PDF to Video Converter", page_icon="🎥")
    
    st.title("PDF → Video")
    
    # File uploader
    uploaded_file = st.file_uploader("Upload a PDF document", type=["pdf"])
    
    if uploaded_file is not None:
        try:
            # Enforce max file size
            file_size_mb = uploaded_file.size / (1024 * 1024)
            if file_size_mb > MAX_FILE_SIZE_MB:
                st.error(f"File is too large! Size: {file_size_mb:.2f}MB. Max allowed size is {MAX_FILE_SIZE_MB}MB.")
                logger.warning(f"Rejected uploaded file due to size limit: {uploaded_file.name} ({file_size_mb:.2f}MB)")
                return
            
            st.success("File uploaded successfully! Ready for processing... (Backend logic coming up next)")
            logger.info(f"File uploaded successfully: {uploaded_file.name} ({file_size_mb:.2f}MB)")
            
        except Exception as e:
            st.error("An error occurred while processing the upload.")
            logger.error(f"Upload logic failed: {e}", exc_info=True)

if __name__ == "__main__":
    main()
