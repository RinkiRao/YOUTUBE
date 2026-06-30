from tkinter import *
from PIL import Image, ImageTk
import pyttsx3
import speech_recognition as sr
import datetime
import webbrowser
import pyjokes
import pywhatkit
import threading
import os
import math

# ---------------- GUI Setup ----------------
root = Tk()
root.title("Jarvis AI")
root.geometry("500x550")
root.configure(bg="black")

# Automatically find Jarvis image
image_name = None
for file in os.listdir():
    if file.lower().startswith("jarvis") and file.lower().endswith((".png", ".jpg", ".jpeg")):
        image_name = file
        break

if image_name:
    img = Image.open("jarvis.png")
    img = img.resize((200, 200))
    photo = ImageTk.PhotoImage(img)
    img_label = Label(root, image=photo, bg="black")
    img_label.pack(pady=20)
else:
    img_label = Label(root, text="Jarvis Image not found", font=("Arial", 20), bg="black", fg="white")
    img_label.pack(pady=20)

# Canvas for animated glowing circle
canvas = Canvas(root, width=250, height=250, bg="black", highlightthickness=0)
canvas.pack()
circle = canvas.create_oval(25, 25, 225, 225, outline="cyan", width=4)

# ---------------- Voice Engine ----------------
engine = pyttsx3.init()
def speak(text):
    engine.say(text)
    engine.runAndWait()

def takecommand():
    r = sr.Recognizer()
    with sr.Microphone() as source:
        r.adjust_for_ambient_noise(source)
        audio = r.listen(source)
    try:
        query = r.recognize_google(audio, language="en-in")
        return query.lower()
    except:
        return "none"

# ---------------- Knowledge Base ----------------
knowledge = {
    "about yourself": "I am Jarvis, your personal AI assistant. I can answer your questions, tell jokes, open websites, and more.",
    "aapne bare me": "I am Jarvis, your smart AI assistant ready to help you.",
    "is country me kitne rajya hai": "Bharat me 28 rajya aur 8 kendrashasit pradesh hai.",
    "bharat me kitne rajya hai": "Bharat me 28 rajya aur 8 kendrashasit pradesh hai."
}

# ---------------- Animated Circle ----------------
angle = 0
def animate_circle():
    global angle
    x0 = 25 + 20*math.sin(math.radians(angle))
    y0 = 25 + 20*math.cos(math.radians(angle))
    x1 = 225 + 20*math.sin(math.radians(angle))
    y1 = 225 + 20*math.cos(math.radians(angle))
    canvas.coords(circle, x0, y0, x1, y1)
    angle += 5
    root.after(50, animate_circle)

# ---------------- WhatsApp contacts ----------------
contacts = {
    "rinki": "+91xxxxxxxxxx",
    "amit": "+91xxxxxxxxxx"
}

def open_whatsapp_chat(contact_name):
    if contact_name in contacts:
        number = contacts[contact_name]
        now = datetime.datetime.now()
        hour = now.hour
        minute = now.minute + 1
        pywhatkit.sendwhatmsg(number, "", hour, minute)
        speak(f"WhatsApp chat with {contact_name} will open in a minute")
    else:
        speak("Contact not found")

# ---------------- Voice Assistant ----------------
def run_jarvis():
    speak("Hello, I am Jarvis. Ask me anything")
    while True:
        query = takecommand()
        if query == "none":
            continue

        # Knowledge based answers
        answered = False
        for key in knowledge:
            if key in query:
                speak(knowledge[key])
                answered = True
                break
        if answered:
            continue

        # Other commands
        if "hello" in query or "hi" in query:
            speak("Hello, how are you?")

        elif "how are you" in query or "kaise ho" in query:
            speak("I am fine, thank you")

        elif "your name" in query or "tumhara naam" in query:
            speak("My name is Jarvis")

        elif "time" in query or "samay" in query:
            current_time = datetime.datetime.now().strftime("%H:%M")
            speak("Abhi time hai " + current_time)

        elif "date" in query or "aaj ki date" in query:
            today = datetime.datetime.now().strftime("%d %B %Y")
            speak("Aaj ki date hai " + today)

        elif "joke" in query or "joke sunao" in query:
            speak(pyjokes.get_joke())

        elif "google" in query or "google kholo" in query:
            speak("Opening Google")
            webbrowser.open("https://www.google.com")

        elif "youtube" in query or "youtube kholo" in query:
            speak("Opening YouTube")
            webbrowser.open("https://www.youtube.com")

        elif "play" in query or "song chalao" in query:
            speak("Playing on YouTube")
            pywhatkit.playonyt(query)

        elif "search" in query:
            speak("Searching on Google")
            webbrowser.open("https://www.google.com/search?q=" + query)

        elif "whatsapp" in query:
            speak("Whose WhatsApp chat do you want to open?")
            contact = takecommand()
            open_whatsapp_chat(contact)

        elif "thank you" in query or "shukriya" in query:
            speak("You are welcome")

        elif "stop" in query:
            speak("Goodbye")
            break

        else:
            speak("Mujhe samajh nahi aaya")

# ---------------- Start voice assistant automatically ----------------
t = threading.Thread(target=run_jarvis)
t.daemon = True
t.start()

# ---------------- Buttons ----------------
mic_btn = Button(root, text="🎤 Talk to Jarvis", command=lambda: threading.Thread(target=run_jarvis, daemon=True).start(), bg="cyan", fg="black", font=("Arial", 12, "bold"))
mic_btn.pack(pady=10)

stop_btn = Button(root, text="⏹ Stop Jarvis", command=root.destroy, bg="red", fg="white", font=("Arial", 12, "bold"))
stop_btn.pack(pady=5)

# Start animation
animate_circle()

root.mainloop()