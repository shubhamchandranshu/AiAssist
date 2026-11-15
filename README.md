# Vani – AI Voice Assistant

🎙️ **Vani** is a Python-based AI voice assistant that can:

* Respond to natural language queries via AI (OpenRouter API)
* Play, pause, resume, and skip songs on Spotify
* Interrupt AI speech or music instantly with a stop command
* Be extended with new features in a modular way

---

## 🚀 Features

* Wake word detection: `"hello vani"` or `"hey vani"`
* AI responses with **interruptible text-to-speech** (pyttsx3)
* Spotify playback and music control (play song, pause, resume, next, stop)
* Stop command system for instantly halting speech or music
* Modular and thread-safe architecture

---

## 🗂️ File Structure

```
AiAssist/
│
├─ src/
│   ├─ main.py              # Entry point
│   ├─ llm.py               # AI API call and response handling
│   ├─ speak_text.py        # pyttsx3-based TTS
│   ├─ spotify_run.py       # Spotify control
│   ├─ audio_input.py       # Microphone input
│   ├─ stop_control.py      # Stop command listener
│   └─ stop_flag.py         # Shared stop_event threading flag
│
├─ .env                     # Environment variables (Spotify API keys, OpenRouter API key)
├─ requirements.txt         # Python dependencies
└─ README.md                # Project documentation
```

---

## ⚙️ Setup Instructions

### 1️⃣ Clone the repository

```bash
git clone https://github.com/ShubhamOGdevNew/Vani.git
cd Vani/src
```

### 2️⃣ Create a virtual environment

```bash
python -m venv venv
# Activate virtual environment
# Windows
venv\Scripts\activate
# macOS/Linux
source venv/bin/activate
```

### 3️⃣ Install dependencies

```bash
pip install -r requirements.txt
```

**`requirements.txt` contents:**

```
spotipy==2.28.1
python-dotenv==1.1.1
pyttsx3==2.90
requests==2.32.0
psutil==5.9.5
```

### 4️⃣ Configure environment variables

Create a `.env` file in `src/`:

```dotenv
OPENROUTER_API_KEY=your_openrouter_api_key

SPOTIFY_CLIENT_ID=your_spotify_client_id
SPOTIFY_CLIENT_SECRET=your_spotify_client_secret
SPOTIFY_REDIRECT_URI=http://localhost:8888/callback
```

> ⚠️ Keep your API keys private. Do not push `.env` to GitHub.

### 5️⃣ Run the assistant

```bash
python main.py
```

* Say **“hello vani”** or **“hey vani”** to activate the assistant.
* Ask questions, play music, or issue commands like **“stop”** or **“pause music”**.

---

## 📂 How the Modules Work

| Module            | Purpose                                                    |
| ----------------- | ---------------------------------------------------------- |
| `main.py`         | Core loop and command routing                              |
| `llm.py`          | Sends user prompts to OpenRouter API and gets AI responses |
| `speak_text.py`   | TTS engine (pyttsx3) with stop-event support               |
| `spotify_run.py`  | Spotify music control (play/pause/resume/next/stop)        |
| `audio_input.py`  | Microphone input and speech-to-text                        |
| `stop_control.py` | Listens for stop commands to interrupt speech/music        |
| `stop_flag.py`    | Shared threading event for stopping TTS or music           |

---

## 🤝 Contributing

1. Fork the repository
2. Create your feature branch: `git checkout -b feature/YourFeature`
3. Commit your changes: `git commit -m "Add your feature"`
4. Push to your branch: `git push origin feature/YourFeature`
5. Open a Pull Request

---

## 📝 Notes

* Make sure **Spotify desktop app** is installed and logged in.
* `pyttsx3` works offline; no external TTS service is needed.
* Stop commands can interrupt both AI speech and music instantly.

---

## 💡 Future Improvements

* Multi-language support
* Integration with other services like weather, reminders, or calendar
* GUI interface for easier controls
* Logging and analytics for assistant interactions
