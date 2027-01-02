import os
import zipfile

os.makedirs("app/src/main/java/com/tajweed/app", exist_ok=True)
os.makedirs("app/src/main/assets", exist_ok=True)

web_archive = "Tsgweed.app New.zip"
web_entry = ", tajweed.app_v3_4/index.html"
with zipfile.ZipFile(web_archive) as archive:
    html = archive.read(web_entry).decode("utf-8")
if len(html) < 10000 or 'id="manifest-data"' not in html:
    raise RuntimeError(f"{web_entry} is missing the complete application page")
with open("app/src/main/assets/index.html", "w", encoding="utf-8") as f:
    f.write(html)

with open("settings.gradle", "w") as f:
    f.write('rootProject.name = "TajweedApp"\ninclude ":app"\n')

with open("build.gradle", "w") as f:
    f.write('buildscript {\n  repositories { google(); mavenCentral() }\n  dependencies { classpath "com.android.tools.build:gradle:8.10.1" }\n}\nallprojects { repositories { google(); mavenCentral() } }\n')

with open("app/build.gradle", "w") as f:
    f.write('''plugins { id "com.android.application" }
def uploadStoreFile = System.getenv("APP_UPLOAD_KEYSTORE_FILE")
def uploadKeyAlias = System.getenv("APP_UPLOAD_KEY_ALIAS")
def uploadStorePassword = System.getenv("APP_UPLOAD_STORE_PASSWORD")
def uploadKeyPassword = System.getenv("APP_UPLOAD_KEY_PASSWORD")
def hasUploadSigning = [uploadStoreFile, uploadKeyAlias, uploadStorePassword, uploadKeyPassword].every { it }

android {
  namespace "com.tajweed.app"
  compileSdk 36
  defaultConfig {
    applicationId "com.tajweed.app"
    minSdk 21
    targetSdk 36
    versionCode 1
    versionName "3.4.0"
  }
  signingConfigs {
    if (hasUploadSigning) {
      release {
        storeFile file(uploadStoreFile)
        storePassword uploadStorePassword
        keyAlias uploadKeyAlias
        keyPassword uploadKeyPassword
      }
    }
  }
  buildTypes {
    release {
      minifyEnabled false
      if (hasUploadSigning) signingConfig signingConfigs.release
    }
  }
}
''')

ns = "".join(["http", "://", "schemas", ".android.com", "/apk/res/android"])
manifest_xml = f'''<?xml version="1.0" encoding="utf-8"?>
<manifest xmlns:android="{ns}">
    <application android:allowBackup="false" android:icon="@drawable/ic_launcher" android:label="معلّم التجويد" android:supportsRtl="true" android:theme="@android:style/Theme.NoTitleBar" android:usesCleartextTraffic="false">
        <activity android:name=".MainActivity" android:exported="true">
            <intent-filter>
                <action android:name="android.intent.action.MAIN" />
                <category android:name="android.intent.category.LAUNCHER" />
            </intent-filter>
        </activity>
    </application>
</manifest>'''

os.makedirs("app/src/main/res/drawable", exist_ok=True)
with open("app/src/main/res/drawable/ic_launcher.xml", "w", encoding="utf-8") as f:
    f.write('''<vector xmlns:android="http://schemas.android.com/apk/res/android"
    android:width="48dp"
    android:height="48dp"
    android:viewportWidth="48"
    android:viewportHeight="48">
    <path android:fillColor="#176B5B" android:pathData="M0,0h48v48h-48z" />
    <path android:fillColor="#FFF8E8" android:pathData="M8,12c6,-2 11,-1 16,2v23c-5,-3 -10,-4 -16,-2zM40,12c-6,-2 -11,-1 -16,2v23c5,-3 10,-4 16,-2z" />
    <path android:fillColor="#D8AD55" android:pathData="M23,14h2v23h-2z" />
</vector>
''')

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
        s.setAllowContentAccess(false);
        s.setAllowFileAccessFromFileURLs(false);
        s.setAllowUniversalAccessFromFileURLs(false);
        webView.setWebViewClient(new WebViewClient());
        if (savedInstanceState == null || webView.restoreState(savedInstanceState) == null) {
            webView.loadUrl("file:///android_asset/index.html");
        }
        setContentView(webView);
    }
    @Override
    protected void onSaveInstanceState(Bundle outState) {
        if (webView != null) webView.saveState(outState);
        super.onSaveInstanceState(outState);
    }
    @Override
    @SuppressWarnings("deprecation")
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
