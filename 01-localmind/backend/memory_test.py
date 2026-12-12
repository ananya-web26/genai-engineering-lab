
import requests

url = "http://localhost:11434/api/chat"

messages = [
    {
        "role": "system",
        "content": "You are a friendly personal assistant. Remember information shared in this conversation."
    }
]

print("LocalMind Memory Test")
print("Type 'exit' to quit.\n")

while True:

    user_input = input("You: ")

    if user_input.lower() == "exit":
        break

    messages.append({
        "role": "user",
        "content": user_input
    })

    payload = {
        "model": "llama3.2",
        "messages": messages,
        "stream": False
    }

    try:
        response = requests.post(
            url,
            json=payload,
            timeout=60
        )

        response.raise_for_status()

        result = response.json()
        answer = result["message"]["content"]

        print("\nLocalMind:", answer, "\n")

        messages.append({
            "role": "assistant",
            "content": answer
        })

    except requests.exceptions.RequestException as e:
        print("Error:", e)
        messages.pop()

