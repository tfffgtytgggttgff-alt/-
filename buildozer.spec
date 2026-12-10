[app]
title = My App
package.name = myapp
package.domain = com.example
source.dir = .
source.include_exts = py,png,jpg,kv,atlas
version = 1.0.0
requirements = python3==3.13.9,hostpython3==3.13.9,kivy==2.3.1,openssl,sqlite3
orientation = portrait
fullscreen = 0
p4a.local_recipes = p4a-recipes

[buildozer]
log_level = 2
warn_on_root = 0

android.minapi = 24
android.ndk_api = 24
android.api = 34
android.archs = arm64-v8a
android.permissions = INTERNET
