[app]
title = SMSBoom
package.name = smsboom
package.domain = org.kivy
source.dir = .
source.include_exts = py,json
source.include_patterns = assets/*
version = 1.0.0
requirements = python3,kivy,httpx,pydantic,loguru,click,openssl,libffi
android.permissions = INTERNET

[buildozer]
log_level = 2
warn_on_root = 0

[app:android]
android.api = 33
android.minapi = 23
android.ndk = 28c
android.sdk_action = skip
android.ndk_action = skip

[app:source]
source_dir = .
