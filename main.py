import speech_recognition as sr
import webbrowser
import pyttsx3
import musicLibrary
from google import genai
from google.genai import types

recognizer = sr.Recognizer()
engine = pyttsx3.init()

import os
from dotenv import load_dotenv

load_dotenv()

client = genai.Client(
    api_key=os.getenv("GEMINI_API_KEY")
    )

def speak(text):
    engine.say(text)
    engine.runAndWait()


def processcommand(c):
    if "open google" in c.lower():
        webbrowser.open("https://www.google.com/")
    elif "open youtube" in c.lower():
        webbrowser.open("https://www.youtube.com/")
    elif "open chat gpt" in c.lower():
        webbrowser.open("https://chatgpt.com/")
    elif "open claude" in c.lower():
        webbrowser.open("https://claude.com/")
    elif c.lower().startswith("play"):
        song = c.lower().split(" ",1)[1]
        link= musicLibrary.music[song]
        webbrowser.open(link)
    else:

        response = client.models.generate_content(
            model="gemini-3.8-flash",
            contents=c,
            config = types.GenerateContentConfig(
                system_instruction="Answer in at most two short sentences, in plain text."
            ),
        )
        print("Jarvis:", response.text)
        speak(response.text)

if __name__ == "__main__":
    speak("Initializing Jarvis......")
    while True:
        r = sr.Recognizer()

        print("recognizing......")
        try:
            with sr.Microphone() as source:
                print("Listening....")
                audio = r.listen(source, timeout=2, phrase_time_limit=2)
            word = r.recognize_google(audio)
            print(word)

            if "stop" in word.lower():
                speak("GoodBye")
                print("GoodBye")
                break

            if "jarvis" in word.lower():
                with sr.Microphone() as source:
                    print("Jarvis Active....")
                    # speak("Jarvis activated")
                    audio = r.listen(source, timeout=4, phrase_time_limit=4)
                    command = r.recognize_google(audio)
                    print(command)
                    processcommand(command)

        except Exception as e:
            print("Not able to understand")
