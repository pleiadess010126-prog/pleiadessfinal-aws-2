import os

def read_tail(filepath, lines=50):
    if not os.path.exists(filepath):
        print(f"File not found: {filepath}")
        return

    print(f"--- Reading tail of {filepath} ---")
    try:
        with open(filepath, 'rb') as f:
            f.seek(0, 2)
            file_size = f.tell()
            seek_offset = min(file_size, 10000)
            f.seek(-seek_offset, 2)
            content = f.read().decode('utf-8', errors='ignore')
            print(content.split('\n')[-lines:])
            print(content)
    except Exception as e:
        print(f"Error reading {filepath}: {e}")

read_tail("error_log.txt")
read_tail("backend_log.txt")
