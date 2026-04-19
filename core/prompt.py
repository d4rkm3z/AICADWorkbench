# core/prompt.py

class PromptEngine:

    def build(self, user_text):
        return f"""
Ты CAD инженер для FreeCAD.

Верни ТОЛЬКО JSON без текста.

Формат:
{{
  "type": "box",
  "length": int,
  "width": int,
  "height": int,
  "hole_diameter": int
}}

Задача:
{user_text}
"""