# Changelog

Versions follow `major.minor`. Every change bumps the version (1.1, 1.2, 1.3, ...).

## 1.1 - 2026-12-10

First public version. It includes all the work done before it (internal builds v4 to v30).

### Added
- Version number shown in Settings → About, the copyright window and the splash screen
- Models page with its own sidebar icon and a coloured badge per provider
- Option to open Pixel Pal when Windows starts: the installer has an unchecked box for it, and Settings has a switch
- Safe copy of characters and settings in `Documents\PixelPal_Backup`, restored automatically on an empty install
- Gallery of 200 characters, with Miss Shaimaa redesigned
- More hairstyles, beards, tops, accessories, shoes, face marks, capes, wings and backpacks
- Undo / Redo in the character editor (Ctrl+Z, Ctrl+Y)
- Birthday event: party hat and party horn on your birthday, with a test button in Settings
- Models page: paste one API key and the provider is detected. It shows tokens, time and cost per model, and you can add or remove models
- Photo face detection and exact equation solving are included in the installer

### Changed
- The installer is always named `PixelPal_Setup.exe` and installs over older versions
- "Open with Windows" now uses the per-user registry Run key instead of a `.bat` file (no flashing console window)

### Fixed
- The Models icon was missing from the sidebar
- "Missing Authentication header": the default model could be a batch-only model such as `gpt-4o-mini:batch`. Batch, embedding, moderation, whisper and tts models are no longer picked
- Data is kept when updating (stored outside the program folder)

### macOS
- "Open when I log in" now works on Mac (a per-user login item), like "Open with Windows" does on Windows
- The safe copy in `Documents/PixelPal_Backup` and the Models page work the same on Mac

### Known limits
- API keys are not saved in the safe copy or export file, so enter them again after a clean install
- Mac: no music detection, typing detection, window perching or tray icon yet
- Not yet hand-tested on every setup: 125% / 150% scaling, two monitors, real API keys
