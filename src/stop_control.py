from audio_input import get_audio_input
from speak_text import speak_text
from stop_flag import stop_event

def stop_response():
    """
    Continuously listens for stop commands.
    When detected, sets stop_event to interrupt speech/music.
    Automatically resets the stop_event after stopping.
    """
    while True:
        user_prompt = get_audio_input(False)
        if not user_prompt:
            continue
        user_prompt = user_prompt.lower()

        if any(phrase in user_prompt for phrase in [
            "stop", "exit", "quit", "shutdown", "stop ai", "exit ai"
        ]):
            print("🛑 Stop command detected.")
            stop_event.set()
            speak_text("Stopping response.")

            # Small delay to ensure ongoing speech/music stops
            import time
            time.sleep(0.2)

            # Automatically reset for next command
            stop_event.clear()
            print("✅ Stop event reset, ready for next command.")
# ----------------------------- #