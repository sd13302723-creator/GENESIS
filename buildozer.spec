[app]

title = GENESIS
package.name = genesis
package.domain = org.genesis.english

source.dir = .
source.include_exts = py,png,jpg,kv,atlas,db,json,txt
source.exclude_dirs = tests,.github,.git,.buildozer,bin

version = 0.1.0

requirements = python3,kivy

orientation = portrait
fullscreen = 0

android.permissions = INTERNET,ACCESS_NETWORK_STATE
android.api = 34
android.build_tools_version = 34.0.0
android.minapi = 24
android.accept_sdk_license = True
android.archs = arm64-v8a

[buildozer]

log_level = 2
warn_on_root = 1
