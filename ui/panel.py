# ui/panel.py

from PySide2 import QtWidgets
import json

from core.ollama import OllamaClient
from core.prompt import PromptEngine
from core.builder import ModelBuilder

class AIPanel(QtWidgets.QDockWidget):

    def __init__(self):
        super().__init__("AI CAD Assistant")

        self.llm = OllamaClient()
        self.prompt = PromptEngine()
        self.builder = ModelBuilder()

        self.widget = QtWidgets.QWidget()
        self.setWidget(self.widget)

        self.layout = QtWidgets.QVBoxLayout()

        self.chat = QtWidgets.QTextEdit()
        self.chat.setPlaceholderText("Chat...")

        self.input = QtWidgets.QLineEdit()
        self.input.setPlaceholderText("Text input field")

        self.btn = QtWidgets.QPushButton("Generate")

        self.layout.addWidget(self.chat)
        self.layout.addWidget(self.input)
        self.layout.addWidget(self.btn)

        self.widget.setLayout(self.layout)

        self.btn.clicked.connect(self.generate)

    def generate(self):
        user_text = self.input.text()
        self.chat.append(f"🧑 {user_text}")

        prompt = self.prompt.build(user_text)
        response = self.llm.ask(prompt)

        self.chat.append(f"🤖 {response}")

        try:
            params = json.loads(response)
            self.builder.build_from_json(params)
        except Exception as e:
            self.chat.append(f"❌ JSON error: {e}")