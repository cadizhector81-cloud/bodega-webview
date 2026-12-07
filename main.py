import json
import os

from kivy.app import App
from kivy.clock import Clock
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.button import Button
from kivy.uix.label import Label
from kivy.uix.textinput import TextInput
from kivy.uix.widget import Widget
from kivy.utils import platform

CONFIG_FILE = "servidor_webview.json"


class BodegaWebViewApp(App):

    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.url_servidor = self._cargar_url()
        self.webview = None

    def _ruta_config(self):
        base = self.user_data_dir if self.user_data_dir else "."
        os.makedirs(base, exist_ok=True)
        return os.path.join(base, CONFIG_FILE)

    def _cargar_url(self):
        for ruta in (self._ruta_config(), CONFIG_FILE):
            try:
                if os.path.exists(ruta):
                    with open(ruta, "r", encoding="utf-8") as f:
                        data = json.load(f)
                        url = data.get("url", "").strip()
                        if url:
                            return url
            except Exception:
                pass
        return "http://192.168.101.4:5050"

    def _guardar_url(self, url_texto):
        limpia = url_texto.strip().rstrip("/")
        if limpia and not limpia.startswith("http://") and not limpia.startswith("https://"):
            limpia = "http://" + limpia
        if not limpia:
            limpia = "http://192.168.101.4:5050"
        self.url_servidor = limpia

        for ruta in (self._ruta_config(), CONFIG_FILE):
            try:
                with open(ruta, "w", encoding="utf-8") as f:
                    json.dump({"url": self.url_servidor}, f)
            except Exception:
                pass
        return self.url_servidor

    def build(self):
        self.title = "Bodega WebView"
        raiz = BoxLayout(orientation="vertical")

        # Barra superior para ajustar o guardar la IP/URL del servidor de la PC
        barra = BoxLayout(size_hint_y=None, height=48, padding=4, spacing=4)
        self.inp_url = TextInput(
            text=self.url_servidor,
            hint_text="http://IP_DE_LA_PC:5050",
            multiline=False,
        )
        self.inp_url.bind(on_text_validate=lambda inst: self.conectar_url())

        btn_ir = Button(text="Conectar", size_hint_x=0.26)
        btn_ir.bind(on_release=lambda btn: self.conectar_url())

        barra.add_widget(self.inp_url)
        barra.add_widget(btn_ir)
        raiz.add_widget(barra)

        # Espacio para el WebView nativo en Android (o aviso en PC)
        self.contenedor_web = BoxLayout()
        if platform != "android":
            self.contenedor_web.add_widget(
                Label(
                    text=(
                        "Vista previa en PC.\n"
                        "Al compilar en Android, aquí se abre la WebView\n"
                        f"apuntando a: {self.url_servidor}"
                    ),
                    halign="center",
                    valign="middle",
                )
            )
        raiz.add_widget(self.contenedor_web)

        if platform == "android":
            Clock.schedule_once(lambda dt: self._iniciar_webview_android(), 0.3)

        return raiz

    def _iniciar_webview_android(self):
        try:
            from android.permissions import Permission, request_permissions
            from android.runnable import run_on_ui_thread
            from jnius import autoclass

            request_permissions([
                Permission.INTERNET,
                Permission.CAMERA,
                Permission.ACCESS_NETWORK_STATE,
                Permission.ACCESS_WIFI_STATE,
            ])

            PythonActivity = autoclass("org.kivy.android.PythonActivity")
            WebView = autoclass("android.webkit.WebView")
            WebViewClient = autoclass("android.webkit.WebViewClient")
            WebChromeClient = autoclass("android.webkit.WebChromeClient")
            LayoutParams = autoclass("android.view.ViewGroup$LayoutParams")

            @run_on_ui_thread
            def crear_y_cargar():
                actividad = PythonActivity.mActivity
                wv = WebView(actividad)
                settings = wv.getSettings()
                settings.setJavaScriptEnabled(True)
                settings.setDomStorageEnabled(True)
                settings.setMediaPlaybackRequiresUserGesture(False)
                wv.setWebViewClient(WebViewClient())
                wv.setWebChromeClient(WebChromeClient())
                actividad.addContentView(
                    wv,
                    LayoutParams(LayoutParams.MATCH_PARENT, LayoutParams.MATCH_PARENT),
                )
                self.webview = wv
                wv.loadUrl(self.url_servidor)

            crear_y_cargar()
        except Exception as e:
            self.contenedor_web.clear_widgets()
            self.contenedor_web.add_widget(Label(text=f"Error al iniciar WebView:\n{e}"))

    def conectar_url(self):
        url = self._guardar_url(self.inp_url.text)
        self.inp_url.text = url
        if platform == "android" and self.webview is not None:
            try:
                from android.runnable import run_on_ui_thread

                @run_on_ui_thread
                def cargar():
                    self.webview.loadUrl(url)

                cargar()
            except Exception:
                pass


if __name__ == "__main__":
    BodegaWebViewApp().run()