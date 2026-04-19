from dataclasses import dataclass

from PySide2 import QtWidgets
import FreeCAD as App

WORKBENCH_PARAMS_KEY = "User parameter:BaseApp/Preferences/AICADWorkbench"

MODEL_NAME_KEY = "model_name"
MODEL_BASE_URL_KEY = "model_base_url"


@dataclass
class Settings:
    model_name: str
    model_base_url: str


class AICADPreferences(QtWidgets.QWidget):
    def __init__(self):
        super().__init__()

        layout = QtWidgets.QFormLayout(self)

        # model base url
        self.modelBaseUrl = QtWidgets.QLineEdit()
        self.modelBaseUrl.setText(
            App.ParamGet(WORKBENCH_PARAMS_KEY).GetString(
                MODEL_BASE_URL_KEY, "")
        )
        layout.addRow("Model baseUrl:", self.modelBaseUrl)

        # model name
        self.model = QtWidgets.QLineEdit()
        self.model.setText(
            App.ParamGet(WORKBENCH_PARAMS_KEY).GetString(MODEL_NAME_KEY, "")
        )
        layout.addRow("Model name:", self.model)

    def saveSettings(self):
        p = App.ParamGet(WORKBENCH_PARAMS_KEY)
        p.SetString(MODEL_BASE_URL_KEY, self.modelBaseUrl.text())
        p.SetString(MODEL_NAME_KEY, self.model.text())

    def getSettings(self) -> Settings:
        appParams = App.ParamGet(WORKBENCH_PARAMS_KEY)

        return Settings(
            model_name=appParams.GetString(MODEL_NAME_KEY, ""),
            model_base_url=appParams.GetString(MODEL_BASE_URL_KEY, "")
        )
