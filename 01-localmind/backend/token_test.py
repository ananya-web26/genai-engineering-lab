
import tiktoken


encoding = tiktoken.get_encoding("cl100k_base")


text = "I am learning LLM engineering with Python."

tokens = encoding.encode(text)

print("Original text:", text)
print("Token IDs:", tokens)
print("Number of tokens:", len(tokens))


print("\nIndividual tokens:")

for token in tokens:
    print(encoding.decode([token]))

