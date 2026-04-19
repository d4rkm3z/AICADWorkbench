from PySide2 import QtWidgets
import FreeCAD as App

class AICADPreferences(QtWidgets.QWidget):

    def __init__(self):
        super().__init__()

        layout = QtWidgets.QFormLayout(self)

        self.model = QtWidgets.QLineEdit()
        self.model.setText(
            App.ParamGet("User parameter:BaseApp/Preferences/AICADWorkbench")
            .GetString("model", "deepseek-coder:6.7b")
        )

        layout.addRow("Ollama model:", self.model)

    def saveSettings(self):
        p = App.ParamGet("User parameter:BaseApp/Preferences/AICADWorkbench")
        p.SetString("model", self.model.text())