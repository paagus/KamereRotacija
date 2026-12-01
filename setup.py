import os

p = "andr" + "oid:"
os.makedirs("app/src/main/res/layout", exist_ok=True)

manifest = f"""<?xml version="1.0" encoding="utf-8"?>
<manifest xmlns:android="http://android.com">
    <uses-permission {p}name="android.permission.INTERNET" />
    <uses-permission {p}name="android.permission.FOREGROUND_SERVICE" />
    <uses-permission {p}name="android.permission.FOREGROUND_SERVICE_MEDIA_PLAYBACK" />
    <uses-permission {p}name="android.permission.SYSTEM_ALERT_WINDOW" />
    <uses-permission {p}name="android.permission.WAKE_LOCK" />
    <application
        {p}allowBackup="true"
        {p}label="Camera Viewer"
        {p}theme="@style/Theme.AppCompat.Light.DarkActionBar">
        <activity
            {p}name=".MainActivity"
            {p}exported="true">
            <intent-filter>
                <action {p}name="android.intent.action.MAIN" />
                <category {p}name="android.intent.category.LAUNCHER" />
            </intent-filter>
        </activity>
        <service
            {p}name=".CameraCycleService"
            {p}exported="false"
            {p}foregroundServiceType="mediaPlayback" />
    </application>
</manifest>"""

layout = f"""<?xml version="1.0" encoding="utf-8"?>
<LinearLayout xmlns:android="http://android.com"
    {p}layout_width="match_parent"
    {p}layout_height="match_parent"
    {p}gravity="center_horizontal"
    {p}orientation="vertical"
    {p}padding="24dp">
    <Button
        {p}id="@+id/btnSelectFile"
        {p}layout_width="match_parent"
        {p}layout_height="wrap_content"
        {p}text="1. Odaberi xx.m3u datoteku" />
    <TextView
        {p}id="@+id/tvStatus"
        {p}layout_width="wrap_content"
        {p}layout_height="wrap_content"
        {p}layout_marginTop="12dp"
        {p}text="Nije učitana nijedna lista"
        {p}textSize="16sp" />
    <EditText
        {p}id="@+id/etMinutes"
        {p}layout_width="match_parent"
        {p}layout_height="wrap_content"
        {p}layout_marginTop="24dp"
        {p}hint="2. Trajanje po kameri (minuta)"
        {p}inputType="number"
        {p}text="1" />
    <Button
        {p}id="@+id/btnStart"
        {p}layout_width="match_parent"
        {p}layout_height="wrap_content"
        {p}layout_marginTop="24dp"
        {p}text="3. Pokreni prikaz u VLC-u" />
    <Button
        {p}id="@+id/btnStop"
        {p}layout_width="match_parent"
        {p}layout_height="wrap_content"
        {p}layout_marginTop="8dp"
        {p}text="Zaustavi" />
</LinearLayout>"""

with open("app/src/main/AndroidManifest.xml", "w") as f:
    f.write(manifest)

with open("app/src/main/res/layout/activity_main.xml", "w") as f:
    f.write(layout)
