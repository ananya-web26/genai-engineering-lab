
import requests
import json

url = "http://localhost:11434/api/chat"



payload = {
    "model": "llama3.2",
    
"messages": [
    {
        "role": "system",
        "content": "You are a senior backend engineer. Explain technical concepts using professional terminology and precise technical details."
    },
    {
        "role": "user",
        "content": "Explain what an API is."
    }
]
,
    "stream": True,
    
"options": {
    "temperature": 0.7,
    "num_predict": 500,
    "stop": ["STOP"]
}

    }




try:
    response = requests.post(
        url,
        json=payload,
        stream=True,
        timeout=60
    )

    response.raise_for_status()

    print("AI Response:")

    for line in response.iter_lines():
        if line:
            chunk = json.loads(line)

            content = chunk.get("message", {}).get("content", "")

            print(content, end="", flush=True)

    print()

except requests.exceptions.ConnectionError:
    print("Error: Cannot connect to Ollama.")

except requests.exceptions.Timeout:
    print("Error: Request timed out.")

except requests.exceptions.RequestException as e:
    print("Request error:", e)

except (KeyError, json.JSONDecodeError):
    print("Error: The AI returned an unexpected response.")
