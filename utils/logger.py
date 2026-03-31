import logging
import os
from .config import LOG_DIR

# Define log file path
LOG_FILE = os.path.join(LOG_DIR, "app.log")

def setup_logger(name="document_explainer"):
    logger = logging.getLogger(name)
    
    # Avoid duplicate handlers if logger already initialized
    if not logger.hasHandlers():
        logger.setLevel(logging.INFO)
        
        # Create formatter
        formatter = logging.Formatter('%(asctime)s - %(name)s - %(levelname)s - %(message)s')
        
        # File handler to capture errors and info
        file_handler = logging.FileHandler(LOG_FILE)
        file_handler.setLevel(logging.INFO)
        file_handler.setFormatter(formatter)
        
        # Console handler (optional, but good for debugging)
        console_handler = logging.StreamHandler()
        console_handler.setLevel(logging.INFO)
        console_handler.setFormatter(formatter)
        
        # Add handlers
        logger.addHandler(file_handler)
        logger.addHandler(console_handler)
        
    return logger

# Default logger instance for direct import
logger = setup_logger()
