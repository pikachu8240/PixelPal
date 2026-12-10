<div align="center">

# Pixel Pal

**A pixel-art desktop companion for Windows.**
Little human characters walk on your taskbar, chat with you in Egyptian Arabic or English, remind you of things and play games.

كائنات بكسل صغيرة بتتمشى على شريط المهام، بتتكلم معاك بالمصري أو بالإنجليزي، وبتفكّرك بمواعيدك وبتلعب معاك.

### [⬇ Download for Windows / تحميل لويندوز](https://github.com/pikachu8240/PixelPal/releases/latest/download/PixelPal_Setup.exe)

Windows 10 and 11 · about 80 MB · free · no admin rights needed

![Pixel Pal tour](docs/demo.gif)

[Watch the video (MP4)](docs/demo.mp4)

</div>

---

## Install on Windows / التثبيت على ويندوز

1. Click **Download for Windows** above (or open the [Releases page](https://github.com/pikachu8240/PixelPal/releases/latest) and download `PixelPal_Setup.exe`).
2. Double-click `PixelPal_Setup.exe`.
3. If Windows shows **"Windows protected your PC"**: click **More info**, then **Run anyway**. This appears because the installer is not signed with a paid certificate. It is normal for small independent apps.
4. Choose, if you like: a **desktop shortcut**, and **open Pixel Pal when Windows starts** (off by default).
5. Click **Install**, then **Finish**. Your character appears on the taskbar and the studio window opens.

عربي: حمّل `PixelPal_Setup.exe` من الزرار اللي فوق ← اضغط عليه مرتين ← لو ويندوز قال "protected your PC" اضغط **More info** ثم **Run anyway** ← اختار الاختصار على سطح المكتب لو عايز ← **Install**.

### Update
Download the newer `PixelPal_Setup.exe` and run it. It installs over the old version and **keeps all your data**. Each version number is shown in **Settings → About**; see the [changelog](CHANGELOG.md).

### Uninstall
**Settings → Apps → Installed apps → Pixel Pal → Uninstall.** At the end it asks whether to delete your saved data. Choose **No** (default) to keep it.

### If you uninstalled by mistake / لو مسحت البرنامج بالغلط
| What you chose when uninstalling | What happens when you install again |
|---|---|
| **No** (keep my data) | Everything comes back: characters, settings, stats, badges, backups. |
| **Yes** (delete my data) | A safe copy of your characters and settings stays in `Documents\PixelPal_Backup` and is restored on the first start. |

API keys are never saved in the safe copy or in exported files, so enter them again on the **Models** page.

### Where your data lives
`%APPDATA%\PixelPal` (paste it in the File Explorer address bar). Inside: `pet_data.json` (your settings and characters), `pet_backups\` (daily backups), `pet_error.log` (only if something went wrong).

## Mac

A Mac version is built but not published here yet. It will be added to the Releases page as a `.dmg` (one for Apple Silicon and one for Intel). Until then this page offers Windows only.

---

## Tour of the app

The studio window has a sidebar on the left. Everything also works in **Arabic (right-to-left)**: switch with the **عربي / English** button at the top.

### Home
Your characters on a small preview desktop, the current mood ("Working", "Calm", ...), and quick actions (focus timer, say hi, dance party, tic-tac-toe, and more).

![Home](docs/img/home.png)

### Characters
Add as many characters as you like. Change hair, beard, top, bottom, accessories, shoes, age and more, and use **Undo / Redo** (Ctrl+Z / Ctrl+Y) if you click something by mistake. Save outfits, duplicate, rename, export, import, or build a character from a photo.

![Characters](docs/img/chars.png)

### Gallery: 200 ready-made characters
Jobs, sport, fantasy and heroes, kids, young, grown-ups and elders. Click one to see it big, then **Add to my characters** or **Dress "Me" like this**.

![Gallery](docs/img/chars_gallery.png)

### Moods
Characters react to what you are doing: working, coding, studying, designing, gaming, watching, listening to music, late at night, and more. You can edit each mood or add your own. Only key *counts* are used, never what you type.

![Moods](docs/img/moods.png)

### Chat & speech
Teach the characters questions and replies, yes/no questions, and things they say on their own. Out of the box they know 147+ topics in Egyptian Arabic and English.

### Reminders
Water, stretch, eye rest, prayer times, Pomodoro, your own reminders and alarms.

![Reminders](docs/img/rem.png)

### Calendar
Gregorian and Hijri dates, holidays, and your own events. On your **birthday** the characters wear a party hat and blow a party horn (set it in Settings, with a *Try* button).

![Calendar](docs/img/cal.png)

### Games
Quizzes and mini-games (tic-tac-toe, memory, and more) with scores and badges.

![Games](docs/img/games.png)

### Models (optional AI)
Paste **one API key** (Gemini, Claude, OpenAI, OpenRouter, Groq, xAI, DeepSeek, or a local server) and Pixel Pal finds the provider. It shows the active model, requests, tokens, and the money spent per model, and you can add or remove models. Pixel Pal works fully without it.

![Models](docs/img/models.png)

### Settings
Language, open with Windows, movement, sound, size, focus timers, daily backups, move your settings to another computer (export / import), and your birthday.

![Settings](docs/img/settings.png)

### Dark mode
![Dark](docs/img/dark_home.png)

---

## Keyboard
| Keys | Action |
|---|---|
| `Ctrl+Alt+P` | Hide or show the characters from anywhere |
| `Ctrl+Z` / `Ctrl+Y` | Undo / Redo in the character editor |

Click a character to chat, double-click to make it jump, right-click for its menu, drop a file on it to hear what it thinks.

## Questions
- **Is it safe?** It runs on your computer. Settings stay in your data folder. It only goes online for the weather, Wikipedia answers, and the AI model if you add one yourself.
- **Does it slow my PC down?** It is light, and you can hide the characters at any time with `Ctrl+Alt+P`.
- **I can't see the characters.** Press `Ctrl+Alt+P` to show them again.

## License
Copyright (c) 2026 Ahmed Hallawa. All rights reserved. Free for personal, non-commercial use. See [LICENSE](LICENSE).
