import speech_recognition as sr
import pyttsx3
import webbrowser
import datetime
import pywhatkit
import pyjokes
import os

engine = pyttsx3.init()

def speak(text):
    print("Jarvis:", text)
    engine.say(text)
    engine.runAndWait()

def takecommand():
    r = sr.Recognizer()

    with sr.Microphone() as source:
        r.adjust_for_ambient_noise(source)
        print("Listening...")
        audio = r.listen(source)

    try:
        query = r.recognize_google(audio, language='en-in')
        print("You said:", query)
        return query.lower()

    except:
        print("Could not understand")
        return "none"

speak("Jarvis is ready")

while True:

    query = takecommand()

    if "hello" in query:
        speak("Hello, how are you")

    elif "time" in query:
        time = datetime.datetime.now().strftime("%H:%M")
        speak("The time is " + time)

    elif "google" in query:
        speak("Opening Google")
        webbrowser.open("https://www.google.com")

    elif "youtube" in query:
        speak("Opening YouTube")
        webbrowser.open("https://www.youtube.com")

    elif "search" in query:
        speak("Searching on Google")
        webbrowser.open("https://www.google.com/search?q=" + query)

    elif "play" in query:
        speak("Playing on YouTube")
        pywhatkit.playonyt(query)

    elif "joke" in query:
        joke = pyjokes.get_joke()
        speak(joke)

    elif "open notepad" in query:
        speak("Opening Notepad")
        os.system("notepad")

    elif "exit" in query or "stop" in query:
        speak("Goodbye")
        break