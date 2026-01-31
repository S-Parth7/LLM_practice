import time
import ollama

MODEL = "mistral:7b"

def call_llm(prompt, temperature = 0.3):
    start = time.time()
    response = ollama.chat(model=MODEL, messages=[{"role": "user", "content": prompt}], options={"temperature": temperature})
    latency = round(time.time() - start, 2)
    return response["message"]["content"], latency

if __name__ == "__main__":
    text, t = call_llm("Explain how transformers use attention in simple terms.")
    print("\n-----Response-----\n")
    print(text)
    print(f"\nLatency: {t} sec")
