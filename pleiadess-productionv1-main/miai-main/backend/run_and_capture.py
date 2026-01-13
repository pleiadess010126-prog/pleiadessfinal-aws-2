import subprocess
import time
import os

print("Starting server on port 8001...")
with open("myserver.txt", "w") as f:
    server_proc = subprocess.Popen(
        [".\\venv\\Scripts\\python.exe", "-m", "uvicorn", "app.main:app", "--port", "8001"],
        cwd="c:\\Users\\priya\\.gemini\\antigravity\\scratch\\Miai\\backend",
        stdout=f,
        stderr=subprocess.STDOUT
    )

    time.sleep(10)

    print("Running test script...")
    test_proc = subprocess.run(
        [".\\venv\\Scripts\\python.exe", "test_invite_debug_8001.py"],
        cwd="c:\\Users\\priya\\.gemini\\antigravity\\scratch\\Miai\\backend",
        capture_output=True,
        text=True
    )

    with open("mytest.txt", "w") as tf:
        tf.write(test_proc.stdout)
        tf.write(test_proc.stderr)

    time.sleep(2)
    server_proc.terminate()
    server_proc.wait()

print("Results captured.")
