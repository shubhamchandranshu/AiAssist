import os
import subprocess
import psutil
import time
from dotenv import load_dotenv
from speak_text import speak_text
import spotipy
from spotipy.oauth2 import SpotifyOAuth
from stop_control import stop_event  # Shared stop flag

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
# 🎵 Spotify Controls
# ----------------------------- #
def ensure_spotify_running():
    """Check if Spotify is running; if not, launch it."""
    for proc in psutil.process_iter(['name']):
        if "spotify" in proc.info['name'].lower():
            return True
    speak_text("🎵 Launching Spotify...")
    spotify_path = r"C:\Users\Rajnish\AppData\Roaming\Spotify\Spotify.exe"
    if os.path.exists(spotify_path):
        subprocess.Popen(spotify_path)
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
    # Wait until a Spotify device is available
    while not get_active_device():
        time.sleep(0.5)
        if stop_event.is_set():
            print("🛑 Stopped before starting playback.")
            return

    device_id = get_active_device()
    results = sp.search(q=song_name, limit=1, type='track')
    if results['tracks']['items']:
        uri = results['tracks']['items'][0]['uri']
        sp.start_playback(device_id=device_id, uris=[uri])
        print(f"🎵 Playing {song_name}")
        speak_text(f"Playing {song_name}")

        # Monitor playback and stop if stop_event is triggered
        while True:
            if stop_event.is_set():
                stop_music()
                break
            playback = sp.current_playback()
            if not playback or not playback['is_playing']:
                break
            time.sleep(0.5)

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

def stop_music():
    try:
        sp.pause_playback()
        print("⏹️ Music stopped.")
        speak_text("Music stopped.")
    except:
        print("⏹️ No active Spotify playback to stop.")
        speak_text("No active Spotify playback to stop.")