import uvicorn
import sys

if __name__ == "__main__":
    try:
        print("Starting server...")
        uvicorn.run("app.main:app", host="0.0.0.0", port=8000, log_level="info")
    except Exception as e:
        print(f"Error: {e}")
        sys.exit(1)
