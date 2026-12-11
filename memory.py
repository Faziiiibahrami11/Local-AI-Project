
import json
import os

MEMORY_FILE = "conversation_memory.json"


def load_memory():
    """Load saved conversation history."""
    if not os.path.exists(MEMORY_FILE):
        return []

    try:
        with open(MEMORY_FILE, "r", encoding="utf-8") as file:
            return json.load(file)
    except (json.JSONDecodeError, OSError):
        return []


def save_memory(history):
    """Save conversation history."""
    with open(MEMORY_FILE, "w", encoding="utf-8") as file:
        json.dump(history, file, ensure_ascii=False, indent=4)


def clear_memory():
    """Clear saved conversation history."""
    save_memory([])
