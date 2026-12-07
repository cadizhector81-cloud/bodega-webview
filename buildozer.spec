[app]

title = Bodega WebView
package.name = bodegawebview
package.domain = org.bodega.webview

source.dir = .
source.include_exts = py,png,jpg,kv,atlas,json

version = 1.0

requirements = python3,kivy,pyjnius

orientation = portrait
fullscreen = 0

android.permissions = INTERNET,CAMERA,ACCESS_NETWORK_STATE,ACCESS_WIFI_STATE
android.cleartext_traffic = True
android.api = 33
android.minapi = 21
android.accept_sdk_license = True

[buildozer]

log_level = 2
warn_on_root = 1