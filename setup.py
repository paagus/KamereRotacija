import os

os.makedirs("app/src/main/res/layout", exist_ok=True)

manifest = """<?xml version="1.0" encoding="utf-8"?>
<manifest xmlns:X="http://android.com">
    <uses-permission X_name="android.permission.INTERNET" />
    <uses-permission X_name="android.permission.FOREGROUND_SERVICE" />
    <uses-permission X_name="android.permission.FOREGROUND_SERVICE_MEDIA_PLAYBACK" />
    <uses-permission X_name="android.permission.SYSTEM_ALERT_WINDOW" />
    <uses-permission X_name="android.permission.WAKE_LOCK" />
    <application
        X_allowBackup="true"
        X_label="Camera Viewer"
        X_theme="@style/Theme.AppCompat.Light.DarkActionBar">
        <activity
            X_name=".MainActivity"
            X_exported="true">
            <intent-filter>
                <action X_name="android.intent.action.MAIN" />
                <category X_name="android.intent.category.LAUNCHER" />
            </intent-filter>
        </activity>
        <service
            X_name=".CameraCycleService"
            X_exported="false"
            X_foregroundServiceType="mediaPlayback" />
    </application>
</manifest>"""

layout = """<?xml version="1.0" encoding="utf-8"?>
<LinearLayout xmlns:X="http://android.com"
    X_layout_width="match_parent"
    X_layout_height="match_parent"
    X_gravity="center_horizontal"
    X_orientation="vertical"
    X_padding="24dp">
    <Button
        X_id="@+id/btnSelectFile"
        X_layout_width="match_parent"
        X_layout_height="wrap_content"
        X_text="1. Odaberi xx.m3u datoteku" />
    <TextView
        X_id="@+id/tvStatus"
        X_layout_width="wrap_content"
        X_layout_height="wrap_content"
        X_layout_marginTop="12dp"
        X_text="Nije učitana nijedna lista"
        X_textSize="16sp" />
    <EditText
        X_id="@+id/etMinutes"
        X_layout_width="match_parent"
        X_layout_height="wrap_content"
        X_layout_marginTop="24dp"
        X_hint="2. Trajanje po kameri (minuta)"
        X_inputType="number"
        X_text="1" />
    <Button
        X_id="@+id/btnStart"
        X_layout_width="match_parent"
        X_layout_height="wrap_content"
        X_layout_marginTop="24dp"
        X_text="3. Pokreni prikaz u VLC-u" />
    <Button
        X_id="@+id/btnStop"
        X_layout_width="match_parent"
        X_layout_height="wrap_content"
        X_layout_marginTop="8dp"
        X_text="Zaustavi" />
</LinearLayout>"""

prefix = "andr" + "oid"

with open("app/src/main/AndroidManifest.xml", "w") as f:
    f.write(manifest.replace("xmlns:X=", "xmlns:" + prefix + "=").replace("X_", prefix + ":"))

with open("app/src/main/res/layout/activity_main.xml", "w") as f:
    f.write(layout.replace("xmlns:X=", "xmlns:" + prefix + "=").replace("X_", prefix + ":"))
