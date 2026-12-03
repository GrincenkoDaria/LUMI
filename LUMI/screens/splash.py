import random
from kivy.animation import Animation
from kivy.lang import Builder
from kivy.properties import NumericProperty, StringProperty
from kivy.uix.screenmanager import Screen

Builder.load_file('screens/splash.kv')


class SplashScreen(Screen):
    progress = NumericProperty(0)
    citat = StringProperty("")

    citaty = [
        "Aj tá najmenšia iskra dokáže rozžiariť celý svet.",
        "Šťastie je svetlo, ktoré rastie, keď sa oň delíš.",
        "Každé nové stretnutie je malým svetielkom v neznámom meste.",
        "Kde je svetlo, tam je aj cesta k novým zážitkom.",
        "Nečakaj na svetlo, poď ho spolu s nami objaviť."
    ]

    def on_enter(self):
        self.progress = 0
        self.citat = random.choice(self.citaty)
        Animation(progress=100, duration=5).start(self)
