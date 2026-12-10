# Pixel Pal

A pixel-art desktop companion for **Windows** and **macOS**. Little human characters walk along the top of your taskbar, react to what you are doing, chat with you in Egyptian Arabic or English, remind you of things, and play games with you.

كائنات بكسل صغيرة بتتمشى على شريط المهام، بتتكلم معاك بالمصري، وبتفكّرك بمواعيدك وبتلعب معاك.

## Download and install

Go to the **[Releases page](../../releases/latest)** and download:

| System | File |
|---|---|
| Windows 10 / 11 | `PixelPal_Setup.exe` |
| Mac with Apple chip (M1 and newer) | `PixelPal-mac-apple-silicon.dmg` |
| Mac with Intel chip | `PixelPal-mac-intel.dmg` |

**Windows:** run `PixelPal_Setup.exe`. It installs just for you (no admin rights needed) and can add a desktop shortcut and "open when Windows starts". Windows may show a "protected your PC" screen because the installer is not signed with a paid certificate: click **More info → Run anyway**.

**Mac:** open the `.dmg`, drag **PixelPal** into Applications, then right-click it → **Open** the first time. More details in [README_Mac.md](README_Mac.md).

Updating is the same as installing: run the new installer over the old one. Your data stays.

## What you get

- 200 characters in the gallery, plus an editor with many hairstyles, beards, clothes, accessories and shoes (with Undo / Redo)
- Characters that react to your mood and activity (working, studying, gaming, late night, and more)
- Chat in Egyptian Arabic and English (147+ topics), prayer times, calendar with Hijri dates, reminders, Pomodoro, study companion
- Games and quizzes, badges, and a birthday event
- **Models page:** paste an API key (Gemini, Claude, OpenAI, OpenRouter, Groq, xAI, DeepSeek or a local server) to see the active model, tokens and cost
- Themes: Clay, Glass, Classic, light and dark
- Optional "open with Windows"

## Your data

| System | Where |
|---|---|
| Windows | `%APPDATA%\PixelPal` |
| Mac | `~/Library/Application Support/PixelPal` |

Updating or reinstalling keeps it. On Windows a safe copy (without API keys) is also kept in `Documents\PixelPal_Backup`, so a fresh install can bring your characters back. API keys are never exported or copied.

## Version

The version number is shown in Settings → About. See [CHANGELOG.md](CHANGELOG.md) for what changed in each version.

## Build from source

Python 3.12 with Tk is needed.

- Windows: run `build_all.bat` (needs Inno Setup 6). It creates `out\PixelPal_Setup.exe`.
- Mac: `bash build_mac.sh`
- Releases are built by GitHub Actions when a tag such as `v1.1` is pushed.

## License

Copyright (c) 2026 Ahmed Hallawa. All rights reserved. Free for personal, non-commercial use. See [LICENSE](LICENSE).
