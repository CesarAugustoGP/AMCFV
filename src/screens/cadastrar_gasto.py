import json
from datetime import datetime
from kivy.uix.screenmanager import Screen
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.textinput import TextInput
from kivy.uix.button import Button
from kivy.uix.label import Label
from src.utils import _user_data_path


class CadastrarGastoScreen(Screen):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        layout = BoxLayout(orientation='vertical', padding=20, spacing=15)

        layout.add_widget(Label(text="Cadastrar Gasto", font_size='22sp'))

        self.valor_input = TextInput(
            hint_text="Valor gasto (ex: 10.00)",
            input_filter="float",
            multiline=False
        )
        layout.add_widget(self.valor_input)

        self.nota_input = TextInput(
            hint_text="Descrição do gasto (opcional)",
            multiline=False
        )
        layout.add_widget(self.nota_input)

        btn_salvar = Button(
            text="Salvar Gasto",
            size_hint=(1, 0.2),
            background_color=(0.8, 0.3, 0.3, 1)
        )
        btn_salvar.bind(on_release=self.salvar_gasto)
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

    def salvar_gasto(self, instance):
        valor_texto = self.valor_input.text.strip().replace(",", ".")
        nota = self.nota_input.text.strip()
        try:
            valor = float(valor_texto)
        except ValueError:
            print("Valor inválido.")
            return

        caminho_dados = _user_data_path("dados_financeiros.json")
        try:
            with open(caminho_dados, "r") as f:
                dados = json.load(f)
        except FileNotFoundError:
            dados = {"ganhos": [], "gastos": [], "corridas": []}

        novo_gasto = {
            "valor": valor,
            "nota": nota,
            "data": datetime.now().strftime("%d/%m/%Y %H:%M")
        }

        dados["gastos"].append(novo_gasto)

        with open(caminho_dados, "w") as f:
            json.dump(dados, f, indent=2)

        self.valor_input.text = ""
        self.nota_input.text = ""

        self.manager.current = "menu"
