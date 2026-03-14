import requests
import json
import pyttsx3  

city = input("Enter the name of the city: \n")

url = f"eNTER YOUR API URL HERE{city}"  

r = requests.get(url)
wdic = json.loads(r.text)

w = wdic["current"]["temp_c"]
c = wdic["current"]["cloud"]
l_u = wdic["current"]["last_updated"]

print(w)
print(c)
print(l_u)

engine = pyttsx3.init()

voices = engine.getProperty("voices")
engine.setProperty("voice", voices[1].id)
engine.setProperty("rate", 170)
engine.say(f"The current weather in {city} is {w} degrees Celsius with {c} percent cloud coverage. Last updated at {l_u}.")
engine.runAndWait()
