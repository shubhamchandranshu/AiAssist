import os
from gtts import gTTS
from dotenv import load_dotenv
from playsound import playsound
import speech_recognition as sr
load_dotenv()  # loads .env in the project root into environment variables
import threading
import requests
import json



def main():
  while True:
      
    prompt = get_audio_input()
    if prompt and "ai shutdown" in prompt.lower():
      exit()
    else:
      data_dict = ai_call(prompt=prompt)



    # Print the dictionary in a pretty-printed JSON format
    print(data_dict["choices"][0]["message"]["content"])

    tts = gTTS(text=data_dict["choices"][0]["message"]["content"], lang='en')
    tts.save("response.mp3")
    playsound("response.mp3")

    os.remove("response.mp3")


def get_audio_input():
    r = sr.Recognizer()
    with sr.Microphone() as source:
        print("Say something!")
        audio = r.listen(source)

    try:
        text = r.recognize_google(audio)
        print(f"You said: {text}")
        return text # Return the recognized text
    except sr.UnknownValueError:
        text = "Could not understand audio"
        return text
    except sr.RequestError as e:
        text = f"Could not request results from Google Speech Recognition service; {e}"
        return text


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
          "content": f"(Note: If user asks questions like who are you? then reply - Your Name is Vani, You are an Ai Voice Assistant.) {prompt}"
        }
      ],
    })
  )
  return response.json()


thread = threading.Thread(target=main, daemon=True)
thread.start()

if __name__ == "__main__":
  main()