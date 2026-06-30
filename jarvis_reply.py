import speech_recognition as sr
import pyttsx3
import webbrowser

engine = pyttsx3.init()

def speak(text):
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

query = takecommand()

if "hello" in query:
    speak("Hello, how are you")

elif "google" in query:
    speak("Opening Google")
    webbrowser.open("https://www.google.com")

elif "youtube" in query:
    speak("Opening YouTube")
    webbrowser.open("https://www.youtube.com")