from pathlib import Path

# Main project directory
BASE_DIR = Path(__file__).resolve().parent.parent

# Data directories
DATA_DIR = BASE_DIR / "data"
RAW_DATA_DIR = DATA_DIR / "raw"
PROCESSED_DATA_DIR = DATA_DIR / "processed"
EXTERNAL_DATA_DIR = DATA_DIR / "external"

# Project directories
MODEL_DIR = BASE_DIR / "models"
REPORT_DIR = BASE_DIR / "reports"

# Database
DATABASE_PATH = BASE_DIR / "creatoriQ.db"

# Project information
PROJECT_NAME = "CreatorIQ"
PROJECT_VERSION = "1.0.0"

print(f"Project: {PROJECT_NAME}")
print(f"Project Directory: {BASE_DIR}")