import datetime
from SpeakListen import speak

# Global variable to track whether the initial greeting has occurred.
initial_greeting_done = False
last_activation_time = None

def get_current_time():
    return datetime.datetime.now().strftime("%I:%M %p")

def get_current_day():
    return datetime.datetime.now().strftime("%A")

def get_current_date():
    return datetime.datetime.now().strftime("%d %B %Y")

def greetme():
    global initial_greeting_done
    global last_activation_time

    current_time = datetime.datetime.now()
    formatted_time = get_current_time()
    current_day = get_current_day()
    current_date = get_current_date()

    if not initial_greeting_done:
        # Initial greeting for the first time the assistant is activated.
        greetings = [
            f"Hello, I am your personal virtual assistant.",
            f"Today is {current_day}.",
        ]
        time_based_greeting = get_time_based_greeting(current_time.hour)
        greetings.append(time_based_greeting)
        greetings.append("How may I assist you?")

        for line in greetings:
            speak(line)

        initial_greeting_done = True
        last_activation_time = current_time
    else:
        # Subsequent greeting after the initial one.
        speak(f"Hello again, Sir. The current time is {formatted_time}.")

def get_time_based_greeting(hour):
    if 0 <= hour < 12:
        return "Good Morning, Sir."
    elif 12 <= hour < 18:
        return "Good Afternoon, Sir."
    else:
        return "Good Evening, Sir."

