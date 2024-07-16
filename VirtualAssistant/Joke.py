import requests
from bs4 import BeautifulSoup
from SpeakListen import speak

def tell_joke():
    try:
        # Use a website that provides jokes
        response = requests.get("https://official-joke-api.appspot.com/random_joke")
        response.raise_for_status()  # Raise an HTTPError if the HTTP request returned an unsuccessful status code

        # Parse the JSON response
        joke_data = response.json()

        # Retrieve the setup and punchline
        setup = joke_data['setup']
        punchline = joke_data['punchline']

        # Tell the joke
        speak(setup)
        speak(punchline)
    except Exception as e:
        speak("Sorry, I couldn't retrieve a joke at the moment.")

