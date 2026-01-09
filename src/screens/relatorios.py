import json
from datetime import datetime
from kivy.uix.screenmanager import Screen
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.spinner import Spinner
from kivy.uix.scrollview import ScrollView
from kivy.uix.button import Button
from src.utils import _user_data_path


class RelatoriosScreen(Screen):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)

        main_layout = BoxLayout(orientation="vertical", padding=15, spacing=10)

        # TOPO - filtros
        filtros = BoxLayout(orientation="vertical", size_hint=(1, None))
        filtros.bind(minimum_height=filtros.setter("height"))

        filtros.add_widget(Label(
            text="[b]Relatórios Financeiros[/b]",
            font_size="24sp",
            markup=True,
            halign="center"
        ))

        self.ano_spinner = Spinner(
            text="Selecione o Ano", size_hint_y=None, height=40)
        self.mes_spinner = Spinner(
            text="Selecione o Mês", size_hint_y=None, height=40)

        filtros.add_widget(
            Label(text="Ano:", font_size="16sp", size_hint_y=None, height=25))
        filtros.add_widget(self.ano_spinner)
        filtros.add_widget(
            Label(text="Mês:", font_size="16sp", size_hint_y=None, height=25))
        filtros.add_widget(self.mes_spinner)

        botoes_box = BoxLayout(size_hint_y=None, height=45, spacing=10)
        btn_gerar = Button(text="Gerar Relatório",
                           background_color=(0.2, 0.6, 0.9, 1))
        btn_gerar.bind(on_release=self.gerar_relatorio)
        btn_voltar = Button(text="Voltar ao Menu",
                            background_color=(0.5, 0.5, 0.5, 1))
        btn_voltar.bind(on_release=lambda x: setattr(
            self.manager, "current", "menu"))
        botoes_box.add_widget(btn_gerar)
        botoes_box.add_widget(btn_voltar)
        filtros.add_widget(botoes_box)
        main_layout.add_widget(filtros)

        # CORPO - relatório (scroll)
        corpo = BoxLayout(orientation="vertical", size_hint=(1, 1))
        self.scroll = ScrollView(size_hint=(1, 1))
        self.label_resultado = Label(
            text="",
            font_size="15sp",
            halign="left",
            valign="top",
            markup=True,
            size_hint_y=None,
        )
        self.label_resultado.bind(texture_size=self._update_text_height)
        self.scroll.add_widget(self.label_resultado)
        corpo.add_widget(self.scroll)
        main_layout.add_widget(corpo)

        self.add_widget(main_layout)

        self.meses_pt = {
            1: "Janeiro", 2: "Fevereiro", 3: "Março", 4: "Abril", 5: "Maio", 6: "Junho",
            7: "Julho", 8: "Agosto", 9: "Setembro", 10: "Outubro", 11: "Novembro", 12: "Dezembro"
        }
        self.dados_por_ano = {}

    def _update_text_height(self, instance, value):
        instance.height = value[1] + 20
        instance.text_size = (self.scroll.width - 25, None)

    def parse_data(self, data_str):
        """Aceita tanto formato BR quanto ISO."""
        for fmt in ("%d/%m/%Y %H:%M", "%Y-%m-%d %H:%M:%S"):
            try:
                return datetime.strptime(data_str, fmt)
            except ValueError:
                continue
        return None

    def on_pre_enter(self):
        """Carrega os dados e preenche os spinners."""
        caminho_dados = _user_data_path("dados_financeiros.json")
        try:
            with open(caminho_dados, "r", encoding="utf-8") as f:
                dados = json.load(f)
        except (FileNotFoundError, json.JSONDecodeError):
            dados = {"ganhos": [], "gastos": [], "corridas": []}

        datas = []
        for grupo in ("ganhos", "gastos", "corridas"):
            for item in dados.get(grupo, []):
                data = self.parse_data(item.get("data", ""))
                if data:
                    datas.append(data)

        if not datas:
            self.ano_spinner.values = []
            self.mes_spinner.values = []
            self.label_resultado.text = "Nenhum dado disponível para gerar relatórios."
            return

        self.dados_por_ano = {}
        for data in datas:
            self.dados_por_ano.setdefault(data.year, set()).add(data.month)

        anos = sorted(self.dados_por_ano.keys())
        self.ano_spinner.values = [str(ano) for ano in anos]

        ultimo_ano = anos[-1]
        self.ano_spinner.text = str(ultimo_ano)
        self._atualizar_meses(str(ultimo_ano))
        self.ano_spinner.bind(text=self._on_ano_selecionado)

    def _on_ano_selecionado(self, spinner, texto):
        self._atualizar_meses(texto)

    def _atualizar_meses(self, ano_texto):
        try:
            ano = int(ano_texto)
        except ValueError:
            return

        meses_num = sorted(self.dados_por_ano.get(ano, []))
        meses_nome = [self.meses_pt[m] for m in meses_num]

        self.mes_spinner.values = meses_nome
        if meses_nome:
            self.mes_spinner.text = meses_nome[-1]
        else:
            self.mes_spinner.text = "Selecione o Mês"

    def gerar_relatorio(self, instance):
        """Gera o relatório completo do mês selecionado."""
        if not self.ano_spinner.text.isdigit():
            self.label_resultado.text = "Selecione um Ano válido."
            return

        ano = int(self.ano_spinner.text)
        mes_nome = self.mes_spinner.text
        mes_num = next((n for n, nome in self.meses_pt.items()
                       if nome == mes_nome), None)

        if not mes_num:
            self.label_resultado.text = "Selecione um Mês válido."
            return

        caminho_dados = _user_data_path("dados_financeiros.json")
        try:
            with open(caminho_dados, "r", encoding="utf-8") as f:
                dados = json.load(f)
        except (FileNotFoundError, json.JSONDecodeError):
            self.label_resultado.text = "Nenhum dado encontrado."
            return

        ganhos, gastos, corridas = [], [], []

        for grupo, lista in [("ganhos", ganhos), ("gastos", gastos), ("corridas", corridas)]:
            for item in dados.get(grupo, []):
                data = self.parse_data(item.get("data", ""))
                if data and data.year == ano and data.month == mes_num:
                    lista.append(item)

        def get_valor(item):
            try:
                return float(item.get("valor", 0))
            except (TypeError, ValueError):
                return 0.0

        total_corridas = sum(get_valor(c) for c in corridas)
        total_ganhos_extras = sum(get_valor(g) for g in ganhos)
        total_gastos = sum(get_valor(g) for g in gastos)
        total_ganhos = total_ganhos_extras + total_corridas
        lucro = total_ganhos - total_gastos

        if not ganhos and not gastos and not corridas:
            self.label_resultado.text = f"Nenhum registro encontrado para {mes_nome}/{ano}."
            return

        texto = (
            f"[b]Relatório de {mes_nome}/{ano}[/b]\n\n"
            f"[b]Total Ganho Corridas:[/b] R$ {total_corridas:.2f}\n"
            f"[b]Outros Ganhos:[/b] R$ {total_ganhos_extras:.2f}\n"
            f"[b]Total de Ganhos (incluindo corridas):[/b] R$ {total_ganhos:.2f}\n"
            f"[b]Total de Gastos:[/b] R$ {total_gastos:.2f}\n"
            f"[b]Lucro:[/b] R$ {lucro:.2f}\n\n"
        )

        if corridas:
            texto += "[b]--- CORRIDAS ---[/b]\n"
            for c in corridas:
                texto += f"{c['data']} - {c.get('quantidade', 0)} Passageiros - R$ {get_valor(c):.2f}\n"
            texto += "\n"

        if ganhos:
            texto += "[b]--- GANHOS ---[/b]\n"
            for g in ganhos:
                texto += f"{g['data']} - {g.get('nota', 'Sem descrição')}: R$ {get_valor(g):.2f}\n"
            texto += "\n"

        if gastos:
            texto += "[b]--- GASTOS ---[/b]\n"
            for g in gastos:
                texto += f"{g['data']} - {g.get('nota', 'Sem descrição')}: R$ {get_valor(g):.2f}\n"

        self.label_resultado.text = texto
        self.label_resultado.markup = True
