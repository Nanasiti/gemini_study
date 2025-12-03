import os
from google import genai
from google.genai import types

def get_client():
    api_key = os.environ.get("GEMINI_API_KEY")
    if not api_key:
        raise ValueError("GEMINI_API_KEY が設定されていません。ターミナルで export してください。")
    return genai.Client(api_key=api_key)

client = get_client()
model = "gemini-2.0-flash-exp"
