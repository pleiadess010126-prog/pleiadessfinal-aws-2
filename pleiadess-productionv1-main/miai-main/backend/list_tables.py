from sqlalchemy import create_engine, inspect
import os
import sys

# Add backend to path to import app config if needed, or just use raw connection string
# I will try to construct the connection string from what I can infer or just use a standard local one if I can't read .env easily
# But wait, I can read the .env file content via the `run_command` cat output I got earlier!
# The cat output was a bit garbled but I might be able to guess.
# Actually, the most reliable way is to import the session or engine from the app code itself.

sys.path.append(os.getcwd())

try:
    from app.core.database import engine
    inspector = inspect(engine)
    tables = inspector.get_table_names()
    print("Tables in the database:")
    for table in tables:
        print(f"- {table}")
except Exception as e:
    print(f"Error inspecting database: {e}")
