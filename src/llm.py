import json
import os
import requests
from speak_text import speak_text
from stop_flag import stop_event  # Shared stop flag

# ----------------------------- #
# 🧠 AI Call via OpenRouter
# ----------------------------- #
def ai_call(prompt):
    """
    Send prompt to OpenRouter API and return the response JSON.
    """
    api_key = os.getenv("OPENROUTER_API_KEY")
    if not api_key:
        raise SystemExit("OPENROUTER_API_KEY not set in environment or .env")

    try:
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
            timeout=30
        )
        response.raise_for_status()
        return response.json()
    except requests.RequestException as e:
        print(f"❌ AI request failed: {e}")
        speak_text("Sorry, I couldn't reach the AI service.")
        return None


# ----------------------------- #
# 🔊 Speak AI Response (Interruptible)
# ----------------------------- #
def speak_response(data_dict, stop_event):
    """
    Speak AI response sentence-by-sentence,
    allowing interruption via stop_event.
    """
    if not data_dict:
        return False

    try:
        text = data_dict["choices"][0]["message"]["content"]
    except (KeyError, IndexError):
        speak_text("Sorry, I had trouble understanding the response.")
        return False

    print(f"\nVani: {text}\n")

    # Split into smaller chunks for smooth interruption
    sentences = text.replace("\n", " ").split(". ")
    for sentence in sentences:
        if stop_event.is_set():
            print("🛑 Response stopped mid-speech.")
            break
        sentence_clean = sentence.strip()
        if sentence_clean:
            speak_text(sentence_clean)

    return True
# ----------------------------- #