import pyautogui
import webbrowser
from SpeakListen import speak
from time import sleep


def open_web(query):
    # To check if query is a URL.
    if query.lower().endswith(".com") or query.lower().endswith(".co.in") or query.lower().endswith(".in") or query.lower().endswith(".org") or query.lower().endswith(".gov.in"):
        query = query.lower().replace("assistant", "").replace("open", "").strip()
        speak(f"Opening {query}, sir.")
        webbrowser.open(f"https://www.{query}")
    else:
        speak("Sorry, I couldn't recognize the website.")


def close_web(query):
    speak("Closing, sir.")
    if any(num in query for num in ["one", "1"]):
        close_tabs(1)
    elif any(num in query for num in ["two", "2"]):
        close_tabs(2)
    elif any(num in query for num in ["three", "3"]):
        close_tabs(3)
    elif any(num in query for num in ["four", "4"]):
        close_tabs(4)
    elif any(num in query for num in ["five", "5"]):
        close_tabs(5)
    else:
        speak("Please provide valid number of tabs.")

def close_tabs(num_tabs):
    for _ in range(num_tabs):
        pyautogui.hotkey("ctrl", "w")
        sleep(0.5)
    speak("Tabs closed.")
