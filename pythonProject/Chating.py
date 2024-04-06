import openai
from config import apikey

openai.api_key = apikey

def chat(query):
    try:
      response = openai.Completion.create(
      engine = "text-davinci-003",
      prompt = "query",
      max_tokens = 50,
      temperature = 0.7
      )

      return response.choices[0].text.strip()
    except Exception as e:
      print("An error occurred:", e)
      return "Sorry, I couldn't understand that."
