import threading
import random
import sys
import time

from dotenv import load_dotenv

from audio_input import get_audio_input
from llm import ai_call, speak_response
from speak_text import speak_text
from spotify_run import play_song, pause_music, resume_music, next_song
from stop_control import stop_response
from stop_flag import stop_event  # Shared stop flag

# Load environment variables
load_dotenv()

# ----------------------------- #
# ⚙️ Global Variables
# ----------------------------- #
music_playing = False

# ----------------------------- #
# 🧩 Helper Functions
# ----------------------------- #
def handle_music_commands(user_prompt):
    """Handle Spotify/music control commands."""
    global music_playing
    user_prompt = user_prompt.lower()

    if any(phrase in user_prompt for phrase in ["pause music", "pause song", "stop music"]):
        pause_music()
        music_playing = False
        return True

    elif any(phrase in user_prompt for phrase in ["resume music", "continue song", "resume song"]):
        resume_music()
        music_playing = True
        return True

    elif any(phrase in user_prompt for phrase in ["next song", "skip song", "next track"]):
        next_song()
        return True

    elif any(phrase in user_prompt for phrase in ["stop song", "end music", "music off"]):
        music_playing = False
        return True

    return False

# ----------------------------- #
# 🧠 Main Loop After Wake Word
# ----------------------------- #
def after_startup():
    global music_playing

    while True:
        stop_event.clear()  # Reset stop flag for each command
        user_prompt = get_audio_input(True)
        if not user_prompt or user_prompt in ["Error", "None"]:
            continue

        user_prompt = user_prompt.lower()

        # ---- Exit AI ----
        if any(phrase in user_prompt for phrase in ["ai shutdown", "exit ai", "stop ai"]):
            print("🛑 Shutting down AI assistant...")
            speak_text("Goodbye!")
            sys.exit()

        # ---- Spotify Play Command ----
        elif any(phrase in user_prompt for phrase in ["play song", "play a song", "play music", "play something"]):
            song_name = (
                user_prompt.replace("play song", "")
                .replace("play a song", "")
                .replace("play music", "")
                .replace("play something", "")
                .strip()
            )

            if not song_name:
                song_name = random.choice([
                    "Imagine Dragons Believer",
                    "The Weeknd Blinding Lights",
                    "Dua Lipa Levitating"
                ])
            threading.Thread(target=play_song, args=(song_name,), daemon=True).start()
            music_playing = True
            continue

        # ---- Music Controls ----
        elif handle_music_commands(user_prompt):
            continue

        # ---- AI Conversation ----
        else:
            ai_response = ai_call(user_prompt)
            music_playing = False

            # Start stop listener thread
            def check_stop():
                while True:
                    if stop_response():
                        sys.exit()

            threading.Thread(target=check_stop, daemon=True).start()

            # Speak AI response with stop-event support
            speak_response(ai_response, stop_event)

        # ---- Keep checking music playback ----
        while music_playing:
            user_prompt = get_audio_input(False)
            if not user_prompt or user_prompt in ["Error", "None"]:
                continue
            if handle_music_commands(user_prompt):
                continue
            if any(phrase in user_prompt for phrase in ["stop ai", "exit ai", "shutdown ai"]):
                speak_text("Goodbye!")
                sys.exit()


# ----------------------------- #
# 🚀 Entry Point
# ----------------------------- #
def main():
    print("🎙️ Starting AI Voice Assistant...")
    woke = False

    while not woke:
        user_prompt = get_audio_input(False)
        if not user_prompt:
            continue
        user_prompt_lower = user_prompt.lower().replace("'", "")

        if "hello vani" in user_prompt_lower or "hey vani" in user_prompt_lower:
            woke = True
            after_startup()


if __name__ == "__main__":
    main()
# ----------------------------- #