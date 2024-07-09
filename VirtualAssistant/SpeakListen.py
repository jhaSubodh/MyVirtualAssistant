import pyttsx3
import speech_recognition as sr

# Initialize the pyttsx3 engine once
engine = pyttsx3.init()

def speak(text):
    engine = pyttsx3.init()
    engine.say(text)
    engine.runAndWait()
    engine.stop()  # Ensure the engine is properly stopped after speaking

def listen(listening=False):
    r = sr.Recognizer()
    with sr.Microphone() as source:
        print("Adjusting for ambient noise. Please wait...")
        r.adjust_for_ambient_noise(source, duration=1)
        print("Please say something...")
        audio = r.listen(source, timeout=10, phrase_time_limit=10)

    try:
        print("Recognizing...")
        query = r.recognize_google(audio, language='en-IN')
        print(f"Recognized: {query}")
        return query
    except sr.UnknownValueError:
        print("Speech Recognition service could not understand the audio.")
        if listening:
            speak("I'm sorry, I didn't catch that. Could you please repeat?")
        return ""  # Return an empty string instead of None
    except sr.RequestError as e:
        print(f"Could not request results from Speech Recognition service; {e}")
        speak("There seems to be a problem with the network connection.")
        return ""  # Return an empty string instead of None
    except sr.WaitTimeoutError:
        print("Listening timed out while waiting for speech.")
        speak("I didn't detect any speech. Please try again.")
        return ""  # Return an empty string instead of None
    except Exception as e:
        print(f"An error occurred: {e}")
        speak("An error occurred while processing your speech. Please try again.")
        return ""  # Return an empty string instead of None

