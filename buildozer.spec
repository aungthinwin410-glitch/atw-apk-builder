[app]
title = A.T.W Code Search
package.name = atwcodesearch
package.domain = org.atw
source.dir = .
source.include_exts = py,png,jpg,kv,atlas,db,json,txt
version = 1.0
requirements = python3,requests,urllib3,charset-normalizer,idna,certifi,rich,pygments,markdown-it-py,mdurl
orientation = portrait
fullscreen = 0
android.permissions = INTERNET,ACCESS_NETWORK_STATE,ACCESS_WIFI_STATE
android.api = 33
android.minapi = 21
android.accept_sdk_license = True

[buildozer]
log_level = 2
warn_on_root = 1
