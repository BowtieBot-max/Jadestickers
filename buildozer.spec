[app]
title = Jade Stickers
package.name = jadestickers
package.domain = com.jade
version = 1.0.0

source.dir = .
source.include_exts = py,png,jpg,kv

requirements = python3,kivy,pillow,pyjnius

orientation = portrait

# Permissions
android.permissions = READ_EXTERNAL_STORAGE

# Target SDK
android.api = 33
android.minapi = 21
android.ndk = 25b

# Release settings
android.debuggable = 0

# App icon
icon.filename = icon.png