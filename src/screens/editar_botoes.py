import json
from kivy.app import App
from kivy.uix.screenmanager import Screen
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.textinput import TextInput
from kivy.uix.button import Button
from kivy.uix.gridlayout import GridLayout
from src.utils import _user_data_path, NumericInput


class EditarBotoesScreen(Screen):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.inputs_nomes = []
        self.inputs_precos = []

        self.layout = BoxLayout(orientation='vertical', padding=20, spacing=15)

        self.layout.add_widget(Label(
            text="Editar Botões de Corrida",
            font_size='20sp',
            size_hint=(1, 0.1),
            halign='center',
            valign='middle',
            text_size=(400, None)
        ))

        self.grid = GridLayout(cols=2, spacing=10, size_hint=(1, 0.7))
        self.layout.add_widget(self.grid)

        self.btn_salvar = Button(
            text="Salvar Alterações",
            size_hint=(1, 0.2),
            background_color=(0.2, 0.6, 0.2, 1)
        )
        self.btn_salvar.bind(on_release=self.salvar_botoes)
        self.layout.add_widget(self.btn_salvar)

        self.add_widget(self.layout)

    def on_pre_enter(self):
        self.grid.clear_widgets()
        self.inputs_nomes.clear()
        self.inputs_precos.clear()

        caminho_precos = _user_data_path("precos.json")
        try:
            with open(caminho_precos, "r", encoding="utf-8") as f:
                precos = json.load(f)
        except FileNotFoundError:
            precos = []

        for i in range(4):
            nome = precos[i]["nome"] if i < len(precos) else ""
            preco = f"{precos[i]['preco']:.2f}" if i < len(precos) else ""

            campo_nome = TextInput(
                text=nome,
                hint_text=f"Nome/Linha {i+1}",
                multiline=False
            )
            campo_preco = NumericInput(
                text=preco,
                hint_text=f"Preço {i+1} {'(obrigatório)' if i == 0 else '(opcional)'}"
            )

            self.inputs_nomes.append(campo_nome)
            self.inputs_precos.append(campo_preco)

            self.grid.add_widget(campo_nome)
            self.grid.add_widget(campo_preco)

    def salvar_botoes(self, instance):
        precos_novos = []
        for i, (nome_input, preco_input) in enumerate(zip(self.inputs_nomes, self.inputs_precos)):
            nome = nome_input.text.strip()
            preco_text = preco_input.text.strip().replace(",", ".")

            if preco_text:
                try:
                    preco_valor = round(float(preco_text), 2)
                    precos_novos.append(
                        {"nome": nome if nome else "", "preco": preco_valor})
                except ValueError:
                    pass
            elif i == 0:
                print("⚠️ O primeiro preço é obrigatório!")
                return

        if not precos_novos:
            print("⚠️ Nenhum preço válido foi inserido.")
            return

        caminho_precos = _user_data_path("precos.json")
        with open(caminho_precos, "w", encoding="utf-8") as f:
            json.dump(precos_novos, f, indent=2, ensure_ascii=False)

        App.get_running_app().precos_passagem = precos_novos
        self.manager.current = "menu"
