[app]

# Cripto Señales para Android - Autor: Luis Tranche Casado
title = Cripto Señales
package.name = criptosenales
package.domain = es.luistranche
version = 1.1

source.dir = .
source.include_exts = py,png
source.exclude_dirs = bin,.buildozer,.github

# python3 + kivy para la interfaz; sqlite3 (base de datos), openssl y certifi (https).
# charset_normalizer fijado en 3.3.2 (versión solo Python): las más nuevas traen un paquete
# para Android que la herramienta no sabe instalar y el APK falla al final.
requirements = python3,kivy==2.3.1,sqlite3,openssl,certifi,pyjnius,charset_normalizer==3.3.2

icon.filename = %(source.dir)s/icon.png
presplash.filename = %(source.dir)s/icon.png
android.presplash_color = #0e1217

orientation = portrait
fullscreen = 0

android.permissions = INTERNET, ACCESS_NETWORK_STATE
android.api = 34
# Se usa el SDK de Android que ya trae el servidor de GitHub (lo prepara el workflow) y no se
# actualiza: la actualización intentaba bajar unas build-tools de prueba (38.0.0rc1) que no existen
# y el APK fallaba con «Aidl not found».
android.skip_update = True
android.minapi = 24
# solo 64 bits (todos los móviles de los últimos años); la pasada de 32 bits rompía el pip
# interno de la herramienta y además alarga la compilación
android.archs = arm64-v8a
android.accept_sdk_license = True
android.allow_backup = True

[buildozer]
log_level = 2
warn_on_root = 1
