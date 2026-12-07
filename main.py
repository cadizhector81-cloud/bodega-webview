from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.textinput import TextInput
from kivy.uix.button import Button
from kivy.utils import platform
from kivy.clock import Clock

try:
    from android.runnable import run_on_ui_thread
    from jnius import autoclass
except ImportError:
    run_on_ui_thread = lambda f: f
    autoclass = None


class BodegaWebViewLayout(BoxLayout):
    def __init__(self, **kwargs):
        super().__init__(orientation="vertical", padding=10, spacing=8, **kwargs)
        self.webview = None

        barra = BoxLayout(size_hint_y=None, height="48dp", spacing=8)
        self.url_input = TextInput(
            text="http://192.168.101.4:5050",
            hint_text="http://IP_DE_LA_PC:5050",
            multiline=False,
            size_hint_x=0.75,
        )
        btn_ir = Button(
            text="Conectar",
            size_hint_x=0.25,
        )
        btn_ir.bind(on_press=self.cargar_url)

        barra.add_widget(self.url_input)
        barra.add_widget(btn_ir)
        self.add_widget(barra)

        self.estado_label = Label(
            text="Escribe la IP de tu servidor en la PC y pulsa Conectar",
            size_hint_y=None,
            height="28dp",
        )
        self.add_widget(self.estado_label)

        self.contenedor_web = BoxLayout()
        self.add_widget(self.contenedor_web)

        if platform == "android" and autoclass is not None:
            Clock.schedule_once(lambda dt: self.crear_webview(), 0.5)
        else:
            self.contenedor_web.add_widget(
                Label(text="Vista previa de escritorio (WebView nativo funciona en Android)")
            )

    def normalizar_url(self, raw_url):
        url = (raw_url or "").strip()
        if not url:
            return "http://192.168.101.4:5050"
        if not url.startswith("http://") and not url.startswith("https://"):
            url = "http://" + url
        return url

    def cargar_url(self, *_args):
        url = self.normalizar_url(self.url_input.text)
        self.url_input.text = url
        self.estado_label.text = f"Cargando: {url}"
        if platform == "android" and self.webview is not None:
            self._cargar_en_android(url)

    @run_on_ui_thread
    def _cargar_en_android(self, url):
        if self.webview is not None:
            self.webview.loadUrl(url)

    @run_on_ui_thread
    def crear_webview(self):
        try:
            PythonActivity = autoclass("org.kivy.android.PythonActivity")
            WebView = autoclass("android.webkit.WebView")
            WebViewClient = autoclass("android.webkit.WebViewClient")
            activity = PythonActivity.mActivity

            wv = WebView(activity)
            settings = wv.getSettings()
            settings.setJavaScriptEnabled(True)
            settings.setDomStorageEnabled(True)
            settings.setLoadWithOverviewMode(True)
            settings.setUseWideViewPort(True)

            wv.setWebViewClient(WebViewClient())
            activity.setContentView(wv)
            self.webview = wv

            url_inicial = self.normalizar_url(self.url_input.text)
            wv.loadUrl(url_inicial)
            self.estado_label.text = f"Conectado a: {url_inicial}"
        except Exception as e:
            self.estado_label.text = f"Error WebView: {e}"


class BodegaWebViewApp(App):
    def build(self):
        self.title = "Bodega WebView"
        return BodegaWebViewLayout()


if __name__ == "__main__":
    BodegaWebViewApp().run()
