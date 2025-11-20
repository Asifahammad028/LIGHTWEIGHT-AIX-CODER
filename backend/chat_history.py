import json
import os

def save_chat_history(history):
    os.makedirs("data", exist_ok=True)
    with open("data/chat_history.json", "w", encoding="utf-8") as f:
        json.dump(history, f, indent=2)


