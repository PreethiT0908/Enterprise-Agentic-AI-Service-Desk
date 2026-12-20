import subprocess
import time

# Start FastAPI
backend = subprocess.Popen(
    ["uvicorn", "main:app", "--reload"],
    cwd="backend"
)

time.sleep(3)

# Start Streamlit
frontend = subprocess.Popen(
    ["streamlit", "run", "login.py"],
    cwd="frontend"
)

backend.wait()
frontend.wait()
