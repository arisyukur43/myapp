[app]
title = Arisyukur App
package.name = arisyukurapp
package.domain = org.test
source.dir = .
source.include_exts = py,png,jpg,kv,atlas
version = 0.1
requirements = python3,kivy
orientation = portrait
fullscreen = 0
android.api = 33
android.minapi = 24
android.ndk = 25b
android.build_tools_version = 35.0.0
android.accept_sdk_license = True
android.archs = arm64-v8a, armeabi-v7a
p4a.branch = v2024.01.21
android.allow_backup = True
android.skip_update = false
osx.kivy_version = 2.2.0
ios.kivy_ios_url = https://github.com/kivy/kivy-ios
ios.kivy_ios_branch = master
ios.ios_deploy_url = https://github.com/phonegap/ios-deploy
ios.ios_deploy_branch = 1.12.2
ios.codesign.allowed = false

[buildozer]
log_level = 2
warn_on_root = 1
p4a.branch = v2024.01.21
