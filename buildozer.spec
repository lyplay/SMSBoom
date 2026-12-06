[app]

# Title of your application
title = SMSBoom

# Package name
package.name = smsboom

# Package domain (needs to be unique)
package.domain = org.kivy

# Source code location
source.dir = .

# Extension of source files included in the package
source.include_exts = py

# Version of your application
version = 1.0.0

# Requirements
requirements = python3,kivy,httpx,pydantic,loguru,click

# Android permissions
android.permissions = INTERNET

[buildozer]

# Default log level
log_level = 2

# Don't warn about running as root
warn_on_root = 0

[app : android]

# Target Android API version
android.api = 33

# Minimum Android API version
android.minapi = 23

# NDK version
android.ndk = 28c

# Skip SDK and NDK download
sdk.action = skip
ndk.action = skip

# Fullscreen
fullscreen = 0
