import json
import os

def load_characters():
    characters = {}
    base = os.path.join(os.path.dirname(__file__), "characters")

    for filename in os.listdir(base):
        if filename.endswith(".json"):
            path = os.path.join(base, filename)
            with open(path, "r", encoding="utf-8") as f:
                data = json.load(f)
                characters[data["name"]] = data["system_prompt"]

    return characters
