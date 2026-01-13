from sqlalchemy import create_engine, inspect
import os
import sys

sys.path.append(os.getcwd())

try:
    from app.core.database import engine
    inspector = inspect(engine)
    tables = inspector.get_table_names()
    print("---TABLES_START---")
    for table in tables:
        print(table)
    print("---TABLES_END---")
except Exception as e:
    print(f"Error inspecting database: {e}")
