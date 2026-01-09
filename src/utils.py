import os
import sys
import json
from kivy.uix.textinput import TextInput
from kivy.app import App


def resource_path(relative_path: str) -> str:
    if hasattr(sys, '_MEIPASS'):
        base_path = sys._MEIPASS
    else:
        base_path = os.path.dirname(
            os.path.abspath(__file__))
    return os.path.join(base_path, relative_path)


def _user_data_path(filename: str) -> str:
    try:
        app = App.get_running_app()
        base_path = app.user_data_dir
    except Exception:
        # fallback caso app ainda não tenha iniciado
        base_path = os.path.join(os.getcwd(), "userdata")

    os.makedirs(base_path, exist_ok=True)
    return os.path.join(base_path, filename)


def ensure_json_exists(filename: str, default_content):
    path = _user_data_path(filename)
    if not os.path.exists(path):
        with open(path, "w", encoding="utf-8") as f:
            json.dump(default_content, f, indent=2, ensure_ascii=False)
    return path


class NumericInput(TextInput):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.input_type = "number"   # força teclado numérico no Android
        self.input_filter = "float"  # só aceita números/decimal
        self.multiline = False

    def get_valor(self) -> float:
        if not self.text.strip():
            return 0.0
        return float(self.text)

    def set_valor(self, valor: float):
        self.text = f"{valor:.2f}"
