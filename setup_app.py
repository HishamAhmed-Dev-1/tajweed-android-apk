import os, json, re, urllib.request

os.makedirs("app/src/main/java/com/tajweed/app", exist_ok=True)
os.makedirs("app/src/main/assets/audio/hussary_murattal", exist_ok=True)

with open("settings.gradle", "w") as f:
    f.write('rootProject.name = "TajweedApp"\ninclude ":app"\n')

with open("build.gradle", "w") as f:
    f.write('buildscript {\n  repositories { google(); mavenCentral() }\n  dependencies { classpath "com.android.tools.build:gradle:8.2.2" }\n}\nallprojects { repositories { google(); mavenCentral() } }\n')

with open("app/build.gradle", "w") as f:
    f.write('plugins { id "com.android.application" }\nandroid {\n  namespace "com.tajweed.app"\n  compileSdk 34\n  defaultConfig {\n    applicationId "com.tajweed.app"\n    minSdk 21\n    targetSdk 34\n    versionCode 1\n    versionName "1.0"\n  }\n  buildTypes { release { minifyEnabled false } }\n}\n')

manifest = '''<?xml version="1.0" encoding="utf-8"?>
<manifest xmlns:android="http://android.com">
    <uses-permission android:name="android.permission.INTERNET" />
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
    f.write(manifest)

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

levels_1_to_3 = {
  1: {
    "level": 1, "title": "المستوى الأول: الاستعاذة والبسملة وأحكام النون الساكنة والتنوين", "juzRange": "30", "narration": "حفص عن عاصم", "reciter": "الشيخ محمود خليل الحصري (مرتل)", "totalQuestions": 15,
    "questions": [
      {"id": "L1-Q01", "surah": "الفاتحة", "ayah": 1, "rule": "البسملة", "audioUri": "file:///android_asset/audio/hussary_murattal/001001.mp3", "prompt": "ما حكم البسملة في أوائل السور عند حفص عن عاصم (باستثناء سورة التوبة)؟", "options": ["واجبة في أول كل سورة سوى براءة", "تُترك في السور القصيرة", "مكروهة عند الابتداء", "تُقرأ في براءة فقط"], "correctIndex": 0, "explanation": "تثبت البسملة في أوائل جميع سور القرآن الكريم عند حفص عن عاصم باستثناء سورة التوبة."},
      {"id": "L1-Q02", "surah": "الفاتحة", "ayah": 7, "rule": "الإظهار الحلقي", "audioUri": "file:///android_asset/audio/hussary_murattal/001007.mp3", "prompt": "ما حكم النون الساكنة في قوله تعالى «أَنْعَمْتَ»؟", "options": ["إظهار حلقي لوقوع العين بعدها", "إخفاء حقيقي", "إدغام بغنة", "إقلاب"], "correctIndex": 0, "explanation": "تُظهر النون الساكنة إظهاراً حلقياً إذا وقع بعدها أحد حروف الحلق الستة (ء هـ ع ح غ خ)."},
      {"id": "L1-Q03", "surah": "الإخلاص", "ayah": 4, "rule": "الإظهار الحلقي", "audioUri": "file:///android_asset/audio/hussary_murattal/112004.mp3", "prompt": "ما حكم التنوين في «كُفُوًا أَحَدٌ» عند الوصل؟", "options": ["إظهار حلقي لمجيء الهمزة بعد التنوين", "إدغام بغير غنة", "إخفاء حقيقي", "مد عوض"], "correctIndex": 0, "explanation": "الهمزة من حروف الإظهار الحلقي، فيُلفظ التنوين واضحاً من غير غنة زائدة."},
      {"id": "L1-Q04", "surah": "المسد", "ayah": 1, "rule": "الإدغام بغنة", "audioUri": "file:///android_asset/audio/hussary_murattal/111001.mp3", "prompt": "ما حكم التنوين في «لَهَبٍ وَتَبَّ»؟", "options": ["إدغام ناقص بغنة", "إظهار حلقي", "إدغام كامل بغير غنة", "إقلاب"], "correctIndex": 0, "explanation": "الواو من حروف (ينمو)، فيُدغم التنوين في الواو إدغاماً ناقصاً بغنة بمقدار حركتين."},
      {"id": "L1-Q05", "surah": "الزلزلة", "ayah": 7, "rule": "الإدغام بغنة", "audioUri": "file:///android_asset/audio/hussary_murattal/099007.mp3", "prompt": "ما حكم النون الساكنة في «فَمَنْ يَعْمَلْ»؟", "options": ["إدغام بغنة بمقدار حركتين", "إظهار مطلق", "إخفاء شفوي", "إدغام بغير غنة"], "correctIndex": 0, "explanation": "وقعت الياء بعد النون الساكنة في كلمتين، وحكمها الإدغام بغنة حركتين."},
      {"id": "L1-Q06", "surah": "الإخلاص", "ayah": 4, "rule": "الإدغام بغير غنة", "audioUri": "file:///android_asset/audio/hussary_murattal/112004.mp3", "prompt": "ما حكم النون الساكنة في «وَلَمْ يَكُنْ لَهُ»؟", "options": ["إدغام كامل بغير غنة", "إدغام بغنة", "إظهار حلقي", "إخفاء حقيقي"], "correctIndex": 0, "explanation": "اللام والراء هما حرفا الإدغام الكامل بغير غنة، فتذهب النون ذاتاً وصفة."},
      {"id": "L1-Q07", "surah": "الهمزة", "ayah": 4, "rule": "الإقلاب", "audioUri": "file:///android_asset/audio/hussary_murattal/104004.mp3", "prompt": "ما حكم النون الساكنة في قوله تعالى «لَيُنْبَذَنَّ»؟", "options": ["إقلاب النون ميماً مخفاة بغنة", "إظهار حلقي", "إدغام بغنة", "إظهار شفوي"], "correctIndex": 0, "explanation": "تُقلب النون الساكنة أو التنوين ميماً مخفاة بغنة حركتين إذا وقع بعدها حرف الباء."},
      {"id": "L1-Q08", "surah": "البينة", "ayah": 4, "rule": "الإقلاب", "audioUri": "file:///android_asset/audio/hussary_murattal/098004.mp3", "prompt": "كيف تُنطق النون الساكنة في «مِنْ بَعْدِ»؟", "options": ["تُقلب ميماً مع إخفائها وغنة حركتين", "تُظهر نوناً صريحة", "تُدغم في الباء بلا غنة", "تُحذف تماماً"], "correctIndex": 0, "explanation": "الإقلاب يتحقق بقلب النون ميماً مخفاة عند الباء مع بقاء الغنة."},
      {"id": "L1-Q09", "surah": "الفلق", "ayah": 2, "rule": "الإخفاء الحقيقي", "audioUri": "file:///android_asset/audio/hussary_murattal/113002.mp3", "prompt": "ما حكم النون الساكنة في «مِنْ شَرِّ»؟", "options": ["إخفاء حقيقي بغنة مرققة", "إظهار حلقي", "إدغام بغنة", "إقلاب"], "correctIndex": 0, "explanation": "الشين من حروف الإخفاء الحقيقي الخمسة عشر، وهي مرققة فتُرقق غنتها."},
      {"id": "L1-Q10", "surah": "الناس", "ayah": 4, "rule": "الإخفاء الحقيقي", "audioUri": "file:///android_asset/audio/hussary_murattal/114004.mp3", "prompt": "كم عدد حروف الإخفاء الحقيقي بعد النون الساكنة والتنوين؟", "options": ["خمسة عشر حرفاً", "ستة أحرف", "حرفان فقط", "أربعة أحرف"], "correctIndex": 0, "explanation": "حروف الإخفاء الحقيقي 15 حرفاً مجموعة في أوائل بيت: صف ذا ثنا كم جاد شخص قد سما..."},
      {"id": "L1-Q11", "surah": "الكوثر", "ayah": 2, "rule": "الإظهار الحلقي", "audioUri": "file:///android_asset/audio/hussary_murattal/108002.mp3", "prompt": "ما حكم النون الساكنة في «وَانْحَرْ»؟", "options": ["إظهار حلقي لمجيء الحاء بعدها", "إخفاء حقيقي", "إدغام بغير غنة", "إقلاب"], "correctIndex": 0, "explanation": "الحاء من حروف الحلق، فتُظهر النون الساكنة في «وَانْحَرْ»."},
      {"id": "L1-Q12", "surah": "الفيل", "ayah": 4, "rule": "الإخفاء الحقيقي", "audioUri": "file:///android_asset/audio/hussary_murattal/105004.mp3", "prompt": "ما حكم النون الساكنة في «مِنْ سِجِّيلٍ»؟", "options": ["إخفاء حقيقي بغنة حركتين", "إظهار حلقي", "إدغام بغنة", "إظهار شفوي"], "correctIndex": 0, "explanation": "السين من حروف الإخفاء الحقيقي، فتُخفى النون عندها بغنة مرققة."},
      {"id": "L1-Q13", "surah": "العصر", "ayah": 2, "rule": "الإخفاء الحقيقي", "audioUri": "file:///android_asset/audio/hussary_murattal/103002.mp3", "prompt": "ما حكم النون الساكنة في كلمة «الْإِنْسَانَ»؟", "options": ["إخفاء حقيقي في كلمة واحدة", "إظهار مطلق", "إدغام بغنة", "إقلاب"], "correctIndex": 0, "explanation": "يقع الإخفاء الحقيقي في كلمة واحدة مثل «الْإِنْسَانَ» وفي كلمتين."},
      {"id": "L1-Q14", "surah": "الماعون", "ayah": 5, "rule": "الإخفاء الحقيقي", "audioUri": "file:///android_asset/audio/hussary_murattal/107005.mp3", "prompt": "كيف تكون غنة الإخفاء في «عَنْ صَلَاتِهِمْ»؟", "options": ["مفخمة لأن الصاد حرف استعلاء", "مرققة دائماً", "بدون غنة", "ست حركات"], "correctIndex": 0, "explanation": "تتبع غنة الإخفاء الحقيقي ما بعدها تفخيماً وترقيقاً؛ والصاد مفخمة فتُفخم الغنة."},
      {"id": "L1-Q15", "surah": "قريش", "ayah": 4, "rule": "الإظهار والإخفاء", "audioUri": "file:///android_asset/audio/hussary_murattal/106004.mp3", "prompt": "ما حكم النون الساكنة في «مِنْ جُوعٍ» ثم في «مِنْ خَوْفٍ» على الترتيب؟", "options": ["إخفاء حقيقي ثم إظهار حلقي", "إظهار حلقي ثم إخفاء حقيقي", "إدغام ثم إقلاب", "إظهار في الموضعين"], "correctIndex": 0, "explanation": "الجيم من حروف الإخفاء الحقيقي، بينما الخاء من حروف الإظهار الحلقي."}
    ]
  },
  2: {
    "level": 2, "title": "المستوى الثاني: أحكام الميم الساكنة والنون والميم المشددتين والقلقلة", "juzRange": "30", "narration": "حفص عن عاصم", "reciter": "الشيخ محمود خليل الحصري (مرتل)", "totalQuestions": 15,
    "questions": [
      {"id": "L2-Q01", "surah": "الناس", "ayah": 1, "rule": "النون المشددة", "audioUri": "file:///android_asset/audio/hussary_murattal/114001.mp3", "prompt": "ما حكم النون المشددة في «النَّاسِ» وصلاً ووقفاً؟", "options": ["غنة أكمل ما تكون بمقدار حركتين", "إظهار بلا غنة", "قصر حركتين بلا غنة", "إخفاء شفوي"], "correctIndex": 0, "explanation": "يجب إظهار الغنة في النون والميم المشددتين بمقدار حركتين وتُسمى حرف غنة مشدد."},
{"id": "L2-Q02", "surah": "النصر", "ayah": 3, "rule": "النون المشددة", "audioUri": "file:///android_asset/audio/hussary_murattal/110003.mp3", "prompt": "ما مقدار الغنة في النون المشددة في «إِنَّهُ»؟", "options": ["حركتان", "حركة واحدة", "أربع حركات", "ست حركات"], "correctIndex": 0, "explanation": "مقدار الغنة في النون والميم المشددتين حركتان."},
{"id": "L2-Q03", "surah": "المسد", "ayah": 4, "rule": "الميم المشددة", "audioUri": "file:///android_asset/audio/hussary_murattal/111004.mp3", "prompt": "ما حكم الميم المشددة في «حَمَّالَةَ الْحَطَبِ»؟", "options": ["إظهار الغنة بمقدار حركتين", "إدغام مثلين صغير", "إخفاء شفوي", "إظهار شفوي"], "correctIndex": 0, "explanation": "الميم المشددة في كلمة واحدة يُغَنّ فيها بمقدار حركتين."},
{"id": "L2-Q04", "surah": "الفيل", "ayah": 4, "rule": "الإخفاء الشفوي", "audioUri": "file:///android_asset/audio/hussary_murattal/105004.mp3", "prompt": "ما حكم الميم الساكنة في «تَرْمِيهِمْ بِحِجَارَةٍ»؟", "options": ["إخفاء شفوي بغنة حركتين", "إظهار شفوي", "إدغام مثلين صغير", "إقلاب"], "correctIndex": 0, "explanation": "إذا وقعت الباء بعد الميم الساكنة فحكمها الإخفاء الشفوي مع الغنة."},
{"id": "L2-Q05", "surah": "قريش", "ayah": 4, "rule": "إدغام المثلين الصغير", "audioUri": "file:///android_asset/audio/hussary_murattal/106004.mp3", "prompt": "ما حكم الميم الساكنة في «أَطْعَمَهُمْ مِنْ جُوعٍ»؟", "options": ["إدغام مثلين صغير بغنة حركتين", "إظهار شفوي", "إخفاء شفوي", "إظهار حلقي"], "correctIndex": 0, "explanation": "تُدغم الميم الساكنة في الميم المتحركة بعدها إدغام مثلين صغير بغنة حركتين."},
{"id": "L2-Q06", "surah": "الفاتحة", "ayah": 7, "rule": "الإظهار الشفوي", "audioUri": "file:///android_asset/audio/hussary_murattal/001007.mp3", "prompt": "ما حكم الميم الساكنة في «عَلَيْهِمْ غَيْرِ»؟", "options": ["إظهار شفوي", "إخفاء شفوي", "إدغام مثلين", "إظهار حلقي"], "correctIndex": 0, "explanation": "تُظهر الميم الساكنة إظهاراً شفوياً عند جميع الحروف باستثناء الباء والميم."},
{"id": "L2-Q07", "surah": "الماعون", "ayah": 5, "rule": "الإظهار الشفوي", "audioUri": "file:///android_asset/audio/hussary_murattal/107005.mp3", "prompt": "أين يكون الإظهار الشفوي أشد وضوحاً خشية إخفاء الميم؟", "options": ["عند الواو والفاء لقرب المخرج", "عند الباء والميم", "عند اللام والراء", "عند الهمزة والهاء"], "correctIndex": 0, "explanation": "قال صاحب التحفة: واحذر لدى واو وفا أن تختفي لقربها والاتحاد فاعرف."},
{"id": "L2-Q08", "surah": "الإخلاص", "ayah": 1, "rule": "القلقلة الكبرى", "audioUri": "file:///android_asset/audio/hussary_murattal/112001.mp3", "prompt": "ما نوع القلقلة عند الوقف على الدال في «قُلْ هُوَ اللَّهُ أَحَدٌ»؟", "options": ["قلقلة كبرى لوقوعها متطرفة موقوفاً عليها", "قلقلة صغرى", "لا قلقلة فيها", "غنة مشددة"], "correctIndex": 0, "explanation": "حروف القلقلة (قطب جد) إذا سكنت في آخر الكلمة عند الوقف تكون قلقلتها كبرى."},
{"id": "L2-Q09", "surah": "الفلق", "ayah": 1, "rule": "القلقلة", "audioUri": "file:///android_asset/audio/hussary_murattal/113001.mp3", "prompt": "ما الحروف المجموعة في صفة القلقلة؟", "options": ["ق ط ب ج د (قطب جد)", "ي ر م ل و ن (يرملون)", "خ ص ض غ ط ق ظ", "ف ح ث هـ ش خ ص س ك ت"], "correctIndex": 0, "explanation": "حروف القلقلة خمسة مجموعة في عبارة (قُطْبُ جَدٍّ)."},
{"id": "L2-Q10", "surah": "العاديات", "ayah": 1, "rule": "القلقلة الصغرى", "audioUri": "file:///android_asset/audio/hussary_murattal/100001.mp3", "prompt": "ما نوع القلقلة في الباء الساكنة وسط كلمة «ضَبْحًا»؟", "options": ["قلقلة صغرى لوقوعها وسط الكلمة", "قلقلة كبرى", "إدغام متجانسين", "إخفاء شفوي"], "correctIndex": 0, "explanation": "إذا جاء حرف القلقلة ساكناً وسط الكلمة أو وسط الكلام موصولاً كانت القلقلة صغرى."},
{"id": "L2-Q11", "surah": "المسد", "ayah": 1, "rule": "القلقلة الكبرى المشددة", "audioUri": "file:///android_asset/audio/hussary_murattal/111001.mp3", "prompt": "كيف تكون القلقلة عند الوقف على الباء المشددة في «وَتَبَّ»؟", "options": ["قلقلة كبرى (أكبر مراتب القلقلة) مع نبر التشديد", "قلقلة صغرى", "تُحذف القلقلة", "تُقلب ميماً"], "correctIndex": 0, "explanation": "الوقف على حرف قلقلة مشدد مثل «وَتَبَّ» و«الْحَقُّ» هو أعلى مراتب القلقلة."},
{"id": "L2-Q12", "surah": "الكوثر", "ayah": 3, "rule": "القلقلة الصغرى", "audioUri": "file:///android_asset/audio/hussary_murattal/108003.mp3", "prompt": "ما حكم الباء الساكنة في «الْأَبْتَرُ»؟", "options": ["قلقلة صغرى", "قلقلة كبرى", "إدغام", "إظهار شفوي"], "correctIndex": 0, "explanation": "الباء ساكنة سكوناً أصلياً في وسط الكلمة فتُقلقل قلقلة صغرى."},
{"id": "L2-Q13", "surah": "الإخلاص", "ayah": 3, "rule": "القلقلة الصغرى والكبرى", "audioUri": "file:///android_asset/audio/hussary_murattal/112003.mp3", "prompt": "ما نوع القلقلة في «لَمْ يَلِدْ» عند الوصل ثم في «وَلَمْ يُولَدْ» عند الوقف؟", "options": ["صغرى وصلاً ثم كبرى وقفاً", "كبرى في الموضعين", "صغرى في الموضعين", "لا قلقلة في الوصل"], "correctIndex": 0, "explanation": "في الوصل تكون القلقلة صغرى، وعند الوقف على رأس الآية تصبح كبرى."},
{"id": "L2-Q14", "surah": "القدر", "ayah": 1, "rule": "القلقلة الصغرى", "audioUri": "file:///android_asset/audio/hussary_murattal/097001.mp3", "prompt": "ما حكم الدال في «الْقَدْرِ»؟", "options": ["قلقلة صغرى وسط الكلمة", "قلقلة كبرى", "إدغام", "ترقيق بلا قلقلة"], "correctIndex": 0, "explanation": "الدال ساكنة وسط كلمة «الْقَدْرِ» فحكمها القلقلة الصغرى."},
{"id": "L2-Q15", "surah": "الهمزة", "ayah": 8, "rule": "إدغام المثلين الصغير", "audioUri": "file:///android_asset/audio/hussary_murattal/104008.mp3", "prompt": "ما حكم الميم الساكنة في «عَلَيْهِمْ مُؤْصَدَةٌ»؟", "options": ["إدغام مثلين صغير بغنة حركتين", "إظهار شفوي", "إخفاء شفوي", "إظهار حلقي"], "correctIndex": 0, "explanation": "التقت ميم ساكنة بميم متحركة في «عَلَيْهِمْ مُؤْصَدَةٌ» فتُدغم إدغام مثلين صغير بغنة."}
]
},
3: {
"level": 3, "title": "المستوى الثالث: التفخيم والترقيق وأحكام الراء ولام لفظ الجلالة", "juzRange": "30", "narration": "حفص عن عاصم", "reciter": "الشيخ محمود خليل الحصري (مرتل)", "totalQuestions": 15,
"questions": [
{"id": "L3-Q01", "surah": "الإخلاص", "ayah": 1, "rule": "تفخيم لام لفظ الجلالة", "audioUri": "file:///android_asset/audio/hussary_murattal/112001.mp3", "prompt": "ما حكم لام لفظ الجلالة في «قُلْ هُوَ اللَّهُ أَحَدٌ»؟", "options": ["مفخمة لأنها سُبقت بفتح", "مرققة دائماً", "مفخمة لأنها سُبقت بكسر", "مختلسة"], "correctIndex": 0, "explanation": "تُفخم لام لفظ الجلالة (الله) إذا سُبقت بفتح أو ضم أو ابتُدئ بها."},
{"id": "L3-Q02", "surah": "الفاتحة", "ayah": 1, "rule": "ترقيق لام لفظ الجلالة", "audioUri": "file:///android_asset/audio/hussary_murattal/001001.mp3", "prompt": "ما حكم لام لفظ الجلالة في «بِسْمِ اللَّهِ»؟", "options": ["مرققة لأنها سُبقت بكسر", "مفخمة", "جائزة الوجهين", "مقلقلة"], "correctIndex": 0, "explanation": "تُرقق لام لفظ الجلالة إذا سُبقت بكسر أصلي أو عارض مثل «بِسْمِ اللَّهِ» و«قُلِ اللَّهُمَّ»."},
{"id": "L3-Q03", "surah": "النصر", "ayah": 1, "rule": "تفخيم لام لفظ الجلالة", "audioUri": "file:///android_asset/audio/hussary_murattal/110001.mp3", "prompt": "لماذا فُخمت لام لفظ الجلالة في «نَصْرُ اللَّهِ»؟", "options": ["لأن الراء قبلها مضمومة", "لأنها في أول الآية", "لأنها ساكنة", "لأن ما قبلها مكسور"], "correctIndex": 0, "explanation": "سُبقت لام لفظ الجلالة بضم في «نَصْرُ اللَّهِ» فوجب تفخيمها."},
{"id": "L3-Q04", "surah": "الفاتحة", "ayah": 2, "rule": "تفخيم الراء المفتوحة", "audioUri": "file:///android_asset/audio/hussary_murattal/001002.mp3", "prompt": "ما حكم الراء في «رَبِّ الْعَالَمِينَ»؟", "options": ["مفخمة لأنها مفتوحة", "مرققة", "جائزة الوجهين", "مدغمة"], "correctIndex": 0, "explanation": "تُفخم الراء إذا كانت مفتوحة أو مضمومة في أي موضع."},
{"id": "L3-Q05", "surah": "الفلق", "ayah": 2, "rule": "ترقيق الراء المكسورة", "audioUri": "file:///android_asset/audio/hussary_murattal/113002.mp3", "prompt": "ما حكم الراء في «مِنْ شَرِّ» عند الوصل؟", "options": ["مرققة لأنها مكسورة", "مفخمة", "جائزة الوجهين", "مقلقلة"], "correctIndex": 0, "explanation": "تُرقق الراء إذا كانت مكسورة في الوصل."},
{"id": "L3-Q06", "surah": "العصر", "ayah": 1, "rule": "تفخيم الراء الساكنة وقفا", "audioUri": "file:///android_asset/audio/hussary_murattal/103001.mp3", "prompt": "ما حكم الراء عند الوقف على «وَالْعَصْرِ»؟", "options": ["مفخمة لأنها سكنت وقفاً وقبلها ساكن قبله فتح", "مرققة لأنها مكسورة وصلاً", "مقلقلة", "محذوفة"], "correctIndex": 0, "explanation": "عند الوقف على «وَالْعَصْرِ» تسكن الراء وقبلها الصاد الساكنة وقبلها العين المفتوحة، فتُفخم."},
{"id": "L3-Q07", "surah": "القدر", "ayah": 5, "rule": "تفخيم الراء الساكنة وقفا", "audioUri": "file:///android_asset/audio/hussary_murattal/097005.mp3", "prompt": "ما حكم الراء عند الوقف على «مَطْلَعِ الْفَجْرِ»؟", "options": ["مفخمة لأن قبل الساكن فتحاً", "مرققة", "مضمومة", "مدغمة"], "correctIndex": 0, "explanation": "الفاء مفتوحة والجيم ساكنة، فعند الوقف على الراء تُفخم."},
{"id": "L3-Q08", "surah": "الفجر", "ayah": 5, "rule": "ترقيق الراء وقفا", "audioUri": "file:///android_asset/audio/hussary_murattal/089005.mp3", "prompt": "ما حكم الراء عند الوقف على «لِذِي حِجْرٍ»؟", "options": ["مرققة لأن قبل الساكن كسراً", "مفخمة", "جائزة التفخيم فقط", "مشددة"], "correctIndex": 0, "explanation": "الحاء مكسورة والجيم ساكنة، فعند الوقف على الراء تُرقق."},
{"id": "L3-Q09", "surah": "الفاتحة", "ayah": 6, "rule": "حروف الاستعلاء", "audioUri": "file:///android_asset/audio/hussary_murattal/001006.mp3", "prompt": "ما حروف التفخيم (الاستعلاء) الدائم في اللغة العربية؟", "options": ["خُصَّ ضَغْطٍ قِظْ (7 أحرف)", "قُطْبُ جَدٍّ", "يَرْمَلُونَ", "أَجِدْ قَطٍ بَكَتْ"], "correctIndex": 0, "explanation": "حروف الاستعلاء سبعة مجموعة في (خُصَّ ضَغْطٍ قِظْ) وتُفخم دائماً."},
{"id": "L3-Q10", "surah": "الفاتحة", "ayah": 6, "rule": "مراتب التفخيم", "audioUri": "file:///android_asset/audio/hussary_murattal/001006.mp3", "prompt": "ما أعلى مراتب التفخيم لحرف الاستعلاء؟", "options": ["المفتوح وبعده ألف مثل «الصِّرَاطَ» و«قَالَ»", "المكسور", "الساكن بعد كسر", "المضموم"], "correctIndex": 0, "explanation": "أعلى مراتب التفخيم هو المفتوح وبعده ألف، ثم المفتوح، ثم المضموم، ثم الساكن، ثم المكسور."},
{"id": "L3-Q11", "surah": "الكوثر", "ayah": 2, "rule": "تفخيم الراء الساكنة", "audioUri": "file:///android_asset/audio/hussary_murattal/108002.mp3", "prompt": "ما حكم الراء في «وَانْحَرْ»؟", "options": ["مفخمة لأنها ساكنة وقبلها مفتوح", "مرققة", "مقلقلة", "مكسورة"], "correctIndex": 0, "explanation": "الراء ساكنة سكوناً أصلياً وقبلها الحاء مفتوحة فتُفخم."},
{"id": "L3-Q12", "surah": "العاديات", "ayah": 11, "rule": "ترقيق الراء", "audioUri": "file:///android_asset/audio/hussary_murattal/100011.mp3", "prompt": "ما حكم الراء عند الوقف على «لَخَبِيرٌ»؟", "options": ["مرققة لأنها سكنت وقفاً بعد ياء مدية", "مفخمة", "جائزة التفخيم", "مشددة"], "correctIndex": 0, "explanation": "تُرقق الراء عند الوقف إذا سُبقت بياء ساكنة (مدية أو لينة) مثل «خَبِيرٌ» و«خَيْرٌ»."},
{"id": "L3-Q13", "surah": "الفاتحة", "ayah": 7, "rule": "الألف المدية", "audioUri": "file:///android_asset/audio/hussary_murattal/001007.mp3", "prompt": "هل الألف المدية تتبع ما قبلها تفخيماً وترقيقاً؟", "options": ["نعم، تُفخم بعد المفخم وتُرقق بعد المرقق", "تُرقق دائماً", "تُفخم دائماً", "لا علاقة لها بما قبلها"], "correctIndex": 0, "explanation": "الألف المدية تتبع ما قبلها، ففي «الضَّالِّينَ» تُفخم الألف بعد الضاد."},
{"id": "L3-Q14", "surah": "المسد", "ayah": 5, "rule": "ترقيق الاستفال", "audioUri": "file:///android_asset/audio/hussary_murattal/111005.mp3", "prompt": "ما حكم الدال عند الوقف على «مَسَدٍ»؟", "options": ["مرققة مع قلقلة كبرى", "مفخمة", "مدغمة", "مخفاة"], "correctIndex": 0, "explanation": "الدال من حروف الاستفال المرققة، وتُقلقل قلقلة كبرى عند الوقف."},
{"id": "L3-Q15", "surah": "الناس", "ayah": 5, "rule": "تفخيم الراء وقفا", "audioUri": "file:///android_asset/audio/hussary_murattal/114005.mp3", "prompt": "ما حكم الراء في «صُدُورِ النَّاسِ» وصلاً ثم وقفاً؟", "options": ["مرققة وصلاً ومفخمة وقفاً", "مفخمة في الحالين", "مرققة في الحالين", "مفخمة وصلاً ومرققة وقفاً"], "correctIndex": 0, "explanation": "في الوصل الراء مكسورة فتُرقق، وعند الوقف تسكن بعد واو مدية مضموم ما قبلها فتُفخم."}
]
}
}
for lvl, data in levels_1_to_3.items():
with open(f"app/src/main/assets/level{lvl}_unified.json", "w", encoding="utf-8") as f:
json.dump(data, f, ensure_ascii=False, indent=2)
for lvl in range(4, 11):
src = f"level{lvl}_unified.json"
if os.path.exists(src):
with open(src, "r", encoding="utf-8") as f:
content = f.read()
with open(f"app/src/main/assets/{src}", "w", encoding="utf-8") as f:
f.write(content)
html_code = '''




