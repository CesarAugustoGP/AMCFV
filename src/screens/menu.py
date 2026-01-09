import json
from kivy.uix.screenmanager import Screen
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.button import Button
from src.utils import _user_data_path


class MenuPrincipalScreen(Screen):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.total_arrecadado = 0.0
        self.total_gasto = 0.0
        self.lucro = 0.0

        self.layout = BoxLayout(orientation='vertical', padding=20, spacing=15)

        self.label_arrecadado = Label(
            text="Total Arrecadado: R$ 0.00", font_size='20sp'
        )
        self.label_gasto = Label(
            text="Total Gasto: R$ 0.00", font_size='20sp'
        )
        self.label_lucro = Label(
            text="Lucro: R$ 0.00", font_size='22sp', bold=True
        )

        self.layout.add_widget(self.label_arrecadado)
        self.layout.add_widget(self.label_gasto)
        self.layout.add_widget(self.label_lucro)

        botoes = [
            ("Cadastrar Ganho", self.cadastrar_ganho),
            ("Cadastrar Gasto", self.cadastrar_gasto),
            ("Ver Histórico", self.ver_historico),
            ("Iniciar Corrida", self.iniciar_corrida),
            ("Editar Botões de Corrida", self.editar_botoes),
            ("Relatórios", self.abrir_relatorios),  # 🔹 Novo botão
        ]

        for texto, func in botoes:
            btn = Button(text=texto, size_hint=(1, 0.15))
            btn.bind(on_release=func)
            self.layout.add_widget(btn)

        self.add_widget(self.layout)

    def on_pre_enter(self):
        self.atualizar_saldos()

    def atualizar_saldos(self):
        caminho_dados = _user_data_path("dados_financeiros.json")

        try:
            with open(caminho_dados, "r", encoding="utf-8") as f:
                dados = json.load(f)
        except (FileNotFoundError, json.JSONDecodeError):
            dados = {"ganhos": [], "gastos": []}

        self.total_arrecadado = sum(item["valor"] for item in dados["ganhos"])
        self.total_gasto = sum(item["valor"] for item in dados["gastos"])
        self.lucro = self.total_arrecadado - self.total_gasto

        self.label_arrecadado.text = f"Total Arrecadado: R$ {self.total_arrecadado:.2f}"
        self.label_gasto.text = f"Total Gasto: R$ {self.total_gasto:.2f}"
        self.label_lucro.text = f"Lucro: R$ {self.lucro:.2f}"

    def cadastrar_ganho(self, instance):
        self.manager.current = "ganho"
        print("Ação: Cadastrar Ganho")

    def cadastrar_gasto(self, instance):
        self.manager.current = "gasto"
        print("Ação: Cadastrar Gasto")

    def ver_historico(self, instance):
        self.manager.current = "historico"
        print("Ação: Ver Histórico")

    def iniciar_corrida(self, instance):
        self.manager.current = "modo_corrida"
        print("Ação: Iniciar Corrida")

    def editar_botoes(self, instance):
        self.manager.current = "editar_botoes"
        print("Ação: Editar Botões")

    def abrir_relatorios(self, instance):
        self.manager.current = "relatorios"
        print("Ação: Relatórios")
