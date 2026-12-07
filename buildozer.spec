[app]

# (str) Title of your application
title = Bodega WebView

# (str) Package name
package.name = bodegawebview

# (str) Package domain (needed for android/ios packaging)
package.domain = org.bodega.webview

# (str) Source code where the main.py live
source.dir = .

# (list) Source files to include (let empty to include all the files)
source.include_exts = py,png,jpg,kv,atlas,html,css,js,json

# (str) Application versioning (method 1)
version = 1.0.0

# (list) Application requirements
# comma separated e.g. requirements = sqlite3,kivy
requirements = python3,kivy,pyjnius,android

# (str) Presplash of the application
#presplash.filename = %(source.dir)s/data/presplash.png

# (str) Icon of the application
#icon.filename = %(source.dir)s/data/icon.png

# (str) Supported orientations (one of landscape, sensorLandscape, portrait or all)
orientation = portrait

# (list) List of service to declare
#services = NAME:ENTRYPOINT_TO_PY

#
# OSX Specific
#

# (str) path to a custom macOS icon
#macos.icon = %(source.dir)s/data/icon.icns

# (str) path to a custom macOS app bundle icon
#macos.app.icon = %(source.dir)s/data/icon.icns

#
# Android specific
#

# (bool) Indicate if the application should be fullscreen or not
fullscreen = 0

# (list) Permissions
android.permissions = INTERNET,ACCESS_NETWORK_STATE,ACCESS_WIFI_STATE

# (int) Target Android API, should be as high as possible.
android.api = 33

# (int) Minimum API your APK / AAB will support.
android.minapi = 21

# (str) Android NDK version to use
#android.ndk = 25b

# (int) Android SDK version to use
#android.sdk = 33

# (str) Android build tools version to use
android.build_tools_version = 33.0.2

# (bool) Use --private data storage prebuild
#android.private_storage = True

# (str) Android entry point, default is ok for Kivy-based app
#android.entrypoint = org.kivy.android.PythonActivity

# (str) Full name including package path of the Java class that implements Android Activity
#android.activity_class_name = org.kivy.android.PythonActivity

# (str) Full name including package path of the Java class that implements Python Service
#android.service_class_name = org.kivy.android.PythonService

# (str) Android app theme, default is ok for Kivy-based app
#android.apptheme = @android:style/Theme.Holo

# (list) Pattern to allowlist for copying into the package
#android.allowlist =

# (list) Pattern to denylist for copying into the package
#android.denylist =

# (list) Extra directories to add to Android project
#android.add_jars = foo.jar,bar.jar,path/to/more/*.jar

# (list) list of java files to add to the android project (can be str or list)
#android.add_src =

# (list) AAR archives to add to the android project
#android.add_aars =

# (list) Put these files as resolved dependencies
#android.depends =

# (list) Gradle dependencies to add
#android.gradle_dependencies =

# (list) add java compile options
#android.add_compile_options =

# (list) packaging options to add
#android.add_packaging_options =

# (list) Java split-apk / APK ABI architectures to build
android.archs = arm64-v8a, armeabi-v7a

# (bool) enables Android auto backup feature (Android API >=23)
android.allow_backup = True

# (str) XML file for custom backup rules (see android.allow_backup)
#android.backup_rules =

# (str) If you need to want to force a specific android build tools version
# (already set above via android.build_tools_version = 33.0.2)

# (bool) Skip update check of SDK during build
#android.no_sdk_check = False

# (bool) accept SDK license automatically
android.accept_sdk_license = True

# (str) python-for-android branch to use, defaults to master
#p4a.branch = master

# (str) python-for-android git clone directory (if empty, it will be automatically cloned from github)
#p4a.source_dir =

# (str) The directory in which python-for-android should look for your own buildozer.spec
#p4a.local_recipes =

# (str) Filename to the custom hook for p4a
#p4a.hook =

# (str) Bootstrap to use for android builds
#p4a.bootstrap = sdl2

# (int) port number to specify an explicit python-for-android port to use
#p4a.port =

# (bool) Indicate whether the screen should stay on
# Don't forget to add the WAKE_LOCK permission if you set this to True
#android.wakelock = False

# (list) Android application meta-data to set (key=value format)
#android.meta_data =

# (list) Android library project to add (will be added in the
# project.properties automatically.)
#android.add_libs_aar =

# (bool) Enable AndroidX support. Enable when 'android.gradle_dependencies'
# contains an 'androidx' package
#android.enable_androidx = True

# (list) extra xml to insert inside the AndroidManifest.xml application tag
#android.extra_manifest_xml =

# (list) extra xml to insert inside the AndroidManifest.xml element
#android.extra_manifest_intent_filters =

# (list) add any additional gradle repositories to Android
#android.add_gradle_repositories =

# (list) add any additional maven repositories to Android
#android.add_maven_repositories =

# (str) override the python-for-android install directory
#p4a.dir =

# (str) override the python-for-android build directory
#p4a.build_dir =

# (str) override the buildozer android directory
#p4a.android_dir =

# (bool) Copy library instead of making a lib link
#android.copy_libs = 1

# (list) The Android archs to build for, choices: armeabi-v7a, arm64-v8a, x86, x86_64
# (already set above via android.archs = arm64-v8a, armeabi-v7a)

# (int) overrides Android build-tools min build version
#android.min_build_tools_version = 33.0.2

# (bool) if True, then skip trying to update the Android sdk
#This can be useful to avoid Internet access or save time once the sdk is installed
#android.no_sdk_update = False

# (bool) if True, then SDK will be updated if needed
#android.auto_update_sdk = True

# (bool) if True, then NDK will be updated if needed
#android.auto_update_ndk = True

# (bool) if True, then SDK/NDK license will be accepted automatically
# (already set above via android.accept_sdk_license = True)

[buildozer]

# (int) Log level (0 = error only, 1 = info, 2 = debug (with command output))
log_level = 2

# (int) Display warning if run as root (0 = no, 1 = yes)
warn_on_root = 1

# (str) Path to build artifact storage, relative to spec file
#bin_dir = ./bin

# (str) Path to build directory (if empty, it will be automatically created)
#build_dir = ./.buildozer
