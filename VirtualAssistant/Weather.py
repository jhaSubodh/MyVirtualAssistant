import requests
from bs4 import BeautifulSoup
from SpeakListen import speak

def weather(query):
    location = query.replace("what is", "").strip()
    search_query = f"weather in {location}"
    url = f"https://www.google.com/search?q={search_query}"

    try:
        response = requests.get(url)
        response.raise_for_status()
        soup = BeautifulSoup(response.text, "html.parser")

        # Extracting temperature and weather description
        temperature = soup.find("div", class_="BNeawe").text
        description = soup.find("div", class_="BNeawe tAd8D AP7Wnd").text

        speak(f"The current weather in {location} is {temperature}. {description}")
    except Exception as e:
        speak("Sorry, I couldn't retrieve the weather information at the moment.")
