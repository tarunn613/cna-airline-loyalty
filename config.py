from __future__ import annotations
import os
from pathlib import Path

# --- Project root = the folder THIS file lives in 
PROJECT_ROOT = Path(__file__).resolve().parent

# --- Core folders (each can be overridden by an environment variable) ---------
DATA_DIR      = Path(os.environ.get("CNA_DATA_DIR",      PROJECT_ROOT / "data"))
RAW_DIR       = Path(os.environ.get("CNA_RAW_DIR",       DATA_DIR / "raw"))
PROCESSED_DIR = Path(os.environ.get("CNA_PROCESSED_DIR", DATA_DIR / "processed"))
IMG_DIR       = Path(os.environ.get("CNA_IMG_DIR",       PROCESSED_DIR / "images"))
DASHBOARD_DIR = PROJECT_ROOT / "dashboard"

# --- Create output folders if they don't exist yet 

for _d in (PROCESSED_DIR, IMG_DIR):
    _d.mkdir(parents=True, exist_ok=True)


RAW_PATH     = str(RAW_DIR)         # Phase 1 reads the four raw CSVs from here
DATA_PATH    = str(PROCESSED_DIR)   # Phases 2-7 read prior phase outputs from here
OUTPUT_PATH  = str(PROCESSED_DIR)   # Phase 1 writes cleaned data here
OUT_PATH_CSV = str(PROCESSED_DIR)   # CSV outputs
OUT_PATH_IMG = str(IMG_DIR)         # chart image outputs

# --- Run `python config.py` to verify the resolved paths 
if __name__ == "__main__":
    print("Resolved paths:")
    print("  PROJECT_ROOT :", PROJECT_ROOT)
    print("  RAW_DIR      :", RAW_DIR)
    print("  PROCESSED_DIR:", PROCESSED_DIR)
    print("  IMG_DIR      :", IMG_DIR)
    print("\nRaw folder exists:", RAW_DIR.exists())
