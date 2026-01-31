import ollama

MODEL="mistral:7b"

class LLM:
    def __init__(self, temperature=0.3):
        self.temperature = temperature

    def stream(self, prompt):
        response = ollama.chat(model=MODEL, messages=[{"role": "user", "content": prompt}], options={"temperature": self.temperature}, stream=True)
        for chunk in response:
            if "message" in chunk and "content" in chunk["message"]:
                yield chunk["message"]["content"]

