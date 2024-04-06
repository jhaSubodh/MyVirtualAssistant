import datetime
from SpeakListen import *


# Global variable to track whether the initial greeting has occurred.
initial_greeting_done = False
last_activation_time = None

def get_current_time():
    current_time = datetime.datetime.now()
    formatted_time = current_time.strftime("%I:%M %p")
    return formatted_time

def get_current_day():
    current_day = datetime.datetime.now().strftime("%A")
    return current_day

def get_current_date():
    current_date = datetime.datetime.now().strftime("%d %B %Y")
    return current_date

def greetme():
    global initial_greeting_done
    global last_activation_time

    # Get the current time.
    current_time = datetime.datetime.now()

    # If initial greeting is done.
    if initial_greeting_done:
        speak("Hello again!,Sir. The current time is " + get_current_time())
    else:
        speak("Hello, I'm your virtual assistant.")
        speak("Today is " + get_current_day())
        speak("The date is " + get_current_date())
        speak("The time is " + get_current_time())

        hour = current_time.hour

        if 0 <= hour < 12:
            speak("Good Morning!, sir.")
        elif 12 <= hour < 18:
            speak("Good Afternoon!, sir.")
        else:
            speak("Good Evening!, sir")

        # Set initial_greeting_done flag to True to indicate that initial greeting has been done.
        initial_greeting_done = True

        # Update the last_activation_time to the current time.
        last_activation_time = datetime.datetime.now()
        speak("How can I assist you Sir?")
