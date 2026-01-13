"""
Quick script to update all Pydantic v1 syntax to v2 in schema files
"""
import re
from pathlib import Path

schema_dir = Path("app/schemas")

def update_schema_file(file_path):
    """Update a single schema file to Pydantic v2 syntax"""
    with open(file_path, 'r', encoding='utf-8') as f:
        content = f.read()
    
    # Check if already has ConfigDict import
    if 'ConfigDict' not in content:
        # Add ConfigDict to imports
        content = content.replace(
            'from pydantic import BaseModel',
            'from pydantic import BaseModel, ConfigDict'
        )
    
    # Replace class Config with model_config
    # Pattern: find "class Config:" followed by "from_attributes = True"
    pattern = r'    class Config:\s+from_attributes = True'
    replacement = '    model_config = ConfigDict(from_attributes=True)'
    content = re.sub(pattern, replacement, content, flags=re.MULTILINE)
    
    with open(file_path, 'w', encoding='utf-8') as f:
        f.write(content)
    
    print(f"✅ Updated: {file_path.name}")

# Update all schema files
for schema_file in schema_dir.glob("*.py"):
    if schema_file.name != "__init__.py":
        try:
            update_schema_file(schema_file)
        except Exception as e:
            print(f"❌ Error updating {schema_file.name}: {e}")

print("\n🎉 All schema files updated to Pydantic v2!")
