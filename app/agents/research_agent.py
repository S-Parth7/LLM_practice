from app.core.llm import LLM

class ResearchAgent:
    def __init__(self):
        self.llm = LLM(temperature=0.2)
    
    def run(self, topic):
        prompt = self._build_prompt(topic)
        return self.llm.chat(prompt)
    
    def run_stream(self, topic):
        prompt = self._build_prompt(topic)
        return self.llm.stream(prompt)

    def _build_prompt(self, topic):
        return f"""
        You are a Research Assistant AI.

        Do the following:
        1. List key concepts
        2. Explain simply
        3. Give real-world examples

        Topic: {topic}
        """