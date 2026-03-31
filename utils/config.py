import os

# Base Directory Setup
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# Define Paths
TEMP_DIR = os.path.join(BASE_DIR, "assets", "temp")
OUTPUT_DIR = os.path.join(BASE_DIR, "assets", "output")
LOG_DIR = os.path.join(BASE_DIR, "logs")

# Ensure required directories exist
os.makedirs(TEMP_DIR, exist_ok=True)
os.makedirs(OUTPUT_DIR, exist_ok=True)
os.makedirs(LOG_DIR, exist_ok=True)

# Define System Limits
MAX_FILE_SIZE_MB = 50
CHUNK_SIZE = 1000     # For text chunking
CHUNK_OVERLAP = 200   # For context overlap between chunks
