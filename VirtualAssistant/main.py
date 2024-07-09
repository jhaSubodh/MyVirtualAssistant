from io import StringIO
from PyQt5.QtWidgets import QApplication, QMainWindow, QPushButton, QStackedWidget, QVBoxLayout, \
    QWidget, QLabel, QFrame, QTextEdit, QHBoxLayout, QSpacerItem, QSizePolicy
from PyQt5.QtGui import QFont, QIcon, QPixmap
from PyQt5.QtCore import Qt, QSize
import sys
from time import sleep
from threading import Thread
from functools import partial

# Import functions from modules
from Greet import greetme, get_current_day, get_current_date, get_current_time
from Weather import weather
from Application import open_application, close_application
from Website import open_web, close_web
from WebSearch import searchWeb, searchYouTube, searchWikipedia
from Keyboard import volume_up, volume_down, mute_volume, unmute_volume, brightness_increase, brightness_decrease
from FileFolderOpr import create_text_document, create_folder
from SpeakListen import speak, listen
from Appreciation import appreciate_assistant
from Joke import tell_joke
from OpenAI import ai
from Chatting import chat
import pyautogui

class CustomOutputStream:
    def __init__(self, text_widget):
        self.text_widget = text_widget

    def write(self, text):
        self.text_widget.append(text)

    def flush(self):
        pass

