from PyQt5.QtWidgets import QApplication, QMainWindow, QPushButton, QStackedWidget, QVBoxLayout, QWidget, QLabel, QFrame, QTextEdit, QHBoxLayout, QSpacerItem, QSizePolicy
from PyQt5.QtGui import QFont, QIcon, QPixmap
from PyQt5.QtCore import Qt, QSize
import sys
import subprocess

class VirtualAssistantUI(QMainWindow):
    def __init__(self):
        super().__init__()

        self.setWindowTitle('MIRROR')
        self.setWindowIcon(QIcon('assistant_icon.png'))  # Set your icon file path
        self.setGeometry(100, 100, 800, 600)  # Set initial window size
        self.setAttribute(Qt.WA_TranslucentBackground)  # Enable window transparency
        self.setStyleSheet("background-color: rgba(0, 0, 0, 0); color: #fff;")  # Set transparent background

        self.initUI()

    def initUI(self):
        # Create a stacked widget to hold multiple pages
        self.stacked_widget = QStackedWidget()
        self.setCentralWidget(self.stacked_widget)

        # Create main page
        main_page = QWidget()
        main_layout = QVBoxLayout(main_page)
        main_layout.setSpacing(10)  # Set spacing between widgets

        # Header with assistant name and control buttons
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

        # Text card "A Smart & Personalized AI" below the header
        text_card_label = QLabel("A Smart & Personalised AI")
        text_card_label.setStyleSheet("background-color: #003366; color: #fff; padding: 10px; border-radius: 5px;")
        text_card_label.setFont(QFont('Arial', 16, QFont.Bold))
        text_card_label.setAlignment(Qt.AlignCenter)
        main_layout.addWidget(text_card_label)
        # Add space between "A Smart & Personalised AI" and the assistant name card
        main_layout.addSpacing(80)

        # Assistant name and logo displayed side by side
        assistant_frame = QFrame()
        assistant_frame.setFrameShape(QFrame.StyledPanel)
        assistant_frame.setStyleSheet("background-color: #222; border-radius: 10px;")
        assistant_layout = QHBoxLayout(assistant_frame)  # Use QHBoxLayout for side-by-side placement
        assistant_layout.setAlignment(Qt.AlignCenter)

        # Swap the positions of the logo and the assistant name
        assistant_logo = QLabel()
        assistant_logo.setPixmap(QPixmap('assistant_logo.png'))  # Set your logo file path
        assistant_layout.addWidget(assistant_logo)

        assistant_label = QLabel("MIRROR")
        assistant_label.setFont(QFont('Arial', 24))
        assistant_layout.addWidget(assistant_label)

        main_layout.addWidget(assistant_frame)

        # Add space between Assistant name card and the text card
        main_layout.addSpacing(100)

        # Greeting text
        greeting_label = QLabel("Hi! Ask me anything.")
        greeting_label.setFont(QFont('Arial', 18))
        greeting_label.setAlignment(Qt.AlignCenter)
        main_layout.addWidget(greeting_label)

        # Add space between the the greeting text and feature cards
        main_layout.addSpacing(24)  # One inch space

        # Feature cards (placeholders for now)
        features = ["Weather", "Open Application", "Open Website"]
        for feature in features:
            feature_button = QPushButton(feature)
            feature_button.setStyleSheet(
                "background-color: #1565c0; color: #ffffff; padding: 15px; border-radius: 5px; font-size: 18px;")
            feature_button.clicked.connect(lambda checked, feature=feature: self.handle_feature_click(feature))
            main_layout.addWidget(feature_button)

        # View More button
        view_more_button = QPushButton("View More")
        view_more_button.setStyleSheet(
            "QPushButton {"
            "  background-color: black;"
            "  color: #ffffff;"
            "  border-radius: 5px;"
            "  padding: 20px;"  # Increased padding for a larger button
            "  font-size: 20px;"  # Increased font size for larger text
            "}"
        )
        view_more_button.clicked.connect(lambda: self.stacked_widget.setCurrentIndex(1))  # Switch to feature page
        main_layout.addWidget(view_more_button)

        # Spacer item to create a gap between the 'View More' button and the 'Next button' icon
        spacer = QSpacerItem(20, 20, QSizePolicy.Minimum, QSizePolicy.Expanding)
        main_layout.addSpacerItem(spacer)

        # Next button
        next_button_icon = QPushButton()  # Create QPushButton instance
        next_button_icon.setIcon(QIcon('next_icon.png'))  # Set icon using setIcon method
        next_button_icon.setIconSize(QSize(125, 125))
        next_button_icon.setStyleSheet("background-color: transparent; border: none;")
        next_button_icon.clicked.connect(lambda: self.stacked_widget.setCurrentIndex(2))  # Switch to interaction page
        main_layout.addWidget(next_button_icon)

        # Add a bottom margin to keep some space between the Next button and the bottom of the window
        main_layout.setContentsMargins(20, 30, 20, 70)  # Left, Top, Right, Bottom margins

        # Add main page to stacked widget
        self.stacked_widget.addWidget(main_page)

        # Create feature page
        feature_page = QWidget()
        feature_layout = QVBoxLayout(feature_page)

        # Feature page content
        feature_label = QLabel("Your Personal Digital Assistant")
        feature_label.setFont(QFont('Arial', 18))
        feature_layout.addWidget(feature_label)

        # Feature cards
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
                "background-color: #333; color: #fff; padding: 10px; border-radius: 10px;")  # Gray cards
            feature_card_layout = QVBoxLayout(feature_card_frame)

            # Heading with increased size
            feature_label = QLabel(feature)
            feature_label.setFont(QFont('Arial', 12))
            feature_card_layout.addWidget(feature_label)

            # Description with increased size
            description_label = QLabel(description)
            description_label.setFont(QFont('Arial', 10))
            feature_card_layout.addWidget(description_label)

            feature_layout.addWidget(feature_card_frame)

        # Back button with blue color
        back_button = QPushButton('Back')
        back_button.setStyleSheet("background-color: #007bff; color: #ffffff;")
        back_button.clicked.connect(lambda: self.stacked_widget.setCurrentIndex(0))
        feature_layout.addWidget(back_button)

        # Add feature page to stacked widget
        self.stacked_widget.addWidget(feature_page)

        # Create interaction page
        interaction_page = QWidget()
        interaction_layout = QVBoxLayout(interaction_page)

        # Assistant name and logo displayed side by side at the top
        interaction_top_frame = QFrame()
        interaction_top_frame.setFrameShape(QFrame.StyledPanel)
        interaction_top_frame.setStyleSheet("background-color: #222;")
        interaction_top_layout = QHBoxLayout(interaction_top_frame)  # Use QHBoxLayout for side-by-side placement
        interaction_top_layout.setAlignment(Qt.AlignCenter)
        assistant_logo_interaction = QLabel()
        assistant_logo_interaction.setPixmap(QPixmap('assistant_logo.png'))  # Set your logo file path
        interaction_top_layout.addWidget(assistant_logo_interaction)
        assistant_label_interaction = QLabel("MIRROR")
        assistant_label_interaction.setFont(QFont('Arial', 24))
        interaction_top_layout.addWidget(assistant_label_interaction)
        interaction_layout.addWidget(interaction_top_frame)

        # Terminal text area with gray background
        self.terminal_text_edit = QTextEdit()
        self.terminal_text_edit.setStyleSheet("background-color: #333; color: #fff; border: none;")
        self.terminal_text_edit.setReadOnly(True)
        self.terminal_text_edit.setFont(QFont('Arial', 12))
        self.terminal_text_edit.setVerticalScrollBarPolicy(Qt.ScrollBarAlwaysOn)
        self.terminal_text_edit.setHorizontalScrollBarPolicy(Qt.ScrollBarAlwaysOff)
        interaction_layout.addWidget(self.terminal_text_edit)

        # Mic button with mic logo at the bottom
        mic_button = QPushButton()
        mic_button_icon = QIcon('mic_icon.png')  # Set your mic icon file path
        mic_button.setIcon(mic_button_icon)
        mic_button.setIconSize(QSize(100, 100))
        mic_button.setStyleSheet("background-color: transparent; border: none;")
        mic_button.clicked.connect(self.activate_assistant)
        interaction_layout.addWidget(mic_button, Qt.AlignCenter)

        # Back button with blue color
        back_button = QPushButton('Back')
        back_button.setStyleSheet("background-color: #007bff; color: #ffffff;")
        back_button.clicked.connect(lambda: self.stacked_widget.setCurrentIndex(0))
        interaction_layout.addWidget(back_button, Qt.AlignRight)

        # Add interaction page to stacked widget
        self.stacked_widget.addWidget(interaction_page)

        # Show the main page initially
        self.stacked_widget.setCurrentIndex(0)

    def handle_feature_click(self, feature):
        # Handle feature clicks
        pass

    def activate_assistant(self):
        # Activate AI assistant
        self.terminal_text_edit.clear()  # Clear terminal text area
        try:
            # Run main.py file and capture its output
            result = subprocess.run(
                ['python', 'main.py'],  # Assuming main.py is in the current directory
                capture_output=True, text=True, timeout=60)
            if result.returncode == 0:
                output = result.stdout
                # Display output in terminal text area as cards (custom formatting can be added here)
                for line in output.splitlines():
                    card_text_edit = QTextEdit()
                    card_text_edit.setReadOnly(True)
                    card_text_edit.setFont(QFont('Arial', 12))
                    card_text_edit.setStyleSheet(
                        "background-color: #222; color: #fff; border: 1px solid #444; padding: 10px; border-radius: 5px; margin-bottom: 5px;")
                    card_text_edit.setPlainText(line)
                    self.terminal_text_edit.append(card_text_edit.toHtml())
            else:
                error_message = f"Error running main.py: {result.stderr}"
                self.terminal_text_edit.setText(error_message)
        except Exception as e:
            self.terminal_text_edit.setText(str(e))  # Display error message if an exception occurs

if __name__ == '__main__':
    app = QApplication(sys.argv)
    ex = VirtualAssistantUI()
    ex.show()
    sys.exit(app.exec_())

