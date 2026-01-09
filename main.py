import os
import json
from kivy.app import App
from kivy.uix.screenmanager import ScreenManager
from src.screens.splash import SplashScreen
from src.screens.cadastro_precos import CadastroPrecosScreen
from src.screens.menu import MenuPrincipalScreen
from src.screens.editar_botoes import EditarBotoesScreen
from src.screens.cadastrar_ganho import CadastrarGanhoScreen
from src.screens.cadastrar_gasto import CadastrarGastoScreen
from src.screens.modo_corrida import ModoCorridaScreen
from src.screens.historico import HistoricoScreen
from src.utils import _user_data_path, resource_path
from src.utils import ensure_json_exists
from src.screens.relatorios import RelatoriosScreen


class AMCFVApp(App):
    precos_passagem = []

    def build(self):
        ensure_json_exists("precos.json", [])
        ensure_json_exists("dados_financeiros.json", {
                           "ganhos": [], "gastos": [], "corridas": []})
        print("Iniciando AMCFV...")
        self.title = "AMCFV - Controle Financeiro de Vans"
        try:
            self.icon = resource_path("assets/Icon.png")
        except Exception:
            self.icon = ""
        caminho_precos = _user_data_path("precos.json")
        if os.path.exists(caminho_precos):
            try:
                with open(caminho_precos, "r", encoding="utf-8") as f:
                    self.precos_passagem = json.load(f)
                print("Preços carregados:", self.precos_passagem)
            except json.JSONDecodeError:
                print("Erro ao carregar o JSON. Usando lista vazia.")
                self.precos_passagem = []
        else:
            print("Arquivo de preços não existe. Usando lista vazia.")
            self.precos_passagem = []

        # Configuração das telas
        sm = ScreenManager()
        sm.add_widget(SplashScreen(name='splash'))
        sm.add_widget(CadastroPrecosScreen(name='cadastro'))
        sm.add_widget(MenuPrincipalScreen(name='menu'))
        sm.add_widget(EditarBotoesScreen(name='editar_botoes'))
        sm.add_widget(CadastrarGanhoScreen(name='ganho'))
        sm.add_widget(CadastrarGastoScreen(name='gasto'))
        sm.add_widget(ModoCorridaScreen(name='modo_corrida'))
        sm.add_widget(HistoricoScreen(name='historico'))
        sm.add_widget(RelatoriosScreen(name="relatorios"))
        sm.current = 'splash'

        print("Aplicativo carregado com sucesso.")
        return sm


if __name__ == "__main__":
    AMCFVApp().run()
