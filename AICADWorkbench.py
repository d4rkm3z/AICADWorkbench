import FreeCAD as App
import FreeCADGui as Gui

class AICADWorkbench(Gui.Workbench):

    MenuText = "AI CAD Workbench"
    ToolTip = "LLM-powered CAD assistant"

    def Initialize(self):
        App.Console.PrintMessage("Initializing {} workbench".format(self.MenuText))
        self.updateGui()

    def Activated(self):
        from PySide2 import QtCore, QtWidgets
        from ui.panel import AIPanel  # Import the UI panel class

        mw = Gui.getMainWindow()
        dock_name = "AICADWorkbenchDock"

        dock = mw.findChild(QtWidgets.QDockWidget, dock_name)

        if not dock:
            dock = QtWidgets.QDockWidget("AI CAD Assistant")
            dock.setObjectName(dock_name)

            # Create and set the UI panel to the dock widget
            self.panel = AIPanel()  # Instantiate the UI panel class
            dock.setWidget(self.panel.widget)
            mw.addDockWidget(QtCore.Qt.LeftDockWidgetArea, dock)
            self.dock = dock

        dock.show()

    def Deactivated(self):
        pass

    # Дополнительный метод для обновления GUI (если нужно)
    def updateGui(self):
        pass

