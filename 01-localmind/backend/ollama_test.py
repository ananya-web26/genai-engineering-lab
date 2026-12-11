
import requests

url = "http://localhost:11434/api/chat"


messages = [
    {
        "role": "system",
        "content": "You are a friendly AI assistant."
    }
]

while True:

    user_input = input("\nYou: ")

    if user_input.lower() == "exit":
        break

    
    messages = [
    {
        "role": "system",
        "content": "You are a pirate. Always speak like a pirate."
    },
    {
        "role": "user",
        "content": "Explain what an API is."
    }
]
    payload = {
        "model": "llama3.2",
        "messages": messages,
        "stream": False
    }

    response = requests.post(url, json=payload)

    result = response.json()

    answer = result["message"]["content"]

    print("\nAI:", answer)

   