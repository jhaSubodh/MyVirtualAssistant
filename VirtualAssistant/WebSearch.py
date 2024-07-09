import wikipedia
import pywhatkit
import webbrowser
from SpeakListen import speak

def searchWeb(query):
    if "web" in query.lower():
        speak("Searching...")
        # Clean the query by removing specific keywords
        query = query.lower().replace("assistant", "").replace("web", "").replace("web search", "").strip()
        speak("This is what I found.")

        try:
            # Construct the search query URL
            search_url = f"https://www.bing.com/search?q={query}"
            # Open a new tab with the search query
            webbrowser.open_new_tab(search_url)
        except Exception as e:
            speak(f"An error occurred while searching: {e}")

def searchYouTube(query):
    if "youtube" in query.lower():
        speak("Searching on YouTube...")
        query = query.lower().replace("assistant", "").replace("youtube", "").replace("youtube search", "").strip()
        speak("This is what I found.")
        web = f"https://www.youtube.com/results?search_query={query}"
        webbrowser.open(web)
        pywhatkit.playonyt(query)
        speak("Here you go sir!")

def searchWikipedia(query):
    try:
        speak("Searching Wikipedia...")
        query = query.replace("assistant", "").replace("wikipedia", "").replace("search wikipedia", "").strip()
        page = wikipedia.page(query)
        summary = wikipedia.summary(query, sentences=2)
        speak(f"According to Wikipedia, {summary}")
    except wikipedia.exceptions.PageError:
        speak("Sorry, no Wikipedia page found for the given query.")
    except wikipedia.exceptions.DisambiguationError as e:
        speak(f"Multiple options found for {query}. Please specify your query more precisely.")
