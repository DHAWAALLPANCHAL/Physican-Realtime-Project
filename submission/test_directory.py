import os
from pathlib import Path



DATA_DIR = Path(__file__).resolve().parent.parent / "data"




for files in DATA_DIR.glob("*.json"):
    print(f"Found data file: {files.name}")

