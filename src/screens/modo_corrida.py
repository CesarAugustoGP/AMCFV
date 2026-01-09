import json
from datetime import datetime
from kivy.uix.screenmanager import Screen
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.gridlayout import GridLayout
from kivy.uix.label import Label
from kivy.uix.button import Button
from kivy.graphics import Color, Rectangle
from kivy.app import App
from src.utils import _user_data_path


class ModoCorridaScreen(Screen):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.passagens = []
        self.total_corrida = 0.0

        self.layout = BoxLayout(orientation='vertical', padding=20, spacing=10)
        self.label_total = Label(text="Total da Corrida: R$ 0.00", font_size='20sp', color=(
            1, 1, 1, 1), size_hint=(1, 0.1))
        self.layout.add_widget(self.label_total)

        self.botoes_layout = GridLayout(cols=2, spacing=10, size_hint=(1, 0.6))
        self.layout.add_widget(self.botoes_layout)

        acoes_layout = BoxLayout(
            orientation='horizontal', size_hint=(1, 0.1), spacing=10)
        self.btn_undo = Button(text="↩ Desfazer Último",
                               background_color=(0.8, 0.2, 0.2, 1))
        self.btn_undo.bind(on_release=self.desfazer_ultimo)
        self.btn_finalizar = Button(
            text="Finalizar Corrida", background_color=(0.2, 0.6, 0.2, 1))
        self.btn_finalizar.bind(on_release=self.finalizar_corrida)

        acoes_layout.add_widget(self.btn_undo)
        acoes_layout.add_widget(self.btn_finalizar)
        self.layout.add_widget(acoes_layout)

        self.add_widget(self.layout)

        self.bind(size=self._update_bg)
        with self.canvas.before:
            Color(0.05, 0.05, 0.05, 1)
            self.bg_rect = Rectangle(pos=self.pos, size=self.size)

    def _update_bg(self, *args):
        self.bg_rect.pos = self.pos
        self.bg_rect.size = self.size

    def on_pre_enter(self):
        self.passagens = []
        self.total_corrida = 0.0
        self.botoes_layout.clear_widgets()
        self.atualizar_label()

        precos = App.get_running_app().precos_passagem
        for item in precos:
            nome = item["nome"] if item["nome"] else f"R$ {item['preco']:.2f}"
            botao = Button(
                text=f"{nome}\nR$ {item['preco']:.2f}",
                background_color=(0.3, 0.3, 0.3, 1),
                font_size='16sp'
            )
            botao.bind(on_release=lambda btn,
                       preco=item["preco"]: self.adicionar_passagem(preco))
            self.botoes_layout.add_widget(botao)

    def adicionar_passagem(self, valor):
        self.passagens.append(valor)
        self.total_corrida += valor
        self.atualizar_label()

    def desfazer_ultimo(self, instance):
        if self.passagens:
            removido = self.passagens.pop()
            self.total_corrida -= removido
            self.atualizar_label()

    def atualizar_label(self):
        self.label_total.text = f"Total da Corrida: R$ {self.total_corrida:.2f}"

    def finalizar_corrida(self, instance):
        if self.total_corrida > 0:
            caminho_dados = _user_data_path("dados_financeiros.json")
            try:
                with open(caminho_dados, "r") as f:
                    dados = json.load(f)
            except FileNotFoundError:
                dados = {"ganhos": [], "gastos": [], "corridas": []}

            dados["corridas"].append({
                "valor": round(self.total_corrida, 2),
                "data": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                "quantidade": len(self.passagens),
                "valores": self.passagens
            })

            dados["ganhos"].append({
                "valor": round(self.total_corrida, 2),
                "data": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                "nota": "Corrida finalizada"
            })

            with open(caminho_dados, "w") as f:
                json.dump(dados, f, indent=4)

        self.manager.get_screen("menu").atualizar_saldos()
        self.manager.current = "menu"
