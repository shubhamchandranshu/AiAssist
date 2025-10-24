# stop_control.py
from audio_input import get_audio_input
import sys

def stop_response():
    """
    Continuously listens for stop commands.
    When detected, exits the program immediately.
    """
    while True:
        user_prompt = get_audio_input(False)
        if not user_prompt:
            continue
        user_prompt = user_prompt.lower()
        if any(phrase in user_prompt for phrase in [
            "stop", "exit", "quit", "shutdown", "stop ai", "exit ai"
        ]):
            print("🛑 Stop command detected. Exiting program...")
            return True
