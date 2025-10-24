import pyttsx3
import time
from stop_flag import stop_event  # Only import the shared stop_event

engine = pyttsx3.init()
engine.setProperty('rate', 170)
engine.setProperty('volume', 1.0)

voices = engine.getProperty('voices')
if voices:
    engine.setProperty('voice', voices[0].id)

def speak_text(text):
    sentences = text.replace("\n", " ").split(". ")
    for sentence in sentences:
        if stop_event.is_set():
            print("🛑 Speech interrupted.")
            break
        if sentence.strip():
            engine.say(sentence.strip())
            engine.runAndWait()
            time.sleep(0.1)
# ----------------------------- #