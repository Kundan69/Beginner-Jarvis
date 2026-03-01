from dotenv import load_dotenv
load_dotenv()
import threading
import cv2
import speech_recognition as sr
import asyncio
import edge_tts
import pygame
import webbrowser
import time
from datetime import datetime
import pytz
import subprocess
import pyautogui
import os
import uuid
from groq import Groq

# ---------------- ADD YOUR API KEY HERE ------------
client = Groq(api_key=os.getenv("GROQ_API_KEY"))

# ---------------- INIT ----------------
recognizer = sr.Recognizer()
pygame.mixer.init()
active_mode = False
speaking = False


# ---------------- SPEAK ----------------
def speak(text):
    asyncio.run(speak_async(text))


async def speak_async(text):
    global speaking
    speaking = True

    file_name = f"voice_{uuid.uuid4().hex}.mp3"

    communicate = edge_tts.Communicate(text, "en-IN-PrabhatNeural")
    await communicate.save(file_name)

    pygame.mixer.music.load(file_name)
    pygame.mixer.music.play()

    while pygame.mixer.music.get_busy():
        pygame.time.Clock().tick(10)

    pygame.mixer.music.unload()
    os.remove(file_name)

    speaking = False


# ---------------- LISTEN ----------------
def listen():
    global speaking

    if speaking:
        return ""

    with sr.Microphone() as source:
        print("Listening...")
        recognizer.adjust_for_ambient_noise(source, duration=0.5)
        audio = recognizer.listen(source)

    try:
        query = recognizer.recognize_google(audio, language="en-IN")
        print("Master:", query)
        return query.lower()
    except:
        return ""


# ---------------- AI FUNCTION ----------------
def ask_ai(question):
    try:
        response = client.chat.completions.create(
            messages=[
                {"role": "system", "content": "You are Jarvis. Reply short and clear."},
                {"role": "user", "content": question}
            ],
            model="llama-3.1-8b-instant",
        )
        return response.choices[0].message.content.strip()

    except Exception as e:
        print("AI Error:", e)
        return "There was an error connecting to AI."


# ---------------- CAMERA ----------------
def camera_worker():
    import cv2

    cap = cv2.VideoCapture(0)   # <- IMPORTANT CHANGE

    if not cap.isOpened():
        print("Camera not opening")
        return

    face_cascade = cv2.CascadeClassifier(
        cv2.data.haarcascades + "haarcascade_frontalface_default.xml"
    )

    while True:
        ret, frame = cap.read()
        if not ret:
            break

        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

        faces = face_cascade.detectMultiScale(gray, 1.3, 5)

        for (x, y, w, h) in faces:
            cv2.rectangle(frame, (x, y), (x+w, y+h), (0, 255, 0), 2)

        cv2.imshow("Jarvis Face Detection - Q to Close", frame)

        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

    cap.release()
    cv2.destroyAllWindows()


def open_camera():
    import threading
    print("Opening camera...")
    thread = threading.Thread(target=camera_worker)
    thread.start()

# ---------------- COMMAND HANDLER ----------------
def handle_command(command):
    global active_mode

    if "stop" in command:
        pygame.mixer.music.stop()
        return

    if "exit" in command or "bye" in command:
        speak("Goodbye boss.")
        active_mode = False
        return

    if "time" in command:
        india = pytz.timezone("Asia/Kolkata")
        current_time = datetime.now(india).strftime("%I:%M %p")
        speak(f"The time is {current_time}")
        return

    if "date" in command:
        india = pytz.timezone("Asia/Kolkata")
        current_date = datetime.now(india).strftime("%d %B %Y")
        speak(f"Today's date is {current_date}")
        return

    if "open camera" in command:
        open_camera()
        return

    if "open notepad" in command:
        speak("Opening Notepad.")
        subprocess.Popen("notepad.exe")
        time.sleep(2)
        return

    if command.startswith("write"):
        text = command.replace("write", "").strip()
        if text:
            pyautogui.write(text + " ")
            speak("Written.")
        else:
            speak("What should I write?")
        return

    if "play" in command:
        song = command.replace("play", "").strip()
        speak("Playing on YouTube.")
        webbrowser.open(
            f"https://www.youtube.com/results?search_query={song}"
        )
        return

    #  AI CHAT (default)
    reply = ask_ai(command)
    speak(reply)


# ---------------- MAIN LOOP ----------------
def jarvis():
    global active_mode

    speak("Jarvis is online.")

    while True:

        if not active_mode:
            print("Waiting for wake word...")
            command = listen()

            if "jarvis" in command:
                active_mode = True
                speak("Yes boss. I am activated.")
                time.sleep(1)

        else:
            command = listen()

            if not command:
                continue

            print("Command:", command)
            handle_command(command)


# ---------------- START ----------------
if __name__ == "__main__":
    jarvis()