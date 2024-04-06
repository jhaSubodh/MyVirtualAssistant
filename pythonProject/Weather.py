import requests
from bs4 import BeautifulSoup
from SpeakListen import speak


def weather(query):
    query = query.replace("what is", "").strip()
    search = f"weather in {query}"
    URL = f"https://www.google.com/search?q={query}"
    r = requests.get(URL)
    data = BeautifulSoup(r.text, "html.parser")
    temp = data.find("dic", class_ = "BNeawe").text
    speak(f"current {search} is {temp}")
