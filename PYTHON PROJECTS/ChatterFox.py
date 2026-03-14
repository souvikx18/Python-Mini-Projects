import pyttsx3
import time
from datetime import datetime

engine = pyttsx3.init()


voices = engine.getProperty("voices")
#1 is female voice and 0 is male voice..
engine.setProperty("voice", voices[1].id)
engine.setProperty("rate", 170)

def speak(text, pause=0.6):
    engine.say(text)
    engine.runAndWait()
    time.sleep(pause)


current_hour = datetime.now().hour

if 5 <= current_hour < 12:
    greeting = "Good morning!"
elif 12 <= current_hour < 18:
    greeting = "Good afternoon!"
else:
    greeting = "Good evening!"


speak(f"{greeting} I'm ChatterFox, your personal voice assistant.I was created by Souvik.")
speak("What would you like me to say?")



while True:
    command = input("\n Type what you want to I say (type 'bye' to exit): ")

    if command.lower() in ["q","bye"]:
        speak("Goodbye! It was great talking to you. Have a wonderful day ahead!")
        break

    elif command.strip() == "":
        speak("Please type something for me to speak.")
    else:
        speak(command)

