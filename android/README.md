# Fieldnote for Android

Native Kotlin version of the original browser notebook. It uses Android views
and a private SQLite database, not a WebView. Create, edit, delete and search
plain-text notes without a connection, an account or a server. There are no app
permissions, ads or trackers.

- Runs on Android 6.0 (API 23) and newer. Targets Android 15 (API 35).
- Notes are stored in this app on this device. They do not sync with the browser
  notes or the Django Fieldnote workspace. Uninstalling or clearing app data
  removes them. There is no backup or import feature yet.
- The debug-signed APK is for local testing, not a Play Store release.

## Build

Open this `android/` directory in Android Studio. Use JDK 17 or 21 and install
Android SDK Platform 35 and Build Tools 35.0.0. Use the included Gradle 8.11.1 wrapper:

```sh
./gradlew :app:assembleDebug :app:lintDebug
```

On Windows PowerShell, use `.\gradlew.bat` instead of `./gradlew`.

Find the APK at `app/build/outputs/apk/debug/app-debug.apk`. To execute the
SQLite integration tests, connect a device or start an emulator, then run
`./gradlew :app:connectedDebugAndroidTest`.

The UI is split into the notes list and editor. `NoteStore` owns SQLite reads
and writes; only the list of notes is filtered in memory. This design is for
small personal notebooks. A larger library should use paged database queries.
