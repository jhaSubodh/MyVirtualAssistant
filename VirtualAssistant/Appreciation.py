from SpeakListen import speak

def appreciate_assistant(user_input):  # Add 'user_input' as a parameter
    appreciation_keywords = ["thank", "great job", "well done", "amazing", "fantastic", "awesome", "helpful"]
    user_input = user_input.lower()

    for keyword in appreciation_keywords:
        if keyword in user_input:
            speak("Thank you! I'm glad I could assist you.")
            return

    speak("Thank you for your feedback!")

