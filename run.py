
import subprocess
import sys
import signal

processes = []

def shutdown(signum=None, frame=None):
    print("\nStopping SpamGuard AI...")

    for process in processes:
        if process.poll() is None:
            process.terminate()

    for process in processes:
        try:
            process.wait(timeout=5)
        except subprocess.TimeoutExpired:
            process.kill()

    sys.exit(0)


signal.signal(signal.SIGINT, shutdown)
signal.signal(signal.SIGTERM, shutdown)

backend = subprocess.Popen([
    sys.executable, "-m", "uvicorn",
    "src.main:app",
    "--host", "0.0.0.0",
    "--port", "8000"
])

processes.append(backend)

frontend = subprocess.Popen([
    sys.executable, "-m", "streamlit",
    "run", "app.py",
    "--server.address", "0.0.0.0",
    "--server.port", "8501"
])

processes.append(frontend)

print("SpamGuard AI is starting!")
print("Backend:  http://localhost:8000")
print("Frontend: http://localhost:8501")

try:
    while True:
        if backend.poll() is not None or frontend.poll() is not None:
            shutdown()
        signal.pause()
except (KeyboardInterrupt, AttributeError):
    shutdown()
