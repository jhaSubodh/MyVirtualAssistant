import os
from openai import OpenAI
from config import apikey

def say(text):
    os.system(f'say "{text}"')

chatStr = ""
def chat(query):
    client = OpenAI(api_key=apikey)
    chatStr = f"Subodh: {query}\n Jasper: "

    try:
        response = client.chat.completions.create(
            model="gpt-3.5-turbo",
            messages=[
                {
                    "role": "user",
                    "content": chatStr,
                }
            ],
            temperature=0.5,
            max_tokens=256,
            top_p=1,
            frequency_penalty=0,
            presence_penalty=0
        )
        ai_response = response["choices"][0]["text"]
        say(ai_response)
        chatStr += f"{ai_response}\n"
        return ai_response
    except Exception as e:
        print("An error occurred:", e)
        return "Sorry, I couldn't understand that."
