import os
import json
import requests
import speech_recognition as sr
from gtts import gTTS
from playsound import playsound
from dotenv import load_dotenv
import spotipy
from spotipy.oauth2 import SpotifyOAuth
import random

load_dotenv()

# ----------------------------- #
# 🎧 Spotify Authentication
# ----------------------------- #
scope = "user-read-playback-state,user-modify-playback-state,user-read-currently-playing"
sp = spotipy.Spotify(auth_manager=SpotifyOAuth(
    client_id=os.getenv("SPOTIFY_CLIENT_ID"),
    client_secret=os.getenv("SPOTIFY_CLIENT_SECRET"),
    redirect_uri=os.getenv("SPOTIFY_REDIRECT_URI"),
    scope=scope
))

# ----------------------------- #
# 🔊 Helper: Speak Text
# ----------------------------- #
def speak_text(text):
    try:
        tts = gTTS(text=text, lang='en')
        tts.save("response.mp3")
        playsound("response.mp3")
        os.remove("response.mp3")
    except Exception as e:
        print(f"Speech Error: {e}")

# ----------------------------- #
# 🎤 Get User Voice Input
# ----------------------------- #
def get_audio_input(woke):
    r = sr.Recognizer()
    with sr.Microphone() as source:
        r.adjust_for_ambient_noise(source, duration=1)
        if woke:
            print("🎤 Say something!")
        audio = r.listen(source, phrase_time_limit=6)

    try:
        text = r.recognize_google(audio)
        if text == "":
            return "None"
        print(f"You said: {text}")
        return text.lower()
    except sr.UnknownValueError:
        return "Error"
    except sr.RequestError as e:
        return f"Could not request results; {e}"

# ----------------------------- #
# 🧠 AI Call via OpenRouter
# ----------------------------- #
def ai_call(prompt):
    api_key = os.getenv("OPENROUTER_API_KEY")
    if not api_key:
        raise SystemExit("OPENROUTER_API_KEY not set in environment or .env")

    response = requests.post(
        url="https://openrouter.ai/api/v1/chat/completions",
        headers={
            "Authorization": f"Bearer {api_key}",
            "Content-Type": "application/json",
        },
        data=json.dumps({
            "model": "meta-llama/llama-3.3-8b-instruct:free",
            "messages": [
                {
                    "role": "user",
                    "content": f"(Note: If user asks who are you, say 'I'm Vani, an AI voice assistant.') {prompt}"
                }
            ],
        }),
    )
    return response.json()

def speak_response(data_dict):
    try:
        text = data_dict["choices"][0]["message"]["content"]
    except (KeyError, IndexError):
        speak_text("Sorry, I had trouble understanding the response.")
        return False
    print(f"\nVani: {text}\n")
    speak_text(text)
    return True

# ----------------------------- #
# 🎵 Spotify Controls
# ----------------------------- #

import subprocess
import psutil

def ensure_spotify_running():
    """Check if Spotify is running; if not, launch it."""
    for proc in psutil.process_iter(['name']):
        if "spotify" in proc.info['name'].lower():
            return True
    speak_text("🎵 Launching Spotify...")
    spotify_path = r"C:\Users\Rajnish\AppData\Roaming\Spotify\Spotify.exe"
    if os.path.exists(spotify_path):
        subprocess.Popen(spotify_path)  # 
    return False

def get_active_device():
    devices = sp.devices()
    for device in devices['devices']:
        if device['is_active']:
            return device['id']
    if devices['devices']:
        return devices['devices'][0]['id']
    return False

def play_song(song_name):
    ensure_spotify_running()
    #Wait till spotify havent started running
    #check if spotify is running
    while not get_active_device():
        pass

    device_id = get_active_device()
    results = sp.search(q=song_name, limit=1, type='track')
    if results['tracks']['items']:
        uri = results['tracks']['items'][0]['uri']
        sp.start_playback(device_id=device_id, uris=[uri])
        print(f"🎵 Playing {song_name}")
        speak_text(f"Playing {song_name}")
    else:
        msg = "I couldn’t find that song on Spotify."
        print("❌ " + msg)
        speak_text(msg)

def pause_music():
    try:
        sp.pause_playback()
        print("⏸️ Music paused.")
        speak_text("Music paused.")
    except:
        speak_text("No active Spotify playback to pause.")

def resume_music():
    try:
        sp.start_playback()
        print("▶️ Music resumed.")
        speak_text("Music resumed.")
    except:
        speak_text("No active Spotify device found to resume playback.")

def next_song():
    try:
        sp.next_track()
        print("⏭️ Skipped to next track.")
        speak_text("Skipped to the next song.")
    except:
        speak_text("Could not skip song, please ensure Spotify is open and active.")

# ----------------------------- #
# 🚀 Main Loop
# ----------------------------- #
def main():
    print("Starting AI Voice Assistant...")
    #Check for call for ai by user
    woke = False
    while not woke:
        user_prompt = get_audio_input(woke)
        if "hello vani" in user_prompt.lower().replace("'", "") or "hey vani" in user_prompt.lower().replace("'", ""):
            woke = True
        else:
            pass
    #Check for active music
    global music_playing
    music_playing = False

    while True:
        
        user_prompt = get_audio_input(woke)
        if user_prompt in ["Error", "None"]:
            continue
        
        # ---- Spotify Voice Commands ----
        if any(phrase in user_prompt for phrase in ["ai shutdown", "exit ai", "stop ai"]):
            print("Shutting down...")
            speak_text("Goodbye!")
            break

        elif any(phrase in user_prompt for phrase in ["play song", "play a song", "play music", "play something"]):
            # Extract the song name if user said one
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
            play_song(song_name)
            continue
        else:
            #Call Ai for response
            ai_response = ai_call(user_prompt)
            if not speak_response(ai_response):
                continue

        # Check if music is playing
        while music_playing:
            get_audio_input()  # Listen for commands while music is playing
            if any(phrase in user_prompt for phrase in ["pause music", "stop music", "pause song"]):
                pause_music()
                continue

            elif any(phrase in user_prompt for phrase in ["resume music", "continue song", "resume song"]):
                resume_music()
                continue

            elif any(phrase in user_prompt for phrase in ["next song", "skip song", "next track"]):
                next_song()
                continue
            elif any(phrase in user_prompt for phrase in ["stop", "exit", "quit"]):
                print("Exiting music control...")
                speak_text("Exiting music control.")
                music_playing = False
                break
            # ---- AI Interaction ----
            else:
                ai_response = ai_call(user_prompt)
                if not speak_response(ai_response):
                    speak_text("Sorry, I had trouble understanding the response.")
# ----------------------------- #
# 🟢 Entry Point
# ----------------------------- #
if __name__ == "__main__":
    main()