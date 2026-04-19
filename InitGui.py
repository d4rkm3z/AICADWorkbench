import FreeCAD

if FreeCAD.GuiUp:
    import FreeCADGui as Gui

    from AICADWorkbench import AICADWorkbench
    from ui.preferencies import AICADPreferences

    Gui.addWorkbench(AICADWorkbench())
    Gui.addPreferencePage(AICADPreferences, "AI CAD Workbench")