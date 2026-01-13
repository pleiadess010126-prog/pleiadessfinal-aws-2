
try:
    with open('backend/.env', 'r') as f:
        content = f.read()
    with open('temp_env_content.txt', 'w') as f:
        f.write(content)
    print("Copied .env to temp_env_content.txt")
except Exception as e:
    print(f"Error: {e}")
