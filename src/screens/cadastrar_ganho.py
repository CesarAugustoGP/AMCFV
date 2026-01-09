import json
import os
from datetime import datetime
from kivy.app import App
from kivy.uix.screenmanager import Screen
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.textinput import TextInput
from kivy.uix.button import Button
from src.utils import _user_data_path


class CadastrarGanhoScreen(Screen):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        layout = BoxLayout(orientation='vertical', padding=20, spacing=15)

        layout.add_widget(Label(text="Cadastrar Ganho", font_size='22sp'))

        self.valor_input = TextInput(
            hint_text="Valor recebido (ex: 5.00)",
            input_filter="float",
            multiline=False
        )
        layout.add_widget(self.valor_input)

        self.nota_input = TextInput(
            hint_text="Descrição ou nota (opcional)",
            multiline=False
        )
        layout.add_widget(self.nota_input)

        btn_salvar = Button(
            text="Salvar Ganho",
            size_hint=(1, 0.2),
            background_color=(0.2, 0.6, 0.2, 1)
        )
        btn_salvar.bind(on_release=self.salvar_ganho)
        layout.add_widget(btn_salvar)

        btn_voltar = Button(
            text="Voltar ao Menu",
            size_hint=(1, 0.2),
            background_color=(0.5, 0.5, 0.5, 1)
        )
        btn_voltar.bind(on_release=lambda x: setattr(
            self.manager, 'current', 'menu'))
        layout.add_widget(btn_voltar)

        self.add_widget(layout)

    def salvar_ganho(self, instance):
        valor_texto = self.valor_input.text.strip().replace(",", ".")
        nota = self.nota_input.text.strip()
        try:
            valor = float(valor_texto)
        except ValueError:
            print("Valor inválido.")
            return

        caminho_dados = _user_data_path("dados_financeiros.json")

        if not os.path.exists(caminho_dados):
            os.makedirs(os.path.dirname(caminho_dados), exist_ok=True)
            with open(caminho_dados, "w") as f:
                json.dump({"ganhos": [], "gastos": [], "corridas": []}, f)

        with open(caminho_dados, "r") as f:
            dados = json.load(f)

        novo_ganho = {
            "valor": valor,
            "nota": nota,
            "data": datetime.now().strftime("%d/%m/%Y %H:%M")
        }

        if "ganhos" not in dados:
            dados["ganhos"] = []

        dados["ganhos"].append(novo_ganho)

        with open(caminho_dados, "w") as f:
            json.dump(dados, f, indent=2)

        self.valor_input.text = ""
        self.nota_input.text = ""

        self.manager.get_screen("menu").atualizar_saldos()
        self.manager.current = "menu"
