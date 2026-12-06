[app]
title = SMSBoom
package.name = smsboom
package.domain = org.kivy
source.dir = .
source.include_exts = py,json
version = 1.0.0
requirements = python3,httpx,pydantic,loguru,click,kivy
android.permissions = INTERNET

[buildozer]
log_level = 2
warn_on_root = 0

[app : android]
android.api = 33
android.minapi = 23
android.build_tools_version = 33.0.0
