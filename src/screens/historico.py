import json
from kivy.uix.screenmanager import Screen
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.button import Button
from kivy.uix.label import Label
from kivy.uix.anchorlayout import AnchorLayout
from kivy.uix.scrollview import ScrollView
from kivy.uix.popup import Popup
from kivy.uix.textinput import TextInput
from src.utils import _user_data_path


class HistoricoScreen(Screen):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.tipo_atual = "corridas"
        self.dados = {}

        layout = BoxLayout(orientation='vertical', padding=10, spacing=10)

        botoes_tipo = BoxLayout(size_hint=(1, 0.1), spacing=10)
        self.btn_corridas = Button(
            text="Corridas", on_release=lambda x: self.mudar_tipo("corridas"))
        self.btn_ganhos = Button(
            text="Ganhos", on_release=lambda x: self.mudar_tipo("ganhos"))
        self.btn_gastos = Button(
            text="Gastos", on_release=lambda x: self.mudar_tipo("gastos"))

        botoes_tipo.add_widget(self.btn_corridas)
        botoes_tipo.add_widget(self.btn_ganhos)
        botoes_tipo.add_widget(self.btn_gastos)
        layout.add_widget(botoes_tipo)

        self.scroll = ScrollView()
        self.container = BoxLayout(
            orientation='vertical', size_hint_y=None, spacing=10)
        self.container.bind(minimum_height=self.container.setter('height'))
        self.scroll.add_widget(self.container)
        layout.add_widget(self.scroll)

        voltar_layout = AnchorLayout(size_hint=(
            1, 0.1), anchor_x='center', anchor_y='center')
        btn_voltar = Button(text="Voltar ao Menu", size_hint=(0.3, 1))
        btn_voltar.bind(on_release=lambda x: setattr(
            self.manager, 'current', 'menu'))
        voltar_layout.add_widget(btn_voltar)
        layout.add_widget(voltar_layout)

        self.add_widget(layout)

    def on_pre_enter(self):
        self.carregar_dados()
        self.exibir_lista()

    def carregar_dados(self):
        try:
            caminho_dados = _user_data_path("dados_financeiros.json")
            with open(caminho_dados, "r") as f:
                self.dados = json.load(f)
        except FileNotFoundError:
            self.dados = {"corridas": [], "ganhos": [], "gastos": []}

        for chave in ("corridas", "ganhos", "gastos"):
            if chave not in self.dados:
                self.dados[chave] = []

    def mudar_tipo(self, tipo):
        self.tipo_atual = tipo
        self.exibir_lista()

    def exibir_lista(self):
        self.container.clear_widgets()
        lista = self.dados.get(self.tipo_atual, [])

        if not lista:
            self.container.add_widget(
                Label(text="Nenhum registro encontrado.", size_hint_y=None, height=40))
            return

        for i, item in enumerate(lista):
            box = BoxLayout(size_hint_y=None, height=70, spacing=10)
            if self.tipo_atual == "corridas":
                texto = f"[{item.get('data', '')}]: R$ {item.get('valor', 0):.2f} - {item.get('quantidade', '?')} passagens"
            else:
                nota = item.get("nota", "")
                texto = f"[{item.get('data', '')}]: R$ {item.get('valor', 0):.2f} - {nota}"

            label = Label(text=texto, size_hint_x=0.7)
            btn_editar = Button(text="Editar", size_hint_x=0.15)
            btn_excluir = Button(text="Excluir", size_hint_x=0.15)
            btn_editar.bind(on_release=lambda btn,
                            idx=i: self.abrir_edicao(idx))
            btn_excluir.bind(on_release=lambda btn,
                             idx=i: self.excluir_item(idx))

            box.add_widget(label)
            box.add_widget(btn_editar)
            box.add_widget(btn_excluir)

            self.container.add_widget(box)

    def abrir_edicao(self, idx):
        item = self.dados[self.tipo_atual][idx]
        content = BoxLayout(orientation='vertical', spacing=10, padding=10)
        valor_input = TextInput(
            text=str(item.get("valor", "")), input_filter="float", multiline=False)
        nota_input = TextInput(text=item.get(
            "nota", "") if self.tipo_atual != "corridas" else "", multiline=False)

        content.add_widget(Label(text="Valor:"))
        content.add_widget(valor_input)
        if self.tipo_atual != "corridas":
            content.add_widget(Label(text="Descrição / Nota:"))
            content.add_widget(nota_input)

        btn_salvar = Button(text="Salvar", size_hint_y=None, height=40)
        content.add_widget(btn_salvar)

        popup = Popup(
            title=f"Editar {self.tipo_atual[:-1].capitalize()}", content=content, size_hint=(0.8, 0.5))

        def salvar_acao(instance):
            try:
                novo_valor = float(valor_input.text.strip().replace(",", "."))
            except ValueError:
                erro_popup = Popup(title="Erro", content=Label(
                    text="Valor inválido!"), size_hint=(0.6, 0.3))
                erro_popup.open()
                return

            self.dados[self.tipo_atual][idx]["valor"] = round(novo_valor, 2)
            if self.tipo_atual != "corridas":
                self.dados[self.tipo_atual][idx]["nota"] = nota_input.text.strip()

            caminho_dados = _user_data_path("dados_financeiros.json")
            with open(caminho_dados, "w") as f:
                json.dump(self.dados, f, indent=4)

            popup.dismiss()
            self.exibir_lista()

        btn_salvar.bind(on_release=salvar_acao)
        popup.open()

    def excluir_item(self, idx):
        def confirmar_exclusao(instance):
            self.dados[self.tipo_atual].pop(idx)
            caminho_dados = _user_data_path("dados_financeiros.json")
            with open(caminho_dados, "w") as f:
                json.dump(self.dados, f, indent=4)
            popup.dismiss()
            self.exibir_lista()

        popup = Popup(title="Confirmar Exclusão", content=BoxLayout(
            orientation='vertical', padding=10, spacing=10), size_hint=(0.7, 0.3))
        box = popup.content
        box.add_widget(Label(text="Tem certeza que deseja excluir este item?"))

        btns = BoxLayout(spacing=10, size_hint_y=None, height=40)
        btn_sim = Button(text="Sim")
        btn_nao = Button(text="Não")
        btn_sim.bind(on_release=confirmar_exclusao)
        btn_nao.bind(on_release=lambda x: popup.dismiss())

        btns.add_widget(btn_sim)
        btns.add_widget(btn_nao)
        box.add_widget(btns)

        popup.open()
