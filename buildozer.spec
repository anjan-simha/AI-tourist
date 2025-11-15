[app]

# (str) Title of your application
title = AI Guide App

# (str) Package name
package.name = aiguideapp

# (str) Package domain (needed for android/ios packaging)
package.domain = org.test

# (str) App version
version = 0.1

# (list) Requirements (must be able to resolve all dependencies)
requirements = python==3.11.0,kivy==2.3.0,kivymd==1.2.0,pyrebase4,requests,SpeechRecognition,vosk,gTTS,tensorflow,geopy,wikipedia,transformers

# (str) The entry point of your application
main.py = main.py

# (list) List of inclusions to be copied to the app directory
# We need to include the inner AI_Guide_App package and screens.kv
source.include_exts = py,kv,png,jpg,mp3,json,spec
source.include_dirs = AI_Guide_App, screens.kv

# (list) Android permissions
android.permissions = INTERNET, ACCESS_FINE_LOCATION, ACCESS_COARSE_LOCATION, RECORD_AUDIO, CAMERA, READ_EXTERNAL_STORAGE, WRITE_EXTERNAL_STORAGE

# (str) Android SDK version to use
android.api = 33

# (str) Android NDK version to use
android.ndk = 25b

# (str) Android minimum API level
android.minapi = 21

# (str) Android target API level
android.targetapi = 33

# (list) Java dependencies (for Firebase, etc.)
# Note: Pyrebase uses requests, which is usually handled by python-for-android.
# Firebase/Google Play Services dependencies might be needed for real deployment.
# android.gradle_dependencies = com.google.firebase:firebase-auth:21.0.1, com.google.firebase:firebase-firestore:24.0.1

[buildozer]

# (int) Log level (0 = none, 1 = error, 2 = warning, 3 = info, 4 = debug)
log_level = 2