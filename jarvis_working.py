import pyttsx3
import speech_recognition as sr
import datetime

# Initialize voice engine
engine = pyttsx3.init()

def speak(audio):
    engine.say(audio)
    engine.runAndWait()

def greetMe():
    hour = int(datetime.datetime.now().hour)
    if hour < 12:
        speak("Good Morning")
    elif hour < 18:
        speak("Good Afternoon")
    else:
        speak("Good Evening")

def takeCommand():
    r = sr.Recognizer()
    with sr.Microphone() as source:
        print("Listening...")
        r.adjust_for_ambient_noise(source, duration=1)
        audio = r.listen(source)
    try:
        query = r.recognize_google(audio, language="en-IN")
        print("You said:", query)
        return query.lower()
    except:
        print("Could not understand")
        return "none"

if __name__ == "__main__":
    greetMe()
    while True:
        query = takeCommand()

        if "hello" in query:
            speak("Hello, how can I help you")
        elif "time" in query:
            time = datetime.datetime.now().strftime("%H:%M")
            speak(f"The time is {time}")
        elif "exit" in query or "quit" in query:
            speak("Goodbye")
            break