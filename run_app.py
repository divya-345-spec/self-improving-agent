import os
import subprocess
import sys

# Get base directory (where the exe/script is located)
BASE_DIR = os.path.dirname(sys.executable) if getattr(sys, 'frozen', False) else os.path.dirname(os.path.abspath(__file__))

# Go one level up if running from dist/
APP_DIR = os.path.abspath(os.path.join(BASE_DIR, ".."))

app_path = os.path.join(APP_DIR, "app.py")

# Run streamlit with correct path
subprocess.run(["streamlit", "run", app_path])
