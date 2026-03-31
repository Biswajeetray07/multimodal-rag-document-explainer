import os
import sys
import subprocess
from dotenv import load_dotenv

# Let's load .env early so it's available for the entire session
load_dotenv()

from utils.logger import logger

def main():
    logger.info("Starting up the PDF to Video Application...")
    
    # Path to the streamlit app
    app_path = os.path.join(os.path.dirname(__file__), "app", "main.py")
    
    # Run the streamlit server
    try:
        logger.info(f"Triggering Streamlit run on {app_path}")
        subprocess.run([sys.executable, "-m", "streamlit", "run", app_path])
    except KeyboardInterrupt:
        logger.info("Application stopped by user (KeyboardInterrupt).")
    except Exception as e:
        logger.error(f"Error starting application: {e}", exc_info=True)

if __name__ == "__main__":
    main()
