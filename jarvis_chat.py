import speech_recognition as sr
import pyttsx3
import datetime
import pyjokes
import webbrowser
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
        print("Could not understand")
        return "none"

speak("Hello, I am Jarvis. How can I help you")

while True:

    query = takecommand()

    if "hello" in query:
        speak("Hello, nice to meet you")

    elif "how are you" in query:
        speak("I am fine, thank you")

    elif "your name" in query:
        speak("My name is Jarvis")

    elif "time" in query:
        time = datetime.datetime.now().strftime("%H:%M")
        speak("The time is " + time)

    elif "joke" in query:
        joke = pyjokes.get_joke()
        speak(joke)

    elif "open google" in query:
        speak("Opening Google")
        webbrowser.open("https://www.google.com")

    elif "open youtube" in query:
        speak("Opening YouTube")
        webbrowser.open("https://www.youtube.com")

    elif "play" in query:
        speak("Playing on YouTube")
        pywhatkit.playonyt(query)

    elif "who made you" in query:
        speak("I was created using Python")

    elif "thank you" in query:
        speak("You are welcome")

    elif "exit" in query or "stop" in query:
        speak("Goodbye")
        break

    else:
        speak("Sorry, I did not understand")