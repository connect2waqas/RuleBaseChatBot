"""Launch the Streamlit app using an absolute path to avoid cwd issues."""
import subprocess
import sys
from pathlib import Path

APP = Path(__file__).resolve().parent / "app.py"
sys.exit(subprocess.call([sys.executable, "-m", "streamlit", "run", str(APP)]))
