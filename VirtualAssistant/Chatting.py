import os
from openai import OpenAI
from config import apikey

# Assuming 'say' is a function that correctly outputs text to speech on your OS
def say(text):
    os.system(f'say "{text}"')

# Initialize the conversation history outside the function
conversation_history = []

def chat(query):
    client = OpenAI(api_key=apikey)
    global conversation_history
    conversation_history.append({"role": "user", "content": query})

    try:
        response = client.chat.completions.create(
            model="gpt-3.5-turbo",
            messages=conversation_history,
            temperature=0.5,
            max_tokens=256,
            top_p=1,
            frequency_penalty=0,
            presence_penalty=0
        )
        ai_response = response.choices[0].message["content"]
        say(ai_response)
        conversation_history.append({"role": "assistant", "content": ai_response})
        return ai_response
    except Exception as e:
        print("An error occurred:", e)
        return "Sorry, I couldn't understand that."

