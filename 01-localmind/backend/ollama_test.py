
import requests

url = "http://localhost:11434/api/chat"

payload = {
    "model": "llama3.2",
    "messages": [
        {
            "role": "user",
            "content": """
            Analyse the topic RAG and return:
            1. topic
            2. difficulty
            3. one-line explanation

            Return the answer as JSON only.
            """
        }
    ],
    "format": "json",
    "stream": False
}

response = requests.post(url, json=payload)

result = response.json()

answer = result["message"]["content"]

print(answer)
