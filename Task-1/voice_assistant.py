import speech_recognition as sr
import pyttsx3
import datetime
import webbrowser
import time as tm

engine = pyttsx3.init()

def speak(text):
    print("Assistant:", text)
    engine = pyttsx3.init('sapi5')
    engine.setProperty('rate',170)
    engine.setProperty('volume',1.0)
    engine.say(text)
    engine.runAndWait()
    engine.stop()
    tm.sleep(0.3)

r = sr.Recognizer()

def listen():
    with sr.Microphone() as source:
        print("Listening...")
        r.adjust_for_ambient_noise(source, duration=1)
        audio = r.listen(source)

    try:
        command = r.recognize_google(audio)
        print("You :", command)
        return command.lower()
    except:
        return ""

speak("Hello, I am your voice assistant")

while True:
    command = listen()

    if command == "":
        continue

    if "hello" in command:
        speak("Hello! How can I help you?")

    elif "time" in command:
        time = datetime.datetime.now().strftime("%H:%M")
        speak("The time is " + time)

    elif "date" in command:
        date = datetime.datetime.now().strftime("%d %B %Y")
        speak("Today's date is " + date)

    elif "open google" in command:
        speak("Opening Google")
        webbrowser.open("https://www.google.com")

    elif "bye" in command or "exit" in command or "stop" in command:
        speak("Bye!Have a nice day!")
        break