class VirtualAssistantUI(QMainWindow):
    def __init__(self):
        super().__init__()

        self.setWindowTitle('JASPER')
        self.setWindowIcon(QIcon('assistant_icon.png'))
        self.setGeometry(100, 100, 800, 600)
        self.setAttribute(Qt.WA_TranslucentBackground)
        self.setStyleSheet("background-color: rgba(0, 0, 0, 0); color: #fff;")

        self.initUI()

    def initUI(self):
        self.stacked_widget = QStackedWidget()
        self.setCentralWidget(self.stacked_widget)

        main_page = QWidget()
        main_layout = QVBoxLayout(main_page)
        main_layout.setSpacing(10)

        header_frame = QFrame()
        header_frame.setFrameShape(QFrame.StyledPanel)
        header_frame.setStyleSheet("background-color: #222; border-radius: 10px;")
        header_layout = QHBoxLayout(header_frame)
        header_layout.setAlignment(Qt.AlignRight)
        minimize_button = QPushButton("")
        minimize_button.setIcon(QIcon('minimize_icon.png'))
        minimize_button.setIconSize(QSize(20, 20))
        minimize_button.setStyleSheet("QPushButton { background-color: transparent; border: none; }")
        maximize_button = QPushButton("")
        maximize_button.setIcon(QIcon('maximize_icon.png'))
        maximize_button.setIconSize(QSize(20, 20))
        maximize_button.setStyleSheet("QPushButton { background-color: transparent; border: none; }")
        quit_button = QPushButton("")
        quit_button.setIcon(QIcon('quit_icon.png'))
        quit_button.setIconSize(QSize(20, 20))
        quit_button.setStyleSheet("QPushButton { background-color: transparent; border: none; }")
        header_layout.addWidget(minimize_button)
        header_layout.addWidget(maximize_button)
        header_layout.addWidget(quit_button)

        text_card_label = QLabel("A Smart & Personalized AI")
        text_card_label.setStyleSheet("background-color: #003366; color: #fff; padding: 10px; border-radius: 5px;")
        text_card_label.setFont(QFont('Arial', 16, QFont.Bold))
        text_card_label.setAlignment(Qt.AlignCenter)
        main_layout.addWidget(text_card_label)
        main_layout.addSpacing(80)

        assistant_frame = QFrame()
        assistant_frame.setFrameShape(QFrame.StyledPanel)
        assistant_frame.setStyleSheet("background-color: #222; border-radius: 10px;")
        assistant_layout = QHBoxLayout(assistant_frame)
        assistant_layout.setAlignment(Qt.AlignCenter)

        assistant_logo = QLabel()
        assistant_logo.setPixmap(QPixmap('assistant_logo.png'))
        assistant_layout.addWidget(assistant_logo)

        assistant_label = QLabel("JASPER")
        assistant_label.setFont(QFont('Arial', 24))
        assistant_layout.addWidget(assistant_label)

        main_layout.addWidget(assistant_frame)
        main_layout.addSpacing(100)

        greeting_label = QLabel("Hi! Ask me anything.")
        greeting_label.setFont(QFont('Arial', 18))
        greeting_label.setAlignment(Qt.AlignCenter)
        main_layout.addWidget(greeting_label)

        main_layout.addSpacing(24)

        features = [
            "Weather: Get the latest weather updates and forecasts",
            "Application: Launch your favorite apps seamlessly",
            "Website: Access websites instantly"]
        for feature in features:
            feature_button = QPushButton(feature)
            feature_button.setStyleSheet(
                "background-color: #1565c0; color: #ffffff; padding: 15px; border-radius: 5px; font-size: 18px;")
            feature_button.clicked.connect(partial(self.handle_feature_click, feature))
            main_layout.addWidget(feature_button)

        view_more_button = QPushButton("View More")
        view_more_button.setStyleSheet(
            "QPushButton {"
            "  background-color: black;"
            "  color: #ffffff;"
            "  border-radius: 5px;"
            "  padding: 20px;"
            "  font-size: 20px;"
            "}"
        )
        view_more_button.clicked.connect(lambda: self.stacked_widget.setCurrentIndex(1))
        main_layout.addWidget(view_more_button)

        spacer = QSpacerItem(20, 20, QSizePolicy.Minimum, QSizePolicy.Expanding)
        main_layout.addSpacerItem(spacer)

        next_button_icon = QPushButton()
        next_button_icon.setIcon(QIcon('next_icon.png'))
        next_button_icon.setIconSize(QSize(125, 125))
        next_button_icon.setStyleSheet("background-color: transparent; border: none;")
        next_button_icon.clicked.connect(lambda: self.stacked_widget.setCurrentIndex(2))
        main_layout.addWidget(next_button_icon)

        main_layout.setContentsMargins(20, 30, 20, 70)

        self.stacked_widget.addWidget(main_page)

        feature_page = QWidget()
        feature_layout = QVBoxLayout(feature_page)

        feature_label = QLabel("Your Personal Digital Assistant")
        feature_label.setFont(QFont('Arial', 18))
        feature_layout.addWidget(feature_label)

        features_description = {
            "Weather": "Get the current weather information.",
            "Open Application": "Open a specified application.",
            "Open Website": "Open and close a specified website.",
            "Web Search": "Perform web searches on Google, YouTube, or Wikipedia.",
            "Volume Control": "Adjust system volume.",
            "File Operations": "Create text documents or folders."
        }
        for feature, description in features_description.items():
            feature_card_frame = QFrame()
            feature_card_frame.setFrameShape(QFrame.StyledPanel)
            feature_card_frame.setStyleSheet(
                "background-color: #333; color: #fff; padding: 10px; border-radius: 10px;")
            feature_card_layout = QVBoxLayout(feature_card_frame)

            feature_label = QLabel(feature)
            feature_label.setFont(QFont('Arial', 12))
            feature_card_layout.addWidget(feature_label)

            description_label = QLabel(description)
            description_label.setFont(QFont('Arial', 10))
            feature_card_layout.addWidget(description_label)

            feature_layout.addWidget(feature_card_frame)

        back_button = QPushButton('Back')
        back_button.setStyleSheet("background-color: #007bff; color: #ffffff;")
        back_button.clicked.connect(lambda: self.stacked_widget.setCurrentIndex(0))
        feature_layout.addWidget(back_button)

        self.stacked_widget.addWidget(feature_page)

        interaction_page = QWidget()
        interaction_layout = QVBoxLayout(interaction_page)

        interaction_top_frame = QFrame()
        interaction_top_frame.setFrameShape(QFrame.StyledPanel)
        interaction_top_frame.setStyleSheet("background-color: #222;")
        interaction_top_layout = QHBoxLayout(interaction_top_frame)
        interaction_top_layout.setAlignment(Qt.AlignCenter)
        assistant_logo_interaction = QLabel()
        assistant_logo_interaction.setPixmap(QPixmap('assistant_logo.png'))
        interaction_top_layout.addWidget(assistant_logo_interaction)
        assistant_label_interaction = QLabel("JASPER")
        assistant_label_interaction.setFont(QFont('Arial', 24))
        interaction_top_layout.addWidget(assistant_label_interaction)
        interaction_layout.addWidget(interaction_top_frame)

        self.terminal_text_edit = QTextEdit()
        self.terminal_text_edit.setStyleSheet("background-color: #333; color: #fff; border: none;")
        self.terminal_text_edit.setReadOnly(True)
        self.terminal_text_edit.setFont(QFont('Arial', 12))
        self.terminal_text_edit.setVerticalScrollBarPolicy(Qt.ScrollBarAlwaysOn)
        self.terminal_text_edit.setHorizontalScrollBarPolicy(Qt.ScrollBarAlwaysOff)
        interaction_layout.addWidget(self.terminal_text_edit)

        mic_button = QPushButton()
        mic_button_icon = QIcon('mic_icon.png')
        mic_button.setIcon(mic_button_icon)
        mic_button.setIconSize(QSize(100, 100))
        mic_button.setStyleSheet("background-color: transparent; border: none;")
        mic_button.clicked.connect(self.activate_assistant)
        interaction_layout.addWidget(mic_button, Qt.AlignCenter)

        back_button = QPushButton('Back')
        back_button.setStyleSheet("background-color: #007bff; color: #ffffff;")
        back_button.clicked.connect(lambda: self.stacked_widget.setCurrentIndex(0))
        interaction_layout.addWidget(back_button, Qt.AlignRight)

        self.stacked_widget.addWidget(interaction_page)

        self.stacked_widget.setCurrentIndex(0)

    def handle_feature_click(self, feature):
        pass

    def activate_assistant(self):
        self.terminal_text_edit.clear()
        Thread(target=self.run_main_logic).start()

    def run_main_logic(self):
        # Redirect the standard output to the custom output stream
        sys.stdout = CustomOutputStream(self.terminal_text_edit)

        # Start the assistant logic
        print("Initializing.....")
        print("JASPER is starting.....")
        speak("Hello Sir")
        print("Assistant is listening.....")
        print("Say 'Hey Jasper' to start")
        listening = False

        while True:
            query = listen(listening)
            if not listening:
                if query and "hey jasper" in query.lower() or "hi jasper" in query.lower() or "jasper" in query.lower():
                    greetme()
                    print("Assistant is listening.....")
                    listening = True
                elif query and "shutdown" in query.lower():
                    speak("Goodbye Sir!!!. Have a good time!!!.")
                    break
                else:
                    print("Say 'Hey JASPER' or 'Hi JASPER' to start")
            else:
                if query:
                    print("Listening.....")
                    if "on hold" in query.lower() or "hold on" in query.lower():
                        speak("Okay Sir. But I'm still here, call me if you want any help.")
                        listening = False

                    elif "today's day" in query.lower() or "day today" in query.lower():
                        speak("Today is " + get_current_day())

                    elif "today's date" in query.lower() or "date today" in query.lower():
                        speak("Today's date is " + get_current_date())

                    elif "time" in query.lower():
                        speak("The time is " + get_current_time())

                    elif "tell me a joke" in query.lower() or "joke" in query.lower():
                        tell_joke()

                    elif any(keyword in query.lower() for keyword in
                             ["thank", "great job", "well done", "amazing", "fantastic", "awesome", "helpful"]):
                        appreciate_assistant(query)

                    elif "how are you" in query:
                        speak("I am good. Thanks for asking!!")
                    elif "what are you doing" in query:
                        speak("I am here to assist you, sir.")
                    elif "what can you do" in query:
                        speak(
                            "I can do plenty of tasks for you sir, like opening websites, launching application, perform websearches for you. I can remember things for you. I can inform you about weather, news and many more tasks.")

                    elif "weather" in query.lower():
                        weather(query)

                    # For opening and closing applications
                    elif "open" in query.lower():
                        app_name = query.lower().split("open ")[1].strip()
                        if open_application(app_name):
                            print(f"Opened {app_name} successfully.")
                            listening = True  # Ensure the assistant continues to listen
                        else:
                            print(f"Failed to open {app_name}.")

                    elif "close" in query.lower():
                        app_name = query.lower().split("close ")[1].strip()
                        if close_application(app_name):
                            print(f"Closed {app_name} successfully.")
                            listening = True  # Ensure the assistant continues to listen
                        else:
                            print(f"{app_name} is not open or could not be closed.")

                    # For opening and closing websites and tabs respectively
                    elif "open" in query.lower() and any(
                            ext in query.lower() for ext in [".com", ".co.in", ".in", ".org", ".gov.in"]):
                        # This block is for opening websites
                        if open_web(query):
                            print(f"Opened website successfully.")
                            listening = True  # Ensure the assistant continues to listen
                        else:
                            print(f"Failed to open website.")

                    elif "close" in query.lower() and "tab" in query.lower():
                        # This block is for closing browser tabs
                        if close_web(query):
                            print(f"Closed browser tabs successfully.")
                            listening = True  # Ensure the assistant continues to listen
                        else:
                            print(f"Failed to close browser tabs.")

                    elif "web" in query.lower():
                        searchWeb(query)
                    elif "youtube" in query.lower():
                        searchYouTube(query)
                    elif "wikipedia" in query.lower():
                        searchWikipedia(query)

                    elif "pause" in query.lower():
                        pyautogui.press("k")
                        speak("video paused")
                    elif "play" in query.lower():
                        pyautogui.press("k")
                        speak("video played")
                    elif "mute video" in query.lower():
                        pyautogui.press("m")
                        speak("video muted")
                    elif "unmute video" in query.lower():
                        pyautogui.press("m")
                        speak("video unmuted")

                    elif "volume" in query.lower():
                        if "up" in query or "increase" in query:
                            speak("Turning volume up.")
                            volume_up()
                        elif "down" in query or "decrease" in query:
                            speak("Turning volume down.")
                            volume_down()
                        elif "mute" in query:
                            speak("Muting the volume.")
                            mute_volume()
                        elif "unmute" in query:
                            speak("Unmuting the volume.")
                            unmute_volume()

                    elif "brightness" in query.lower():
                        if "increase" in query:
                            speak("Increasing the brightness.")
                            brightness_increase()
                        elif "decrease" in query:
                            speak("Decreasing down the brightness.")
                            brightness_decrease()

                    elif "create text document" in query.lower():
                        filename = query.split("create text document")[1].strip()
                        create_text_document(filename)
                    elif "create folder" in query.lower():
                        folder_name = query.split("create folder")[1].strip()
                        create_folder(folder_name)

                    elif "remember that" in query.lower():
                        remember_message = query.replace("assistant", "").replace("remember that",
                                                                                  "").strip() + "\n"
                        with open("Remember.txt", "a") as remember:
                            remember.write(remember_message)
                            speak("Remembered it.")

                    elif "what do you remember" in query.lower():
                        with open("Remember.txt", "r") as remember:
                            lines = remember.readlines()
                            for line in lines:
                                speak("You told me to remember that " + line.strip())
                                sleep(1)

                    # OpenAI prompt
                    elif "using ai" in query.lower():
                        ai(prompt=query)

                    elif "jasper quit" in query.lower():
                        exit()

                    elif "reset chat" in query.lower():
                        conversation_history = []  # Reset the conversation history
                        speak("Chat history has been reset.")

                    elif "let's chat" in query.lower():
                        chat(query)

                    # To TURN OFF ASSISTANT.
                    elif "shutdown" in query.lower():
                        speak("Goodbye Sir!!!. See you later.")
                        listening = False
                        break

                    else:
                        speak("Sorry, I didn't heard that. Waiting for your response.")

            sleep(1)

            # Reset stdout so other parts of the application will print to the console as normal
            sys.stdout = sys.__stdout__

if __name__ == '__main__':
    app = QApplication(sys.argv)
    ex = VirtualAssistantUI()
    ex.show()
    sys.exit(app.exec_())
