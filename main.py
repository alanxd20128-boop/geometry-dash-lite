import kivy
kivy.require('2.1.0')
from kivy.app import App
from kivy.uix.widget import Widget
from kivy.uix.label import Label
from kivy.graphics import Rectangle, Color
from kivy.clock import Clock

class GameWidget(Widget):
    def __init__(self, **kwargs):
        super(GameWidget, self).__init__(**kwargs)
        with self.canvas:
            Color(0.1, 0.1, 0.2, 1)
            self.bg = Rectangle(pos=self.pos, size=self.size)
            Color(0.9, 0.2, 0.2, 1)
            self.player = Rectangle(pos=(100, 100), size=(50, 50))
            Color(0.2, 0.8, 0.2, 1)
            self.ground = Rectangle(pos=(0, 0), size=(800, 50))
        
        self.bind(pos=self.update_canvas, size=self.update_canvas)
        self.vy = 0
        self.is_jumping = False
        Clock.schedule_interval(self.update, 1.0 / 60.0)

    def update_canvas(self, *args):
        self.bg.pos = self.pos
        self.bg.size = self.size
        self.ground.size = (self.width, 50)

    def on_touch_down(self, touch):
        if not self.is_jumping:
            self.vy = 12
            self.is_jumping = True

    def update(self, dt):
        # Gravedad simple estilo Geometry Dash simplificado
        self.vy -= 0.6
        y = self.player.y + self.vy
        if y <= 50:
            y = 50
            self.vy = 0
            self.is_jumping = False
        self.player.pos = (self.player.x, y)

class GeometryDashApp(App):
    def build(self):
        return GameWidget()

if __name__ == '__main__':
    GeometryDashApp().run()
