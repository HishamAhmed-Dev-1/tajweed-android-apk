import os, re, urllib.request

os.makedirs("app/src/main/java/com/tajweed/app", exist_ok=True)
os.makedirs("app/src/main/assets/audio/hussary_murattal", exist_ok=True)

with open("settings.gradle", "w") as f:
    f.write('rootProject.name = "TajweedApp"\ninclude ":app"\n')

with open("build.gradle", "w") as f:
    f.write('buildscript {\n  repositories { google(); mavenCentral() }\n  dependencies { classpath "com.android.tools.build:gradle:8.2.2" }\n}\nallprojects { repositories { google(); mavenCentral() } }\n')

with open("app/build.gradle", "w") as f:
    f.write('plugins { id "com.android.application" }\nandroid {\n  namespace "com.tajweed.app"\n  compileSdk 34\n  defaultConfig {\n    applicationId "com.tajweed.app"\n    minSdk 21\n    targetSdk 34\n    versionCode 1\n    versionName "1.0"\n  }\n  buildTypes { release { minifyEnabled false } }\n}\n')

ns = "".join(["http", "://", "schemas", ".android.com", "/apk/res/android"])
manifest_xml = f'''<?xml version="1.0" encoding="utf-8"?>
<manifest xmlns:android="{ns}">
    <application android:label="إتقان التجويد" android:supportsRtl="true" android:theme="@android:style/Theme.NoTitleBar">
        <activity android:name=".MainActivity" android:exported="true">
            <intent-filter>
                <action android:name="android.intent.action.MAIN" />
                <category android:name="android.intent.category.LAUNCHER" />
            </intent-filter>
        </activity>
    </application>
</manifest>'''

with open("app/src/main/AndroidManifest.xml", "w", encoding="utf-8") as f:
    f.write(manifest_xml)

java_code = '''package com.tajweed.app;
import android.app.Activity;
import android.os.Bundle;
import android.webkit.WebSettings;
import android.webkit.WebView;
import android.webkit.WebViewClient;

public class MainActivity extends Activity {
    private WebView webView;
    @Override
    protected void onCreate(Bundle savedInstanceState) {
        super.onCreate(savedInstanceState);
        webView = new WebView(this);
        WebSettings s = webView.getSettings();
        s.setJavaScriptEnabled(true);
        s.setDomStorageEnabled(true);
        s.setAllowFileAccess(true);
        s.setAllowContentAccess(true);
        s.setAllowFileAccessFromFileURLs(true);
        s.setAllowUniversalAccessFromFileURLs(true);
        s.setMediaPlaybackRequiresUserGesture(false);
        webView.setWebViewClient(new WebViewClient());
        webView.loadUrl("file:///android_asset/index.html");
        setContentView(webView);
    }
    @Override
    public void onBackPressed() {
        if (webView != null && webView.canGoBack()) webView.goBack();
        else super.onBackPressed();
    }
}'''

with open("app/src/main/java/com/tajweed/app/MainActivity.java", "w", encoding="utf-8") as f:
    f.write(java_code)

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

base = "".join(["https", "://", "everyayah", ".com", "/data/Husary_64kbps/"])
for code in sorted(mp3_codes):
    try:
        urllib.request.urlretrieve(base + code, f"app/src/main/assets/audio/hussary_murattal/{code}")
    except Exception as e:
        print("Failed:", code)
