# ai_brain.py - simple wrapper hooking into openai_client
from .openai_client import ask_openai

def think(prompt):
    # lightweight wrapper for the AI assistant
    resp = ask_openai(prompt)
    return resp or 'Sorry, I could not generate an answer.'
