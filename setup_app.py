import os, re, urllib.request

os.makedirs("app/src/main/java/com/tajweed/app", exist_ok=True)
os.makedirs("app/src/main/assets/audio/hussary_murattal", exist_ok=True)

with open("settings.gradle", "w") as f:
    f.write('rootProject.name = "TajweedApp"\ninclude ":app"\n')

with open("build.gradle", "w") as f:
    f.write('buildscript {\n  repositories { google(); mavenCentral() }\n  dependencies { classpath "com.android.tools.build:gradle:8.2.2" }\n}\nallprojects { repositories { google(); mavenCentral() } }\n')

with open("app/build.gradle", "w") as f:
    f.write('plugins { id "com.android.application" }\nandroid {\n  namespace "com.tajweed.app"\n  compileSdk 34\n  defaultConfig {\n    applicationId "com.tajweed.app"\n    minSdk 21\n    targetSdk 34\n    versionCode 1\n    versionName "1.0"\n  }\n  buildTypes { release { minifyEnabled false } }\n}\n')

ns = "http://" + "https://android.com"
with open("app/src/main/AndroidManifest.xml", "w", encoding="utf-8") as f:
    f.write(f'<?xml version="1.0" encoding="utf-8"?>\n<manifest xmlns:android="{ns}">\n<uses-permission android:name="android.permission.INTERNET" />\n<application android:label="إتقان التجويد" android:supportsRtl="true" android:theme="@android:style/Theme.NoTitleBar">\n<activity android:name=".MainActivity" android:exported="true">\n<intent-filter>\n<action android:name="android.intent.action.MAIN" />\n<category android:name="android.intent.category.LAUNCHER" />\n</intent-filter>\n</activity>\n</application>\n</manifest>')

with open("app/src/main/java/com/tajweed/app/MainActivity.java", "w", encoding="utf-8") as f:
    f.write('package com.tajweed.app;\nimport android.app.Activity;\nimport android.os.Bundle;\nimport android.webkit.WebSettings;\nimport android.webkit.WebView;\nimport android.webkit.WebViewClient;\npublic class MainActivity extends Activity {\nprivate WebView webView;\n@Override\nprotected void onCreate(Bundle savedInstanceState) {\nsuper.onCreate(savedInstanceState);\nwebView = new WebView(this);\nWebSettings s = webView.getSettings();\ns.setJavaScriptEnabled(true);\ns.setDomStorageEnabled(true);\ns.setAllowFileAccess(true);\ns.setAllowContentAccess(true);\ns.setAllowFileAccessFromFileURLs(true);\ns.setAllowUniversalAccessFromFileURLs(true);\ns.setMediaPlaybackRequiresUserGesture(false);\nwebView.setWebViewClient(new WebViewClient());\nwebView.loadUrl("file:///android_asset/index.html");\nsetContentView(webView);\n}\n@Override\npublic void onBackPressed() {\nif (webView != null && webView.canGoBack()) webView.goBack();\nelse super.onBackPressed();\n}\n}')

for lvl in range(1, 11):
    src = f"level{lvl}_unified.json"
    if os.path.exists(src):
        with open(src, "r", encoding="utf-8") as f:
            c = f.read()
        with open(f"app/src/main/assets/{src}", "w", encoding="utf-8") as f:
            f.write(c)

mp3_codes = set()
for lvl in range(1, 11):
    path = f"app/src/main/assets/level{lvl}_unified.json"
    if os.path.exists(path):
        with open(path, "r", encoding="utf-8") as f:
            mp3_codes.update(re.findall(r'(\d{6}\.mp3)', f.read()))

base = "https://" + "everyayah.com" + "/data/Husary_64kbps/"
for code in sorted(mp3_codes):
    try:
        urllib.request.urlretrieve(base + code, f"app/src/main/assets/audio/hussary_murattal/{code}")
    except Exception as e:
        print("Failed:", code)
