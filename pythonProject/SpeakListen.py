import pyttsx3
import speech_recognition as sr

def speak(text):
    engine = pyttsx3.init()
    engine.say(text)
    engine.runAndWait()


def listen(listening=False):
    r = sr.Recognizer()
    with sr.Microphone() as source:
        r.pause_threshold = 0.5
        r.adjust_for_ambient_noise(source)
        audio = r.listen(source)

    try:
        print("Processing.....")
        query = r.recognize_google(audio, language='en-IN')
        print(f"You said: {query}")
        return query
    except sr.UnknownValueError:
        if listening:
            print("\nSorry, I don't understand what you're saying.")
        return None
    except Exception as e:
        print(f"Some error occurred: {str(e)}")
        return None
