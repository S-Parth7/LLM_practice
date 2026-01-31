import ollama

resp = ollama.chat(
    model="mistral:7b",
    messages=[{"role": "user", "content": "Count from 1 to 10 slowly"}],
    stream=True
)

for chunk in resp:
    print(chunk)