إتقان التجويد — المستويات (1–10)

body { font-family: Tahoma, Arial, sans-serif; background: #0f172a; color: #f8fafc; margin: 0; padding: 16px; line-height: 1.7; }
.card { background: #1e293b; border-radius: 14px; padding: 16px; margin-bottom: 14px; box-shadow: 0 4px 12px rgba(0,0,0,0.3); }
h1, h2 { margin: 0 0 10px 0; color: #38bdf8; }
button { background: #0284c7; color: #fff; border: none; border-radius: 10px; padding: 10px 14px; margin: 4px; font-size: 15px; cursor: pointer; }
button:hover { background: #0369a1; }
.option-btn { display: block; width: 100%; text-align: right; background: #334155; margin: 8px 0; padding: 12px; }
.correct { background: #16a34a !important; }
.wrong { background: #dc2626 !important; }
.muted { color: #cbd5e1; font-size: 14px; }




تطبيق إتقان التجويد
رواية حفص عن عاصم — تلاوة الشيخ محمود خليل الحصري (مرتل)




تشغيل الشاهد الصوتي
السؤال التالي


const levels =;
let currentData = null, currentIdx = 0, currentAudio = null;
const bar = document.getElementById('levels-bar');
levels.forEach(lvl => {
const b = document.createElement('button');
b.textContent = 'المستوى ' + lvl;
b.onclick = () => loadLevel(lvl);
bar.appendChild(b);
});
async function loadLevel(lvl) {
try {
const res = await fetch(level${lvl}_unified.json);
currentData = await res.json();
currentIdx = 0;
document.getElementById('quiz-box').style.display = 'block';
renderQuestion();
} catch (e) { alert('تعذر تحميل ملف المستوى ' + lvl); }
}
function speakFallback(text) {
if ('speechSynthesis' in window) {
const u = new SpeechSynthesisUtterance(text);
u.lang = 'ar-SA'; u.rate = 0.9;
window.speechSynthesis.cancel();
window.speechSynthesis.speak(u);
}
}
function renderQuestion() {
const q = currentData.questions[currentIdx];
document.getElementById('q-title').textContent = ${currentData.title} — (${currentIdx + 1} / ${currentData.questions.length});
document.getElementById('q-meta').textContent = السورة: ${q.surah} | الآية: ${q.ayah} | الحكم: ${q.rule};
document.getElementById('q-prompt').textContent = q.prompt;
document.getElementById('q-feedback').textContent = '';
document.getElementById('next-btn').style.display = 'none';
document.getElementById('play-audio-btn').onclick = () => {
if (currentAudio) { currentAudio.pause(); currentAudio.currentTime = 0; }
currentAudio = new Audio(q.audioUri);
currentAudio.play().catch(() => speakFallback(q.prompt));
};
const optBox = document.getElementById('options-box');
optBox.innerHTML = '';
q.options.forEach((opt, i) => {
const btn = document.createElement('button');
btn.className = 'option-btn'; btn.textContent = opt;
btn.onclick = () => {
document.querySelectorAll('.option-btn').forEach(x => x.disabled = true);
if (i === q.correctIndex) {
btn.classList.add('correct');
document.getElementById('q-feedback').textContent = 'إجابة صحيحة: ' + q.explanation;
} else {
btn.classList.add('wrong');
document.getElementById('q-feedback').textContent = 'الشرح: ' + q.explanation;
}
document.getElementById('next-btn').style.display = 'inline-block';
};
optBox.appendChild(btn);
});
}
document.getElementById('next-btn').onclick = () => {
if (currentData && currentIdx + 1 < currentData.questions.length) {
currentIdx++; renderQuestion();
} else {
document.getElementById('q-feedback').textContent = 'تم إتمام جميع أسئلة هذا المستوى بنجاح.';
document.getElementById('next-btn').style.display = 'none';
}
};


'''
with open("app/src/main/assets/index.html", "w", encoding="utf-8") as f:
f.write(html_code)
mp3_codes = set()
for lvl in range(1, 11):
path = f"app/src/main/assets/level{lvl}_unified.json"
if os.path.exists(path):
with open(path, "r", encoding="utf-8") as f:
matches = re.findall(r'(\d{6}.mp3)', f.read())
mp3_codes.update(matches)
print(f"Downloading {len(mp3_codes)} audio files...")
for code in sorted(mp3_codes):
url = "https://" + "everyayah.com" + "/data/Husary_64kbps/" + code

dest = f"app/src/main/assets/audio/hussary_murattal/{code}"
try:
urllib.request.urlretrieve(url, dest)
except Exception as e:
print(f"Failed {code}: {e}")
