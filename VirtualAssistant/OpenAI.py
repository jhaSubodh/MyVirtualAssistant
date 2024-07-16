import os
from openai import OpenAI
from config import apikey

def ai(prompt):
    try:
        client = OpenAI(api_key=apikey)
        text = f"OpenAI response for Prompt: {prompt} \n ********************* \n\n"

        response = client.chat.completions.create(
            model="gpt-3.5-turbo",
            messages=[
                {
                    "role": "user",
                    "content": prompt,
                }
            ],
            temperature=0.5,
            max_tokens=256,
            top_p=1,
            frequency_penalty=0,
            presence_penalty=0
        )
        generated_text = response["choices"][0]["text"]
        print(generated_text)
        text += generated_text

        # Creating directory if it doesn't exist
        if not os.path.exists("OpenAI"):
            os.mkdir("OpenAI")

        # Generating filename
        filename = ''.join(prompt.split('ai')[1:]).strip() + ".txt"
        file_path = os.path.join("OpenAI", filename)

        # Writing to file
        with open(file_path, "w") as f:
            f.write(text)

        print(f"Response saved to {file_path}")

    except Exception as e:
        print("An error occurred:", str(e))
