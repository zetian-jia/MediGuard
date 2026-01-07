import os
try:
    from openai import OpenAI
except ImportError:
    OpenAI = None

class LocalLLMAgent:
    def __init__(self, base_url="http://localhost:11434/v1", api_key="ollama"):
        """
        Initialize with a local LLM endpoint (e.g., Ollama, LocalAI).
        """
        self.client = None
        if OpenAI:
            self.client = OpenAI(
                base_url=base_url,
                api_key=api_key,
            )

    def analyze_text(self, text, prompt="Analyze this medical text for inconsistencies."):
        if not self.client:
            return "Error: OpenAI client not initialized (missing library?)"
        
        try:
            response = self.client.chat.completions.create(
                model="qwen:1.5-7b", # Example model name
                messages=[
                    {"role": "system", "content": "You are a medical documentation assistant."},
                    {"role": "user", "content": f"{prompt}\n\nText:\n{text}"}
                ]
            )
            return response.choices[0].message.content
        except Exception as e:
            return f"Error calling local LLM: {str(e)}"
