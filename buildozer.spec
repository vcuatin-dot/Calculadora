[app]

android.sdk_path = /home/runner/.buildozer/android/platform/android-sdk

android.ndk_path = /home/runner/.buildozer/android/platform/android-sdk/ndk/27.3.13750724

android.api = 35
android.minapi = 23
android.ndk = 27c
android.ndk_api = 23

android.skip_update = True
android.accept_sdk_license = True

title = Calculadora
package.name = calculadora
package.domain = org.test

source.dir = .
source.include_exts = py,png,jpg,jpeg,kv,atlas,db
source.exclude_dirs = .git,.github,.buildozer,bin

version = 0.1

requirements = python3,kivy,kivymd==1.2.0,pillow

orientation = portrait
fullscreen = 0

presplash.filename = %(source.dir)s/calcu.png
icon.filename = %(source.dir)s/calcu.png

# Android
android.api = 35
android.minapi = 23
android.ndk = 27c
android.ndk_api = 23

android.sdk_path = /usr/local/lib/android/sdk
android.ndk_path = /usr/local/lib/android/sdk/ndk/27.3.13750724

android.skip_update = True
android.accept_sdk_license = True

android.archs = arm64-v8a, armeabi-v7a

# Bootstrap
p4a.bootstrap = sdl2

# Permisos Android (agrega solo los que necesite tu app)
android.permissions = INTERNET

# Configuración adicional
android.allow_backup = True
android.debug_artifact = apk

[buildozer]

log_level = 2
warn_on_root = 1
