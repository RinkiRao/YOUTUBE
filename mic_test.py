import pyttsx3
import speech_recognition as sr
import datetime

engine = pyttsx3.init()

def speak(audio):
    engine.say(audio)
    engine.runAndWait()

def takecommand():
    r = sr.Recognizer()

    with sr.Microphone() as source:
        print("Listening...")
        audio = r.listen(source)

    try:
        query = r.recognize_google(audio)
        print("You said:", query)
        return query.lower()

    except:
        print("Say that again...")
        return "none"

def greetMe():
    hour = int(datetime.datetime.now().hour)

    if hour < 12:
        speak("Good Morning")
    elif hour < 18:
        speak("Good Afternoon")
    else:
        speak("Good Evening")

if __name__ == "__main__":
    greetMe()

    while True:
        query = takecommand()

        if "hello" in query:
            speak("Hello, how can I help you")

        if "time" in query:
            time = datetime.datetime.now().strftime("%H:%M")
            speak(time)