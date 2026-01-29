import pyttsx3
import webbrowser
import speech_recognition as sr
import time

# Initialize text-to-speech engine
engine = pyttsx3.init()

def speak(text):
    try:
        engine.say(text)
        engine.runAndWait()
        engine.stop()
    except Exception as e:
        print(f"Speech error: {e}")

speak("Initialising Alexa")

def processCommand(c):
    c = c.lower()

    if "google" in c:
        webbrowser.open("https://google.com")
    elif "gold" in c:
        webbrowser.open("https://in.tradingview.com/chart/v1a0nCYb/?symbol=FOREXCOM%3AXAUUSD")
    elif "forex factory" in c:
        webbrowser.open("https://www.forexfactory.com/")
    elif "music" in c:
        webbrowser.open("https://www.youtube.com/watch?v=4etXyEu9jxA&list=RD4etXyEu9jxA&start_radio=1")
    elif "youtube" in c:
        webbrowser.open("https://youtube.com")
    else:
        speak("Searching that on Google")
        query = c.replace(" ", "+")
        webbrowser.open(f"https://www.google.com/search?q={query}")

# Main loop
while True:
    r = sr.Recognizer()
    print("recognizing...")

    try:
        with sr.Microphone() as source:
            print("listening")
            r.adjust_for_ambient_noise(source)
            audio = r.listen(source, timeout=3, phrase_time_limit=2)

        word = r.recognize_google(audio)
        print(f"You said: {word}")

        if word.lower() == "alexa":
            print("✅ Alexa trigger detected")
            speak("Alexa activated")
            print("✅ Speak function completed")

            # Wait a bit to avoid overlap
            time.sleep(2)

            with sr.Microphone() as source:
                print("alexa active")
                r.adjust_for_ambient_noise(source)
                audio = r.listen(source, timeout=5)
                command = r.recognize_google(audio)
                print(f"Command: {command}")
                processCommand(command)

    except sr.UnknownValueError:
        print("Didn't catch that.")
    except sr.WaitTimeoutError:
        print("Listening timed out.")
    except Exception as e:
        print(f"Error: {e}")
