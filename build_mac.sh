#!/bin/bash
# Builds PixelPal.app on a Mac (needs Python 3.10+ from python.org, with Tk). Run: bash build_mac.sh
set -e
cd "$(dirname "$0")"
python3 -m pip install --upgrade pip pyinstaller pillow pypdf tzdata opencv-python-headless numpy sympy
python3 - <<'PY'
from PIL import Image
import os
im = Image.open("pixelpal.ico").convert("RGBA").resize((1024, 1024), Image.NEAREST)
os.makedirs("PixelPal.iconset", exist_ok=True)
for s in (16, 32, 64, 128, 256, 512):
    im.resize((s, s), Image.NEAREST).save(f"PixelPal.iconset/icon_{s}x{s}.png")
    im.resize((s * 2, s * 2), Image.NEAREST).save(f"PixelPal.iconset/icon_{s}x{s}@2x.png")
PY
iconutil -c icns PixelPal.iconset -o PixelPal.icns
python3 -m PyInstaller --noconfirm --windowed --name PixelPal --icon PixelPal.icns \
  --osx-bundle-identifier com.ahmedhallawa.pixelpal --collect-data tzdata --hidden-import pypdf \
  --hidden-import cv2 --collect-data cv2 --hidden-import sympy --exclude-module scipy \
  --exclude-module matplotlib --exclude-module pandas pixel_pal.py
codesign --force --deep --sign - dist/PixelPal.app
mkdir -p out
ditto -c -k --keepParent dist/PixelPal.app out/PixelPal-mac.zip
hdiutil create -volname "Pixel Pal" -srcfolder dist/PixelPal.app -ov -format UDZO out/PixelPal-mac.dmg
echo "Done: out/PixelPal-mac.dmg and out/PixelPal-mac.zip"
