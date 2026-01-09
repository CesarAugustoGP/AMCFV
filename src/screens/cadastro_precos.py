from kivy.uix.screenmanager import Screen
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.gridlayout import GridLayout
from kivy.uix.textinput import TextInput
from kivy.uix.button import Button
from kivy.uix.label import Label
import json
from kivy.app import App
from src.utils import _user_data_path, NumericInput


class CadastroPrecosScreen(Screen):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.input_nomes = []
        self.input_precos = []

        layout = BoxLayout(orientation='vertical', padding=20, spacing=15)

        layout.add_widget(Label(
            text="Cadastro de Preços de Passagem",
            font_size='20sp',
            size_hint=(1, 0.1),
            halign='center',
            valign='middle',
            text_size=(400, None)
        ))

        grid = GridLayout(cols=2, spacing=10, size_hint=(1, 0.7))

        for i in range(4):
            campo_nome = TextInput(
                hint_text=f"Nome/Linha {i+1} (opcional)",
                multiline=False
            )
            campo_preco = NumericInput(
                hint_text=f"Preço {i+1} {'(obrigatório)' if i == 0 else '(opcional)'}"
            )
            self.input_nomes.append(campo_nome)
            self.input_precos.append(campo_preco)
            grid.add_widget(campo_nome)
            grid.add_widget(campo_preco)

        layout.add_widget(grid)

        btn_salvar = Button(
            text="Salvar Preços",
            size_hint=(1, 0.2),
            background_color=(0.2, 0.6, 0.2, 1)
        )
        btn_salvar.bind(on_release=self.salvar_precos)

        layout.add_widget(btn_salvar)
        self.add_widget(layout)

    def salvar_precos(self, instance):
        precos = []
        for i, (nome_input, preco_input) in enumerate(zip(self.input_nomes, self.input_precos)):
            nome = nome_input.text.strip()
            preco_text = preco_input.text.strip().replace(",", ".")

            if preco_text:
                try:
                    preco_valor = round(float(preco_text), 2)
                    precos.append(
                        {"nome": nome if nome else "", "preco": preco_valor}
                    )
                except ValueError:
                    pass
            elif i == 0:
                print("⚠️ O primeiro preço é obrigatório!")
                return

        if len(precos) == 0:
            print("⚠️ Por favor, insira ao menos um preço válido.")
            return

        with open(_user_data_path("precos.json"), "w", encoding="utf-8") as f:
            json.dump(precos, f, indent=2)

        app = App.get_running_app()
        app.precos_passagem = precos

        self.manager.current = "menu"
