import speech_recognition as sr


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

def main():
    get_audio_input(True)
    
if __name__ == "__main__":
    main()