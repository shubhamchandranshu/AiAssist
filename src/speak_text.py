# speak_text.py
from gtts import gTTS
import os
import threading
from stop_flag import stop_event
from playsound import playsound
import time

def speak_text(text, stop_event=None):
    """
    Speak text using gTTS. Allows stop_event to interrupt by deleting the file mid-playback.
    """
    filename = "response.mp3"

    def run():
        if stop_event and stop_event.is_set():
            return
        tts = gTTS(text=text, lang='en')
        tts.save(filename)
        try:
            playsound(filename)
        except:
            # Expected if file was removed mid-playback
            pass
        finally:
            if os.path.exists(filename):
                os.remove(filename)

    t = threading.Thread(target=run)
    t.start()

    # Optional: monitor stop_event to interrupt mid-playback
    if stop_event:
        while t.is_alive():
            if stop_event.is_set() and os.path.exists(filename):
                try:
                    os.remove(filename)
                except:
                    pass
            time.sleep(0.05)

    t.join()
