import json
import os

# مسیر ذخیره فایل در پوشه کاربر
DATA_DIR = os.path.expanduser("~/.phantom")
DATA_FILE = os.path.join(DATA_DIR, "tasks.json")

def load_tasks():
    if not os.path.exists(DATA_FILE):
        return []
    try:
        with open(DATA_FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    except (json.JSONDecodeError, IOError):
        return []

def save_tasks(tasks):
    os.makedirs(DATA_DIR, exist_ok=True)
    with open(DATA_FILE, "w", encoding="utf-8") as f:
        json.dump(tasks, f, ensure_ascii=False, indent=2)
