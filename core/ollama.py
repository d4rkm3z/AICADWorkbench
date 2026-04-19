import requests
from core.prompt import PromptEngine
from core.builder import ModelBuilder
from ui.preferencies import AICADPreferences, Settings


class OllamaClient:
    def __init__(self):
        self.settings: Settings = AICADPreferences().getSettings()

        print(self.settings)

    def ask(self, prompt):
        res = requests.post(self.settings.model_base_url, json={
            "model": self.settings.model_name,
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
