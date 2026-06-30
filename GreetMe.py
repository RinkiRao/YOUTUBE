import pyttsx3
import speech_recognition as sr
import datetime

engine = pyttsx3.init()

def speak(audio):
    engine.say(audio)
    engine.runAndWait()

def greetMe():
    hour = int(datetime.datetime.now().hour)

    if hour >= 0 and hour <= 12:
        speak("Good Morning sir")
    elif hour >12 and hour<18:
        speak("Good Afternoon, sir") 
    else:
        speak("Good Evening, sir")   

    speak("please tell me, How can I help you? ")    

greetMe()