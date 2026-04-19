# core/builder.py
import FreeCAD as App
import Part

class ModelBuilder:

    def build_from_json(self, params):
        doc = App.activeDocument() or App.newDocument()

        box = Part.makeBox(
            params.get("length", 50),
            params.get("width", 30),
            params.get("height", 10)
        )

        Part.show(box)
        doc.recompute()