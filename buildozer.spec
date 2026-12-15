
[app]

# Nama aplikasi
title = SIAP DESA GUMANANO

# Identitas package
package.name = siapdesagumanano
package.domain = id.desagumanano

# Folder sumber aplikasi
source.dir = .

# File yang dimasukkan ke APK
source.include_exts = py,png,jpg,jpeg,kv,atlas,json,txt,ttf,otf,mp3,wav

# File yang dikecualikan
source.exclude_dirs = .git,.github,.buildozer,bin,__pycache__

# Versi aplikasi
version = 1.0.0

# Library Python
requirements = python3,kivy==2.3.1,plyer

# Branch python-for-android
p4a.branch = develop

# Orientasi aplikasi
orientation = portrait
fullscreen = 0

# Izin Android
android.permissions = INTERNET,CAMERA

# Android API
android.api = 35
android.minapi = 24
android.ndk = 25b
android.ndk_api = 24

# Android SDK dan Build Tools
android.sdk = 35
android.build_tools_version = 35.0.0

# Arsitektur
android.archs = arm64-v8a

# Lisensi SDK
android.accept_sdk_license = True
android.skip_update = False

# Pengaturan Android
android.enable_androidx = True
android.allow_backup = True

# Icon aplikasi
# Aktifkan jika icon.png sudah tersedia
# icon.filename = %(source.dir)s/icon.png

# Splash screen
# Aktifkan jika presplash.png sudah tersedia
# presplash.filename = %(source.dir)s/presplash.png

# Format APK
android.debug_artifact = apk

# Logging
log_level = 2


[buildozer]

log_level = 2
warn_on_root = 1
