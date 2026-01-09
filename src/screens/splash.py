from kivy.uix.floatlayout import FloatLayout
from kivy.graphics import Rectangle, Color
from kivy.uix.label import Label
from kivy.clock import Clock
from kivy.uix.screenmanager import Screen
from kivy.app import App


class SplashBackground(FloatLayout):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.bind(size=self._update_canvas, pos=self._update_canvas)
        self._update_canvas()

    def _update_canvas(self, *args):
        self.canvas.before.clear()
        with self.canvas.before:
            for i in range(20):
                gray = 0.05 + (i * 0.03)
                Color(gray, gray, gray, 1)
                Rectangle(
                    pos=(0, i * (self.height / 20)),
                    size=(self.width, self.height / 20)
                )


class SplashScreen(Screen):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        layout = FloatLayout()
        layout_canvas = SplashBackground()
        layout.add_widget(layout_canvas)

        titulo = Label(
            text="Aplicativo Móvel para\nControle Financeiro de Vans",
            font_size='24sp',
            halign='center',
            valign='middle',
            color=(1, 1, 1, 1),
            pos_hint={'center_x': 0.5, 'center_y': 0.55},
            text_size=(800, None)
        )
        autor = Label(
            text="Feito por: Cesar Augusto Gonçalves Pires",
            font_size='16sp',
            halign='center',
            valign='middle',
            color=(0.9, 0.9, 0.9, 1),
            pos_hint={'center_x': 0.5, 'center_y': 0.47},
            text_size=(800, None)
        )
        uerj = Label(
            text="Aluno da UERJ - ZONA OESTE",
            font_size='14sp',
            halign='center',
            valign='middle',
            color=(0.8, 0.8, 0.8, 1),
            pos_hint={'center_x': 0.5, 'center_y': 0.42},
            text_size=(800, None)
        )

        layout.add_widget(titulo)
        layout.add_widget(autor)
        layout.add_widget(uerj)
        self.add_widget(layout)

    def on_enter(self):
        Clock.schedule_once(self.proximo, 3)

    def proximo(self, *args):
        app = App.get_running_app()
        self.manager.current = 'cadastro' if not app.precos_passagem else 'menu'
