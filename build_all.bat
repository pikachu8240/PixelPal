@echo off
chcp 65001 >nul
title Pixel Pal - build
cd /d "%~dp0"
python -m pip install --upgrade pip
python -m pip install --upgrade pyinstaller pillow pycaw comtypes pystray pypdf tzdata opencv-python-headless numpy sympy
if errorlevel 1 ( echo pip failed & exit /b 1 )
python -m PyInstaller --noconfirm --onedir --windowed --name PixelPal --icon pixelpal.ico ^
  --collect-submodules comtypes --hidden-import pystray._win32 --collect-data tzdata ^
  --hidden-import pycaw.pycaw --hidden-import pypdf --hidden-import cv2 --collect-data cv2 --hidden-import sympy ^
  --exclude-module scipy --exclude-module matplotlib --exclude-module pandas --exclude-module torch ^
  --exclude-module tensorflow --exclude-module IPython --exclude-module jedi --exclude-module PyQt5 ^
  --exclude-module PyQt6 --exclude-module PySide2 --exclude-module PySide6 --exclude-module notebook ^
  --exclude-module sklearn --exclude-module streamlit --exclude-module pyarrow --exclude-module PyPDF2 pixel_pal.py
if errorlevel 1 ( echo build failed & exit /b 1 )
set "ISCC=%LOCALAPPDATA%\Programs\Inno Setup 6\ISCC.exe"
if not exist "%ISCC%" set "ISCC=%ProgramFiles(x86)%\Inno Setup 6\ISCC.exe"
"%ISCC%" PixelPal.iss
if errorlevel 1 ( echo installer failed & exit /b 1 )
echo BUILD_DONE: out\PixelPal_Setup.exe
