from kivy.app import App
from kivy.clock import Clock
from kivy.core.window import Window
from kivy.uix.screenmanager import ScreenManager 
from kivy.utils import platform 

from screens.splash import SplashScreen
from screens.home import Home
from screens.auth import Auth


if platform not in ('android', 'ios'):
    Window.size = (360, 640)

Window.clearcolor = (60/255, 30/255, 100/255, 1)


class LumiApp(App):
    def build(self):
        sm = ScreenManager()
        sm.add_widget(SplashScreen(name='splash'))
        sm.add_widget(Home(name='home'))
        sm.add_widget(Auth(name='auth'))

        Clock.schedule_once(lambda dt: setattr(sm, 'current', 'home'), 7)
        return sm


if __name__ == '__main__':
    LumiApp().run()
