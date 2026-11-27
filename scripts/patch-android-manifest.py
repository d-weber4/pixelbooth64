#!/usr/bin/env python3
"""Insert CAMERA / RECORD_AUDIO permissions into the generated AndroidManifest.

PixelBooth uses getUserMedia (camera, plus mic in video mode). Capacitor's
WebView bridge grants the WebView media-capture request only when the app
itself holds these Android permissions, so they must be declared.
Idempotent: safe to run on every CI build.
"""
import pathlib
import sys

MANIFEST = pathlib.Path("android/app/src/main/AndroidManifest.xml")
PERMISSIONS = [
    "android.permission.CAMERA",
    "android.permission.RECORD_AUDIO",
]

text = MANIFEST.read_text()
for perm in PERMISSIONS:
    if perm not in text:
        line = f'    <uses-permission android:name="{perm}" />\n'
        text = text.replace("</manifest>", line + "</manifest>")
        print(f"added {perm}")
    else:
        print(f"already present: {perm}")
MANIFEST.write_text(text)
sys.exit(0)
