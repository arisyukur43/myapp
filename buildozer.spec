
[app]

# Nama aplikasi
title = MyApp

# Nama package aplikasi
package.name = myapp
package.domain = org.example

# Folder sumber aplikasi
source.dir = .

# File yang akan dimasukkan ke APK
source.include_exts = py,png,jpg,jpeg,kv,atlas,json,txt,ttf,otf,mp3,wav

# File yang tidak perlu dimasukkan
source.exclude_dirs = .git,.github,.buildozer,bin,__pycache__

# Versi aplikasi
version = 1.0.0

# Library Python
# Tambahkan library lain jika aplikasi menggunakannya
requirements = python3,kivy==2.3.1

# Gunakan branch python-for-android yang sudah diperbaiki
p4a.branch = develop

# Orientasi aplikasi
orientation = portrait

# Dukungan layar
fullscreen = 0

# Android permissions
android.permissions = INTERNET

# Android API
android.api = 35
android.minapi = 24
android.ndk = 25b
android.ndk_api = 24

# Android SDK dan Build Tools
android.sdk = 35
android.build_tools_version = 35.0.0

# Arsitektur Android
android.archs = arm64-v8a

# Lisensi Android
android.accept_sdk_license = True

# Izinkan Buildozer memperbarui komponen SDK
android.skip_update = False

# Android application settings
android.enable_androidx = True

# Pengaturan tambahan
android.allow_backup = True

# Icon aplikasi
# Aktifkan jika file icon.png tersedia
# icon.filename = %(source.dir)s/icon.png

# Splash screen
# Aktifkan jika file presplash.png tersedia
# presplash.filename = %(source.dir)s/presplash.png

# Nama file APK debug
android.debug_artifact = apk

# Log level
log_level = 2


[buildozer]

# Direktori kerja Buildozer
log_level = 2

# Peringatan konfigurasi
warn_on_root = 1
