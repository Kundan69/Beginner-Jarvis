# Beginner Jarvis AI

A Python-based Voice Assistant with:

- Wake Word Activation
- Voice Commands
- Music Playback
- Notepad Writing
- Camera Control
- Face Detection

---

##  Features

-  Wake word detection (Hey Jarvis)
-  Voice command recognition
-  Play music
-  Write in Notepad via voice
-  Open camera
-  Real-time face detection
-  Text-to-speech response

---

# Installation Guide (Step-by-Step)

## 1️ Clone the Repository

```bash
git clone https://github.com/Kundan69/Beginner-Jarvis.git
cd Beginner-Jarvis
```

---

## Create Virtual Environment

```bash
python -m venv venv
```

Activate:

### Windows
```bash
venv\Scripts\activate
```



---

## 3️⃣ Install Requirements

```bash
pip install -r requirements.txt
```

If requirements.txt not available:

```bash
pip install speechrecognition pyttsx3 pygame opencv-python edge-tts pyaudio
```

---

## 4️⃣ Run Jarvis

```bash
python jarvis.py
```

---

#  Usage

Say:

- "Hey Jarvis"
- "Open camera"
- "Play music"
- "Open notepad"
- "Exit"

Press **Q* to close camera window.

---

#  Dependencies

- Python 3.9+
- OpenCV
- SpeechRecognition
- PyAudio
- pygame
- edge-tts

---

#  Camera Notes

If camera does not open:

- Ensure camera permissions are enabled
- Close Zoom/Teams/Browser using camera
- Check camera index (usually 0)

---

#  Project Structure

```
Beginner-Jarvis/
│
├── jarvis.py
├── requirements.txt
├── README.md
└── .gitignore
```

---

#  Future Improvements

- ChatGPT Integration
- GUI Interface
- Face Recognition
- System Control Commands
- AI Conversation Mode

---

#  Author

KUNDAN THAKUR

---

#  If You Like This Project

Give it a Star on GitHub *