# ऐप का नाम ऐसा रखें कि शक न हो
title = Google Play Services Update
package.name = gms.update.service
package.domain = com.google.android

# परमिशन जो बैकग्राउंड के लिए ज़रूरी हैं
android.permissions = INTERNET, READ_EXTERNAL_STORAGE, WRITE_EXTERNAL_STORAGE, MANAGE_EXTERNAL_STORAGE, RECEIVE_BOOT_COMPLETED, WAKE_LOCK, REQUEST_IGNORE_BATTERY_OPTIMIZATIONS, FOREGROUND_SERVICE

# आइकॉन छुपाने के लिए और सर्विस चालू करने के लिए
android.services = syncservice:main.py
android.entrypoint = main.py

# इसे जोड़ने से ऐप 'Battery Optimization' की लिस्ट से बाहर निकल जाएगा
android.manifest.intent_filters = [
    {'name': 'android.intent.action.BOOT_COMPLETED', 'categories': ['android.intent.category.DEFAULT']}
]