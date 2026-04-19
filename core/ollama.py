# core/ollama.py
import requests
from core.prompt import PromptEngine
from core.builder import ModelBuilder

class OllamaClient:
    def __init__(self, model="deepseek-coder:6.7b"):
        self.url = "http://localhost:11434/api/generate"
        self.model = model

    def ask(self, prompt):
        res = requests.post(self.url, json={
            "model": self.model,
            "prompt": PromptEngine.build(prompt),
            "stream": False
        })
        
        print(res.json())

        data = res.json()

        if "response" in data:
            return data["response"]

        if "error" in data:
            return f"OLLAMA ERROR: {data['error']}"

        return f"Unexpected response: {data}"
    
    