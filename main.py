import speech_recognition as sr
import webbrowser
import pyttsx3
import musiclib

recognizer = sr.Recognizer()
engine = pyttsx3.init()

def processCommand(command):
    if "exit" in command.lower():
        exit()
    elif "open google" in command.lower():
        webbrowser.open("https://www.google.com")
    elif "open youtube" in command.lower():
        webbrowser.open("https://www.youtube.com")
    elif command.lower().startswith("play"):
        song = command.lower().split(" ")[1]
        link = musiclib.music[song]
        webbrowser.open(link)

        

def speak(text):
    engine.say(text)
    engine.runAndWait()


if __name__ == "__main__":
    speak("Hi, I am Genesis, your personal assistant. How can I help you?")
while True:
    # wake up at hi genesis
    r = sr.Recognizer()

    try:
        with sr.Microphone() as source:
            print("Listening...")
            # print("Recognizing...")
            audio = r.listen(source, timeout = 2, phrase_time_limit = 1)
        word = r.recognize_google(audio)
        print(word)
        if (word.lower() == "hello"):
            speak("Ya ")
            # listen for command
            with sr.Microphone() as source:
                print("Listening for command...")
                audio = r.listen(source)
            command = r.recognize_google(audio)

            processCommand(command)
       

    except Exception as e:
        print("Genesis error; {0}".format(e))
