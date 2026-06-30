import speech_recognition as sr
import pyttsx3
import datetime
import webbrowser
import pyjokes
import pywhatkit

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
        return "none"

speak("Hello, main Jarvis hoon. Main aapki madad kar sakta hoon")

while True:

    query = takecommand()

    if "hello" in query or "hi" in query:
        speak("Hello, kaise ho")

    elif "kaise ho" in query or "how are you" in query:
        speak("Main bilkul theek hoon")

    elif "tumhara naam kya hai" in query or "your name" in query:
        speak("Mera naam Jarvis hai")

    elif "time" in query or "samay" in query:
        time = datetime.datetime.now().strftime("%H:%M")
        speak("Abhi time hai " + time)

    elif "date" in query or "aaj ki date" in query:
        date = datetime.datetime.now().strftime("%d %B %Y")
        speak("Aaj ki date hai " + date)

    elif "joke" in query or "joke sunao" in query:
        speak(pyjokes.get_joke())

    elif "open google" in query or "google kholo" in query:
        speak("Google khol raha hoon")
        webbrowser.open("https://www.google.com")

    elif "open youtube" in query or "youtube kholo" in query:
        speak("YouTube khol raha hoon")
        webbrowser.open("https://www.youtube.com")

    elif "play" in query or "song chalao" in query:
        speak("Song play kar raha hoon")
        pywhatkit.playonyt(query)

    elif "search" in query:
        speak("Google par search kar raha hoon")
        webbrowser.open("https://www.google.com/search?q=" + query)

    elif "thank you" in query or "shukriya" in query:
        speak("Aapka swagat hai")

    elif "stop" in query:
        speak("Goodbye")
        break

    else:
        speak("Mujhe samajh nahi aaya")