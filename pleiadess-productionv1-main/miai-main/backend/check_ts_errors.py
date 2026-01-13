import subprocess
import sys

result = subprocess.run(
    ['npx', 'tsc', '--noEmit'],
    cwd=r'C:\Users\priya\.gemini\antigravity\scratch\Miai\frontend',
    capture_output=True,
    text=True,
    shell=True
)

print("=== STDOUT ===")
print(result.stdout)
print("\n=== STDERR ===")
print(result.stderr)
print(f"\nReturn code: {result.returncode}")
