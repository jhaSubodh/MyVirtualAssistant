from time import sleep
from Greet import *
from Weather import weather
from Application import *
from Website import open_web, close_web
from WebSearch import *
from Keyboard import volume_up, volume_down
from FileFolderOpr import *
from SpeakListen import *

if __name__ == "__main__":
    listening = False

    while True:
        query = listen(listening)
        if not listening:
            if query and "hey mirror" in query.lower():  # Check if query is not None
                greetme()
                print("Assistant is listening.....")
                listening = True
            elif query and "shutdown" in query.lower():
                speak("Goodbye Sir!!!. Have a good time!!!.")
                break
            else:
                print("Say 'Hey Mirror' to start")
        else:
            if query:
                print("Listening.....")
                # To put assistant on HOLD.
                if "on hold" in query.lower() or "hold on" in query.lower():
                    speak("Okay Sir. But I'm still here, call me if you want any help.")
                    listening = False

                # To know TODAY'S DAY.
                elif "today's day" in query.lower():
                    speak("Today is " + get_current_day())

                # To know TODAY'S DATE.
                elif "today's date" in query.lower():
                    speak("Today's date is " + get_current_date())

                # To know CURRENT TIME.
                elif "current time" in query.lower():
                    speak("The time is " + get_current_time())

                # General interactions.
                elif "how are you" in query:
                    speak("I am good. Thanks for asking!!")
                elif "what are you doing" in query:
                    speak("I am here to assist you, sir.")
                elif "what can you do for me" in query:
                    speak("I can do plenty of tasks for you sir, like opening websites, launching application, perform websearches for you. I can remember things for you. I can inform you about weather, news and many more tasks.")

                # To know WEATHER.
                elif "weather" in query.lower():
                    weather(query)

                # To access APPLICATIONS.
                elif "open" in query.lower():
                    open_app(query)

                # To access WEBSITES.
                elif "open" in query.lower():
                    open_web(query)
                elif "close" in query.lower():
                    close_web(query)

                # To perform FREE WEBSEARCH.
                elif "google" in query.lower():
                    searchGoogle(query)
                elif "youtube" in query.lower():
                    searchYouTube(query)
                elif "wikipedia" in query.lower():
                    searchWikipedia(query)

                # To access VIDEO CONTROLS.
                elif "pause" in query.lower():
                    pyautogui.press("k")
                    speak("video paused")
                elif "play" in query.lower():
                    pyautogui.press("k")
                    speak("video played")
                elif "mute" in query.lower():
                    pyautogui.press("m")
                    speak("video muted")
                elif "unmute" in query.lower():
                    pyautogui.press("m")
                    speak("video muted")

                # To access VOLUME CONTROLS.
                elif "volume" in query.lower():
                    if "up" in query or "increase" in query:
                        speak("Turning volume up.")
                        volume_up()
                    elif "down" in query or "decrease" in query:
                        speak("Turning volume down.")
                        volume_down()
                    """
                # To access BRIGHTNESS CONTROLS.
                elif "brightness" in query.lower():
                    if "up" in query or "increase" in query:
                        speak("Brightness increased.")
                        brightness_up()
                    elif "down" in query or "decrease" in query:
                        speak("Brightness Decreased.")
                        brightness_down()
                    """
                # To perform FILE OPERATIONS.
                elif "create text document" in query.lower():
                    filename = query.split("create text document")[1].strip()
                    create_text_document(filename)
                elif "create folder" in query.lower():
                    folder_name = query.split("create folder")[1].strip()
                    create_folder(folder_name)

                # To REMEMBER THINGS.
                elif "remember that" in query.lower():
                    remember_message = query.replace("assistant", "").replace("remember that", "").strip() + "\n"
                    with open("Remember.txt", "a")as remember:
                        remember.write(remember_message)
                        speak("Remembered it.")

                # To RECALL THINGS.
                elif "what do you remember" in query.lower():
                    with open("Remember.txt", "r")as remember:
                        lines = remember.readlines()
                        for line in lines:
                            speak("You told me to remember that " + line.strip())
                            sleep(1)

                # To TURN OFF ASSISTANT.
                elif "shutdown" in query.lower():
                    speak("Goodbye Sir!!!. See you later.")
                    listening = False
                    break
                else:
                    speak("Sorry, I didn't understand that command.")
            else:
                print("Waiting for input.....")
