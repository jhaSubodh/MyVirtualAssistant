import pyautogui
import webbrowser
from SpeakListen import speak
from time import sleep
import pygetwindow as gw

def open_web(query):
    # Check if the query is likely a URL.
    if any(ext in query.lower() for ext in [".com", ".co.in", ".in", ".org", ".gov.in"]):
        query = query.lower().replace("assistant", "").replace("open", "").strip()
        try:
            speak(f"Opening {query}, sir.")
            webbrowser.open(f"https://www.{query}")
            return True
        except Exception as e:  # Catch a general exception
            speak(f"Sorry, I couldn't open the website due to: {e}")
            return False
    else:
        speak("Sorry, I couldn't recognize the website.")
        return False

def close_web(query):
    # Extract the number of tabs to close from the query.
    num_tabs = extract_number_of_tabs(query)
    if num_tabs > 0:
        # Check if the browser is open and in focus
        if is_browser_open_and_in_focus():
            close_tabs(num_tabs)
        else:
            speak("The browser is not open or not in focus.")
    else:
        speak("Please provide a valid number of tabs to close.")

def is_browser_open_and_in_focus():
    try:
        # Check if the browser window is active
        active_window = gw.getActiveWindow()
        if active_window is not None and 'edge' in active_window.title.lower():
            return True
        else:
            print(f"Active window: {active_window.title if active_window else 'None'}")
            return False
    except Exception as e:
        print(f"An error occurred: {e}")
        return False

def extract_number_of_tabs(query):
    # Convert words to numbers if necessary.
    words_to_numbers = {
        "one": 1, "two": 2, "three": 3, "four": 4, "five": 5,
        "six": 6, "seven": 7, "eight": 8, "nine": 9, "ten": 10
    }
    for word, num in words_to_numbers.items():
        if word in query.lower():
            return num
    # Check for digits in the query.
    digits = [int(s) for s in query.split() if s.isdigit()]
    num_tabs = digits[0] if digits else 0
    print(f"Number of tabs to close: {num_tabs}")
    return num_tabs

def close_tabs(num_tabs):
    try:
        for _ in range(num_tabs):
            pyautogui.hotkey("ctrl", "w")
            sleep(0.5)
        speak(f"{num_tabs} tabs closed.")
    except Exception as e:
        speak(f"An error occurred while closing tabs: {e}")
