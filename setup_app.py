import json
from pathlib import Path
from urllib.request import urlopen

from audio_validation import is_mp3_audio


ROOT = Path(__file__).resolve().parent
APP_DIR = ROOT / "app"
MAIN_DIR = APP_DIR / "src" / "main"
ASSETS_DIR = MAIN_DIR / "assets"
ANDROID_PACKAGE_DIR = MAIN_DIR / "java" / "com" / "tajweed" / "app"


def write_file(path, content):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(content, encoding="utf-8")


write_file(ROOT / "settings.gradle", 'rootProject.name = "TajweedApp"\ninclude ":app"\n')
write_file(
    ROOT / "build.gradle",
    """buildscript {
  repositories { google(); mavenCentral() }
  dependencies { classpath "com.android.tools.build:gradle:8.2.2" }
}
allprojects { repositories { google(); mavenCentral() } }
""",
)
write_file(
    APP_DIR / "build.gradle",
    """plugins { id "com.android.application" }
android {
  namespace "com.tajweed.app"
  compileSdk 34
  defaultConfig {
    applicationId "com.tajweed.app"
    minSdk 21
    targetSdk 34
    versionCode 1
    versionName "1.0"
  }
  buildTypes { release { minifyEnabled false } }
}
""",
)

manifest_xml = """<?xml version="1.0" encoding="utf-8"?>
<manifest xmlns:android="http://schemas.android.com/apk/res/android">
    <application android:label="إتقان التجويد" android:supportsRtl="true" android:theme="@android:style/Theme.NoTitleBar">
        <activity android:name=".MainActivity" android:exported="true">
            <intent-filter>
                <action android:name="android.intent.action.MAIN" />
                <category android:name="android.intent.category.LAUNCHER" />
            </intent-filter>
        </activity>
    </application>
</manifest>
"""
write_file(MAIN_DIR / "AndroidManifest.xml", manifest_xml)

java_code = """package com.tajweed.app;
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
        WebSettings settings = webView.getSettings();
        settings.setJavaScriptEnabled(true);
        settings.setDomStorageEnabled(true);
        settings.setAllowFileAccess(true);
        settings.setAllowContentAccess(false);
        settings.setAllowFileAccessFromFileURLs(true);
        settings.setAllowUniversalAccessFromFileURLs(false);
        settings.setMediaPlaybackRequiresUserGesture(false);
        webView.setWebViewClient(new WebViewClient());
        webView.loadUrl("file:///android_asset/index.html");
        setContentView(webView);
    }
    @Override
    public void onBackPressed() {
        if (webView != null && webView.canGoBack()) webView.goBack();
        else super.onBackPressed();
    }
}"""
write_file(ANDROID_PACKAGE_DIR / "MainActivity.java", java_code)

levels = []
audio_codes = set()
for level in range(1, 11):
    source = ROOT / f"level{level}_unified.json"
    if not source.is_file():
        continue

    data = json.loads(source.read_text(encoding="utf-8"))
    questions = data.get("questions")
    if data.get("level") != level or not isinstance(questions, list) or not questions:
        raise ValueError(f"Invalid quiz data in {source.name}")
    if data.get("totalQuestions") != len(questions):
        raise ValueError(f"Question count mismatch in {source.name}")
    for question in questions:
        options = question.get("options") if isinstance(question, dict) else None
        correct_index = question.get("correctIndex") if isinstance(question, dict) else None
        audio_code = question.get("audioCode") if isinstance(question, dict) else None
        if not isinstance(options, list) or not isinstance(correct_index, int):
            raise ValueError(f"Invalid question in {source.name}")
        if not 0 <= correct_index < len(options):
            raise ValueError(f"Invalid answer index in {source.name}")
        if not isinstance(audio_code, str) or not audio_code.endswith(".mp3") or not audio_code[:6].isdigit():
            raise ValueError(f"Invalid audio code in {source.name}")
        audio_codes.add(audio_code)

    write_file(ASSETS_DIR / source.name, source.read_text(encoding="utf-8"))
    levels.append(level)

if not levels:
    raise FileNotFoundError("No level*_unified.json quiz data was found")

template = ROOT / "index.html.template"
html = template.read_text(encoding="utf-8")
if html.count("__LEVELS__") != 1:
    raise ValueError("The HTML template must contain exactly one __LEVELS__ placeholder")
write_file(ASSETS_DIR / "index.html", html.replace("__LEVELS__", json.dumps(levels)))

audio_dir = ASSETS_DIR / "audio" / "hussary_murattal"
audio_dir.mkdir(parents=True, exist_ok=True)
audio_base_url = "https://everyayah.com/data/Husary_64kbps/"
for audio_code in sorted(audio_codes):
    audio_file = audio_dir / audio_code
    if audio_file.is_file():
        if is_mp3_audio(audio_file.read_bytes()):
            continue
    with urlopen(audio_base_url + audio_code, timeout=30) as response:
        audio = response.read()
    if not is_mp3_audio(audio):
        raise RuntimeError(f"Downloaded audio file is not a valid MP3: {audio_code}")
    temporary_file = audio_file.with_suffix(".mp3.tmp")
    temporary_file.write_bytes(audio)
    temporary_file.replace(audio_file)
