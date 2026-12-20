import subprocess
import time

print("Starting FastAPI Backend...")

backend = subprocess.Popen(
    ["uvicorn", "main:app", "--reload"],
    cwd="backend"
)

time.sleep(5)

print("Starting Streamlit Frontend...")

frontend = subprocess.Popen(
    ["streamlit", "run", "login.py"],
    cwd="frontend"
)

backend.wait()
frontend.wait()
