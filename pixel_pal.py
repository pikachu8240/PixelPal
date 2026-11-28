"""
pixel_pal_v25.pyw - Pixel Pal: a pixel-art desktop companion for Windows (v25).
Copyright (c) 2026 Ahmed Hallawa. All rights reserved. See LICENSE.
Version history is kept in the project doc "desktop-pet/versions.md".

Double-click this file to open the studio (no terminal window). Your characters appear on the desktop,
walk along the top of the taskbar, react to what you are doing, and talk to you in Arabic or English.
Click a character to chat, double-click it to make it jump, right-click it for its menu,
and drop a file on it to hear what it thinks. Ctrl+Alt+P hides or shows the characters from anywhere.

New in v27:
  - Pixel Pal now runs on macOS too (same features: characters, chat, games, calendar; music and typing
    detection, window perching and the tray icon are Windows only). Data lives in
    ~/Library/Application Support/PixelPal and survives every update

New in v26:
  - Updating never loses your data: the installed program keeps stats, badges, scores and settings in
    %APPDATA%\\PixelPal, copies old data over on the first start, and saves a before_update backup

New in v25:
  - The characters talk Egyptian Arabic: 147 conversation topics with 530+ replies (greetings, how are you and
    the answers to it, feelings, study, football, family, advice, riddles...), follow-ups to "yes / no / why / more",
    and a few Franco-Arabic phrases (ezayak, shokran...)
  - Gallery grows to 100 characters, including Miss Shaimaa, Besant and 23 more
  - The windows show the name "Pixel Pal" without the version number (v24)

New in v23:
  - The Appearance page scrolls, so the night lantern and every setting under it can be reached

New in v22:
  - New dark theme "Night navy" (the new default for Dark): very dark blue surfaces and calm mid-tone buttons with
    white text, instead of the bright lilac buttons. Frappé, Macchiato and Mocha are still on the Appearance page

New in v21:
  - 6 new games: Rock paper scissors and True or false (in the character's bubble), Guess the number, Typing race,
    Simon and Snake (small windows). Typing race and True or false ask for their length and show the countdown bar
  - Games page scrolls, 4 columns on a wide screen, new games marked "New"; the chat picker shows 5 games per page
  - Calendar: occasion and event names in the cells are no longer cut, the Coming up list shows the name, then
    how long and the date; Egyptian days use a medal icon (Windows shows flag emoji as letters)
  - Bubbles with many answer buttons are wider, and the "how long?" question is two short lines

New in v20:
  - Timed games (chicken shooter, squash the bug, catch the coffee) ask how long to play (minutes and seconds),
    from the Games page, the menu or the chat, and show a countdown bar at the top of the screen (click to stop)
  - Quiz: 132 questions in 11 topics (space, science, geography, history, maths, sports, technology, animals,
    human body, Egypt, general) or mixed, 5 / 10 / 15 questions, and Skip / Stop buttons on every question
  - Chat: "يلا نلعب" asks which game, then its length or topic; "نلعب الفراخ دقيقتين" or "مسابقة فضاء" start directly
  - Badges: 53 badges on 5 numbered pages (chat, focus, games, habits, time and occasions)
  - Calendar: every coming occasion in a scrolling list with dates, a clear Hijri date, Hijri month names on the
    first day, event titles in the cells and a colour legend
  - Gallery: 75 characters (Artist Menna next to Engineer Ahmed)
  - Layout: Add-ons and Settings scroll, no clipped text in lists and tiles, text box on the right of its icon
  - A more professional Help page and copyright text; smoother speech bubbles and sidebar

New in v19:
  - Games page: taller cards, description and best score no longer overlap the title
  - Characters gallery: 60 ready characters (19 new, incl. Artist Nadine beside Engineer Ahmed)
  - Add-ons: clearer jacket and pajama settings, with a live line showing the pajama hours
  - Fix: the program no longer closes at start (welcome splash is off by default; use --splash)
  - Fix: music detection runs in the background, so the window does not freeze

New in v17:
  - New Calendar page: Gregorian and Hijri dates side by side, Islamic occasions (Ramadan, Laylat al-Qadr, both
    Eids, Arafah, Hijri new year, Ashura, Mawlid, Isra and Miraj, mid-Shaban), Egyptian national days, Coptic
    Christmas, Easter and Sham El-Nessim, and your own events (once, weekly, monthly or yearly) with reminders
  - The character knows the calendar: greets you on holidays, counts down to Ramadan and the Eids, tells you
    today's events in the morning and reminds you before each one
  - Chat: "فاضل كام يوم على رمضان؟", "امتى العيد؟", "النهارده كام هجري؟", "إيه المناسبات الجاية؟",
    "افتكر إن عندي ميعاد دكتور يوم الخميس الساعة 5", "عندي إيه بكره؟", "مواعيدي الأسبوع ده"
  - Hijri adjustment (±2 days) for the moon sighting, and switches for Egyptian / Christian holidays

New in v16:
  - Characters page has a Gallery tab: 41 ready characters in groups (kids, young, grown-ups, elders, jobs),
    with 20 professions (engineer, doctor, surgeon, nurse, pharmacist, chef, police officer, pilot, firefighter,
    builder, teacher, coder, artist, photographer, coach, barista, lawyer, journalist, farmer). Click one to see it
    big, add it, or dress your own character like it and keep editing
  - New outfits: chef jacket, uniform, scrubs, overalls, pilot shirt, firefighter coat, apron, tracksuit; new hats:
    chef hat, hard hat, police cap, pilot cap, nurse cap, graduation cap, fire helmet; things on the chest:
    stethoscope, ID badge, medal, camera, whistle; and a Kid size
  - New "My day" page: daily habits with streaks and reminders, a mood diary with a month calendar,
    20 badges to unlock, eye rest (20-20-20), and Pomodoro cheering
  - Student mode add-on: news headlines (RSS) and your calendar events (iCal link) with reminders
  - Export / import every setting in one file (Settings)
  - Chat: "شربت مية", "صليت", "عاداتي", "أوسمتي", "الأخبار", "مواعيدي"

New in v15:
  - The paw logo at the top of the sidebar is gone. The open sidebar shows just the name "Pixel Pal";
    the closed rail has a menu button (three lines) that opens it

New in v14:
  - New name: the program is now called "Pixel Pal" (it was "Pet Studio"). Your saved characters,
    moods and settings (pet_data.json) carry over as they are, and old exported files still import

New in v13:
  - The character understands much more in the chat: prayer times ("الفجر امتى؟"), the time and date in any
    country, timers (it holds a stopwatch and rings a bell), alarms with a reason, how long you've been on the
    laptop, maths and equations, games, Wikipedia topics, and an optional AI key (Gemini or Claude)
  - Talk to your character from any studio page (talk bar at the top)
  - Characters hold real conversations when they meet, and you can give them a topic to look up and discuss
  - New Games page: XO, Chicken shooter, Bug hunt with a slingshot, Catch the coffee, Memory cards, Quiz
  - Drop a PDF on a character: it reads it, knows the subject and studies with you (hints every few minutes)
  - Country -> city picker with every country and 164 Egyptian cities
  - Real day / night sky, typing at the desk (no sliding), lantern held or standing, a nicer night cap
  - Smoother HD character art, more clothes and accessories, a gallery of 12 ready-made characters,
    a better character-from-photo, and you can remove every character
  - New "Glass" look, a splash "Welcome" screen, new dropdowns with icons, clearer help windows,
    a copyright section, custom intervals for lines and questions (Arabic / English)
  - Fixed: the program closing when a PDF was dropped, text spilling out of the speech bubble,
    characters sitting on top of each other, characters hidden in screenshots, and less lag

New in v12:
  - New "Clay" look for the whole studio: soft pastel colours, puffy rounded cards, buttons, tiles,
    switches and pickers with a 3D bottom edge (the old flat look is still there as "Classic")
  - New sidebar: a slim rail of icons by default; click the paw to open it and see every page name.
    Settings sits at the bottom, with the start / stop button
  - Hand-drawn outline icons (home, characters, moods, chat, reminders, add-ons, appearance, settings)
  - A 5th speech bubble style, "Clay" (the new default)

New in v11:
  - New "Appearance" page: 4 Catppuccin themes (Latte, Frappe, Macchiato, Mocha) with live previews,
    8 accent colours, text size for the whole studio, full or compact (icons only) sidebar,
    and a greeting banner on the Home page
  - New speech bubbles: 4 styles (Modern, Comic, Pixel, Soft), a header with the speaker's name and
    a small icon, text that types itself, a pop-in animation, a time bar, hover on the answer buttons,
    and three text sizes. A live preview of every style is on the Appearance page
  - Page titles with a coloured icon, and messages shown as a coloured pill

New in v10:
  - New look based on the Catppuccin colour palette, with Light and Dark mode and a top bar
    (language, light / dark, help)
  - "Add-ons" page with every extra feature in one place, each with an on / off switch:
      weather (jacket when it's cold, umbrella when it rains, from the internet),
      prayer times for your city, to-do list, typing along when you type fast,
      goodbye when the laptop lid closes, battery and internet reactions,
      pajamas and a lamp at night, dizzy when you shake the mouse, jump on double-click,
      comments on files you drop on a character, a morning mood question,
      and games: Tic-tac-toe (XO) against your character and "Squash the bug"
  - New chat window next to the character: you see what you type, what it answers and what it does
  - Clearer, coloured speech bubbles with the speaker's name
  - Welcome screen on first start, a help window, and build_exe.bat to make a stand-alone program

Everything runs on your computer. Weather uses Open-Meteo (no account needed); prayer times are
calculated on your computer. Typing detection only counts key presses, it never records what you type.
Data: pet_data.json (installed copy: %APPDATA%\\PixelPal; .pyw copy: next to this file). Errors: pet_error.log.

Optional extras:
  pip install pillow               -> suggest a character from a photo (also needed for the tray icon)
  pip install opencv-python        -> better face detection for the photo suggestion
  pip install pycaw                -> detect music playing on Windows (for the music mood)
  pip install pystray              -> icon next to the clock in the taskbar
"""
import copy
import ctypes
import difflib
import json
import math
import os
import random
import re
import shutil
import sys
import time
import traceback
import struct
import threading
import wave
import socket
import subprocess
import urllib.parse
import urllib.request
import collections
import tkinter as tk
import tkinter.font as tkfont
from tkinter import colorchooser, filedialog, messagebox, simpledialog, ttk

try:                                        # optional: music detection (Windows)
    from pycaw.pycaw import AudioUtilities
except Exception:
    AudioUtilities = None
try:                                        # optional: real sound level (comes with pycaw)
    from pycaw.pycaw import IAudioMeterInformation
except Exception:
    IAudioMeterInformation = None
try:                                        # optional: tray icon
    import pystray
except Exception:
    pystray = None
try:                                        # sounds (Windows standard library)
    import winsound
except Exception:
    winsound = None
try:                                        # optional: photo suggestions
    from PIL import Image, ImageStat
except Exception:
    Image = None
    ImageStat = None
try:                                        # optional: better face detection
    import cv2
except Exception:
    cv2 = None

APP_NAME = "Pixel Pal"
APP_VERSION = "v28"
HERE = (os.path.dirname(sys.executable) if getattr(sys, "frozen", False)
        else os.path.dirname(os.path.abspath(__file__)))
# Installed copies keep their data outside the program folder, so updating, re-installing or moving the
# program never touches it: Windows %APPDATA%\\PixelPal, macOS ~/Library/Application Support/PixelPal.
# Running the .pyw/.py directly keeps the data next to the file as before.
if getattr(sys, "frozen", False) and sys.platform == "darwin":
    DATA_DIR = os.path.join(os.path.expanduser("~"), "Library", "Application Support", "PixelPal")
elif getattr(sys, "frozen", False) and os.environ.get("APPDATA"):
    DATA_DIR = os.path.join(os.environ["APPDATA"], "PixelPal")
else:
    DATA_DIR = HERE
try:
    os.makedirs(DATA_DIR, exist_ok=True)
except OSError:
    DATA_DIR = HERE
DATA_PATH = os.path.join(DATA_DIR, "pet_data.json")
OLD_CHARACTER_PATH = os.path.join(HERE, "character.json")
LOG_PATH = os.path.join(DATA_DIR, "pet_error.log")
BACKUP_DIR = os.path.join(DATA_DIR, "pet_backups")
SOUND_DIR = os.path.join(DATA_DIR, "pet_sounds")

STORE_VERSION = 6
TRANSPARENT = "#010101"     # becomes see-through on Windows; don't use this colour for the pet
SPR_W, SPR_H = 28, 35       # sprite size in "pixels" before scaling
BUBBLE_SPACE = 205          # room above the pet for speech bubbles and the parachute
TASKBAR_HEIGHT = 48         # only used if the real taskbar size can't be read
IS_WIN = sys.platform == "win32"
IS_MAC = sys.platform == "darwin" or os.environ.get("PIXELPAL_FAKE_MAC") == "1"
if IS_MAC:
    TASKBAR_HEIGHT = 84     # the Dock (size can't be read from Tk)
    UI_FONT, EMOJI_FONT, SYMBOL_FONT, MONO_FONT = "Helvetica Neue", "Apple Color Emoji", "Helvetica Neue", "Menlo"
    TRANSBG = "systemTransparent" if sys.platform == "darwin" else TRANSPARENT
else:
    UI_FONT, EMOJI_FONT, SYMBOL_FONT, MONO_FONT = "Segoe UI", "Segoe UI Emoji", "Segoe UI Symbol", "Consolas"
    TRANSBG = TRANSPARENT


def borderless(win):
    """No title bar. On macOS the usual overrideredirect windows can't take keyboard focus, so the
    native 'plain, no decorations' window style is used there instead."""
    if IS_MAC:
        try:
            win.tk.call("::tk::unsupported::MacWindowStyle", "style", win._w, "plain", "none")
            return
        except Exception:
            pass
    win.overrideredirect(True)


def make_transparent(win):
    """Makes the TRANSBG colour see-through (Windows: colour key, macOS: real window transparency)."""
    try:
        if IS_MAC:
            win.attributes("-transparent", True)
        else:
            win.attributes("-transparentcolor", TRANSPARENT)
    except tk.TclError:
        pass
ACTIVE_WINDOW = 20          # input within this many seconds = "you're working"
SLOW_TICK = 2               # seconds between music / window checks
TICK_MS = 33                # pet animation tick (about 30 fps)
PARACHUTE_HEIGHT = 140      # drops from higher than this (pixels) open a parachute
MUSIC_PEAK = 0.01           # sound level (0..1) that counts as "music is playing"
MUSIC_HOLD = 6              # seconds the music mood stays after the sound stops (short pauses)
GAME_SECONDS = 30           # length of one "catch the coffee" round
BUG_SECONDS = 30            # length of one "squash the bug" round
CHICKEN_SECONDS = 40        # length of one "chicken shooter" round
WEATHER_EVERY = 30 * 60     # seconds between weather updates
NET_EVERY = 20              # seconds between internet checks
FAST_TYPING = 2.6           # key presses per second that count as "typing" (sits at the desk)
OUTLINE = "#1b1b24"
MOUTH = "#9c3d4a"
HP_COLOR = "#e2525c"
FONT = MONO_FONT
AR_FONT = UI_FONT
WOOD, WOOD_L, WOOD_D = "#9a6a3c", "#c0905a", "#6e4826"

GENDERS = ["male", "female"]
HAIR_STYLES = ["short", "curly", "long", "bun", "spiky", "ponytail", "buzz", "hijab", "hijab_turban", "hijab_long"]
HIJABS = ("hijab", "hijab_turban", "hijab_long")
TOP_STYLES = ["hoodie", "shirt", "polo", "sweater", "jersey", "vest", "jacket", "suit", "labcoat", "galabeya",
              "dress", "abaya", "chef", "uniform", "scrubs", "overalls", "pilot", "firefighter", "apron", "tracksuit"]
BOTTOM_STYLES = ["pants", "jeans", "shorts", "skirt", "long_skirt"]
FACIAL_HAIR = ["none", "beard", "stubble", "mustache"]
ACCESSORIES = ["none", "glasses", "sunglasses", "cap", "beanie", "headphones", "bow", "crown", "chef_hat", "hard_hat",
               "police_cap", "pilot_cap", "nurse_cap", "grad_cap", "fire_helmet"]
HATS = ("cap", "beanie", "crown", "chef_hat", "hard_hat", "police_cap", "pilot_cap", "nurse_cap", "grad_cap",
        "fire_helmet")
NECKS = ["none", "stethoscope", "lanyard", "medal", "camera", "whistle"]
AGES = ["adult", "kid"]
POSES = ["walk", "stand", "sit", "chill", "dance", "sleep", "wave"]
MOUTHS = ["smile", "flat", "frown"]
BROWS = ["none", "sad", "angry"]
EYES = ["open", "closed"]
TRIGGERS = ["manual", "back", "window", "time", "music", "work", "idle", "default"]
ACTION_KEYS = ["walk", "wave", "sit", "dance", "sleep", "chill"]
ACTION_TAGS = ["dance", "wave", "jump", "sleep", "sit", "chill", "focus"]
MUSIC_DETECT = ["auto", "off"]
LANGS = ["ar", "en"]
SIZES = ["3", "4", "5", "6"]
SEASONS = ["auto", "off", "ramadan", "eid", "winter"]
REPEATS = ["daily", "once", "every"]

DEFAULT_PARTS = {
    "gender": "male",
    "hair_style": "short", "hair_color": "#2b1d14",
    "skin": "#e0ac7e", "eyes": "#1d1d2b",
    "top_style": "hoodie", "top": "#2d2d34",
    "bottom_style": "pants", "bottom": "#2f4a7a",
    "shoes": "#f2f2f2", "facial_hair": "none",
    "accessory": "none", "accessory_color": "#1b1b24",
    "hijab_color": "#6b4f8a",
    "scarf": "",
    "neck": "none", "age": "adult",
}
LOOK_KEYS = tuple(DEFAULT_PARTS)
DEFAULT_BEHAVIOR = {"on_desktop": True, "actions": {k: True for k in ACTION_KEYS},
                    "speed": 1.0, "chatty": 1.0, "social": True, "show_name": False,
                    "intro": "", "outfits": {}}
HABIT_ICONS = ["💧", "🕌", "📚", "🏃", "🍎", "😴", "📖", "💊", "🧘", "🚭", "💪", "✍"]
DEFAULT_HABITS = [{"icon": "💧", "ar": "شرب المية", "en": "Drink water", "target": 8, "every": 90},
                  {"icon": "🕌", "ar": "الصلاة", "en": "Prayers", "target": 5, "every": 0},
                  {"icon": "📚", "ar": "المذاكرة", "en": "Study", "target": 1, "every": 0},
                  {"icon": "🏃", "ar": "رياضة", "en": "Exercise", "target": 1, "every": 0}]
MOOD_LEVELS = [("😄", "ممتاز", "Great", "#40a02b"), ("🙂", "كويس", "Good", "#8bd5ca"), ("😐", "عادي", "Okay", "#f9c74f"),
               ("😴", "تعبان", "Tired", "#fab387"), ("😔", "زعلان", "Sad", "#e78284")]
# (key, icon, Arabic name, English name, Arabic how, English how)
ACHIEVEMENTS = [
    ("first_chat", "💬", "أول دردشة", "First chat", "كلّم الكاركتر أول مرة", "Talk to your character once"),
    ("chatty", "🗣", "رغّاي", "Chatterbox", "100 رسالة شات", "100 chat messages"),
    ("focus1", "🎯", "أول تركيز", "First focus", "خلّص جلسة بومودورو", "Finish a Pomodoro"),
    ("focus10", "🔥", "مركّز", "Focused", "10 جلسات تركيز", "10 focus sessions"),
    ("focus_h", "⏳", "10 ساعات", "10 hours", "10 ساعات تركيز", "10 hours of focus"),
    ("tasks10", "✅", "منجز", "Doer", "خلّص 10 مهام", "Finish 10 tasks"),
    ("xo_win", "❌", "كسبت XO", "XO win", "اكسب الكاركتر في XO", "Beat your character at XO"),
    ("xo_5", "🏆", "بطل XO", "XO champ", "اكسب XO 5 مرات", "Win XO 5 times"),
    ("chicken20", "🐔", "صياد", "Hunter", "20 فرخة في جولة", "20 chickens in one round"),
    ("coffee15", "☕", "قهوجي", "Barista", "15 فنجان في جولة", "15 cups in one round"),
    ("memory", "🧠", "ذاكرة حديد", "Iron memory", "خلّص لعبة الذاكرة", "Finish Memory cards"),
    ("quiz5", "❓", "فهلوي", "Quiz whiz", "5 إجابات صح في المسابقة", "5 right quiz answers"),
    ("habit7", "🌱", "أسبوع التزام", "7-day streak", "عادة 7 أيام ورا بعض", "A habit 7 days in a row"),
    ("habit30", "🌳", "شهر التزام", "30-day streak", "عادة 30 يوم ورا بعض", "A habit 30 days in a row"),
    ("diary7", "📔", "يوميات", "Diary", "سجّل مزاجك 7 أيام", "Log your mood on 7 days"),
    ("days7", "📅", "صاحب قديم", "Old friend", "استخدم البرنامج 7 أيام", "Use the app on 7 days"),
    ("gallery", "🖼", "جامع كاركترز", "Collector", "ضيف كاركتر من المعرض", "Add a gallery character"),
    ("study", "📖", "مذاكر", "Studier", "ذاكر من ملف PDF", "Study from a PDF"),
    ("eyes10", "👀", "عين مرتاحة", "Rested eyes", "ريّح عينك 10 مرات", "Rest your eyes 10 times"),
    ("owl", "🦉", "بومة الليل", "Night owl", "تفضل صاحي بعد 2 بالليل", "Be up after 2 am"),
    # v20
    ("chat500", "📣", "حكّاي", "Storyteller", "500 رسالة شات", "500 chat messages"),
    ("chat1000", "🎙", "نجم الشات", "Chat star", "1000 رسالة شات", "1000 chat messages"),
    ("chars3", "👥", "شلة", "Squad", "يبقى عندك 3 كاركترز", "Have 3 characters"),
    ("chars6", "🎎", "عيلة كبيرة", "Big family", "يبقى عندك 6 كاركترز", "Have 6 characters"),
    ("named", "🪪", "اتعرفنا", "Introduced", "اكتب اسمك في الإعدادات", "Set your name in Settings"),
    ("dressed", "👔", "ستايلست", "Stylist", "لبّس كاركتر شكل من المعرض", "Dress a character from the gallery"),
    ("focus50", "🧘", "راهب التركيز", "Focus monk", "50 جلسة تركيز", "50 focus sessions"),
    ("focus_50h", "🏔", "50 ساعة", "50 hours", "50 ساعة تركيز", "50 hours of focus"),
    ("tasks50", "📋", "منظّم", "Organised", "خلّص 50 مهمة", "Finish 50 tasks"),
    ("tasks100", "🏗", "ماكينة شغل", "Machine", "خلّص 100 مهمة", "Finish 100 tasks"),
    ("eyes50", "😌", "عين صقر", "Eagle eye", "ريّح عينك 50 مرة", "Rest your eyes 50 times"),
    ("xo_20", "👑", "ملك XO", "XO king", "اكسب XO 20 مرة", "Win XO 20 times"),
    ("chicken40", "🍗", "صياد محترف", "Pro hunter", "40 فرخة في جولة", "40 chickens in one round"),
    ("coffee25", "🥤", "مدمن قهوة", "Coffee addict", "25 فنجان في جولة", "25 cups in one round"),
    ("bugs15", "🐜", "مبيد", "Exterminator", "15 حشرة في جولة", "15 bugs in one round"),
    ("bugs30", "🔨", "صايد الحشرات", "Bug buster", "30 حشرة في جولة", "30 bugs in one round"),
    ("memory_fast", "⚡", "ذاكرة البرق", "Lightning memory", "خلّص الذاكرة في 12 حركة أو أقل",
     "Finish Memory in 12 moves or fewer"),
    ("quiz_perfect", "💯", "العلامة الكاملة", "Perfect score", "كل إجابات المسابقة صح (5 أو أكتر)",
     "Get every quiz answer right (5 or more)"),
    ("quiz_cats5", "🎓", "موسوعة", "Encyclopedia", "العب المسابقة في 5 مجالات", "Play the quiz on 5 topics"),
    ("games25", "🕹", "جيمر", "Gamer", "العب 25 لعبة", "Play 25 games"),
    ("habit_new", "➕", "عادة جديدة", "New habit", "ضيف عادة من عندك", "Add your own habit"),
    ("habit3", "🌿", "بداية حلوة", "Good start", "عادة 3 أيام ورا بعض", "A habit 3 days in a row"),
    ("habit14", "🌲", "أسبوعين", "Two weeks", "عادة 14 يوم ورا بعض", "A habit 14 days in a row"),
    ("habit60", "🌴", "شهرين", "Two months", "عادة 60 يوم ورا بعض", "A habit 60 days in a row"),
    ("habit100", "💎", "100 يوم", "100 days", "عادة 100 يوم ورا بعض", "A habit 100 days in a row"),
    ("diary30", "🗓", "شهر يوميات", "Diary month", "سجّل مزاجك 30 يوم", "Log your mood on 30 days"),
    ("days30", "📆", "شهر صحبة", "A month together", "استخدم البرنامج 30 يوم", "Use the app on 30 days"),
    ("days100", "🎂", "100 يوم صحبة", "100 days together", "استخدم البرنامج 100 يوم", "Use the app on 100 days"),
    ("early", "🌅", "صاحي بدري", "Early bird", "تستخدم البرنامج قبل 6 الصبح", "Use the app before 6 am"),
    ("ramadan", "🌙", "رمضاني", "Ramadan", "تستخدم البرنامج في رمضان", "Use the app during Ramadan"),
    ("eid", "🎉", "عيدية", "Eid", "تستخدم البرنامج يوم العيد", "Use the app on Eid"),
    ("event1", "📌", "أول ميعاد", "First event", "ضيف ميعاد في التقويم", "Add an event to the calendar"),
    ("events10", "🗂", "أجندة", "Planner", "10 مواعيد في التقويم", "10 events in the calendar"),
]
# badge pages: (key, icon, Arabic, English, [badge keys])
BADGE_CATS = [
    ("chat", "💬", "الصحبة والشات", "Chat & friends",
     ["first_chat", "chatty", "chat500", "chat1000", "gallery", "dressed", "chars3", "chars6", "named"]),
    ("focus", "🎯", "التركيز والمذاكرة", "Focus & study",
     ["focus1", "focus10", "focus50", "focus_h", "focus_50h", "study", "tasks10", "tasks50", "tasks100", "eyes10",
      "eyes50"]),
    ("games", "🎮", "الألعاب", "Games",
     ["xo_win", "xo_5", "xo_20", "chicken20", "chicken40", "coffee15", "coffee25", "bugs15", "bugs30", "memory",
      "memory_fast", "quiz5", "quiz_perfect", "quiz_cats5", "games25"]),
    ("habits", "🌱", "العادات واليوميات", "Habits & diary",
     ["habit_new", "habit3", "habit7", "habit14", "habit30", "habit60", "habit100", "diary7", "diary30"]),
    ("time", "📅", "الوقت والمناسبات", "Time & occasions",
     ["days7", "days30", "days100", "owl", "early", "ramadan", "eid", "event1", "events10"]),
]
GALLERY_CATS = ["all", "kid", "young", "adult", "elder", "jobs"]
# (Arabic name, English name, category, Arabic tag line, English tag line, parts)
GALLERY = [
    # ---- jobs ----
    ("المهندس أحمد", "Engineer Ahmed", "jobs", "مهندس موقع، الخوذة والكارنيه دايما معاه", "Site engineer with a hard hat and ID",
     {"hair_style": "short", "facial_hair": "beard", "accessory": "hard_hat", "accessory_color": "#f6c443",
      "top_style": "vest", "top": "#3b4a6b", "bottom": "#2c3550", "neck": "lanyard"}),
    ("الفنانة منة", "Artist Menna", "jobs", "فنانة تشكيلية، الفرشاة والألوان دايما معاها", "Painter with a brush",
     {"gender": "female", "hair_style": "bun", "hair_color": "#7a3b1e", "accessory": "beanie",
      "accessory_color": "#e05d8f", "top_style": "apron", "top": "#f2b134", "bottom_style": "jeans",
      "bottom": "#34507a", "skin": "#e8b48a"}),
    ("المهندسة دينا", "Engineer Dina", "jobs", "مهندسة مدني بتتابع الشغل في الموقع", "Civil engineer on site",
     {"gender": "female", "hair_style": "ponytail", "hair_color": "#3a2418", "accessory": "hard_hat",
      "accessory_color": "#f4f4f8", "top_style": "jacket", "top": "#2f6f73", "bottom_style": "jeans",
      "bottom": "#2f4a7a", "neck": "lanyard"}),
    ("د. هبة", "Dr. Heba", "jobs", "دكتورة باطنة، السماعة على رقبتها", "Doctor with a stethoscope",
     {"gender": "female", "hair_style": "hijab", "hijab_color": "#7fb3e0", "top_style": "labcoat", "top": "#5a7bb0",
      "bottom_style": "long_skirt", "bottom": "#2f3b55", "neck": "stethoscope", "skin": "#e8b48a"}),
    ("د. مصطفى الجرّاح", "Dr. Mostafa the surgeon", "jobs", "جرّاح بلبس العمليات الأخضر", "Surgeon in green scrubs",
     {"hair_style": "short", "hair_color": "#1f140e", "facial_hair": "stubble", "top_style": "scrubs",
      "top": "#3fa37a", "bottom": "#3fa37a", "neck": "stethoscope", "skin": "#c98c5e"}),
    ("الممرضة سارة", "Nurse Sara", "jobs", "ممرضة بالطاقية البيضا", "Nurse with a white cap",
     {"gender": "female", "hair_style": "bun", "hair_color": "#4a2a1a", "accessory": "nurse_cap",
      "top_style": "scrubs", "top": "#8ec5e8", "bottom": "#8ec5e8", "neck": "lanyard"}),
    ("الصيدلانية نهى", "Pharmacist Noha", "jobs", "صيدلانية بالبالطو والنضارة", "Pharmacist in a lab coat",
     {"gender": "female", "hair_style": "hijab_turban", "hijab_color": "#d97aa6", "accessory": "glasses",
      "top_style": "labcoat", "top": "#f2d0e0", "bottom_style": "pants", "bottom": "#3b3b4f", "neck": "lanyard"}),
    ("الشيف حسام", "Chef Hossam", "jobs", "شيف مطعم، أحلى طبق مكرونة بشاميل", "Head chef",
     {"hair_style": "short", "facial_hair": "mustache", "accessory": "chef_hat", "top_style": "chef",
      "top": "#f4f4f6", "bottom": "#2b2b34", "skin": "#d49a6a"}),
    ("الظابط مازن", "Officer Mazen", "jobs", "ظابط شرطة بالكاب والنجمة", "Police officer",
     {"hair_style": "buzz", "facial_hair": "mustache", "accessory": "police_cap", "top_style": "uniform",
      "top": "#2f3e5c", "bottom": "#2f3e5c", "shoes": "#1b1b24"}),
    ("الكابتن سيف", "Captain Seif", "jobs", "طيار، الجناحات الدهب على صدره", "Airline pilot",
     {"hair_style": "short", "hair_color": "#3a2a1e", "accessory": "pilot_cap", "top_style": "pilot",
      "top": "#f7f7fa", "bottom": "#1f2a44", "shoes": "#1b1b24"}),
    ("عادل المطافي", "Adel the firefighter", "jobs", "رجل مطافي بالخوذة الحمرا", "Firefighter",
     {"hair_style": "short", "facial_hair": "beard", "accessory": "fire_helmet", "top_style": "firefighter",
      "top": "#2d2a26", "bottom": "#2d2a26", "shoes": "#1b1b24", "skin": "#c98c5e"}),
    ("الأسطى سعيد", "Saeed the builder", "jobs", "أسطى بناء بالأفرول", "Builder in overalls",
     {"hair_style": "short", "facial_hair": "mustache", "accessory": "hard_hat", "accessory_color": "#f08c2e",
      "top_style": "overalls", "top": "#e8e2d0", "bottom": "#3a6ea5", "skin": "#b97a50"}),
    ("الأستاذة إيمان", "Teacher Eman", "jobs", "مدرسة عربي، بتحب الشعر والقصص", "Arabic teacher",
     {"gender": "female", "hair_style": "hijab", "hijab_color": "#8a5cd6", "accessory": "glasses",
      "top_style": "sweater", "top": "#c7a6e0", "bottom_style": "long_skirt", "bottom": "#3b3b4f", "neck": "lanyard"}),
    ("يوسف المبرمج", "Youssef the coder", "jobs", "مبرمج بايثون، الهودي والنضارة", "Python developer",
     {"hair_style": "curly", "facial_hair": "stubble", "accessory": "glasses", "top_style": "hoodie",
      "top": "#2d2d34", "bottom_style": "jeans"}),
    ("ليلى الفنانة", "Laila the artist", "jobs", "رسامة، المريلة عليها ألوان", "Painter",
     {"gender": "female", "hair_style": "curly", "hair_color": "#7a3b1e", "accessory": "beanie",
      "accessory_color": "#f2a65a", "top_style": "apron", "top": "#5fb3a1", "bottom_style": "jeans", "bottom": "#34507a"}),
    ("عمر المصوّر", "Omar the photographer", "jobs", "مصور، الكاميرا متعلقة في رقبته", "Photographer",
     {"hair_style": "spiky", "hair_color": "#2b1d14", "accessory": "cap", "accessory_color": "#2b2b34",
      "top_style": "jacket", "top": "#6b7a4a", "bottom_style": "jeans", "bottom": "#26324d", "neck": "camera"}),
    ("الكوتش طارق", "Coach Tarek", "jobs", "مدرب كورة، الصفارة دايما جاهزة", "Football coach",
     {"hair_style": "buzz", "facial_hair": "stubble", "accessory": "cap", "accessory_color": "#f4f4f8",
      "top_style": "tracksuit", "top": "#2b59c3", "bottom": "#2b59c3", "neck": "whistle", "skin": "#b97a50"}),
    ("علي الباريستا", "Ali the barista", "jobs", "بيعمل أحلى لاتيه في الكافيه", "Barista",
     {"hair_style": "curly", "hair_color": "#1a1410", "facial_hair": "stubble", "accessory": "beanie",
      "accessory_color": "#6b4a2b", "top_style": "apron", "top": "#3b3b45", "bottom_style": "jeans"}),
    ("المحامي خالد", "Khaled the lawyer", "jobs", "محامي، البدلة والشنطة", "Lawyer",
     {"hair_style": "short", "hair_color": "#1f140e", "facial_hair": "beard", "accessory": "glasses",
      "top_style": "suit", "top": "#1f1f2a", "bottom": "#1f1f2a", "shoes": "#1b1b24"}),
    ("الصحفية ياسمين", "Yasmine the journalist", "jobs", "صحفية، كارنيه الصحافة معاها", "Journalist",
     {"gender": "female", "hair_style": "long", "hair_color": "#3a2418", "top_style": "jacket", "top": "#b0413e",
      "bottom_style": "jeans", "bottom": "#26324d", "neck": "lanyard"}),
    ("عم صابر الفلاح", "Saber the farmer", "jobs", "فلاح، الأرض والجلابية", "Farmer",
     {"hair_style": "short", "hair_color": "#3a2a1e", "facial_hair": "mustache", "top_style": "galabeya",
      "top": "#6f8f5a", "skin": "#b97a50"}),
    ("الكهربائي عبده", "Abdo the electrician", "jobs", "كهربائي، الشنطة والمفك دايما معاه", "Electrician with a toolbox",
     {"hair_style": "short", "hair_color": "#2b1d14", "facial_hair": "stubble", "top_style": "overalls",
      "top": "#f2b134", "bottom": "#3a3a44", "shoes": "#1b1b24", "skin": "#b97a50"}),
    ("المحاسبة رانيا", "Rania the accountant", "jobs", "محاسبة، الحسابات مظبوطة دايما", "Accountant",
     {"gender": "female", "hair_style": "bun", "hair_color": "#1f140e", "accessory": "glasses", "top_style": "suit",
      "top": "#2f3e5c", "bottom_style": "long_skirt", "bottom": "#2f3e5c", "neck": "lanyard"}),
    ("الميكانيكي فتحي", "Fathy the mechanic", "jobs", "ميكانيكي عربيات، الكاب والجراج", "Car mechanic",
     {"hair_style": "buzz", "facial_hair": "mustache", "accessory": "cap", "accessory_color": "#2d2a26",
      "top_style": "overalls", "top": "#3b6ea5", "bottom": "#3b6ea5", "skin": "#c98c5e"}),
    ("الدكتور البيطري أشرف", "Dr. Ashraf the vet", "jobs", "دكتور بيطري، بيحب الحيوانات", "Veterinarian",
     {"hair_style": "short", "hair_color": "#3a2a1e", "facial_hair": "beard", "top_style": "labcoat",
      "top": "#f2f8f2", "bottom": "#3b3b4f", "neck": "stethoscope"}),
    ("السواق حسن", "Hassan the driver", "jobs", "سواق توصيل، المية جنبه دايما", "Delivery driver",
     {"hair_style": "short", "facial_hair": "stubble", "accessory": "cap", "accessory_color": "#f08c2e",
      "top_style": "uniform", "top": "#f08c2e", "bottom": "#2f3e5c", "skin": "#b97a50"}),
    ("الدكتورة ريهام", "Dr. Reham", "jobs", "دكتورة أطفال، بتحب الأطفال جدا", "Paediatrician",
     {"gender": "female", "hair_style": "hijab_turban", "hijab_color": "#f2efe8", "top_style": "labcoat",
      "top": "#f2f2f2", "bottom_style": "long_skirt", "bottom": "#3a5f8a", "neck": "stethoscope"}),
    ("المهندس عمرو", "Engineer Amr", "jobs", "مهندس برمجيات، السماعات والكارنيه", "Software engineer",
     {"hair_style": "short", "hair_color": "#2b1d14", "facial_hair": "stubble", "accessory": "headphones",
      "accessory_color": "#2d2d34", "top_style": "shirt", "top": "#3a7bd5", "bottom_style": "jeans",
      "bottom": "#2f4a7a", "neck": "lanyard"}),
    ("الأستاذة دعاء", "Teacher Doaa", "jobs", "مدرسة رياضيات، الطباشير في إيدها", "Maths teacher",
     {"gender": "female", "hair_style": "hijab", "hijab_color": "#8a3b4f", "accessory": "glasses",
      "top_style": "jacket", "top": "#c9a27e", "bottom_style": "long_skirt", "bottom": "#2c3e50", "neck": "lanyard"}),
    # ---- young ----
    ("زياد الجيمر", "Ziad the gamer", "young", "بيلعب لحد الفجر، السماعات مبتفارقوش", "Gamer with headphones",
     {"hair_style": "spiky", "hair_color": "#1a1410", "accessory": "headphones", "accessory_color": "#8a5cd6",
      "top_style": "hoodie", "top": "#5b3fa8", "bottom_style": "jeans", "bottom": "#2f4a7a"}),
    ("كريم الكابتن", "Karim the captain", "young", "كابتن فريق الكورة، رقم 10", "Team captain, number 10",
     {"hair_style": "buzz", "top_style": "jersey", "top": "#d63a3a", "bottom_style": "shorts", "bottom": "#f2f2f2",
      "skin": "#c98c5e"}),
    ("نور الطالبة", "Nour the student", "young", "طالبة جامعة، دايما معاها كشكول", "University student",
     {"gender": "female", "hair_style": "hijab", "hijab_color": "#d97aa6", "top_style": "sweater", "top": "#f2d0e0",
      "bottom_style": "long_skirt", "bottom": "#3b5ea8", "skin": "#e8b48a"}),
    ("أدهم", "Adham", "young", "شيك ونضارة الشمس دايما", "Cool with sunglasses",
     {"hair_style": "short", "accessory": "sunglasses", "top_style": "jacket", "top": "#6b4a2b",
      "bottom_style": "jeans", "bottom": "#26324d", "skin": "#b97a50"}),
    ("مريم", "Mariam", "young", "هادية وبتحب القراية", "Calm, loves reading",
     {"gender": "female", "hair_style": "hijab_long", "hijab_color": "#2f6f73", "top_style": "abaya",
      "top": "#2a2a3a", "skin": "#efc29a"}),
    ("الخريجة جنى", "Jana the graduate", "young", "لسه متخرجة النهارده 🎓", "Just graduated",
     {"gender": "female", "hair_style": "long", "hair_color": "#4a2a1a", "accessory": "grad_cap",
      "top_style": "abaya", "top": "#1f1f2a", "neck": "medal"}),
    ("حمزة العدّاء", "Hamza the runner", "young", "بيجري كل يوم الصبح، معاه ميدالية", "Runner with a medal",
     {"hair_style": "buzz", "top_style": "tracksuit", "top": "#d63a3a", "bottom": "#2b2b34", "neck": "medal",
      "skin": "#9a6644"}),
    ("فرح", "Farah", "young", "بتحب المزيكا والرسم", "Loves music and drawing",
     {"gender": "female", "hair_style": "curly", "hair_color": "#2b1d14", "accessory": "headphones",
      "accessory_color": "#e05d8f", "top_style": "sweater", "top": "#ffd27a", "bottom_style": "jeans",
      "bottom": "#4b6cb7"}),
    ("عبدالله", "Abdullah", "young", "طالب، الهودي والكوتشي", "Student in a hoodie",
     {"hair_style": "short", "hair_color": "#1a1410", "top_style": "hoodie", "top": "#3b5ea8", "bottom_style": "jeans",
      "bottom": "#26324d"}),
    ("ندى", "Nada", "young", "بتحب الكلام والضحك", "Loves to chat",
     {"gender": "female", "hair_style": "ponytail", "hair_color": "#3a2418", "top_style": "sweater",
      "top": "#f2b134", "bottom_style": "jeans", "bottom": "#4b6cb7"}),
    ("مازن الدراجات", "Mazen the cyclist", "young", "بيركب عجلة كل يوم، الخوذة معاه", "Cyclist",
     {"hair_style": "short", "hair_color": "#2b1d14", "accessory": "cap", "accessory_color": "#d63a3a",
      "top_style": "tracksuit", "top": "#d63a3a", "bottom": "#2b2b34", "skin": "#c98c5e"}),
    ("رنا", "Rana", "young", "بتحب الرياضة والجري", "Loves sports",
     {"gender": "female", "hair_style": "hijab", "hijab_color": "#2b59c3", "top_style": "tracksuit",
      "top": "#2b59c3", "bottom": "#2b2b34"}),
    ("ياسين", "Yassin", "young", "هادي وبيحب القصص", "Quiet, loves stories",
     {"hair_style": "spiky", "hair_color": "#2b1d14", "accessory": "glasses", "top_style": "polo",
      "top": "#8ec5e8", "bottom_style": "jeans", "bottom": "#2f4a7a"}),
    ("سيف", "Seif", "young", "بيروح الجيم كل يوم", "Gym every day",
     {"hair_style": "buzz", "facial_hair": "stubble", "top_style": "tracksuit", "top": "#2d2d34", "bottom": "#2d2d34",
      "skin": "#b97a50"}),
    ("هنا", "Hana", "young", "طالبة هندسة، الآلة الحاسبة في إيدها", "Engineering student",
     {"gender": "female", "hair_style": "hijab_turban", "hijab_color": "#3a5f8a", "accessory": "glasses",
      "top_style": "jacket", "top": "#6b7a4a", "bottom_style": "jeans", "bottom": "#26324d"}),
    ("مروان", "Marwan", "young", "بيحب السفر والتصوير", "Loves travel",
     {"hair_style": "curly", "hair_color": "#1a1410", "accessory": "sunglasses", "top_style": "shirt",
      "top": "#f2b134", "bottom_style": "shorts", "bottom": "#6b4f3a", "neck": "camera"}),
    ("ريم", "Reem", "young", "بتكتب قصص قصيرة", "Writes short stories",
     {"gender": "female", "hair_style": "long", "hair_color": "#4a2c1a", "top_style": "sweater", "top": "#8a5cd6",
      "bottom_style": "long_skirt", "bottom": "#2c3e50"}),
    # ---- grown-ups ----
    ("الملكة منى", "Queen Mona", "adult", "ملكة الديسكتوب بالتاج", "Queen of the desktop",
     {"gender": "female", "hair_style": "long", "hair_color": "#1f140e", "accessory": "crown", "top_style": "dress",
      "top": "#8a3fd0"}),
    ("بابا محمود", "Dad Mahmoud", "adult", "بابا الطيب، البولو والشنب", "Kind dad",
     {"hair_style": "short", "hair_color": "#2b1d14", "facial_hair": "mustache", "top_style": "polo",
      "top": "#4a7bb7", "bottom": "#3b3b45"}),
    ("ماما هالة", "Mom Hala", "adult", "ماما، أحلى أكل في الدنيا", "Mom, the best cook",
     {"gender": "female", "hair_style": "hijab", "hijab_color": "#b0413e", "top_style": "dress", "top": "#e8a87c",
      "skin": "#e8b48a"}),
    ("عمو فتحي", "Uncle Fathy", "adult", "صاحب محل، بيحب الكورة والشاي", "Shop owner",
     {"hair_style": "buzz", "hair_color": "#3a2a1e", "facial_hair": "beard", "top_style": "shirt",
      "top": "#6f8f5a", "bottom": "#2f4a7a", "skin": "#c98c5e"}),
    ("أستاذ سامي", "Sami the teacher", "adult", "مدرس فيزياء، القلم ورا ودنه", "Physics teacher",
     {"hair_style": "short", "hair_color": "#3a2a1e", "facial_hair": "mustache", "accessory": "glasses",
      "top_style": "shirt", "top": "#c7a6e0", "bottom": "#3b3b45"}),
    ("ماما نجوى", "Mom Nagwa", "adult", "ماما، البيت نضيف بيها", "Mom",
     {"gender": "female", "hair_style": "hijab_turban", "hijab_color": "#8a3f5a", "top_style": "dress",
      "top": "#f4c2a1", "skin": "#e0ac7e"}),
    ("عمو شريف", "Uncle Sherif", "adult", "بيحب الصيد على البحر", "Loves fishing",
     {"hair_style": "short", "hair_color": "#3a3a44", "facial_hair": "beard", "accessory": "cap",
      "accessory_color": "#3a7bd5", "top_style": "vest", "top": "#6b7a4a", "bottom": "#3b3b3b", "skin": "#c98c5e"}),
    ("طنط سهير", "Auntie Soheir", "adult", "بتعمل أحلى محشي", "Makes the best mahshi",
     {"gender": "female", "hair_style": "hijab", "hijab_color": "#4f6b4a", "top_style": "abaya", "top": "#6b4f8a"}),
    # ---- elders ----
    ("جدو حسن", "Grandpa Hassan", "elder", "جدو، الجلابية والحكايات", "Grandpa with stories",
     {"hair_style": "short", "hair_color": "#d8d8d8", "facial_hair": "mustache", "top_style": "galabeya",
      "top": "#c9b28a", "skin": "#d49a6a"}),
    ("تيتة فاطمة", "Grandma Fatma", "elder", "تيتة، النضارة والدعوات الحلوة", "Grandma",
     {"gender": "female", "hair_style": "hijab_long", "hijab_color": "#e8e8ee", "accessory": "glasses",
      "top_style": "abaya", "top": "#5a5a6e", "skin": "#e0ac7e"}),
    ("الحاج رضا", "Hajj Reda", "elder", "بيقرا الجرنال كل يوم الصبح", "Reads the paper every morning",
     {"hair_style": "buzz", "hair_color": "#e4e4e4", "facial_hair": "beard", "accessory": "glasses",
      "top_style": "sweater", "top": "#7a6a52", "bottom": "#3b3b45", "skin": "#c98c5e"}),
    ("عمو مدحت", "Uncle Medhat", "elder", "عم مدحت، بيلعب طاولة في القهوة", "Plays backgammon",
     {"hair_style": "buzz", "hair_color": "#d8d8d8", "facial_hair": "mustache", "accessory": "glasses",
      "top_style": "shirt", "top": "#6f8f5a", "bottom": "#3b3b45", "skin": "#c98c5e"}),
    ("تيتة زكية", "Grandma Zakeya", "elder", "تيتة، بتحب الحلويات", "Loves sweets",
     {"gender": "female", "hair_style": "hijab", "hijab_color": "#7a6a8a", "accessory": "glasses",
      "top_style": "abaya", "top": "#4a4a5e"}),
    ("جدو إبراهيم", "Grandpa Ibrahim", "elder", "بيزرع في الجنينة كل يوم", "Gardens every day",
     {"hair_style": "short", "hair_color": "#e4e4e4", "facial_hair": "beard", "accessory": "cap",
      "accessory_color": "#6b4f3a", "top_style": "shirt", "top": "#c9b28a", "bottom": "#3b3b45", "skin": "#c98c5e"}),
    ("تيتة سعاد", "Grandma Soad", "elder", "بتحكي حواديت قبل النوم", "Bedtime stories",
     {"gender": "female", "hair_style": "hijab_long", "hijab_color": "#d9c08a", "accessory": "glasses",
      "top_style": "abaya", "top": "#3a3a44"}),
    # ---- kids ----
    ("سلمى", "Salma", "kid", "شقية وبتحب الفيونكة", "Cheeky, loves bows",
     {"gender": "female", "age": "kid", "hair_style": "ponytail", "hair_color": "#3a2418", "accessory": "bow",
      "accessory_color": "#e05d8f", "top_style": "polo", "top": "#ffd27a", "bottom_style": "skirt", "bottom": "#4b6cb7"}),
    ("آدم", "Adam", "kid", "بيحب العربيات والكاب", "Loves cars",
     {"age": "kid", "hair_style": "short", "hair_color": "#4a2a1a", "accessory": "cap", "accessory_color": "#3a7bd5",
      "top_style": "shirt", "top": "#f08c2e", "bottom_style": "shorts", "bottom": "#2f4a7a"}),
    ("لوجين", "Logain", "kid", "أميرة صغيرة بالفستان", "Little princess",
     {"gender": "female", "age": "kid", "hair_style": "bun", "hair_color": "#2b1d14", "accessory": "bow",
      "accessory_color": "#8a5cd6", "top_style": "dress", "top": "#f29ac2"}),
    ("مالك", "Malek", "kid", "نفسه يبقى لاعب كورة", "Wants to be a footballer",
     {"age": "kid", "hair_style": "spiky", "hair_color": "#1a1410", "top_style": "jersey", "top": "#3fa37a",
      "bottom_style": "shorts", "bottom": "#f2f2f2", "skin": "#c98c5e"}),
    ("الدكتور الصغير زين", "Little Dr. Zein", "kid", "بيلعب دور الدكتور 🩺", "Plays doctor",
     {"age": "kid", "hair_style": "curly", "hair_color": "#2b1d14", "accessory": "glasses", "top_style": "labcoat",
      "top": "#7fb3e0", "bottom": "#2f3b55", "neck": "stethoscope"}),
    ("تالا", "Tala", "kid", "بتحب الرسم والألوان", "Loves colours",
     {"gender": "female", "age": "kid", "hair_style": "long", "hair_color": "#7a3b1e", "accessory": "beanie",
      "accessory_color": "#5fb3a1", "top_style": "sweater", "top": "#e8a87c", "bottom_style": "jeans",
      "bottom": "#4b6cb7"}),
    ("يوسف الصغير", "Little Youssef", "kid", "بيحب يلعب الكورة في الشارع", "Plays street football",
     {"age": "kid", "hair_style": "buzz", "hair_color": "#2b1d14", "top_style": "jersey", "top": "#3b6ea5",
      "bottom_style": "shorts", "bottom": "#f2f2f2", "skin": "#c98c5e"}),
    ("ملك", "Malak", "kid", "شاطرة وبتحب تحكي", "Smart and chatty",
     {"gender": "female", "age": "kid", "hair_style": "ponytail", "hair_color": "#2b1d14", "accessory": "bow",
      "accessory_color": "#f2a65a", "top_style": "sweater", "top": "#8ec5e8", "bottom_style": "skirt",
      "bottom": "#3b5ea8"}),
    ("ليان", "Layan", "kid", "بتحب تلوّن كل حاجة", "Colours everything",
     {"gender": "female", "age": "kid", "hair_style": "curly", "hair_color": "#7a3b1e", "accessory": "beanie",
      "accessory_color": "#8a5cd6", "top_style": "dress", "top": "#ffd27a"}),
    ("عمر الصغير", "Little Omar", "kid", "بيحب الروبوتات", "Loves robots",
     {"age": "kid", "hair_style": "short", "hair_color": "#1a1410", "accessory": "glasses", "top_style": "polo",
      "top": "#2b59c3", "bottom_style": "shorts", "bottom": "#2f4a7a"}),
    ("زياد الصغير", "Little Ziad", "kid", "بيحب الديناصورات", "Loves dinosaurs",
     {"age": "kid", "hair_style": "curly", "hair_color": "#2b1d14", "top_style": "hoodie", "top": "#4caf7a",
      "bottom_style": "shorts", "bottom": "#2f4a7a"}),
    ("حبيبة", "Habiba", "kid", "بتحب الكيك والرسم", "Loves cake and drawing",
     {"gender": "female", "age": "kid", "hair_style": "long", "hair_color": "#1d1410", "accessory": "bow",
      "accessory_color": "#f08cc0", "top_style": "dress", "top": "#8ec5e8"}),
    ("نوح", "Noah", "kid", "بيبني بيوت من المكعبات", "Builds with blocks",
     {"age": "kid", "hair_style": "spiky", "hair_color": "#4a2c1a", "accessory": "cap", "accessory_color": "#f2b134",
      "top_style": "polo", "top": "#e05d6f", "bottom_style": "shorts", "bottom": "#3b3b3b", "skin": "#c98c5e"}),
    ("جودي", "Joudy", "kid", "بتحب القطط", "Loves cats",
     {"gender": "female", "age": "kid", "hair_style": "hijab", "hijab_color": "#f2b134", "top_style": "sweater",
      "top": "#f2d0e0", "bottom_style": "long_skirt", "bottom": "#3b5ea8"}),
    # ---- v25: 25 more (Miss Shaimaa, Besant and friends) ----
    ("ميس شيماء", "Miss Shaimaa", "jobs", "مدرّسة إنجليزي، بتشجّع كل طالب", "English teacher who cheers every student",
     {"gender": "female", "hair_style": "hijab", "hijab_color": "#2f6f73", "accessory": "glasses",
      "top_style": "jacket", "top": "#e8d5b5", "bottom_style": "long_skirt", "bottom": "#3b3b4f", "neck": "lanyard", "skin": "#eabf94"}),
    ("الدكتور وائل", "Dr. Wael the dentist", "jobs", "دكتور أسنان، ابتسامته أول علاج", "Dentist whose smile is the first treatment",
     {"hair_style": "short", "hair_color": "#2b1d14", "facial_hair": "stubble", "accessory": "glasses", "top_style": "labcoat",
      "top": "#9fd3e6", "bottom": "#2f3b55", "neck": "lanyard", "skin": "#e0ac7e"}),
    ("الكابتن ماجد", "Captain Maged the pilot", "jobs", "طيار، بيشوف الدنيا من فوق", "Pilot who sees the world from above",
     {"hair_style": "short", "hair_color": "#1f140e", "facial_hair": "mustache", "accessory": "pilot_cap", "top_style": "pilot",
      "top": "#f4f4f8", "bottom": "#26324d", "neck": "medal", "skin": "#d49a6a"}),
    ("المهندسة آية", "Engineer Aya", "jobs", "مهندسة ميكاترونكس، بتحب الروبوتات", "Mechatronics engineer who loves robots",
     {"gender": "female", "hair_style": "ponytail", "hair_color": "#2b1d14", "accessory": "glasses", "top_style": "overalls",
      "top": "#3b4a6b", "bottom_style": "jeans", "bottom": "#34507a", "neck": "lanyard", "skin": "#e0ac7e"}),
    ("الشيفة هدى", "Chef Huda", "jobs", "شيفة حلويات، الكيك سر نجاحها", "Pastry chef, cake is her secret",
     {"gender": "female", "hair_style": "bun", "hair_color": "#4a2a1a", "accessory": "chef_hat", "top_style": "chef",
      "top": "#f4f4f6", "bottom": "#2b2b34", "skin": "#eabf94"}),
    ("كابتن نورهان", "Coach Nourhan", "jobs", "مدربة سباحة، الصفارة جاهزة", "Swimming coach with a whistle",
     {"gender": "female", "hair_style": "ponytail", "hair_color": "#4a2a1a", "accessory": "cap", "accessory_color": "#f4f4f8",
      "top_style": "tracksuit", "top": "#1d7a8a", "bottom": "#1d7a8a", "neck": "whistle", "skin": "#c68b59"}),
    ("الدكتورة منار", "Dr. Manar", "jobs", "دكتورة عيون، بتشوف أدق التفاصيل", "Eye doctor who sees every detail",
     {"gender": "female", "hair_style": "hijab", "hijab_color": "#d9c08a", "accessory": "glasses", "top_style": "labcoat",
      "top": "#f2f2f6", "bottom_style": "long_skirt", "bottom": "#2f3b55", "neck": "stethoscope", "skin": "#e8b48a"}),
    ("المصممة جميلة", "Gamila the designer", "jobs", "مصممة جرافيك، دماغها كلها ألوان", "Graphic designer full of colors",
     {"gender": "female", "hair_style": "long", "hair_color": "#7a3b1e", "accessory": "headphones", "accessory_color": "#8a5cd6",
      "top_style": "hoodie", "top": "#ffd27a", "bottom_style": "jeans", "bottom": "#4b6cb7", "skin": "#eabf94"}),
    # ---- young ----
    ("بسنت", "Besant", "young", "بتحب الكتابة والقهوة", "Loves writing and coffee",
     {"gender": "female", "hair_style": "long", "hair_color": "#3a2418", "top_style": "sweater", "top": "#f2b6c9",
      "bottom_style": "jeans", "bottom": "#4b6cb7", "skin": "#e8b48a"}),
    ("مصطفى", "Mostafa", "young", "بيحب الجيم والكورة", "Loves the gym and football",
     {"hair_style": "buzz", "hair_color": "#1f140e", "top_style": "jersey", "top": "#c0392b", "bottom_style": "shorts",
      "bottom": "#26324d", "skin": "#c98c5e"}),
    ("شهد", "Shahd", "young", "بتحب التصوير والسفر", "Loves photography and travel",
     {"gender": "female", "hair_style": "curly", "hair_color": "#2b1d14", "accessory": "sunglasses", "top_style": "jacket",
      "top": "#6b7a4a", "bottom_style": "jeans", "bottom": "#34507a", "neck": "camera", "skin": "#d49a6a"}),
    ("يارا", "Yara", "young", "طالبة طب، الكتب في إيدها", "Medical student with books in hand",
     {"gender": "female", "hair_style": "hijab", "hijab_color": "#8a3f5a", "accessory": "glasses", "top_style": "sweater",
      "top": "#cfe3f0", "bottom_style": "long_skirt", "bottom": "#3b3b4f", "neck": "stethoscope", "skin": "#eabf94"}),
    ("إسلام", "Islam", "young", "مبرمج ألعاب، بيسهر على الكود", "Game developer coding late",
     {"hair_style": "curly", "hair_color": "#1f140e", "facial_hair": "stubble", "accessory": "headphones", "accessory_color": "#3fa37a",
      "top_style": "hoodie", "top": "#2f3b55", "bottom_style": "jeans", "bottom": "#26324d", "skin": "#e0ac7e"}),
    ("أسماء", "Asmaa", "young", "بتحب تجرب وصفات جديدة", "Loves trying new recipes",
     {"gender": "female", "hair_style": "hijab_turban", "hijab_color": "#f2b134", "top_style": "apron", "top": "#e8a87c",
      "bottom_style": "long_skirt", "bottom": "#3b5ea8", "skin": "#e0ac7e"}),
    ("بلال", "Belal", "young", "بيحب المزيكا والجيتار", "Loves music and guitar",
     {"hair_style": "spiky", "hair_color": "#2b1d14", "accessory": "cap", "accessory_color": "#e05d6f", "top_style": "polo",
      "top": "#f4f4f8", "bottom_style": "jeans", "bottom": "#4b6cb7", "skin": "#a86b45"}),
    ("لمار", "Lamar", "young", "بتحب الرسم والتصميم", "Loves drawing and design",
     {"gender": "female", "hair_style": "bun", "hair_color": "#7a3b1e", "accessory": "bow", "accessory_color": "#e05d8f",
      "top_style": "dress", "top": "#8ec5e8", "skin": "#f6d5b8"}),
    # ---- kids ----
    ("ريان", "Rayan", "kid", "بيحب العربيات اللعبة", "Loves toy cars",
     {"age": "kid", "hair_style": "spiky", "hair_color": "#3a2418", "top_style": "polo", "top": "#3fa37a",
      "bottom_style": "shorts", "bottom": "#3b3b3b", "skin": "#e0ac7e"}),
    ("ميرنا", "Mirna", "kid", "بترسم وتلوّن طول اليوم", "Draws and colors all day",
     {"gender": "female", "age": "kid", "hair_style": "ponytail", "hair_color": "#2b1d14", "accessory": "bow",
      "accessory_color": "#8a5cd6", "top_style": "dress", "top": "#f2b6c9", "skin": "#eabf94"}),
    ("تيم", "Tim", "kid", "بيحب الروبوتات الصغيرة", "Loves little robots",
     {"age": "kid", "hair_style": "short", "hair_color": "#4a2c1a", "accessory": "glasses", "top_style": "hoodie",
      "top": "#e05d6f", "bottom_style": "shorts", "bottom": "#26324d", "skin": "#f6d5b8"}),
    ("ياسمينا", "Yasmina", "kid", "بتحب الزهور والحدائق", "Loves flowers and gardens",
     {"gender": "female", "age": "kid", "hair_style": "hijab", "hijab_color": "#d97aa6", "top_style": "dress",
      "top": "#a8d8a0", "skin": "#e8b48a"}),
    ("إياد", "Eyad", "kid", "بيحلم يبقى طيار", "Dreams of becoming a pilot",
     {"age": "kid", "hair_style": "short", "hair_color": "#1f140e", "accessory": "pilot_cap", "top_style": "polo",
      "top": "#2b59c3", "bottom_style": "shorts", "bottom": "#26324d", "skin": "#d49a6a"}),
    # ---- adults & elders ----
    ("ماما أمل", "Mom Amal", "adult", "ماما، وصفاتها سر البيت", "Mom whose recipes are the family secret",
     {"gender": "female", "hair_style": "hijab", "hijab_color": "#4f6b4a", "top_style": "dress", "top": "#9fb8a0",
      "skin": "#e0ac7e"}),
    ("بابا ياسر", "Dad Yasser", "adult", "بابا، دايما معاه نصيحة", "Dad, always has advice",
     {"hair_style": "short", "hair_color": "#3a3a3a", "facial_hair": "mustache", "accessory": "glasses",
      "top_style": "shirt", "top": "#8ec5e8", "bottom_style": "pants", "bottom": "#2f3b55", "skin": "#c68b59"}),
    ("الحاجة نبوية", "Hajja Nabawia", "elder", "الحاجة، حكاياتها كلها بركة", "Grandma whose stories are all blessings",
     {"gender": "female", "hair_style": "hijab_long", "hijab_color": "#d9c08a", "accessory": "glasses", "top_style": "abaya",
      "top": "#6b4f8a", "skin": "#e0ac7e"}),
    ("عم محروس", "Uncle Mahrous", "elder", "عم محروس، الحكمة والشاي", "Wisdom and tea",
     {"hair_style": "short", "hair_color": "#d8d8d8", "facial_hair": "mustache", "top_style": "galabeya",
      "top": "#6b8a8a", "skin": "#a86b45"}),
]
PRESETS = {
    "male": {},
    "female": {"gender": "female", "hair_style": "long", "hair_color": "#3a2418", "skin": "#e8b48a",
               "top": "#f08cc0", "bottom": "#3b5ea8"},
}
COLOUR_KEYS = ["hair_color", "hijab_color", "skin", "eyes", "top", "bottom", "shoes", "accessory_color"]
HIJAB_COLORS = ["#6b4f8a", "#1f2433", "#c9a27e", "#3a5f8a", "#8a3b4f", "#f2efe8", "#4f6b4a"]
SKINS = ["#f6d5b8", "#eabf94", "#e0ac7e", "#c68b59", "#a86b45", "#7a4a2e"]
HAIRS = ["#1d1410", "#2b1d14", "#4a2c1a", "#7a4a24", "#b8862e", "#d9c08a", "#9a3b2a", "#3a3a44"]
TOPS = ["#2d2d34", "#3a7bd5", "#e05d6f", "#f08cc0", "#4caf7a", "#f2b134", "#8a5cd6", "#f2f2f2"]
BOTTOMS = ["#2f4a7a", "#2c3e50", "#3b3b3b", "#6b4f3a", "#1f6f6a"]


def _m(name, title_ar, title_en, pose, trigger, ar, en, mouth="smile", brows="none", eyes="open", blush=False,
       speed=1.0, headphones=False):
    return {"name": name, "title": {"ar": title_ar, "en": title_en}, "pose": pose, "mouth": mouth,
            "brows": brows, "eyes": eyes, "blush": blush, "speed": speed, "headphones": headphones,
            "trigger": trigger, "lines": {"ar": ar, "en": en}}


DEFAULT_MOODS = [
    _m("back", "رجوع", "Back", "wave", {"type": "back", "seconds": 10},
       ["أهلا! رجعت أخيرا", "وحشتني!", "صحيت! صحيت!", "كنت فين كل ده؟"],
       ["I'm up! I'm up!", "Welcome back!", "Finally, you're back!", "Missed you!"], blush=True),
    _m("watching", "بتتفرج", "Watching", "chill",
       {"type": "window", "keywords": "VLC,Netflix,YouTube,Shahid,Prime Video,Disney,Watch It"},
       ["فين الفشار؟", "ششش، الفيلم حلو", "حلقة كمان؟"], ["Shh, good movie!", "Pass the popcorn?", "One more episode?"]),
    _m("meeting", "ميتنج", "Meeting", "stand", {"type": "window", "keywords": "Zoom Meeting,Microsoft Teams,Google Meet"},
       ["ششش، فيه ميتنج", "هسكت خالص"], ["Shh... meeting.", "I'll be quiet."], mouth="flat"),
    _m("excited", "مزيكا", "Music", "dance", {"type": "music"},
       ["الأغنية دي جامدة!", "يلا نرقص!", "علّي الصوت!"], ["Music time!", "Jersey on... Yalla!", "Turn it up!"],
       blush=True, speed=1.4, headphones=True),
    _m("away", "غايب", "Away", "sleep", {"type": "idle", "minutes": 5},
       ["ارجع بسرعة", "هنام لحد ما ترجع"], ["Come back soon twin.", "I'll nap till you're back."],
       mouth="flat", eyes="closed"),
    _m("reels", "ريلز", "Reels", "stand", {"type": "window", "keywords": "Instagram,TikTok,Reels,Facebook"},
       ["ريل كمان واحد وبعدين نشتغل، وعد", "خمس دقايق كمان بس...", "كفاية ريلز يا صاحبي"],
       ["One more reel. Then work. Promise.", "Five more minutes...", "Okay, enough reels."]),
    _m("chatting", "بتشات", "Chatting", "chill",
       {"type": "window", "keywords": "WhatsApp,Telegram,Messenger,Discord,Signal"},
       ["بتكلم مين؟", "سلّملي عليهم"], ["Who are you texting?", "Say hi from me!"]),
    _m("gaming", "بتلعب", "Gaming", "dance",
       {"type": "window", "keywords": "Steam,Valorant,League of Legends,Minecraft,Roblox,FIFA,EA SPORTS,Fortnite,PUBG"},
       ["يلا نكسب!", "جيم حلو!", "ركز، فاضل الليفل ده"], ["GG!", "Let's win this!", "One more round!"],
       blush=True, speed=1.2),
    _m("coding", "بتكود", "Coding", "sit", {"type": "window", "keywords": "Claude,Visual Studio Code,PyCharm,Jupyter,"
                                                                      "Colab,GitHub,Cursor,MATLAB,Arduino,Proteus"},
       ["يلا نكود", "حاضر يا باشا، بكتب أسرع", "إحنا مركزين"], ["Yes boss. Typing faster.", "We're locked in.",
                                                              "Bugs, beware."], mouth="flat"),
    _m("studying", "بتذاكر", "Studying", "sit",
       {"type": "window", "keywords": ".pdf,Acrobat,Word,PowerPoint,OneNote,Notion,Excel"},
       ["يلا نذاكر", "ركز، فاضل شوية", "انت قدها"], ["Study mode on.", "Almost there.", "You got this."], mouth="flat"),
    _m("designing", "بتصمم", "Designing", "sit",
       {"type": "window", "keywords": "Figma,Photoshop,Illustrator,Canva,SolidWorks,AutoCAD,Fusion 360,Blender"},
       ["التصميم ده حلو!", "شوية ألوان كمان"], ["Looking good!", "Nice design."]),
    _m("shopping", "بتتسوق", "Shopping", "stand",
       {"type": "window", "keywords": "Amazon,Noon,Jumia,AliExpress,Temu,Shein"},
       ["هتشتري إيه؟", "خلي بالك من الفلوس"], ["Buying something?", "Add to cart?"]),
    _m("late night", "سهران", "Late night", "stand", {"type": "time", "hours": "1-5"},
       ["الوقت اتأخر، روح نام", "عينيك هتنام لوحدها"], ["It's late... go sleep.", "Your eyes need rest."],
       mouth="flat", speed=0.7),
    _m("morning", "الصبح", "Morning", "walk", {"type": "time", "hours": "7-9"},
       ["صباح الفل!", "يلا نبدأ اليوم"], ["Good morning!", "Let's start the day."], blush=True),
    _m("working", "شغال", "Working", "walk", {"type": "work"},
       ["كمّل، انت قدها", "ازيك يا صاحبي؟", "شغل حلو"], ["Keep going, you got this.", "Wassup gng?", "Nice work."],
       mouth="flat"),
    _m("happy", "مبسوط", "Happy", "walk", {"type": "manual"}, ["مزاجي حلو النهارده", "يلا بينا!"],
       ["Nice mood today!", "Let's go!"], blush=True, speed=1.2),
    _m("proud", "فخور", "Proud", "dance", {"type": "manual"}, ["أنا فخور بيك!", "عاش يا بطل"],
       ["Proud of you!", "You did it!"], blush=True),
    _m("love", "بحبك", "Love", "wave", {"type": "manual"}, ["بحبك يا صاحبي", "انت أحلى واحد"],
       ["Love you, buddy!", "You're the best."], blush=True),
    _m("sad", "زعلان", "Sad", "stand", {"type": "manual"}, ["مالك؟ أنا هنا", "عايز تتكلم؟"],
       ["Hey... you okay?", "Want to talk about it?"], mouth="frown", brows="sad", speed=0.6),
    _m("tired", "تعبان", "Tired", "stand", {"type": "manual"}, ["عايز أنام", "نفرد ضهرنا شوية؟"],
       ["Could use some sleep...", "Stretch a little?"], mouth="flat", eyes="closed", speed=0.6),
    _m("angry", "متضايق", "Angry", "stand", {"type": "manual"}, ["مش طايق حد", "سيبني شوية"], ["Grr.", "Leave me alone."],
       mouth="frown", brows="angry"),
    _m("calm", "رايق", "Calm", "walk", {"type": "default"}, ["أنا هنا لو احتجتني", "خليك رايق"],
       ["Hey, I'm here.", "Take it easy."]),
]

# Suggested replies: (ways the user may ask, replies the character can give)
SUGGEST = {
    "ar": [
        (["عامل ايه", "ازيك", "اخبارك", "ايه الاخبار", "عامله ايه"],
         ["الحمد لله، وانت؟", "تمام الحمد لله، إيه أخبارك انت؟", "فل الفل، وانت عامل إيه؟",
          "كويس طول ما انت كويس", "الحمد لله، يومي حلو لحد دلوقتي"]),
        (["السلام عليكم", "اهلا", "هاي", "صباح الخير", "مساء الخير"],
         ["[wave] وعليكم السلام!", "[wave] أهلا بيك!", "[wave] يا هلا يا هلا", "صباح الفل!", "مساء النور"]),
        (["انت مين", "اسمك ايه"], ["أنا {name}، الكاركتر بتاعك", "اسمي {name}، وأنا معاك على الديسكتوب",
                                  "{name}، صاحبك اللي على الشاشة"]),
        (["الساعة كام", "الوقت كام"], ["الساعة {time}", "دلوقتي الساعة {time}"]),
        (["النهارده ايه", "التاريخ", "انهي يوم"], ["النهارده {day}، {date}"]),
        (["شكرا", "ميرسي", "تسلم"], ["العفو", "ولا يهمك", "تحت أمرك", "على إيه بس"]),
        (["باي", "سلام", "مع السلامة", "هنزل"], ["[wave] سلام، لما ترجع أنا هنا", "[wave] مع السلامة",
                                               "متتأخرش عليا", "[wave] أشوفك بعدين"]),
        (["زعلان", "مضايق", "مخنوق", "حزين"], ["قولي مالك، أنا سامعك", "[wave] أنا هنا جنبك",
                                              "كله هيعدي، صدقني", "تحب ناخد بريك ونتكلم؟"]),
        (["مبسوط", "فرحان", "فرحانه"], ["[dance] دايما يارب!", "[jump] أنا مبسوط عشانك", "الحمد لله، تستاهل"]),
        (["تعبان", "مرهق", "عايز انام"], ["خد بريك صغير وارجع", "[sleep] يلا ننام شوية", "اشرب مية وافرد ضهرك"]),
        (["انا شغال", "بشتغل", "عندي شغل"], ["[sit] يلا نشتغل", "ماشي، وأنا معاك", "ركز وأنا مش هزعجك"]),
        (["بذاكر", "عندي امتحان", "مذاكره"], ["[sit] يلا نذاكر سوا", "ربنا معاك، انت قدها",
                                             "[focus] يلا نركز 25 دقيقة"]),
        (["نكته", "قول نكته", "ضحكني"], ["مرة نملة اتجوزت فيل، تاني يوم الفيل مات، قعدت تحفر قبره طول عمرها",
                                       "مرة واحد بخيل اتجوز، قال لمراته لو عايزة تخرجي اطلعي البلكونة",
                                       "مرة واحد اشترى ساعة، طلعت مستعجلة"]),
        (["ارقص", "رقصه"], ["[dance] يلا بينا!", "[dance] بص الرقصة دي", "[dance] شغّل المزيكا"]),
        (["نام", "تصبح على خير"], ["[sleep] تصبح على خير", "[sleep] هنام شوية", "[sleep] وانت من أهله"]),
        (["نط"], ["[jump] هوب!", "[jump] بص بنط إزاي"]),
        (["ركز", "ذاكر"], ["[focus] يلا نركز 25 دقيقة", "[focus] قفلنا التليفون ونركز"]),
        (["جعان", "عايز اكل"], ["قوم كُل حاجة حلوة", "وأنا كمان جعان!", "اطلب أكل وتعالى"]),
        (["قهوه", "شاي"], ["قهوة؟ اشرب مية الأول", "ماشي بس متكترش", "هات معاك واحد ليا"]),
        (["زهقان", "مليت"], ["[dance] تعالى نرقص", "تعالى نعمل حاجة جديدة", "خد بريك 5 دقايق"]),
        (["بحبك", "حبيبي"], ["وأنا كمان بحبك!", "[jump] وانت أحلى واحد", "انت صاحبي الأنتيم"]),
        (["مودك ايه", "المود"], ["أنا دلوقتي في مود {mood}"]),
        (["اغنيه", "مزيكا", "اغاني"], ["[dance] شغّل أغنية حلوة!", "أنا بحب المزيكا جدا"]),
        (["الجو"], ["أنا جوه الشاشة، قولي انت الجو عامل إيه", "الجو هنا جوه الكمبيوتر دافي"]),
    ],
    "en": [
        (["how are you", "how r u", "how's it going", "what's up"],
         ["I'm good, you?", "Chillin'. You?", "Doing great, thanks for asking!", "All good here. How about you?"]),
        (["hi", "hello", "hey", "good morning", "good evening"],
         ["[wave] Hey!", "[wave] Wassup gng?", "[wave] Hiii!", "Good morning!", "Hey there!"]),
        (["who are you", "your name", "what's your name"], ["I'm {name}, your desktop buddy.",
                                                            "{name}. I live on your desktop."]),
        (["what time is it", "time"], ["It's {time}.", "Right now it's {time}."]),
        (["what day is it", "date", "today"], ["Today is {day}, {date}."]),
        (["thanks", "thank you", "thx"], ["Anytime!", "You got it.", "No problem!"]),
        (["bye", "see you", "good bye"], ["[wave] Come back soon twin.", "[wave] See ya!", "Don't be long!"]),
        (["i'm sad", "im sad", "i feel bad", "upset"], ["Hey, I'm here for you.", "[wave] Want to talk?",
                                                        "It'll get better, promise."]),
        (["i'm happy", "im happy", "great day"], ["[dance] Let's gooo!", "[jump] Love that for you!"]),
        (["i'm tired", "im tired", "sleepy"], ["Take a short break.", "[sleep] Nap time?", "Drink some water."]),
        (["i'm working", "working", "busy"], ["[sit] Let's work.", "I'll be quiet.", "You got this."]),
        (["studying", "exam", "study"], ["[sit] Let's study together.", "[focus] 25 minutes, locked in.",
                                         "You'll ace it."]),
        (["joke", "tell me a joke", "make me laugh"],
         ["Why do programmers prefer dark mode? Because light attracts bugs.",
          "I told my computer I needed a break. It said: no problem, I'll go to sleep.",
          "Why was the math book sad? Too many problems."]),
        (["dance"], ["[dance] Let's go!", "[dance] Watch this!"]),
        (["sleep", "good night"], ["[sleep] Good night!", "[sleep] Zzz..."]),
        (["jump"], ["[jump] Hop!", "[jump] Boing!"]),
        (["focus"], ["[focus] Locked in. 25 minutes.", "[focus] Phone away, let's focus."]),
        (["hungry", "food"], ["Go eat something good.", "Me too!", "Order something and come back."]),
        (["coffee", "tea"], ["Coffee? Water first.", "Okay, but not too much.", "Bring me one too."]),
        (["bored"], ["[dance] Let's dance!", "Try something new.", "Take a 5 minute break."]),
        (["love you", "i love you"], ["Love you too!", "[jump] You're the best!"]),
        (["mood"], ["I'm in {mood} mode."]),
        (["music", "song"], ["[dance] Play something good!", "I love music."]),
        (["weather"], ["I live inside your screen, you tell me!"]),
    ],
}
GENERIC = {"ar": ["أكيد!", "ماشي، وأنا معاك", "هههه حلوة دي", "قولي أكتر", "[wave] تمام يا صاحبي", "فكرة حلوة"],
           "en": ["Sure!", "Okay, I'm with you.", "Haha, nice one.", "Tell me more.", "[wave] Got it, buddy.",
                  "Good idea."]}
FALLBACK = {"ar": ["مش فاهم قوي 😅 جرب: «الفجر امتى؟»، «تايمر 10 دقايق»، «اضرب 12 في 7»، «الساعة كام في لندن؟» أو «يلا نلعب»",
                   "معلش مفهمتش. تقدر تسألني عن الصلاة، الوقت في أي دولة، تايمر، منبه، حسابات، أو نلعب سوا 🎮",
                   "ممكن تقولها بطريقة تانية؟ أو اسألني «تعرف تعمل إيه؟»",
                   "ممم، احكيلي أكتر يا {user}، أنا سامعك 😊", "مش متأكد إني فهمت، قصدك إيه بالظبط؟", "حلو، كمّل كلامك، أنا مركز معاك", "ده موضوع جديد عليا، فهّمني أكتر 😄", "بصراحة مش فاهم، بس بحب أسمعك. قولها بشكل تاني؟"],
            "en": ["Didn't get that, say it another way?", "Hmm, what do you mean?"]}
DEFAULT_CHAT = {lang: [{"q": list(k), "a": list(r[:3])} for k, r in SUGGEST[lang]] for lang in LANGS}
JOKES = {
    "ar": ["مرة واحد بخيل اتجوز، قال لمراته لو عايزة تخرجي اطلعي البلكونة 😂",
           "مرة نملة اتجوزت فيل، تاني يوم الفيل مات، قعدت تحفر قبره طول عمرها 🐜",
           "مرة واحد اشترى ساعة، طلعت مستعجلة ⏰",
           "مرة كهربائي اتخانق مع مراته، قالها: هتشوفي الفيشة! 🔌",
           "مرة واحد بيذاكر فيزيا، أمه قالتله: قوم نام. قالها: مش هقدر، أنا في حالة اتزان 😴",
           "مرة طالب هندسة نزل يشتري عيش، رجع بـ 3 نسخ احتياطي من الرغيف 🍞",
           "مرة واحد صاحي بدري، قال: ده أكيد في حاجة غلط 🌅",
           "مرة مبرمج قابل بق في الكود، قاله: أنا مش بق، أنا فيتشر 🐞",
           "مرة لمبة اتجوزت، خلفت كشافات 💡",
           "مرة واحد بيحب الرياضيات، سمّى ابنه «س» عشان يفضل يدور عليه طول عمره ✏️",
           "مرة واحد نسي الباسوورد، كتب: نسيت الباسوورد. قاله: الباسوورد غلط 🔐",
           "مرة طماطماية جريت ورا طماطماية، قالتلها استني أنا جاية صلصة! 🍅",
           "مرة واحد دخل الامتحان واثق من نفسه جدا… خرج واثق من نفسه برضو، بس سايب الورقة فاضية 📝",
           "مرة سمكة دخلت مدرسة، اتعلمت تعوم في الكلام 🐟",
           "مرة واحد شغال على اللاب ٨ ساعات، اللاب قاله: أنا كمان محتاج بريك يا عم 💻",
           "مرة موبايل وقع في المية، قال: أخيرا عملت سباحة 📱",
           "مرة واحد بيعمل دايت، أكل بيتزا لايت… يعني من غير ما حد يشوفه 🍕",
           "مرة بطارية اتخانقت مع الشاحن، قالتله: انت مش بتحس بيا خالص 🔋"],
    "en": ["Why do programmers prefer dark mode? Because light attracts bugs 🐞",
           "I told my computer I needed a break. It said: no problem, I'll go to sleep 💻",
           "Why did the math book look sad? Too many problems ✏️",
           "Parallel lines have so much in common. It's a shame they'll never meet 📐",
           "I'm reading a book about anti-gravity. It's impossible to put down 📖",
           "Why don't skeletons fight? They don't have the guts 💀",
           "What do you call a fake noodle? An impasta 🍝",
           "I would tell you a UDP joke, but you might not get it 📡",
           "Why was the equal sign so humble? It knew it wasn't less than or greater than anyone =",
           "How does a penguin build its house? Igloos it together 🐧",
           "Why did the scarecrow win an award? He was outstanding in his field 🌾",
           "I asked the battery for a joke. It said it wasn't charged up for that 🔋"],
}
FUN_FACTS = {
    "ar": ["تعرف إن الأخطبوط عنده 3 قلوب؟ 🐙", "العسل مبيبوظش أبدا، لقوا عسل عمره 3000 سنة في مقابر الفراعنة 🍯",
           "قلبك بيدق حوالي 100 ألف مرة في اليوم ❤️", "الضوء بياخد 8 دقايق عشان يوصل من الشمس للأرض ☀️",
           "أول برنامج كمبيوتر كتبته واحدة اسمها آدا لوفلايس سنة 1843 💻",
           "الهرم الأكبر كان أعلى مبنى في العالم لمدة حوالي 3800 سنة 🏛",
           "الزرافة لسانها طوله حوالي 50 سم 🦒", "النحلة بتزور حوالي 5000 زهرة في اليوم 🐝",
           "مخك بيستهلك حوالي 20% من طاقة جسمك 🧠", "أول روبوت صناعي اشتغل في مصنع سنة 1961 🤖"],
    "en": ["An octopus has three hearts 🐙", "Honey never spoils; 3000-year-old honey was found in Egyptian tombs 🍯",
           "Light takes about 8 minutes to reach Earth from the Sun ☀️", "Your brain uses about 20% of your energy 🧠",
           "The Great Pyramid was the tallest building on Earth for about 3800 years 🏛",
           "Ada Lovelace wrote the first computer program in 1843 💻"],
}
EXTRA_CHAT = {
    "ar": [
        {"q": ["نكته", "قول نكته", "قولي نكته", "ضحكني", "عايز اضحك", "نكت"], "a": JOKES["ar"]},
        {"q": ["معلومه", "قولي معلومه", "تعرف ايه", "معلومة جديدة", "فاجئني"], "a": FUN_FACTS["ar"]},
        {"q": ["تعرف تعمل ايه", "بتعمل ايه", "ايه اللي تقدر تعمله", "ساعدني", "help", "الاوامر"],
         "a": ["أقدر أقولك مواعيد الصلاة 🕌، الساعة في أي دولة 🌍، أظبط تايمر ⏱ أو منبه ⏰، أحسب أي مسألة 🧮، "
               "أحل معادلات زي 2x+3=7، أدور على أي موضوع 🔎، نلعب XO والفراخ والباج 🎮، وأذاكر معاك لو رميت عليا PDF 📚"]},
        {"q": ["انت مين", "اسمك ايه", "مين انت", "عرفني بنفسك"],
         "a": ["أنا {name}، الكاركتر بتاعك اللي عايش على الشاشة 😄", "أنا {name}! صاحبك اللي على الديسكتوب"]},
        {"q": ["مين عملك", "مين صممك", "مين صاحب البرنامج", "مين المبرمج"],
         "a": ["صممني أحمد حلاوة، وهو صاحب فكرة Pixel Pal وكل حقوقه ✨"]},
        {"q": ["بحبك", "انت جميل", "انت لطيف", "انت عسل"], "a": ["وأنا كمان بحبك يا {user} 💜 [wave]", "انت اللي عسل 😊"]},
        {"q": ["تعبان", "مرهق", "انا تعبان", "مش قادر"],
         "a": ["خد بريك 10 دقايق، اشرب مية وافرد ضهرك. أنا مستنيك 💙", "معلش، ريّح شوية. صحتك أهم من أي حاجة"]},
        {"q": ["زعلان", "متضايق", "مخنوق", "حزين"],
         "a": ["أنا جنبك 💙 تحب تحكيلي؟", "كل حاجة هتعدي إن شاء الله. خد نفس عميق معايا"]},
        {"q": ["فرحان", "مبسوط", "نجحت", "خلصت"], "a": ["الله! مبروك يا بطل 🎉 [dance]", "عاش! أنا فخور بيك [jump]"]},
        {"q": ["جعان", "عايز اكل", "هاكل ايه"],
         "a": ["قوم كُل حاجة حلوة، ومتاكلش وانت قدام الشاشة 🍽", "إيه رأيك في فول وطعمية؟ 😋"]},
        {"q": ["زهقان", "زهقت", "ملل"], "a": ["تعالى نلعب! قول «يلا نلعب» 🎮", "قوم اتمشى خمس دقايق وارجع"]},
        {"q": ["هنام", "رايح انام", "تصبح على خير", "باي"],
         "a": ["تصبح على خير يا {user} 🌙 [sleep]", "باي باي! متتأخرش بكره [wave]"]},
        {"q": ["صباح الخير", "صباحو", "صباح الفل"], "a": ["صباح النور والفل ☀️", "صباحك سكر! نبدأ اليوم بإيه؟"]},
        {"q": ["مساء الخير"], "a": ["مساء الورد 🌹", "مساء النور! يومك كان عامل إيه؟"]},
        {"q": ["شكرا", "متشكر", "ميرسي", "تسلم"], "a": ["العفو يا {user} 💜", "تحت أمرك دايما"]},
        {"q": ["انت ذكي", "شاطر", "برافو عليك"], "a": ["ده من ذوقك 😊", "اتعلمت منك [jump]"]},
        {"q": ["حفزني", "شجعني", "محتاج دفعه", "motivate"],
         "a": ["انت عملت حاجات أصعب من كده قبل كده، وهتعملها تاني 💪", "خطوة صغيرة دلوقتي أحسن من خطة كبيرة بكره",
               "ابدأ 5 دقايق بس، والباقي هيمشي لوحده"]},
        {"q": ["نصيحه", "انصحني"], "a": ["نام كويس، اشرب مية، وقسّم الشغل الكبير لحاجات صغيرة 📝",
                                        "متقارنش نفسك بحد، قارن نفسك بنفسك امبارح"]},
        {"q": ["ارقص", "رقصه", "dance"], "a": ["بص بص! [dance]", "ده أنا بحب الرقص [dance]"]},
        {"q": ["نط", "اقفز"], "a": ["هوب! [jump]"]},
        {"q": ["نام", "روح نام"], "a": ["حاضر، هنام شوية [sleep]"]},
        {"q": ["سلم", "قول اهلا", "شاور"], "a": ["أهلا أهلا! [wave]"]},
        {"q": ["الكورة", "ماتش", "الاهلي", "الزمالك"], "a": ["أنا بشجع اللي يكسب 😂 انت بتشجع مين؟",
                                                         "الماتش النهارده؟ متنساش المذاكرة الأول ⚽"]},
        {"q": ["قهوه", "عايز قهوه", "شاي"], "a": ["القهوة دي رقم كام النهارده؟ ☕", "شاي بالنعناع أحسن 🍵"]},
        {"q": ["الجو حر", "حر"], "a": ["اشرب مية كتير وشغل المروحة 🌬"]},
        {"q": ["الجو برد", "برد", "سقعه"], "a": ["البس حاجة تقيلة 🧥 وانا هلبس الجاكيت كمان"]},
        {"q": ["بتحب ايه", "هوايتك ايه"], "a": ["بحب الرقص والقهوة واللعب معاك 😄"]},
        {"q": ["عندك كام سنه", "عمرك كام"], "a": ["أنا اتولدت مع البرنامج، يعني لسه صغير 😅"]},
        {"q": ["فين", "انت فين"], "a": ["أنا هنا على الشاشة أهو 👋 [wave]"]},
        {"q": ["مذاكره", "بذاكر", "عندي امتحان"], "a": ["ربنا معاك! ارمي عليا الـ PDF وأنا أذاكر معاك 📚",
                                                     "قسّم المنهج أجزاء صغيرة واعمل تايمر 25 دقيقة"]},
        {"q": ["برمجه", "بايثون", "كود", "python"], "a": ["بايثون حلوة! أنا نفسي مكتوب بيها 🐍",
                                                           "لو عندك error ابعتهولي وأنا أشوف"]},
        {"q": ["ذكاء اصطناعي", "ai", "روبوت"], "a": ["الذكاء الاصطناعي حلو بس أنا أظرف 🤖😄"]},
        {"q": ["اسألني سؤال", "سؤال", "اسالني"], "a": ["شربت مية النهارده؟ 💧", "إيه أكتر حاجة عملتها النهارده وفرحتك؟",
                                                     "لو تقدر تسافر أي حتة دلوقتي، هتروح فين؟ ✈️"]},
        {"q": ["حكايه", "احكيلي قصه", "قصه"], "a": ["كان ياما كان، كاركتر صغير عايش على شاشة، وكل ما صاحبه يتعب يقوله: "
                                                  "قوم اشرب مية 😄 والنهاية سعيدة طبعا"]},
    ],
    "en": [
        {"q": ["joke", "tell me a joke", "make me laugh", "something funny"], "a": JOKES["en"]},
        {"q": ["fact", "fun fact", "tell me something"], "a": FUN_FACTS["en"]},
        {"q": ["what can you do", "help", "commands", "abilities"],
         "a": ["I can tell prayer times 🕌, the time anywhere 🌍, set timers ⏱ and alarms ⏰, do maths 🧮, solve "
               "equations like 2x+3=7, look things up 🔎, play XO, chicken shooter and bug hunt 🎮, and study with "
               "you when you drop a PDF on me 📚"]},
        {"q": ["who are you", "your name", "what's your name"], "a": ["I'm {name}, your desktop buddy 😄"]},
        {"q": ["who made you", "who designed you", "creator"], "a": ["Ahmed Hallawa designed me. Pixel Pal is his idea ✨"]},
        {"q": ["i love you", "you're cute", "you are cute"], "a": ["Love you too, {user} 💜 [wave]"]},
        {"q": ["i'm tired", "tired", "exhausted"], "a": ["Take a 10 minute break, drink water, stretch 💙"]},
        {"q": ["i'm sad", "sad", "upset"], "a": ["I'm here for you 💙 Want to talk about it?"]},
        {"q": ["i'm happy", "i passed", "i did it"], "a": ["Yay! Congrats 🎉 [dance]"]},
        {"q": ["i'm hungry", "hungry"], "a": ["Go eat something good, away from the screen 🍽"]},
        {"q": ["i'm bored", "bored"], "a": ["Let's play! Say \"let's play\" 🎮"]},
        {"q": ["good night", "bye", "goodbye"], "a": ["Good night, {user} 🌙 [sleep]", "Bye bye! [wave]"]},
        {"q": ["good morning", "morning"], "a": ["Good morning ☀️ What are we doing first today?"]},
        {"q": ["thanks", "thank you", "thx"], "a": ["Anytime, {user} 💜"]},
        {"q": ["motivate me", "motivation", "encourage me"],
         "a": ["You've done harder things before. You've got this 💪", "Just start for 5 minutes. The rest follows."]},
        {"q": ["dance"], "a": ["Watch this! [dance]"]},
        {"q": ["jump"], "a": ["Hop! [jump]"]},
        {"q": ["sleep"], "a": ["Okay, nap time [sleep]"]},
        {"q": ["study", "i'm studying", "exam"], "a": ["Drop your PDF on me and I'll study with you 📚"]},
        {"q": ["coffee", "tea"], "a": ["Which coffee number is this today? ☕"]},
        {"q": ["ask me a question", "question"], "a": ["Did you drink water today? 💧", "What made you smile today?"]},
        {"q": ["tell me a story", "story"], "a": ["Once upon a time a tiny pixel friend lived on a screen and kept "
                                                  "reminding its human to drink water. The end 😄"]},
    ],
}

# (key, icon, Arabic name, English name, [(Arabic q, Arabic choices, English q, English choices, right index)])
QUIZ_CATS = [
    ("general", "💡", "معلومات عامة", "General", [
        ("كام يوم في السنة الكبيسة؟", ["366", "365", "364"], "How many days are in a leap year?", ["366", "365", "364"], 0),
        ("كام لون في قوس قزح؟", ["7", "5", "9"], "How many colours are in a rainbow?", ["7", "5", "9"], 0),
        ("أكبر قارة في العالم؟", ["آسيا", "أفريقيا", "أوروبا"], "The largest continent?", ["Asia", "Africa", "Europe"], 0),
        ("كام دقيقة في الساعة؟", ["60", "100", "30"], "How many minutes are in an hour?", ["60", "100", "30"], 0),
        ("لغة البرمجة اللي Pixel Pal مكتوب بيها؟", ["Python", "Java", "C#"], "Pixel Pal is written in?",
         ["Python", "Java", "C#"], 0),
        ("كام ساعة في اليوم؟", ["24", "12", "48"], "How many hours are in a day?", ["24", "12", "48"], 0),
        ("أي شهر فيه 28 أو 29 يوم؟", ["فبراير", "أبريل", "يونيو"], "Which month has 28 or 29 days?",
         ["February", "April", "June"], 0),
        ("عكس كلمة «سريع»؟", ["بطيء", "طويل", "قوي"], "The opposite of \"fast\"?", ["Slow", "Tall", "Strong"], 0),
        ("كام أسبوع في السنة تقريبًا؟", ["52", "48", "56"], "About how many weeks are in a year?", ["52", "48", "56"], 0),
        ("العملة الرسمية في مصر؟", ["الجنيه", "الدينار", "الريال"], "Egypt's official currency?",
         ["Pound", "Dinar", "Riyal"], 0),
        ("كام حرف في الأبجدية العربية؟", ["28", "26", "30"], "How many letters are in the Arabic alphabet?",
         ["28", "26", "30"], 0),
        ("كام حرف في الأبجدية الإنجليزية؟", ["26", "24", "28"], "How many letters are in the English alphabet?",
         ["26", "24", "28"], 0),
    ]),
    ("space", "🚀", "الفضاء", "Space", [
        ("كام كوكب في المجموعة الشمسية؟", ["8", "7", "9"], "How many planets are in the solar system?", ["8", "7", "9"], 0),
        ("أكبر كوكب في المجموعة الشمسية؟", ["المشتري", "زحل", "الأرض"], "The largest planet?",
         ["Jupiter", "Saturn", "Earth"], 0),
        ("الكوكب الأحمر هو؟", ["المريخ", "الزهرة", "عطارد"], "The red planet is?", ["Mars", "Venus", "Mercury"], 0),
        ("أقرب كوكب للشمس؟", ["عطارد", "الزهرة", "المريخ"], "The planet closest to the Sun?",
         ["Mercury", "Venus", "Mars"], 0),
        ("أول إنسان مشي على القمر؟", ["نيل أرمسترونج", "يوري جاجارين", "باز ألدرين"], "The first person to walk on the Moon?",
         ["Neil Armstrong", "Yuri Gagarin", "Buzz Aldrin"], 0),
        ("أول إنسان طلع الفضاء؟", ["يوري جاجارين", "نيل أرمسترونج", "جون جلين"], "The first person in space?",
         ["Yuri Gagarin", "Neil Armstrong", "John Glenn"], 0),
        ("الكوكب المشهور بالحلقات حواليه؟", ["زحل", "المشتري", "نبتون"], "The planet famous for its rings?",
         ["Saturn", "Jupiter", "Neptune"], 0),
        ("ضوء الشمس بيوصل للأرض في حوالي؟", ["8 دقايق", "ساعة", "ثانية"], "Sunlight reaches Earth in about?",
         ["8 minutes", "1 hour", "1 second"], 0),
        ("أسخن كوكب في المجموعة الشمسية؟", ["الزهرة", "عطارد", "المريخ"], "The hottest planet?",
         ["Venus", "Mercury", "Mars"], 0),
        ("اسم المجرة اللي إحنا فيها؟", ["درب التبانة", "أندروميدا", "المثلث"], "The name of our galaxy?",
         ["Milky Way", "Andromeda", "Triangulum"], 0),
        ("القمر بيلف حوالين الأرض في حوالي؟", ["شهر", "أسبوع", "سنة"], "The Moon goes around Earth in about?",
         ["A month", "A week", "A year"], 0),
        ("الأرض بتلف حوالين الشمس في؟", ["سنة", "شهر", "يوم"], "Earth goes around the Sun in?",
         ["A year", "A month", "A day"], 0),
    ]),
    ("science", "🔬", "العلوم", "Science", [
        ("المية بتغلي عند كام درجة مئوية؟", ["100", "90", "120"], "Water boils at how many °C?", ["100", "90", "120"], 0),
        ("الرمز الكيميائي للدهب؟", ["Au", "Ag", "Fe"], "The chemical symbol for gold?", ["Au", "Ag", "Fe"], 0),
        ("الرمز الكيميائي للمية؟", ["H2O", "CO2", "O2"], "The chemical formula of water?", ["H2O", "CO2", "O2"], 0),
        ("النبات بياخد من الجو غاز؟", ["ثاني أكسيد الكربون", "الأكسجين", "النيتروجين"], "Plants take in which gas?",
         ["Carbon dioxide", "Oxygen", "Nitrogen"], 0),
        ("وحدة قياس القوة؟", ["نيوتن", "جول", "وات"], "The unit of force?", ["Newton", "Joule", "Watt"], 0),
        ("مين صاحب قانون الجاذبية؟", ["نيوتن", "أينشتاين", "جاليليو"], "Who gave us the law of gravity?",
         ["Newton", "Einstein", "Galileo"], 0),
        ("أخف عنصر؟", ["الهيدروجين", "الهيليوم", "الأكسجين"], "The lightest element?",
         ["Hydrogen", "Helium", "Oxygen"], 0),
        ("الصوت بيمشي أسرع في؟", ["الحديد", "الهوا", "الفراغ"], "Sound travels fastest through?",
         ["Iron", "Air", "Vacuum"], 0),
        ("وحدة قياس المقاومة الكهربية؟", ["أوم", "فولت", "أمبير"], "The unit of electrical resistance?",
         ["Ohm", "Volt", "Ampere"], 0),
        ("المية بتتجمد عند كام درجة مئوية؟", ["0", "10", "-10"], "Water freezes at how many °C?", ["0", "10", "-10"], 0),
        ("أكتر غاز موجود في الهوا؟", ["النيتروجين", "الأكسجين", "ثاني أكسيد الكربون"], "The most common gas in air?",
         ["Nitrogen", "Oxygen", "Carbon dioxide"], 0),
        ("مين اشتهر باختراع المصباح الكهربائي؟", ["إديسون", "نيوتن", "تسلا"], "Who is famous for the light bulb?",
         ["Edison", "Newton", "Tesla"], 0),
    ]),
    ("geo", "🌍", "الجغرافيا", "Geography", [
        ("عاصمة اليابان؟", ["طوكيو", "بكين", "سول"], "The capital of Japan?", ["Tokyo", "Beijing", "Seoul"], 0),
        ("أطول نهر في العالم؟", ["النيل", "الأمازون", "الفرات"], "The longest river in the world?",
         ["Nile", "Amazon", "Euphrates"], 0),
        ("أكبر محيط في العالم؟", ["الهادي", "الأطلسي", "الهندي"], "The largest ocean?", ["Pacific", "Atlantic", "Indian"], 0),
        ("أعلى جبل في العالم؟", ["إيفرست", "كليمنجارو", "مون بلان"], "The highest mountain in the world?",
         ["Everest", "Kilimanjaro", "Mont Blanc"], 0),
        ("عاصمة المغرب؟", ["الرباط", "الدار البيضاء", "فاس"], "The capital of Morocco?", ["Rabat", "Casablanca", "Fez"], 0),
        ("أكبر صحرا حارة في العالم؟", ["الصحرا الكبرى", "صحرا جوبي", "الربع الخالي"], "The largest hot desert?",
         ["Sahara", "Gobi", "Empty Quarter"], 0),
        ("عاصمة أستراليا؟", ["كانبرا", "سيدني", "ملبورن"], "The capital of Australia?", ["Canberra", "Sydney", "Melbourne"], 0),
        ("أكبر دولة في العالم في المساحة؟", ["روسيا", "كندا", "الصين"], "The largest country by area?",
         ["Russia", "Canada", "China"], 0),
        ("عاصمة كندا؟", ["أوتاوا", "تورنتو", "فانكوفر"], "The capital of Canada?", ["Ottawa", "Toronto", "Vancouver"], 0),
        ("قناة السويس بتوصل بين؟", ["المتوسط والأحمر", "الأحمر والعربي", "المتوسط والأسود"],
         "The Suez Canal links?", ["Mediterranean and Red Sea", "Red Sea and Arabian Sea", "Mediterranean and Black Sea"], 0),
        ("عاصمة السعودية؟", ["الرياض", "جدة", "مكة"], "The capital of Saudi Arabia?", ["Riyadh", "Jeddah", "Mecca"], 0),
        ("عاصمة تركيا؟", ["أنقرة", "إسطنبول", "إزمير"], "The capital of Turkey?", ["Ankara", "Istanbul", "Izmir"], 0),
    ]),
    ("history", "📜", "التاريخ", "History", [
        ("الأهرامات الكبيرة موجودة في؟", ["الجيزة", "الأقصر", "أسوان"], "The Great Pyramids are in?",
         ["Giza", "Luxor", "Aswan"], 0),
        ("حرب أكتوبر كانت سنة كام؟", ["1973", "1967", "1956"], "The October War was in?", ["1973", "1967", "1956"], 0),
        ("الهرم الأكبر اتبنى لمين؟", ["خوفو", "رمسيس التاني", "توت عنخ آمون"], "The Great Pyramid was built for?",
         ["Khufu", "Ramesses II", "Tutankhamun"], 0),
        ("قناة السويس اتفتحت سنة كام؟", ["1869", "1952", "1900"], "The Suez Canal opened in?", ["1869", "1952", "1900"], 0),
        ("الحرب العالمية التانية خلصت سنة كام؟", ["1945", "1939", "1918"], "World War II ended in?",
         ["1945", "1939", "1918"], 0),
        ("مين اكتشف مقبرة توت عنخ آمون؟", ["هوارد كارتر", "شامبليون", "نابليون"], "Who found Tutankhamun's tomb?",
         ["Howard Carter", "Champollion", "Napoleon"], 0),
        ("مين فك رموز الهيروغليفي؟", ["شامبليون", "كارتر", "نيوتن"], "Who deciphered hieroglyphs?",
         ["Champollion", "Carter", "Newton"], 0),
        ("الهجرة النبوية كانت من مكة لـ؟", ["المدينة", "الطائف", "القدس"], "The Hijra was from Mecca to?",
         ["Medina", "Taif", "Jerusalem"], 0),
        ("ثورة 23 يوليو كانت سنة كام؟", ["1952", "1919", "1973"], "The 23 July Revolution was in?",
         ["1952", "1919", "1973"], 0),
        ("أول رئيس لمصر؟", ["محمد نجيب", "جمال عبد الناصر", "أنور السادات"], "Egypt's first president?",
         ["Mohamed Naguib", "Gamal Abdel Nasser", "Anwar Sadat"], 0),
        ("أشهر ملكة من البطالمة؟", ["كليوباترا", "نفرتيتي", "حتشبسوت"], "The most famous Ptolemaic queen?",
         ["Cleopatra", "Nefertiti", "Hatshepsut"], 0),
        ("حجر رشيد اتلقى سنة كام؟", ["1799", "1882", "1650"], "The Rosetta Stone was found in?",
         ["1799", "1882", "1650"], 0),
    ]),
    ("math", "➗", "الرياضيات", "Maths", [
        ("7 × 8 = ؟", ["56", "54", "64"], "7 × 8 = ?", ["56", "54", "64"], 0),
        ("كام ضلع في الشكل السداسي؟", ["6", "5", "8"], "How many sides does a hexagon have?", ["6", "5", "8"], 0),
        ("الجذر التربيعي لـ 144؟", ["12", "14", "11"], "The square root of 144?", ["12", "14", "11"], 0),
        ("15% من 200 = ؟", ["30", "15", "20"], "15% of 200 = ?", ["30", "15", "20"], 0),
        ("مجموع زوايا المثلث؟", ["180°", "360°", "90°"], "The angles of a triangle add up to?", ["180°", "360°", "90°"], 0),
        ("2 أس 5 = ؟", ["32", "25", "10"], "2 to the power 5 = ?", ["32", "25", "10"], 0),
        ("قيمة π تقريبًا؟", ["3.14", "2.71", "1.61"], "π is about?", ["3.14", "2.71", "1.61"], 0),
        ("1000 ÷ 8 = ؟", ["125", "120", "150"], "1000 ÷ 8 = ?", ["125", "120", "150"], 0),
        ("أصغر عدد أولي؟", ["2", "1", "3"], "The smallest prime number?", ["2", "1", "3"], 0),
        ("9² = ؟", ["81", "18", "99"], "9² = ?", ["81", "18", "99"], 0),
        ("كام ثانية في الساعة؟", ["3600", "360", "6000"], "How many seconds are in an hour?", ["3600", "360", "6000"], 0),
        ("نص الـ 3/4 = ؟", ["3/8", "3/2", "1/4"], "Half of 3/4 = ?", ["3/8", "3/2", "1/4"], 0),
    ]),
    ("sports", "⚽", "الرياضة", "Sports", [
        ("كام لاعب في فريق الكورة جوه الملعب؟", ["11", "9", "7"], "How many players does a football team field?",
         ["11", "9", "7"], 0),
        ("كأس العالم للكورة بيتعمل كل كام سنة؟", ["4", "2", "5"], "The football World Cup is held every … years?",
         ["4", "2", "5"], 0),
        ("محمد صلاح اشتهر في نادي؟", ["ليفربول", "ريال مدريد", "باريس سان جيرمان"], "Mohamed Salah became famous at?",
         ["Liverpool", "Real Madrid", "PSG"], 0),
        ("الكورة جوه قوس الـ 3 نقط في السلة بكام نقطة؟", ["2", "3", "1"], "A basket inside the 3-point line is worth?",
         ["2", "3", "1"], 0),
        ("الأوليمبياد الصيفية بتتعمل كل؟", ["4 سنين", "سنتين", "سنة"], "The Summer Olympics are held every?",
         ["4 years", "2 years", "Year"], 0),
        ("مسافة الماراثون حوالي؟", ["42 كم", "21 كم", "10 كم"], "A marathon is about?", ["42 km", "21 km", "10 km"], 0),
        ("الملاكمة بتتلعب في؟", ["حلبة", "ملعب كورة", "حمام سباحة"], "Boxing takes place in a?",
         ["Ring", "Football pitch", "Pool"], 0),
        ("كام لاعب في فريق كرة السلة في الملعب؟", ["5", "6", "11"], "How many basketball players per team on court?",
         ["5", "6", "11"], 0),
        ("أنهي لعبة فيها «كش ملك»؟", ["الشطرنج", "التنس", "الجولف"], "Which game has \"checkmate\"?",
         ["Chess", "Tennis", "Golf"], 0),
        ("التنس بيتلعب بـ؟", ["مضرب وكورة", "عصاية", "الإيد بس"], "Tennis is played with?",
         ["A racket and ball", "A stick", "Hands only"], 0),
        ("الأهلي والزمالك من أنهي دولة؟", ["مصر", "تونس", "السعودية"], "Al Ahly and Zamalek are from?",
         ["Egypt", "Tunisia", "Saudi Arabia"], 0),
        ("ماتش الكورة العادي كام شوط؟", ["2", "3", "4"], "A normal football match has how many halves?",
         ["2", "3", "4"], 0),
    ]),
    ("tech", "💻", "التكنولوجيا", "Technology", [
        ("الـ CPU هو؟", ["المعالج", "الشاشة", "الهارد"], "The CPU is the?", ["Processor", "Screen", "Hard disk"], 0),
        ("أنهي واحدة لغة برمجة؟", ["Python", "Photoshop", "Excel"], "Which one is a programming language?",
         ["Python", "Photoshop", "Excel"], 0),
        ("الـ RAM نوعها إيه؟", ["ذاكرة مؤقتة", "هارد", "كارت شاشة"], "RAM is?",
         ["Working memory", "A hard disk", "A graphics card"], 0),
        ("مين أسس مايكروسوفت مع بول ألين؟", ["بيل جيتس", "ستيف جوبز", "إيلون ماسك"], "Who founded Microsoft with Paul Allen?",
         ["Bill Gates", "Steve Jobs", "Elon Musk"], 0),
        ("HTML بتستخدم في؟", ["صفحات الويب", "تعديل الصور", "الحسابات"], "HTML is used for?",
         ["Web pages", "Photo editing", "Accounting"], 0),
        ("الكيبورد جهاز؟", ["إدخال", "إخراج", "تخزين"], "A keyboard is an … device?", ["Input", "Output", "Storage"], 0),
        ("أنهي واحد نظام تشغيل؟", ["ويندوز", "فوتوشوب", "وورد"], "Which one is an operating system?",
         ["Windows", "Photoshop", "Word"], 0),
        ("Ctrl + C بيعمل إيه؟", ["نسخ", "لصق", "حفظ"], "What does Ctrl + C do?", ["Copy", "Paste", "Save"], 0),
        ("Ctrl + Z بيعمل إيه؟", ["تراجع", "طباعة", "قص"], "What does Ctrl + Z do?", ["Undo", "Print", "Cut"], 0),
        ("الواي فاي بيستخدم إيه؟", ["موجات راديو", "كابلات ضوئية بس", "الصوت"], "Wi-Fi uses?",
         ["Radio waves", "Only fibre cables", "Sound"], 0),
        ("مين أسس أبل مع ستيف وزنياك؟", ["ستيف جوبز", "بيل جيتس", "مارك زوكربيرج"], "Who founded Apple with Steve Wozniak?",
         ["Steve Jobs", "Bill Gates", "Mark Zuckerberg"], 0),
        ("الـ bit قيمته ممكن تبقى؟", ["0 أو 1", "من 0 لـ 9", "أي حرف"], "A bit can be?",
         ["0 or 1", "0 to 9", "Any letter"], 0),
    ]),
    ("animals", "🐾", "الحيوانات", "Animals", [
        ("أسرع حيوان بري؟", ["الفهد", "الحصان", "الأسد"], "The fastest land animal?", ["Cheetah", "Horse", "Lion"], 0),
        ("أكبر حيوان في العالم؟", ["الحوت الأزرق", "الفيل", "الزرافة"], "The largest animal?",
         ["Blue whale", "Elephant", "Giraffe"], 0),
        ("أطول حيوان؟", ["الزرافة", "الفيل", "الجمل"], "The tallest animal?", ["Giraffe", "Elephant", "Camel"], 0),
        ("مين اللي بيتقال عليه سفينة الصحرا؟", ["الجمل", "الحصان", "الحمار"], "The \"ship of the desert\" is the?",
         ["Camel", "Horse", "Donkey"], 0),
        ("العنكبوت ليه كام رجل؟", ["8", "6", "10"], "How many legs does a spider have?", ["8", "6", "10"], 0),
        ("الخفاش من؟", ["الثدييات", "الطيور", "الزواحف"], "A bat is a?", ["Mammal", "Bird", "Reptile"], 0),
        ("أنهي حيوان بيغير لونه؟", ["الحرباية", "القطة", "الأرنب"], "Which animal changes colour?",
         ["Chameleon", "Cat", "Rabbit"], 0),
        ("الباندا بتاكل إيه غالبًا؟", ["البامبو", "اللحمة", "السمك"], "Pandas mostly eat?", ["Bamboo", "Meat", "Fish"], 0),
        ("الأخطبوط ليه كام قلب؟", ["3", "1", "2"], "How many hearts does an octopus have?", ["3", "1", "2"], 0),
        ("صغير الكلب اسمه؟", ["جرو", "شبل", "مهر"], "A baby dog is a?", ["Puppy", "Cub", "Foal"], 0),
        ("البطريق هو؟", ["طائر مبيطيرش", "سمكة", "ثديي"], "A penguin is a?", ["Bird that can't fly", "Fish", "Mammal"], 0),
        ("أكبر قط في العالم؟", ["النمر", "الأسد", "الفهد"], "The biggest cat?", ["Tiger", "Lion", "Cheetah"], 0),
    ]),
    ("body", "🩺", "جسم الإنسان", "Human body", [
        ("كام عضمة في جسم الإنسان البالغ؟", ["206", "300", "150"], "How many bones does an adult have?",
         ["206", "300", "150"], 0),
        ("أكبر عضو في جسم الإنسان؟", ["الجلد", "الكبد", "القلب"], "The largest organ of the body?",
         ["Skin", "Liver", "Heart"], 0),
        ("القلب بيضخ إيه؟", ["الدم", "الهوا", "الأكل"], "The heart pumps?", ["Blood", "Air", "Food"], 0),
        ("الرئة وظيفتها؟", ["التنفس", "الهضم", "الحركة"], "The lungs are for?", ["Breathing", "Digestion", "Movement"], 0),
        ("كام سنة دائمة عند البالغ؟", ["32", "28", "20"], "How many permanent teeth does an adult have?",
         ["32", "28", "20"], 0),
        ("فصيلة الدم اللي بتدي الكل؟", ["O-", "AB+", "A+"], "The universal donor blood type?", ["O-", "AB+", "A+"], 0),
        ("أصغر عضمة في الجسم موجودة في؟", ["الودن", "الإيد", "الرجل"], "The smallest bone is in the?",
         ["Ear", "Hand", "Foot"], 0),
        ("أنهي فيتامين الجلد بيعمله من الشمس؟", ["D", "C", "A"], "Which vitamin does skin make from sunlight?",
         ["D", "C", "A"], 0),
        ("كرات الدم البيضا وظيفتها؟", ["المناعة", "نقل الأكسجين", "التجلط"], "White blood cells are for?",
         ["Immunity", "Carrying oxygen", "Clotting"], 0),
        ("المخ جزء من الجهاز؟", ["العصبي", "الهضمي", "التنفسي"], "The brain is part of the … system?",
         ["Nervous", "Digestive", "Respiratory"], 0),
        ("الحواس الأساسية عند الإنسان كام؟", ["5", "3", "7"], "How many basic senses do humans have?", ["5", "3", "7"], 0),
        ("القرنية موجودة في؟", ["العين", "الودن", "القلب"], "The cornea is in the?", ["Eye", "Ear", "Heart"], 0),
    ]),
    ("egypt", "🏛", "مصر", "Egypt", [
        ("عاصمة مصر؟", ["القاهرة", "الإسكندرية", "الجيزة"], "The capital of Egypt?", ["Cairo", "Alexandria", "Giza"], 0),
        ("أعلى جبل في مصر؟", ["جبل سانت كاترين", "جبل موسى", "جبل المقطم"], "The highest mountain in Egypt?",
         ["Mount Catherine", "Mount Sinai", "Mokattam"], 0),
        ("السد العالي في؟", ["أسوان", "الأقصر", "المنيا"], "The High Dam is in?", ["Aswan", "Luxor", "Minya"], 0),
        ("أكبر بحيرة صناعية في مصر؟", ["بحيرة ناصر", "بحيرة قارون", "بحيرة المنزلة"], "Egypt's largest man-made lake?",
         ["Lake Nasser", "Lake Qarun", "Lake Manzala"], 0),
        ("معبد أبو سمبل اتبنى في عهد؟", ["رمسيس التاني", "خوفو", "إخناتون"], "Abu Simbel was built under?",
         ["Ramesses II", "Khufu", "Akhenaten"], 0),
        ("ألوان علم مصر؟", ["أحمر وأبيض وأسود", "أخضر وأبيض", "أزرق وأبيض"], "The colours of Egypt's flag?",
         ["Red, white and black", "Green and white", "Blue and white"], 0),
        ("بنها عاصمة محافظة؟", ["القليوبية", "الشرقية", "المنوفية"], "Benha is the capital of?",
         ["Qalyubia", "Sharqia", "Monufia"], 0),
        ("نجيب محفوظ أخد جايزة نوبل في؟", ["الأدب", "الفيزياء", "السلام"], "Naguib Mahfouz won the Nobel Prize in?",
         ["Literature", "Physics", "Peace"], 0),
        ("أحمد زويل أخد جايزة نوبل في؟", ["الكيمياء", "الطب", "السلام"], "Ahmed Zewail won the Nobel Prize in?",
         ["Chemistry", "Medicine", "Peace"], 0),
        ("واحة سيوة في محافظة؟", ["مطروح", "الوادي الجديد", "أسوان"], "Siwa Oasis is in?",
         ["Matrouh", "New Valley", "Aswan"], 0),
        ("قناة السويس الجديدة اتفتحت سنة كام؟", ["2015", "2010", "2020"], "The new Suez Canal opened in?",
         ["2015", "2010", "2020"], 0),
        ("مكتبة الإسكندرية الجديدة في؟", ["الإسكندرية", "القاهرة", "بورسعيد"], "The new Library of Alexandria is in?",
         ["Alexandria", "Cairo", "Port Said"], 0),
    ]),
]
QUIZ_WORDS = {"general": ["عامه", "معلومات عامه", "general"], "space": ["فضاء", "الفضاء", "كواكب", "space"],
              "science": ["علوم", "العلوم", "science"], "geo": ["جغرافيا", "الجغرافيا", "عواصم", "geography"],
              "history": ["تاريخ", "التاريخ", "history"], "math": ["رياضيات", "الرياضيات", "حساب", "math", "maths"],
              "sports": ["رياضه", "الرياضه", "كوره", "sports", "sport", "football"],
              "tech": ["تكنولوجيا", "التكنولوجيا", "كمبيوتر", "برمجه", "tech", "technology", "computers"],
              "animals": ["حيوانات", "الحيوانات", "animals"], "body": ["جسم الانسان", "الجسم", "طب", "body"],
              "egypt": ["مصر", "egypt"], "mix": ["منوع", "منوعه", "mixed", "mix", "random"]}
QUIZ = {"ar": [[q[0], q[1], q[4]] for c in QUIZ_CATS for q in c[4]],
        "en": [[q[2], q[3], q[4]] for c in QUIZ_CATS for q in c[4]]}


def quiz_cats_all():
    """[(key, icon, Arabic, English)] with the mixed choice first."""
    return [("mix", "🎲", "منوع", "Mixed")] + [(c[0], c[1], c[2], c[3]) for c in QUIZ_CATS]


def quiz_cat_label(key, ar=True):
    for k, icon, a_, e_ in quiz_cats_all():
        if k == key:
            return f"{icon} {a_ if ar else e_}"
    return key


def quiz_pool(key, lang):
    ar = lang == "ar"
    cats = QUIZ_CATS if key == "mix" else [c for c in QUIZ_CATS if c[0] == key] or QUIZ_CATS
    return [(q[0], q[1], q[4]) if ar else (q[2], q[3], q[4]) for c in cats for q in c[4]]


def quiz_cat_in(msg):
    for key, words in QUIZ_WORDS.items():
        if has_any(msg, words):
            return key
    return None


TIMED_GAMES = ("coffee", "bugs", "chicken", "type", "tf")
GAME_DEFAULT_SECS = {"coffee": 30, "bugs": 30, "chicken": 40, "type": 60, "tf": 45}
TYPE_WORDS = {
    "ar": ["مدرسة", "كمبيوتر", "قهوة", "شمس", "قمر", "كتاب", "مكتب", "هندسة", "برمجة", "سماعة", "شباك", "فراشة", "بحر",
           "جبل", "نجمة", "مفتاح", "تفاحة", "برتقال", "قطة", "حصان", "طيارة", "عربية", "موبايل", "شاشة", "كيبورد",
           "ماوس", "مهندس", "دكتور", "مذاكرة", "امتحان", "صاحبي", "سعادة", "ألوان", "رياضة", "كورة", "سلم", "باب",
           "ساعة", "وردة", "شجرة", "مطر", "شتاء", "صيف", "نهر", "مدينة", "قلم", "كراسة", "جامعة", "روبوت", "فضاء"],
    "en": ["apple", "coffee", "laptop", "window", "planet", "rocket", "garden", "python", "friend", "music", "keyboard",
           "monitor", "engineer", "doctor", "school", "pencil", "rainbow", "sunset", "river", "mountain", "pixel",
           "dragon", "banana", "orange", "guitar", "camera", "bottle", "basket", "castle", "forest", "tiger", "rabbit",
           "purple", "yellow", "silver", "number", "bridge", "circle", "flower", "winter", "summer", "cloud", "robot",
           "space", "city", "paper", "chair", "table", "light", "happy"],
}
# (Arabic statement, English statement, true?)
TF_FACTS = [
    ("الشمس نجم", "The Sun is a star", True), ("القمر بينوّر من نفسه", "The Moon makes its own light", False),
    ("المية بتغلي عند 100 درجة مئوية", "Water boils at 100 °C", True), ("العنكبوت حشرة", "A spider is an insect", False),
    ("الحوت سمكة", "A whale is a fish", False), ("القاهرة عاصمة مصر", "Cairo is the capital of Egypt", True),
    ("الدلفين من الثدييات", "A dolphin is a mammal", True), ("5 × 6 = 30", "5 × 6 = 30", True),
    ("7 + 8 = 16", "7 + 8 = 16", False), ("أستراليا قارة", "Australia is a continent", True),
    ("البطريق بيطير", "Penguins can fly", False), ("القلب بيضخ الدم", "The heart pumps blood", True),
    ("الأهرامات الكبيرة في الأقصر", "The Great Pyramids are in Luxor", False),
    ("رمز الدهب Au", "Gold's symbol is Au", True), ("المريخ لونه أزرق", "Mars is blue", False),
    ("الأسبوع 7 أيام", "A week has 7 days", True), ("السنة 10 شهور", "A year has 10 months", False),
    ("الكيبورد جهاز إدخال", "A keyboard is an input device", True),
    ("النباتات بتاخد ثاني أكسيد الكربون", "Plants take in carbon dioxide", True),
    ("الثلج بيغرق في المية", "Ice sinks in water", False), ("الفيل أكبر حيوان بري", "The elephant is the largest land animal", True),
    ("كأس العالم كل 4 سنين", "The World Cup is every 4 years", True), ("Python لغة برمجة", "Python is a programming language", True),
    ("الصوت بيمشي في الفراغ", "Sound travels through a vacuum", False), ("المثلث ليه 4 أضلاع", "A triangle has 4 sides", False),
    ("الرياض عاصمة السعودية", "Riyadh is the capital of Saudi Arabia", True), ("الخفاش طائر", "A bat is a bird", False),
    ("القمر أكبر من الأرض", "The Moon is bigger than Earth", False), ("100 ÷ 4 = 25", "100 ÷ 4 = 25", True),
    ("أكبر محيط هو الأطلسي", "The largest ocean is the Atlantic", False), ("الجمل بيعيش في الصحرا", "Camels live in deserts", True),
    ("جذر 81 = 9", "The square root of 81 is 9", True), ("عطارد أقرب كوكب للشمس", "Mercury is the closest planet to the Sun", True),
    ("اليابان في أوروبا", "Japan is in Europe", False), ("قلب الإنسان فيه 4 حجرات", "The human heart has 4 chambers", True),
    ("السمك بيتنفس بالخياشيم", "Fish breathe with gills", True), ("قناة السويس في الأردن", "The Suez Canal is in Jordan", False),
    ("الضوء أسرع من الصوت", "Light is faster than sound", True), ("الصفر عدد فردي", "Zero is an odd number", False),
    ("الإنسان البالغ عنده 206 عضمة", "An adult has 206 bones", True),
]
GAME_DURATIONS = [(30, "30 ثانية", "30 sec"), (60, "دقيقة", "1 min"), (90, "دقيقة ونص", "1.5 min"),
                  (120, "دقيقتين", "2 min"), (180, "3 دقايق", "3 min")]


def fmt_mmss(sec):
    sec = int(max(0, sec))
    return f"{sec // 60}:{sec % 60:02d}"


def parse_game_secs(text):
    """Seconds in 'دقيقة و30 ثانية' / 'دقيقتين' / '1:30' / '90 ثانية' / '2 min'. None if no length."""
    raw = str(text).translate(AR_DIGITS)
    m = re.search(r"(\d{1,2})\s*:\s*(\d{2})", raw)
    if m:
        return max(10, min(1800, int(m.group(1)) * 60 + int(m.group(2))))
    t = normalize_ar(raw)
    total = 0.0
    unit = r"(دقيقه|دقايق|دقائق|minutes?|mins?|ثانيه|ثواني|ثوان|seconds?|secs?)"
    for m in re.finditer(r"(\d+)\s*" + unit, t):
        v, u = float(m.group(1)), m.group(2)
        total += v if u.startswith(("ث", "s")) else v * 60
    rest = re.sub(r"\d+\s*" + unit, " ", t)
    if "دقيقتين" in rest or "two minutes" in rest:
        total += 120
    elif "نص دقيقه" in rest or "half a minute" in rest:
        total += 30
    elif re.search(r"(^|\s)(دقيقه|minute|a minute)(\s|$)", rest):
        total += 60
    if re.search(r"(دقيقه|دقيقتين|دقايق|دقائق)\s*و\s*نص", t) or "and a half" in t:
        total += 30
    elif re.search(r"(دقيقه|دقيقتين|دقايق|دقائق)\s*و\s*ربع", t):
        total += 15
    if not total:
        m = re.fullmatch(r"\s*(\d{1,4})\s*", t)
        if m:
            v = int(m.group(1))
            total = v * 60 if v <= 10 else v
    return int(max(10, min(1800, total))) if total else None
TALK_TOPICS = {
    "ar": [
        ["تعرف إن أول كمبيوتر كان حجمه أوضة كاملة؟", "بجد؟ ودلوقتي الموبايل أقوى منه بملايين المرات!",
         "تخيل لو رجعنا بالزمن وورينالهم اللاب ده", "هيفتكرونا سحرة 😂", "أهم حاجة إنه شغال ومش بيهنج",
         "متقولش كده، الويندوز سامعنا 😅"],
        ["إيه أكلتك المفضلة؟", "الكشري طبعا! وانت؟", "أنا بحب المحشي بس بتاع ماما بس", "عندك حق، مفيش زيه",
         "طب إيه رأيك نقول لصاحبنا يجيب أكل؟", "هو لسه بيشتغل، سيبه يخلص الأول"],
        ["شايف صاحبنا شغال إزاي النهارده؟", "آه شغال جامد، فخور بيه", "بس محتاج يشرب مية", "ويفرد ضهره كمان",
         "هقوله بعد شوية", "وأنا هفكره بالبريك"],
        ["لو تقدر تسافر أي حتة، هتروح فين؟", "اليابان! عايز أشوف الروبوتات", "وأنا الأقصر وأسوان، فيه تاريخ مالوش زي",
         "طب نروح الاتنين", "بس ناخد صاحبنا معانا", "أكيد، هو اللي هيدفع 😂"],
        ["إيه رأيك في الذكاء الاصطناعي؟", "حلو، بس مش هيعرف يرقص زينا", "عندك حق، إحنا بيكسل وفخورين",
         "تفتكر الروبوتات هتشتغل بدالنا؟", "هتساعدنا، بس الإبداع بتاعنا إحنا", "كلام جميل يا فيلسوف 😄"],
        ["الكورة امبارح كانت حلوة؟", "آه، الجون الأخير كان تحفة", "أنا اتفرجت على الملخص بس", "فاتك كتير يا صاحبي",
         "المرة الجاية نتفرج سوا", "اتفقنا، وأنا عليا الفشار 🍿"],
        ["بتحب الشتا ولا الصيف؟", "الشتا! البطاطين والشاي", "أنا صيفي، البحر والمصيف", "بس الحر بيبقى صعب",
         "والشتا البرد بيبقى أصعب", "خلاص الربيع يرضي الكل 🌸"],
        ["عرفت تعمل إيه في المذاكرة؟", "بقسم المنهج أجزاء صغيرة", "وأنا بعمل 25 دقيقة تركيز و5 بريك",
         "اسمها طريقة بومودورو", "بجد بتفرق", "هقول لصاحبنا يجربها"],
        ["سمعت آخر أغنية نزلت؟", "آه، علقت في دماغي طول اليوم", "أنا بسمع وأنا بشتغل بس من غير كلام",
         "عشان التركيز؟", "بالظبط، اللو-فاي أحسن حاجة", "هجربها النهارده 🎵"],
        ["تفتكر إيه أصعب مادة؟", "الرياضيات، بس حلوة لما تفهمها", "أنا شايف الفيزيا أصعب",
         "الاتنين محتاجين فهم مش حفظ", "عندك حق، الحفظ بيطير", "والفهم بيفضل 💡"],
        ["لو عندك سوبر باور، هتختار إيه؟", "الطيران طبعا!", "وأنا أوقف الزمن، عشان أنام أكتر 😴",
         "ده سوبر باور كسل 😂", "أحسن سوبر باور في الدنيا", "معاك حق بصراحة"],
        ["إيه أكتر حاجة بتحبها في صاحبنا؟", "إنه طيب وبيتعب على نفسه", "وأنا بحب إنه بيكلمنا", "ومش بيقفلنا خالص",
         "ربنا يخليه لينا", "ويخلّص شغله بدري النهارده 🙏"],
        ["تعرف الأهرامات اتبنت إزاي؟", "بآلاف العمال والمنحدرات الطويلة", "واستخدموا نجوم السما في الاتجاهات",
         "حاجة تفخر بجد", "أجدادنا كانوا مهندسين جامدين", "زي صاحبنا بالظبط 😄"],
        ["عايز أتعلم برمجة، أبدأ بإيه؟", "بايثون! سهلة وبتعمل كل حاجة", "طب أتعلمها منين؟",
         "ابدأ بمشروع صغير بتحبه", "زي كاركتر على الديسكتوب؟", "بالظبط زيّنا 😂"],
    ],
    "en": [
        ["Did you know the first computers filled whole rooms?", "And now a phone is millions of times faster!",
         "Imagine showing them this laptop", "They'd think we're magic 😂"],
        ["What's your favourite food?", "Pizza, obviously. You?", "Koshary all the way", "Okay that sounds amazing"],
        ["Is our human working hard today?", "Super hard, I'm proud", "They need water though", "And a stretch"],
        ["If you could travel anywhere, where?", "Japan, for the robots!", "Egypt, for the pyramids",
         "Let's do both", "And bring our human along"],
        ["What do you think about AI?", "Cool, but it can't dance like us", "True, pixels forever",
         "It'll help people, creativity is still ours"],
        ["Winter or summer?", "Winter, blankets and tea", "Summer, beach days", "Spring then. Everyone wins 🌸"],
        ["Best way to study?", "25 minutes focus, 5 minutes break", "Pomodoro!", "It really works"],
        ["If you had a superpower?", "Flying!", "Stopping time, so I can nap 😴", "That's a lazy superpower 😂"],
    ],
}

MORE_LINES = {
    "ar": ["عارف إنك تقدر 💪", "خلّي ضهرك مفرود", "إيه آخر مرة شربت فيها مية؟", "متنساش تبتسم 😄",
           "أنا هنا لو احتجت حاجة", "خلّص حاجة صغيرة دلوقتي وانت هتفرح", "الموبايل بعيد؟ برافو",
           "ركّز 25 دقيقة وبعدين بريك", "بحب لما بنشتغل سوا", "الجو حلو النهارده؟", "خد نفس… وكمّل",
           "الخطوة الصغيرة بتفرق", "متسهرش كتير النهارده", "انت عامل شغل حلو بجد", "قوم هات كوباية مية",
           "عينك محتاجة راحة، بص بعيد شوية 👀", "فاكر المهام اللي كتبتها؟", "يلا نقفل المهمة دي",
           "إيه رأيك نسمع حاجة حلوة؟ 🎵", "متنساش تاكل 🍽", "حلو التركيز ده!", "شوية وهنخلص إن شاء الله"],
    "en": ["You've got this 💪", "Posture check!", "When did you last drink water?", "Don't forget to smile 😄",
           "I'm here if you need me", "Finish one small thing now", "Phone away? Nice.", "25 minutes focus, then a break",
           "I like working with you", "Breathe… and keep going", "Small steps add up", "Don't stay up too late",
           "Rest your eyes, look away 👀", "Remember your to-do list?", "Music break? 🎵", "Don't forget to eat 🍽"],
}
MORE_QUESTIONS = {
    "ar": [["عملت المهام اللي كتبتها النهارده؟", "عاش يا بطل 🎉", "لسه فيه وقت، نبدأ بأصغرها؟"],
           ["الموبايل بعيد عنك دلوقتي؟", "برافو! كده التركيز أحسن", "حطه في درج شوية"],
           ["قعدت مستقيم؟", "حلو، ضهرك هيشكرك", "افرد ضهرك دلوقتي"],
           ["اتمشيت النهارده؟", "حلو أوي", "حتى 5 دقايق مشي تفرق"],
           ["عايز نعمل تايمر تركيز؟", "يلا! قولي «تايمر 25 دقيقة»", "ماشي، براحتك"],
           ["فطرت النهارده؟", "بالهنا والشفا", "الفطار مهم! قوم كُل حاجة"],
           ["صليت؟", "تقبل الله", "قوم صلي وتعالى نكمل"],
           ["خلصت الواجب؟", "عاش!", "يلا نخلصه سوا"],
           ["فاكر تشحن اللاب؟", "تمام", "اشحنه قبل ما يفصل 🔋"],
           ["عايز تسمع نكتة؟", "مرة واحد اشترى ساعة طلعت مستعجلة ⏰😂", "ماشي، وقت تاني"],
           ["نمت 7 ساعات امبارح؟", "حلو، جسمك هيشكرك", "النهارده نام بدري"],
           ["كتبت مهامك لبكره؟", "منظم!", "اكتب 3 حاجات بس"]],
    "en": [["Did you finish your tasks today?", "Proud of you 🎉", "Still time! Start with the smallest one?"],
           ["Is your phone away right now?", "Nice, better focus", "Put it in a drawer for a bit"],
           ["Sitting up straight?", "Your back thanks you", "Fix that posture now"],
           ["Did you go for a walk today?", "Love it", "Even 5 minutes helps"],
           ["Want a focus timer?", "Say \"timer 25 minutes\"!", "Okay, maybe later"],
           ["Had breakfast?", "Enjoy!", "Breakfast matters, go eat"],
           ["Want to hear a joke?", "Why do programmers like dark mode? Light attracts bugs 🐞", "Okay, later"],
           ["Did you sleep 7 hours?", "Nice!", "Early night tonight"]],
}


LINE_BANK = {
    "ar": ["متنساش تشرب مية", "إيه رأيك ناخد بريك؟", "انت شغال حلو النهارده", "افرد ضهرك شوية",
           "القهوة دي رقم كام النهارده؟", "يلا نخلّص اللي ورانا", "أنا معاك متقلقش", "خد نفس عميق",
           "بص بعيد عن الشاشة 20 ثانية", "فاضل شوية ونخلص", "انت أحسن مما انت فاكر", "قوم اتمشى شوية",
           "كُلت النهارده؟", "ركز ركز، قربنا", "يومك حلو إن شاء الله", "متنساش ترد على الرسايل",
           "الشاشة دي بيتي، أهلا بيك فيه", "عايز أرقص بس انت شغال"],
    "en": ["Hi! Need a break?", "Coffee is a bean. Beans are food. Fine.", "Go drink some water.",
           "Stretch a little?", "You're doing great today.", "Look away from the screen for 20 seconds.",
           "Deep breath.", "Almost done, keep going.", "Did you eat today?", "Quick walk?", "I believe in you.",
           "Don't forget to reply to your messages.", "This screen is my home. Welcome!", "Fix your posture!",
           "Small steps count.", "I'd dance, but you're working.", "Snack time?", "Proud of you, honestly."],
}
QUESTION_BANK = {
    "ar": [["كلت حاجة غير القهوة النهارده؟", "عاش يا بطل", "قوم كُل حاجة حالا، أنا مستنيك"],
           ["شربت مية؟", "برافو عليك", "قوم اشرب مية دلوقتي"],
           ["تاخد بريك 5 دقايق؟", "يلا نفرد ضهرنا", "تمام، نكمل شغل"],
           ["ذاكرت النهارده؟", "فخور بيك", "لسه فيه وقت، يلا"],
           ["نمت كويس امبارح؟", "حلو، يبقى يومنا هيبقى حلو", "النهارده تنام بدري، اتفقنا؟"],
           ["عملت رياضة النهارده؟", "يا وحش!", "حتى 10 دقايق مشي تفرق"],
           ["كلمت أهلك النهارده؟", "حلو أوي", "ابعتلهم رسالة صغيرة"],
           ["مركز دلوقتي؟", "يلا كمّل", "خلينا نبدأ تركيز 25 دقيقة"],
           ["قفلت التليفون وانت بتذاكر؟", "برافو!", "حطه بعيد شوية"],
           ["خلصت المهمة اللي كانت عليك؟", "عاش!", "لسه فيه وقت، يلا"]],
    "en": [["Have you eaten something that isn't coffee?", "Proud of you.", "Go eat. Now. I'll wait."],
           ["Drank water today?", "Hydrated king.", "Water. Go. Now."],
           ["Wanna take a 5 minute break?", "Stretch time!", "Okay, back to work then."],
           ["Did you sleep well?", "Nice, today will be good.", "Early night tonight, deal?"],
           ["Did you exercise today?", "Beast mode!", "Even a 10 minute walk helps."],
           ["Did you call your family today?", "Love that.", "Send them a quick message."],
           ["Are you focused right now?", "Keep going!", "Let's start a 25 minute focus."],
           ["Phone away while studying?", "Nice!", "Put it a bit further away."],
           ["Did you finish that task?", "Let's go!", "Still time, let's do it."],
           ["Studied today?", "Proud of you.", "There's still time."]],
}
LINE_BANK = {lang: LINE_BANK[lang] + MORE_LINES[lang] for lang in LANGS}
QUESTION_BANK = {lang: QUESTION_BANK[lang] + MORE_QUESTIONS[lang] for lang in LANGS}
DEFAULT_LINES = {lang: LINE_BANK[lang][:20] for lang in LANGS}
DEFAULT_QUESTIONS = {lang: [list(q) for q in QUESTION_BANK[lang][:12]] for lang in LANGS}
SAY = {
    "hello": {"ar": ["أهلا!", "ازيك؟ عامل إيه؟", "صباح الفل!", "أنا هنا أهو!"],
              "en": ["Wassup gng?", "I'm up! I'm up!", "Hi!", "Hey there!"]},
    "checkin": {"ar": ["ازيك؟", "عامل إيه؟ أنا هنا لو احتجتني", "وحشتني!", "يا صاحبي!", "كله تمام؟"],
                "en": ["Hey! How's it going?", "Still here with you!", "You doing okay?", "Hiii!", "All good?"]},
    "focus": {"ar": ["ششش، إحنا مركزين", "يلا نركز"], "en": ["Shh. We're locked in.", "Focus mode on."]},
    "focus_done": {"ar": ["خلصنا التركيز! عاش", "برافو، خد بريك"], "en": ["Focus done! Good job.", "Break time, you earned it."]},
    "break": {"ar": ["يلا بريك!"], "en": ["Okay, break time!"]},
    "oof": {"ar": ["آه!", "إيه ده!"], "en": ["Oof!", "Ouch!"]},
    "landing": {"ar": ["هبطت بسلام!", "وييييي!", "باراشوت جامد!"], "en": ["Wheee!", "Safe landing!", "Nailed it!"]},
    "greet": {"ar": ["أهلا!", "ازيك يا صاحبي؟", "إيه الأخبار؟", "تعالى نقعد شوية"],
              "en": ["Hey!", "Yo, wassup?", "Hiii!", "Wanna sit for a bit?"]},
    "talk": {"ar": ["سمعت آخر حاجة؟", "الجو حلو النهارده", "هو شغال جامد النهارده", "تعالى نتمشى",
                    "الشاي ده حلو", "عايز أنام", "إمتى البريك؟", "انت عامل إيه في شغلك؟"],
             "en": ["Did you eat today?", "He's working hard...", "Nice hoodie.", "Wanna race?", "I'm bored.",
                    "This tea is good.", "When's the break?", "How's your day?"]},
    "bye": {"ar": ["باي!", "أشوفك بعدين", "يلا سلام"], "en": ["See ya!", "Later!", "Gotta go!"]},
    "sleeping": {"ar": ["ششش... أنا نايم", "زززز... سيبني شوية", "أنا نايم، هصحى بعد شوية"],
                 "en": ["Shh... I'm sleeping.", "Zzz... five more minutes.", "I'm asleep, I'll wake up soon."]},
    "wake": {"ar": ["صحيت! صحيت!", "خلاص صحيت أهو"], "en": ["I'm up! I'm up!", "Okay okay, I'm awake!"]},
    "intro": {"ar": ["أهلا يا {user}! ازيك عامل إيه؟ أنا اسمي {name}", "ازيك يا {user}؟ أنا {name}، وهفضل معاك النهارده",
                     "صباح الفل يا {user}! أنا {name}، عامل إيه؟"],
              "en": ["Hi {user}! How are you? My name is {name}.", "Hey {user}, I'm {name}. I'll hang out here today!",
                     "Hello {user}! I'm {name}. How's it going?"]},
    "hug": {"ar": ["حضن!", "وحشتني يا صاحبي", "إحنا صحاب للأبد"], "en": ["Hug!", "Missed you, buddy!", "Best friends!"]},
    "play": {"ar": ["يلا نلعب!", "مين يرقص أحسن؟", "هاي فايف!"], "en": ["Let's play!", "Dance battle!", "High five!"]},
    "perch": {"ar": ["المنظر من فوق حلو", "قاعد فوق الشباك، متقفلوش!", "أنا هنا فوق"],
              "en": ["Nice view up here!", "Don't close this window!", "I'm up here!"]},
    "perch_fall": {"ar": ["الشباك اتقفل! آآآه", "مين شال الأرض؟"], "en": ["Hey, my window!", "Whoa, who moved the floor?"]},
    "follow": {"ar": ["رايح فين؟ استناني!", "هييجي ورا الماوس"], "en": ["Wait for me!", "Where are you going?"]},
    "break_start": {"ar": ["بريك! قوم اتحرك شوية", "عاش! خد {m} دقايق راحة"],
                    "en": ["Break time! Stretch a bit.", "Nice! Take {m} minutes off."]},
    "break_done": {"ar": ["البريك خلص، يلا نرجع نركز", "يلا الجولة الجاية"], "en": ["Break's over, back to focus.", "Next round, let's go!"]},
    "pomo_done": {"ar": ["خلصنا كل الجولات! بطل", "يوم مذاكرة جامد، عاش"], "en": ["All rounds done! Legend.", "Great session, well done!"]},
    "catch_start": {"ar": ["امسك القهوة! حرّك الماوس", "يلا! القهوة بتقع"], "en": ["Catch the coffee! Move the mouse.", "Go! Coffee incoming!"]},
    "catch_end": {"ar": ["خلصنا! مسكت {n} قهوة", "{n} قهوة! وأعلى سكور {best}"], "en": ["Done! You caught {n} coffees.", "{n} coffees! Best: {best}"]},
    "catch_one": {"ar": ["هبّ!", "مسكتها!", "يمّ"], "en": ["Got it!", "Yum!", "Nice!"]},
    "ramadan": {"ar": ["رمضان كريم!", "فاضل قد إيه على الفطار؟", "متنساش تشرب مية بعد الفطار"],
                "en": ["Ramadan Kareem!", "How long till iftar?", "Drink water after iftar!"]},
    "eid": {"ar": ["كل سنة وانت طيب!", "عيد مبارك! فين الكحك؟", "العيدية فين؟"],
            "en": ["Eid Mubarak!", "Where's the kahk?", "Happy Eid!"]},
    "winter": {"ar": ["الجو برد! البس تقيل", "تلج تلج!", "عايز كوباية سحلب"],
               "en": ["It's cold! Wear something warm.", "Snow!", "Hot chocolate time?"]},
    "fullscreen": {"ar": ["هستخبى لحد ما تخلص"], "en": ["I'll hide till you're done."]},
}

SAY.update({
    "cold": {"ar": ["الجو برد! لبست الجاكيت 🧥", "برد أوي النهارده، البس تقيل يا {user} 🧣"],
             "en": ["It's cold! Jacket on 🧥", "Chilly today, dress warm {user} 🧣"]},
    "rain": {"ar": ["بتمطر برا! معايا الشمسية ☔", "خلي بالك، الدنيا بتمطر 🌧️"],
             "en": ["It's raining! Got my umbrella ☔", "Careful, it's raining outside 🌧️"]},
    "hot": {"ar": ["الجو حر أوي! اشرب مية كتير ☀️"], "en": ["It's really hot! Drink lots of water ☀️"]},
    "weather_now": {"ar": ["الجو في {city} دلوقتي {temp}° و{desc}"], "en": ["It's {temp}° and {desc} in {city} right now."]},
    "weather_none": {"ar": ["مش عارف الجو، اختار مدينتك من الإضافات 🙂"], "en": ["I don't know the weather yet, pick your city in Add-ons 🙂"]},
    "prayer": {"ar": ["حان وقت صلاة {p} 🕌", "يلا يا {user}، أذان {p} 🕌"], "en": ["It's time for {p} prayer 🕌", "{user}, it's {p} time 🕌"]},
    "prayer_next": {"ar": ["الصلاة الجاية {p} الساعة {time} 🕌"], "en": ["Next prayer: {p} at {time} 🕌"]},
    "battery_low": {"ar": ["البطارية {n}% بس! اشحن 🔋", "أنا تعبان... البطارية قربت تخلص، اشحن 🔋"],
                    "en": ["Battery at {n}%! Please charge 🔋", "I'm so tired... battery's almost empty, plug in 🔋"]},
    "battery_charge": {"ar": ["الحمد لله، بنشحن! ⚡", "شحن! رجعتلي الطاقة ⚡"], "en": ["Yay, charging! ⚡", "Power's back! ⚡"]},
    "net_off": {"ar": ["النت فصل! 📶", "إيه ده؟ النت قطع 🤔"], "en": ["The internet is down! 📶", "Huh? No internet 🤔"]},
    "net_on": {"ar": ["النت رجع! 🎉", "رجع النت، يلا نكمل 🎉"], "en": ["Internet's back! 🎉", "We're online again 🎉"]},
    "typing": {"ar": ["بنكتب بسرعة! ⌨️", "إيدك سريعة النهارده 🔥", "اكتب وأنا معاك ⌨️"],
               "en": ["Typing fast! ⌨️", "Fast fingers today 🔥", "Keep typing, I'm with you ⌨️"]},
    "lid_close": {"ar": ["سلام يا {user}! هستناك 👋", "باي، متتأخرش عليا 👋"], "en": ["Bye {user}! I'll wait for you 👋", "See you soon 👋"]},
    "lid_open": {"ar": ["رجعت! وحشتني 😄", "أهلا تاني يا {user}! 👋"], "en": ["You're back! Missed you 😄", "Welcome back {user}! 👋"]},
    "dizzy": {"ar": ["الدنيا بتلف بيا 😵", "براحة! دوخت 😵"], "en": ["The world is spinning 😵", "Easy! I'm dizzy 😵"]},
    "dbl": {"ar": ["هوب!", "بص بنط إزاي! 🦘"], "en": ["Hop!", "Look how high I jump! 🦘"]},
    "todo_done": {"ar": ["عاش! خلصت \"{task}\" 🎉", "برافو يا {user}! مهمة كمان خلصت ✅"],
                  "en": ["Nice! \"{task}\" is done 🎉", "Well done {user}! One more task finished ✅"]},
    "todo_add": {"ar": ["ضفت \"{task}\" للمهام ✍️"], "en": ["Added \"{task}\" to your list ✍️"]},
    "todo_all": {"ar": ["خلصت كل المهام! انت بطل 🏆"], "en": ["Every task done! You're a hero 🏆"]},
    "morning_q": {"ar": ["صباح الخير يا {user}! مزاجك عامل إيه النهارده؟"], "en": ["Good morning {user}! How are you feeling today?"]},
    "m_happy": {"ar": ["دايما يارب! يلا نخلّي اليوم حلو 🌞"], "en": ["Love that! Let's make it a great day 🌞"]},
    "m_ok": {"ar": ["تمام، نخليه أحسن سوا 💪"], "en": ["Okay, let's make it better together 💪"]},
    "m_tired": {"ar": ["خد بالك من نفسك، ونشرب قهوة ☕"], "en": ["Take it easy today, coffee first ☕"]},
    "m_sad": {"ar": ["أنا جنبك، لو عايز تتكلم كلّمني 💛"], "en": ["I'm here for you, talk to me anytime 💛"]},
    "night": {"ar": ["لبست البيجامة، الليل جه 🌙", "الدنيا ليلت... متسهرش كتير 🌙"], "en": ["Pajamas on, it's night 🌙", "It's late... don't stay up too long 🌙"]},
    "day": {"ar": ["صباح النور! رجعت للبسي ☀️"], "en": ["Good morning! Back in my clothes ☀️"]},
    "xo_start": {"ar": ["يلا نلعب XO! أنا O 😎"], "en": ["Let's play tic-tac-toe! I'm O 😎"]},
    "xo_pet_win": {"ar": ["كسبتك! 😎", "هههه كسبت!"], "en": ["Got you! 😎", "I win!"]},
    "xo_you_win": {"ar": ["برافو! غلبتني 👏"], "en": ["Well played! You beat me 👏"]},
    "xo_draw": {"ar": ["تعادل! 🤝"], "en": ["A draw! 🤝"]},
    "bug_start": {"ar": ["في باجز على الشاشة! اضربهم 🐞"], "en": ["Bugs on the screen! Squash them 🐞"]},
    "bug_hit": {"ar": ["خبطة!", "باج أقل!", "برافو!"], "en": ["Splat!", "One bug less!", "Nice!"]},
    "bug_end": {"ar": ["خلصنا! ضربت {n} باج (أحسن رقم {best}) 🐞"], "en": ["Done! You squashed {n} bugs (best {best}) 🐞"]},
    "file_pdf": {"ar": ["واو PDF تاني؟ يلا نذاكر 📚"], "en": ["Wow, another PDF? Let's study 📚"]},
    "file_doc": {"ar": ["\"{name}\"؟ تقرير جديد شكله مهم 📝"], "en": ["\"{name}\"? A new report, looks important 📝"]},
    "file_slides": {"ar": ["بريزنتيشن! هتشرح قدام الناس؟ 🎤"], "en": ["A presentation! Are you presenting? 🎤"]},
    "file_sheet": {"ar": ["أرقام كتير... ربنا يعينك 📊"], "en": ["So many numbers... good luck 📊"]},
    "file_code": {"ar": ["كود! خلي بالك من الباجز 🐞"], "en": ["Code! Watch out for bugs 🐞"]},
    "file_image": {"ar": ["صورة حلوة! 📸"], "en": ["Nice picture! 📸"]},
    "file_video": {"ar": ["فيلم؟ عزمني 🍿"], "en": ["A movie? Invite me 🍿"]},
    "file_audio": {"ar": ["أغنية؟ شغّلها! 🎵"], "en": ["A song? Play it! 🎵"]},
    "file_archive": {"ar": ["ملف مضغوط... جواه إيه؟ 📦"], "en": ["A zip file... what's inside? 📦"]},
    "file_program": {"ar": ["برنامج؟ اتأكد إنه من مصدر موثوق 🛡️"], "en": ["A program? Make sure it's from a trusted source 🛡️"]},
    "file_cad": {"ar": ["تصميم هندسي! يا باشمهندس 📐"], "en": ["An engineering design! Nice, engineer 📐"]},
    "file_folder": {"ar": ["فولدر كامل! إيه ده كله؟ 📁"], "en": ["A whole folder! What's all this? 📁"]},
    "file_many": {"ar": ["{n} ملفات مرة واحدة؟ 😅"], "en": ["{n} files at once? 😅"]},
    "file_other": {"ar": ["\"{name}\"؟ مش عارف ده إيه بس شكله مهم 🤔"], "en": ["\"{name}\"? Not sure what it is, but it looks important 🤔"]},
})
OLD_CHAT_QS = {"عامل ايه", "انا شغال", "انا بتفرج على فيلم", "انا زعلان", "انت مين", "شكرا", "باي",
               "عامل ايه / ازيك / اخبارك", "how are you / how r u", "انا شغال / بشتغل", "انا زعلان / مضايق",
               "i'm sad / im sad", "انت مين / اسمك ايه", "who are you / your name", "الساعة كام",
               "what time is it / time", "النهارده ايه / التاريخ", "ارقص / رقصة", "dance", "نام / تصبح على خير",
               "sleep / good night", "ركز / ذاكر", "focus", "نط", "jump", "السلام عليكم / هاي / اهلا",
               "hi / hello / hey", "نكتة / قول نكتة", "joke", "المود / مودك ايه", "mood", "شكرا / ميرسي",
               "thanks / thank you", "باي / سلام", "bye"}
TRIG_ICON = {"manual": "☚", "back": "↺", "window": "▣", "time": "☾", "music": "♪",
             "work": "⌨", "idle": "☁", "default": "★"}
TRIG_COLOR = {"manual": "#8a5cd6", "back": "#22a06b", "window": "#3a7bd5", "time": "#2c3e7a", "music": "#e05d6f",
              "work": "#f2a33a", "idle": "#7a8194", "default": "#5b5bd6"}

# ---------------------------------------------------------------------------
# Translations (Arabic, English)
# ---------------------------------------------------------------------------
LANG = "ar"
TR = {
    "nav_home": ("الرئيسية", "Home"), "nav_chars": ("الكاركترز", "Characters"), "nav_moods": ("المودات", "Moods"),
    "nav_chat": ("الشات والكلام", "Chat & speech"), "nav_settings": ("الإعدادات", "Settings"),
    "sub_home": ("الكاركترز بتوعك وهما بيتحركوا، وفاهمين إنك بتعمل إيه دلوقتي",
                 "Your characters moving, and what they think you're doing right now"),
    "sub_chars": ("ضيف كاركترز بلا حدود، غيّر شكلهم وتصرفاتهم، واختار مين يطلع على الديسكتوب",
                  "Add as many characters as you like, change their look and behaviour, pick who goes on the desktop"),
    "sub_moods": ("كل مود بيقول الكاركترز يعملوا إيه، وإمتى يشتغل لوحده حسب اللي انت بتعمله",
                  "Each mood says what the characters do, and when it turns on by itself"),
    "sub_chat": ("الكلام العربي والإنجليزي منفصلين: الأسئلة والردود، أسئلة أيوه/لأ، والكلام اللي بيقولوه لوحدهم",
                 "Arabic and English content kept apart: questions and replies, yes/no questions, and things they say"),
    "sub_settings": ("اللغة والتشغيل والحركة والحجم", "Language, startup, movement and size"),
    "status_on": ("{n} شغالين على الديسكتوب", "{n} on the desktop"),
    "status_off": ("الكاركترز واقفين", "Characters stopped"),
    "btn_stop_all": ("وقّف الكاركترز", "Stop characters"), "btn_start_all": ("شغّل الكاركترز", "Start characters"),
    "saved": ("اتحفظ ✓", "Saved ✓"), "error_logged": ("حصل خطأ، اتسجل في pet_error.log", "An error was logged in pet_error.log"),
    "cant_save": ("ما قدرتش أحفظ: {e}", "Couldn't save: {e}"),
    # home
    "scene": ("الديسكتوب بتاعك", "Your desktop"), "now": ("فاهمين إنك دلوقتي", "They think you're"),
    "win_title": ("الشباك المفتوح", "Active window"), "idle_for": ("من غير حركة", "Idle for"),
    "music": ("الموسيقى", "Music"), "music_on": ("شغالة", "Playing"), "music_off": ("مفيش", "None"),
    "music_na": ("محتاج pycaw", "Needs pycaw"), "sec": ("{n} ثانية", "{n} s"),
    "on_desktop_count": ("على الديسكتوب", "On the desktop"), "quick": ("أوامر سريعة", "Quick actions"),
    "q_focus": ("ركّز 25 دقيقة", "Focus 25 min"), "q_stop_focus": ("وقّف التركيز", "Stop focus"),
    "q_ask": ("اسألني سؤال", "Ask me"), "q_meet": ("يتقابلوا", "Meet up"),
    "q_party": ("حفلة رقص", "Dance party"), "q_wave": ("سلّموا عليّا", "Wave at me"),
    "q_nap": ("ناموا", "Nap time"), "q_hello": ("كلموني", "Say hi"),
    "force_mood": ("مود ثابت", "Fixed mood"), "auto": ("تلقائي", "Automatic"),
    "need_two": ("محتاج كاركترين على الأقل على الديسكتوب", "You need at least two characters on the desktop"),
    "no_pets": ("مفيش كاركتر على الديسكتوب", "No character on the desktop"),
    "focus_left": ("تركيز: فاضل {m} دقيقة", "Focus: {m} min left"),
    "why_manual": ("انت مختار المود ده بنفسك", "You picked this mood yourself"),
    "why_window": ("الشباك اللي قدامك فيه كلمة \"{kw}\"", "The window in front of you has \"{kw}\""),
    "why_focus": ("وقت تركيز، فهما قاعدين على المكتب", "Focus time, so they sit at the desk"),
    "none": ("—", "—"), "speak": ("الكاركترز بيتكلموا", "Characters speak"),
    # characters
    "chars": ("الكاركترز", "Characters"), "new": ("+ جديد", "+ New"),
    "new_male": ("راجل", "Male"), "new_female": ("ست", "Female"), "new_photo": ("من صورة...", "From a photo..."),
    "dup": ("تكرار", "Duplicate"),
    "dup_tip": ("بيعمل كاركتر جديد بنفس الشكل بالظبط، عشان تعدّل عليه من غير ما تبوّظ الأصلي",
                "Makes a new character with exactly the same look, so you can change it without touching the original"),
    "rename": ("غيّر الاسم", "Rename"), "from_photo": ("من صورة", "From photo"), "delete": ("امسح", "Delete"),
    "photo_tip": ("ارفع صورتك، وأنا أعمل كاركتر بلون بشرتك وشعرك ودقنك ونضارتك",
                  "Upload your photo and I'll make a character with your skin, hair, beard and glasses"),
    "switch_tip": ("شغّل أو اقفل الكاركتر ده على الديسكتوب", "Show or hide this character on the desktop"),
    "unlimited": ("تقدر تضيف كاركترز من غير حد", "You can add as many characters as you like"),
    "preview": ("المعاينة", "Preview"), "tab_look": ("الشكل", "Look"), "tab_colors": ("الألوان", "Colours"),
    "tab_behavior": ("التصرفات", "Behaviour"), "gender": ("راجل ولا ست", "Male or female"),
    "hair": ("الشعر", "Hair"), "beard": ("الدقن", "Beard"), "top": ("اللبس الفوق", "Top"),
    "bottom": ("اللبس التحت", "Bottom"), "accessory": ("إكسسوار", "Accessory"),
    "colors_hint": ("دوس على أي دايرة عشان تغيّر اللون", "Click a circle to change its colour"),
    "shuffle": ("شكل عشوائي", "Random look"),
    "actions": ("الحركات المسموحة", "Allowed actions"),
    "actions_hint": ("لو قفلت حركة، الكاركتر هيتمشى بدالها", "If you turn an action off, the character walks instead"),
    "walk_speed": ("سرعة المشي", "Walking speed"), "chatty": ("قد إيه بيتكلم", "How chatty"),
    "social": ("يقابل الكاركترز التانيين ويقعدوا على ترابيزة", "Meets the other characters at a table"),
    "show_name": ("يظهر اسمه فوق راسه", "Show its name above its head"),
    "on_desktop": ("على الديسكتوب", "On the desktop"),
    "keep_one": ("لازم يفضل كاركتر واحد على الأقل", "At least one character must stay"),
    "up": ("لفوق", "Up"),
    "down": ("لتحت", "Down"),
    "country": ("الدولة", "Country"),
    "city_word": ("المدينة", "City"),
    "ai_title": ("ذكاء اصطناعي (اختياري)", "AI (optional)"),
    "ai_hint": ("الكاركتر بيفهم الصلاة والوقت والحسابات والتايمر من غير نت. لو حطيت مفتاح Gemini (مجاني من "
                "aistudio.google.com) أو Claude، هيرد على أي سؤال ويحل مسائل من الصور.",
                "The character understands prayers, time, maths and timers offline. Add a Gemini key (free at "
                "aistudio.google.com) or a Claude key and it answers anything and solves maths from photos."),
    "ai_saved": ("اتحفظ المفتاح", "Key saved"),
    "soon": ("قريب إن شاء الله", "Coming soon"),
    "save": ("حفظ", "Save"),
    "talk_ph": ("كلّم الكاركتر… مثلا: الفجر امتى؟", "Talk to your character… e.g. timer 10 min"),
    "topic_search": ("الكاركترز بيدوروا على الموضوع...", "Your characters are looking it up..."),
    "topic_none": ("ملقوش حاجة عن الموضوع ده (محتاج نت)", "Nothing found (needs internet)"),
    "topic_h": ("موضوع للكاركترز", "A topic for your characters"),
    "topic_ph": ("مثلا: الفضاء، الأهرامات، الذكاء الاصطناعي", "e.g. space, pyramids, AI"),
    "topic_go": ("خليهم يتكلموا", "Let them talk"),
    "every_q": ("يسأل كل كام دقيقة (0 = لا)", "Ask every N minutes (0 = never)"),
    "every_l": ("يقول جملة كل كام دقيقة (0 = لا)", "Say a line every N minutes (0 = never)"),
    "lang_speech": ("لغة الكلام", "Speaking language"),
    "lang_both": ("الاتنين", "Both"),
    "saved_every": ("تمام، كل {n} دقيقة", "Okay, every {n} minutes"),
    "off_every": ("اتقفل", "Turned off"),
    "nav_games": ("الألعاب", "Games"),
    "sub_games": ("العب مع الكاركترز بتوعك. تقدر كمان تقول في الشات «يلا نلعب»", "Play with your characters. You can "
                  "also say \"let's play\" in the chat"),
    "g_chicken": ("صيد الفراخ", "Chicken shooter"),
    "g_memory": ("لعبة الذاكرة", "Memory cards"),
    "g_rps": ("حجر ورقة مقص", "Rock paper scissors"), "g_guess": ("خمّن الرقم", "Guess the number"),
    "g_type": ("سباق الكتابة", "Typing race"), "g_simon": ("سيمون", "Simon"), "g_snake": ("الثعبان", "Snake"),
    "g_tf": ("صح ولا غلط", "True or false"),
    "gd_rps": ("ضد الكاركتر، أول واحد يكسب 3 جولات", "Against your character, first to 3 rounds"),
    "gd_guess": ("الكاركتر فكّر في رقم من 1 لـ 100، وبيقولك أكبر ولا أصغر", "Your character picks 1 to 100 and says higher or lower"),
    "gd_type": ("اكتب الكلمات اللي بتظهر بأسرع ما يمكن قبل الوقت ما يخلص", "Type the words as fast as you can before time runs out"),
    "gd_simon": ("افتكر ترتيب الألوان، وكل مستوى بيزيد لون", "Remember the colour order; each level adds one"),
    "gd_snake": ("كُل النقط الحمرا وما تخبطش في الحيطة أو في ديلك", "Eat the red dots without hitting a wall or your tail"),
    "gd_tf": ("جمل سريعة: صح ولا غلط؟ جاوب أكتر عدد قبل الوقت", "Quick facts: true or false? Answer as many as you can"),
    "type_hint": ("اكتب الكلمة اللي فوق، وهتتغير لوحدها لما تكتبها صح", "Type the word above; it changes when you get it right"),
    "guess_hint": ("فكرت في رقم من 1 لـ 100. اكتب تخمينك ودوس Enter", "I picked a number from 1 to 100. Type a guess and press Enter"),
    "guess_btn": ("خمّن", "Guess"), "new_round": ("جولة جديدة", "New round"),
    "simon_hint": ("اتفرج على الألوان وهي بتنوّر، وبعدين دوس عليها بنفس الترتيب", "Watch the colours light up, then click them in the same order"),
    "simon_go": ("دورك! دوس بنفس الترتيب", "Your turn! Same order"),
    "snake_hint": ("الأسهم أو WASD للحركة، والمسافة توقف وتكمّل", "Arrows or WASD to move, Space to pause"),
    "snake_on": ("يلا! ⭐", "Go! ⭐"), "new_tag": ("جديد", "New"),
    "g_quiz": ("مسابقة أسئلة", "Quiz"),
    "gd_xo": ("إكس أو ضد الكاركتر بتاعك، تلات مستويات", "Tic-tac-toe against your character, three levels"),
    "gd_chicken": ("الفراخ بتطير على الشاشة. دوس على الفرخة والكاركتر يضربها بالنبلة! الدهبية بـ 3",
                   "Chickens fly across the screen. Click one and your character hits it with the slingshot! Gold = 3"),
    "gd_bug": ("حشرات بتجري على الشاشة، دوس عليها والكاركتر يصطادها بالنبلة",
               "Bugs run around your screen. Click one and your character shoots it"),
    "gd_coffee": ("الكاركتر بيجري يمسك فناجين القهوة اللي نازلة بالماوس", "Move the mouse so your character catches the "
                  "falling coffee cups"),
    "gd_memory": ("اقلب الكروت ولاقي الأزواج بأقل عدد حركات", "Flip the cards and find the pairs in as few moves as possible"),
    "gd_quiz": ("132 سؤال في 11 مجال: فضاء، علوم، جغرافيا، تاريخ وغيرهم", "132 questions on 11 topics: space, science, geography, history and more"),
    "games_tip": ("💡 من الشات: «يلا نلعب XO» أو «نلعب الفراخ» أو «يلا نلعب» وهو يقترح عليك",
                  "💡 From the chat: \"let's play XO\", \"chicken shooter\" or just \"let's play\""),
    "play": ("العب", "Play"),
    "best_n": ("أحسن سكور: {n}", "Best: {n}"),
    "best_moves": ("أحسن نتيجة: {n} حركة", "Best: {n} moves"),
    "best_tries": ("أحسن نتيجة: {n} محاولة", "Best: {n} tries"),
    "not_yet": ("لسه ملعبتهاش", "Not played yet"),
    "xo_line": ("انت {a} · الكاركتر {b} · تعادل {c}", "You {a} · Pet {b} · Draw {c}"),
    "open_games": ("صفحة الألعاب", "Games page"),
    "mem_moves": ("الحركات: {n}", "Moves: {n}"),
    "mem_win": ("خلصتها في {n} حركة! 🎉", "Done in {n} moves! 🎉"),
    "chicken_start": ("يلا! دوس على الفراخ وأنا أضربها بالنبلة 🐔", "Go! Click the chickens and I'll hit them 🐔"),
    "chicken_end": ("خلصنا! اصطدنا {n} فرخة 🍗", "Done! We got {n} chickens 🍗"),
    "new_best": ("رقم قياسي جديد! 🏆", "New record! 🏆"),
    "quiz_start": ("يلا نشوف معلوماتك! {n} أسئلة في {c} 🧠", "Let's test you! {n} questions on {c} 🧠"),
    "quiz_head": ("سؤال {i} من {t}  ·  {c}", "Question {i} of {t}  ·  {c}"),
    "quiz_skip": ("⏭ تخطّي", "⏭ Skip"), "quiz_stop": ("✕ إنهاء", "✕ Stop"),
    "quiz_skipped": ("ماشي، السؤال اللي بعده ⏭", "OK, next question ⏭"),
    "quiz_skips": ("واتخطيت {s}", "skipped {s}"),
    "quiz_stopped": ("تمام، وقفنا المسابقة. جبت {n} صح.", "OK, quiz stopped. You got {n} right."),
    "qz_title": ("مسابقة أسئلة", "Quiz"), "qz_sub": ("اختار المجال وعدد الأسئلة. تقدر تتخطى أي سؤال أو تنهي المسابقة في أي وقت.",
                 "Pick a topic and how many questions. You can skip a question or stop at any time."),
    "qz_count": ("عدد الأسئلة", "Questions"), "qz_go": ("ابدأ المسابقة", "Start the quiz"),
    "qz_which": ("تحب أسئلة في إيه؟ 🧠", "What topic? 🧠"), "qz_more": ("المزيد ⏩", "More ⏩"),
    "gt_title": ("مدة اللعبة", "Game length"),
    "gt_sub": ("اختار اللعبة تفضل شغالة قد إيه. هيظهر عداد فوق الشاشة بالوقت الباقي، ودوس عليه لو عايز توقفها.",
               "Choose how long the game lasts. A countdown shows at the top of the screen; click it to stop."),
    "gt_min": ("دقايق", "minutes"), "gt_sec": ("ثواني", "seconds"), "gt_go": ("ابدأ اللعب", "Start"),
    "gt_cancel": ("إلغاء", "Cancel"), "gt_stop": ("إيقاف", "Stop"),
    "gt_ask": ("{g}: تحب اللعبة قد إيه؟ ⏱\nأو اكتب المدة، مثلا: دقيقة و30 ثانية",
               "{g}: how long? ⏱\nOr type it, e.g. 1 min 30 sec"),
    "gt_go_msg": ("يلا بينا! {g} لمدة {d} ⏱", "Let's go! {g} for {d} ⏱"),
    "quiz_ok": ("صح! 👏", "Correct! 👏"),
    "quiz_no": ("لأ، الإجابة: {a}", "No, it's: {a}"),
    "quiz_end": ("جبت {n} من {t}! 🎉", "You got {n} out of {t}! 🎉"),
    "gallery": ("من معرض الكاركترز", "From the gallery"),
    "neck": ("على الصدر", "On the chest"), "age": ("السن", "Age"),
    "nav_cal": ("التقويم", "Calendar"),
    "sub_cal": ("التاريخ الهجري والميلادي، المناسبات والأعياد، ومواعيدك", "Hijri and Gregorian dates, holidays and your events"),
    "cal_today": ("النهارده", "Today"), "cal_day": ("اليوم", "Day"),
    "cal_occ": ("المناسبات", "Occasions"), "cal_events": ("مواعيدك", "Your events"),
    "cal_no_events": ("مفيش مواعيد في اليوم ده", "No events on this day"),
    "cal_add": ("ميعاد جديد", "New event"), "cal_title": ("اكتب الميعاد (مثلا: دكتور الأسنان)، واختار أيقونته من الشمال", "Event (e.g. dentist) and its icon"),
    "cal_time": ("الساعة (17:30، فاضي = طول اليوم)", "Time (17:30, empty = all day)"),
    "cal_remind": ("يفكرني قبلها بـ (دقايق)", "Remind me before (minutes)"),
    "cal_add_btn": ("➕  ضيف الميعاد", "➕  Add event"), "cal_added": ("اتضاف في التقويم ✓", "Added to the calendar ✓"),
    "cal_bad_time": ("اكتب الساعة كده: 17:30", "Write the time like 17:30"),
    "cal_upcoming": ("المناسبات الجاية", "Coming up"), "cal_in": ("بعد {n} يوم", "in {n} days"),
    "cal_tomorrow": ("بكره", "tomorrow"), "cal_is_today": ("النهارده", "today"),
    "cal_settings": ("إعدادات التقويم", "Calendar settings"),
    "cal_adjust": ("تظبيط الهجري (± يوم)", "Hijri adjustment (± days)"),
    "cal_l_islamic": ("مناسبة إسلامية", "Islamic"), "cal_l_eg": ("عيد مصري", "Egyptian"),
    "cal_l_christian": ("عيد مسيحي", "Christian"), "cal_l_event": ("مواعيدك", "Your events"),
    "cal_eg": ("الأعياد المصرية الرسمية", "Egyptian national days"), "cal_christian": ("الأعياد المسيحية", "Christian holidays"),
    "cal_announce": ("الكاركتر يقولي على المناسبات ويعد معايا", "My character announces holidays and counts down"),
    "cal_note": ("المناسبات الإسلامية بالحساب الفلكي، وممكن تفرق يوم حسب رؤية الهلال.",
                 "Islamic dates are calculated and can differ by a day depending on the moon sighting."),
    "rep_once": ("مرة واحدة", "Once"), "rep_weekly": ("كل أسبوع", "Weekly"), "rep_monthly": ("كل شهر", "Monthly"),
    "rep_yearly": ("كل سنة", "Yearly"),
    "nav_day": ("يومي", "My day"), "sub_day": ("عاداتك، مزاجك، أوسمتك، وراحة عينك", "Habits, mood diary, badges and eye rest"),
    "habits": ("العادات اليومية", "Daily habits"),
    "habits_hint": ("دوس + كل ما تعمل العادة. كليك يمين عشان تنقص أو تمسح.", "Click + each time you do it. Right-click to undo or delete."),
    "habit_new": ("عادة جديدة", "New habit"),
    "habit_name_hint": ("اكتب اسم العادة، واختار أيقونتها من الشمال", "Type the habit, pick its icon"), "habit_name": ("اسم العادة", "Habit name"),
    "habit_target": ("كام مرة في اليوم", "Times a day"), "habit_every": ("يفكرني كل (دقايق، 0 = لا)", "Remind every (min, 0 = off)"),
    "habit_add": ("➕  ضيف العادة", "➕  Add habit"), "habit_minus": ("نقّص واحدة", "Undo one"),
    "habit_del": ("امسح العادة", "Delete habit"), "streak": ("🔥 {n} يوم", "🔥 {n} days"),
    "best_streak": ("أحسن: {n}", "Best: {n}"),
    "diary": ("يوميات المزاج", "Mood diary"), "diary_q": ("مزاجك النهارده عامل إيه؟", "How are you today?"),
    "diary_top": ("أكتر مزاج الشهر ده: {m}", "Most common this month: {m}"), "diary_none": ("لسه مفيش تسجيل الشهر ده", "Nothing logged this month yet"),
    "diary_saved": ("اتسجل مزاجك ✓", "Mood saved ✓"),
    "badges": ("الأوسمة", "Badges"), "badges_n": ("{a} من {b}", "{a} of {b}"),
    "wellbeing": ("راحتك", "Wellbeing"),
    "eye_rest": ("ريّح عينك (قاعدة 20-20-20)", "Rest your eyes (20-20-20 rule)"),
    "eye_every": ("كل كام دقيقة شغل", "Every how many minutes of work"),
    "eye_hint": ("كل 20 دقيقة شغل، الكاركتر يقولك تبص على حاجة بعيدة 6 متر لمدة 20 ثانية.",
                 "After every 20 minutes of work, your character asks you to look at something 6 m away for 20 seconds."),
    "eye_try": ("👀  جرّب دلوقتي", "👀  Try it now"),
    "pomo_cheer": ("الكاركتر يشجعك وانت بتذاكر", "Your character cheers you on while you focus"),
    "pomo_start": ("🎯  ابدأ بومودورو", "🎯  Start a Pomodoro"),
    "pomo_line": ("{a} دقيقة مذاكرة و{b} راحة × {c} جولات", "{a} min focus, {b} min break × {c} rounds"),
    "my_chars": ("كاركترزي", "My characters"), "gallery_tab": ("المعرض", "Gallery"),
    "gc_all": ("الكل", "All"), "gc_kid": ("أطفال", "Kids"), "gc_young": ("شباب وبنات", "Young"),
    "gc_adult": ("رجالة وستات", "Grown-ups"), "gc_elder": ("كبار السن", "Elders"), "gc_jobs": ("مهن", "Jobs"),
    "gg_all": ("الكل", "All"), "gg_male": ("ولاد", "Boys / men"), "gg_female": ("بنات", "Girls / women"),
    "g_add_new": ("➕  ضيفه للكاركترز بتوعي", "➕  Add to my characters"),
    "g_apply": ("👕  لبّس «{n}» الشكل ده", "👕  Dress «{n}» like this"),
    "g_random": ("🎲  واحد عشوائي", "🎲  Surprise me"),
    "g_pick": ("اختار كاركتر من المعرض", "Pick a character from the gallery"),
    "g_pick_hint": ("دوس على أي كاركتر تشوفه كبير، وبعدين ضيفه أو لبّس الكاركتر بتاعك شكله، وعدّل عليه براحتك من «كاركترزي».",
                    "Click any character to see it big, then add it or dress your own character like it, and tweak it in «My characters»."),
    "g_applied": ("«{n}» لبس الشكل الجديد، عدّل عليه زي ما تحب", "«{n}» has the new look. Tweak it as you like"),
    "g_count": ("{n} كاركتر", "{n} characters"),
    "g_parts": ("التفاصيل", "Details"),
    "gallery_hint": ("دوس على أي كاركتر عشان تضيفه، وبعدين تقدر تعدل شكله", "Click a character to add it, then "
                     "change anything you like"),
    "gallery_added": ("اتضاف {n}", "Added {n}"),
    "photo_ai": ("بحلل الصورة بالذكاء الاصطناعي...", "Reading the photo with AI..."),
    "st_glass": ("زجاج", "Glass"),
    "glass_alpha": ("شفافية الشباك", "Window see-through"),
    "art_style": ("شكل رسم الكاركتر", "Character art"),
    "art_hd": ("ناعم HD", "Smooth HD"),
    "art_pixel": ("بيكسل كلاسيك", "Classic pixel"),
    "lantern": ("الفانوس بالليل", "Night lantern"),
    "lan_hold": ("ماسكه في إيده", "Held in hand"),
    "lan_stand": ("واقف جنبه", "Standing by"),
    "lan_off": ("من غير", "None"),
    "all_rights": ("كل الحقوق محفوظة.", "All rights reserved."),
    "e_pdf": ("قراءة الـ PDF (pypdf)", "Read PDFs (pypdf)"),
    "e_tz": ("توقيت الدول (tzdata)", "World time zones (tzdata)"),
    "e_math": ("حل معادلات بالظبط (sympy)", "Exact equations (sympy)"),
    "copy_h": ("حقوق الملكية", "Copyright"),
    "copy_title": ("فكرة وتصميم وتطوير: أحمد حلاوة", "Conceived, designed and developed by Ahmed Hallawa"),
    "copy_body": ("جميع الحقوق محفوظة لمؤلف البرنامج أحمد حلاوة، بما في ذلك الفكرة والتصميم والشخصيات والكود. "
                  "يُحظر نسخ البرنامج أو أي جزء منه، أو إعادة توزيعه أو بيعه أو نشره، دون إذن كتابي مسبق من المؤلف.",
                  "All rights, including the idea, the design, the characters and the code, belong to the author, "
                  "Ahmed Hallawa. No part of this software may be copied, redistributed, sold or published without "
                  "the author's prior written permission."),
    "copy_line": ("© {y} أحمد حلاوة. جميع الحقوق محفوظة.", "© {y} Ahmed Hallawa. All rights reserved."),
    "about": ("عن البرنامج", "About"),
    "no_chars_yet": ("مفيش كاركترز لسه، ضيف واحد من صفحة الكاركترز", "No characters yet. Add one on the Characters page"),
    "no_chars_title": ("مفيش كاركترز", "No characters"),
    "no_chars_hint": ("مسحت كل الكاركترز. ضيف كاركتر جديد ولد أو بنت، أو اعمله من صورتك.",
                      "You removed every character. Add a new boy or girl, or make one from your photo."),
    "confirm_delete": ("تمسح '{n}'؟", "Delete '{n}'?"), "new_name": ("الاسم الجديد:", "New name:"),
    "char_name": ("اسم الكاركتر:", "Character name:"), "photo_title": ("اختار صورتك", "Choose your photo"),
    "photo_tips": ("اقتراحي ليك", "My suggestion"), "pick_color": ("اختار لون", "Pick a colour"),
    "desktop_now": ("على الديسكتوب", "on the desktop"), "hidden": ("مستخبي", "hidden"),
    "c_hair_color": ("الشعر والدقن", "Hair & beard"), "c_skin": ("البشرة", "Skin"), "c_eyes": ("العيون", "Eyes"),
    "c_top": ("اللبس الفوق", "Top"), "c_bottom": ("اللبس التحت", "Bottom"), "c_shoes": ("الجزمة", "Shoes"),
    "c_accessory_color": ("الإكسسوار", "Accessory"),
    # moods
    "moods": ("المودات", "Moods"),
    "order_hint": ("الترتيب مهم: أول مود شرطه يتحقق هو اللي بيشتغل. الأسماء بتظهر بلغة الكلام.",
                   "Order matters: the first match wins. Names show in the speech language."),
    "new_mood": ("مود جديد", "New mood"), "del_mood": ("امسح", "Delete"), "mood_settings": ("إعدادات المود", "Mood settings"),
    "name_ar": ("الاسم بالعربي", "Arabic name"), "name_en": ("الاسم بالإنجليزي", "English name"),
    "f_pose": ("بيعملوا إيه", "What they do"), "f_mouth": ("الفم", "Mouth"), "f_brows": ("الحواجب", "Eyebrows"),
    "f_eyes": ("العيون", "Eyes"),
    "f_trigger": ("يشتغل إمتى", "When it turns on"),
    "f_speed": ("السرعة", "Speed"), "headphones": ("سماعات ونوتات موسيقى", "Headphones and music notes"),
    "blush": ("خدود وردي", "Pink cheeks"),
    "lines_ar": ("الجمل بالعربي (سطر لكل جملة)", "Arabic lines (one per line)"),
    "lines_en": ("الجمل بالإنجليزي (سطر لكل جملة)", "English lines (one per line)"),
    "save_mood": ("احفظ المود", "Save mood"), "mood_look": ("شكلهم في المود ده", "How it looks"),
    "how": ("إزاي بيشتغل", "How it works"), "detect": ("بيتعرف إزاي", "How it's detected"),
    "does": ("بيعملوا إيه", "What they do"), "try_now": ("جرّبه دلوقتي", "Try it now"),
    "back_auto": ("رجّعه تلقائي", "Back to automatic"), "all_types": ("شرح كل الأنواع", "Explain all types"),
    "mood_name_needed": ("اكتب اسم للمود", "Type a mood name"), "need_number": ("لازم يكون رقم", "Must be a number"),
    "hours_fmt": ("الساعات لازم تبقى كده: 23-5", "Hours must look like this: 23-5"),
    "keep_one_mood": ("لازم يفضل مود واحد على الأقل", "At least one mood must stay"),
    "mood_running": ("المود '{n}' شغال دلوقتي ✓", "Mood '{n}' is on now ✓"),
    "auto_back": ("رجع تلقائي ✓", "Back to automatic ✓"),
    "p_window": ("كلمات من اسم الشباك", "Words in the window title"), "p_idle": ("بعد كام دقيقة", "After how many minutes"),
    "p_back": ("لمدة كام ثانية", "For how many seconds"), "p_time": ("من ساعة لساعة", "From hour to hour"),
    "help_title": ("شرح المودات", "How moods work"), "help_triggers": ("يشتغل إمتى", "When a mood turns on"),
    "help_poses": ("بيعملوا إيه", "What the characters do"),
    "help_tip": ("المودات بتتراجع من فوق لتحت، وأول مود شرطه يتحقق هو اللي بيكسب. حط المهم فوق بالأسهم.",
                 "Moods are checked from top to bottom and the first match wins. Move the important ones up with the arrows."),
    "d_window": ("لما اسم الشباك اللي قدامك فيه كلمة من دول: {kw}",
                 "When the title of the window in front of you contains one of: {kw}"),
    "d_idle": ("لما ماتلمسش الكيبورد ولا الماوس {n} دقيقة", "When you don't touch the keyboard or mouse for {n} minutes"),
    "d_back": ("أول {n} ثانية بعد ما ترجع من الغياب", "The first {n} seconds after you come back from being away"),
    "d_time": ("في الساعات دي من اليوم: {h}", "During these hours of the day: {h}"),
    "d_music": ("لما يكون فيه صوت شغال على الجهاز (أغاني أو فيديو). بيتعرف تلقائي بـ pycaw",
                "When sound is playing on the computer (songs or video). Detected automatically with pycaw"),
    "d_work": ("لما تكون استخدمت الكيبورد أو الماوس في آخر 20 ثانية",
               "When you used the keyboard or mouse in the last 20 seconds"),
    "d_manual": ("مش بيشتغل لوحده. بتختاره من كليك يمين على الكاركتر أو من الرئيسية",
                 "Never turns on by itself. Pick it from the right-click menu or the Home page"),
    "d_default": ("لما ولا مود تاني شرطه يتحقق", "When no other mood's condition is met"),
    "a_walk": ("بيتمشوا رايح جاي على الديسكتوب", "They walk back and forth on the desktop"),
    "a_stand": ("واقفين، وكل شوية يتمشوا خطوتين", "They stand, and walk a little now and then"),
    "a_sit": ("بيقعدوا على كرسي قدام مكتب عليه لابتوب ويكتبوا، وكل دقيقة أو اتنين يقوموا يتمشوا",
              "They sit on a chair at a desk with a laptop and type, and walk around every minute or two"),
    "a_chill": ("قاعدين على كرسي مرتاحين", "They sit on a chair and relax"), "a_dance": ("بيرقصوا", "They dance"),
    "a_sleep": ("بيناموا في سرير، ولو دوست عليهم يقولولك إنهم نايمين", "They sleep in a bed, and tell you so if you click them"),
    "a_wave": ("بيسلّموا عليك", "They wave at you"), "a_jump": ("بينطوا", "They jump"),
    "a_headphones": ("وبيلبسوا سماعات وتطلع نوتات موسيقى", "and wear headphones with music notes"),
    # chat
    "speak_hint": ("كل الكلام (الردود، المودات، السلام، الأسئلة) هيبقى باللغة دي",
                   "Everything they say (replies, moods, greetings, questions) uses this language"),
    "editing": ("بتعدّل", "Editing"), "ar_content": ("الكلام العربي", "Arabic content"),
    "en_content": ("الكلام الإنجليزي", "English content"),
    "qa": ("الأسئلة والردود", "Questions & replies"), "qa_hint": ("اختار سؤال وعدّل ردوده", "Pick a question and edit its replies"),
    "new_q": ("+ سؤال جديد", "+ New question"), "q_ways": ("السؤال (كل طريقة ممكن تقوله بيها في سطر)",
                                                           "The question (each way you might say it, one per line)"),
    "q_replies": ("الردود (كل رد في سطر، الكاركتر بيختار واحد)", "Replies (one per line, the character picks one)"),
    "suggested": ("ردود مقترحة (دوس عشان تضيفها)", "Suggested replies (click to add)"),
    "more_sugg": ("اقتراحات تانية", "More ideas"), "save_q": ("احفظ السؤال", "Save question"),
    "q_count": ("{a} طريقة · {b} رد", "{a} ways · {b} replies"),
    "q_empty": ("اكتب السؤال ورد واحد على الأقل", "Write the question and at least one reply"),
    "insert": ("ضيف", "Insert"),
    "tokens_tip": ("{time} الساعة، {date} التاريخ، {day} اليوم، {name} اسم الكاركتر، {mood} المود.\n"
                   "[dance] [wave] [jump] [sleep] [sit] [focus] بتخلّي الكاركتر يعمل الحركة.",
                   "{time} time, {date} date, {day} weekday, {name} character name, {mood} mood.\n"
                   "[dance] [wave] [jump] [sleep] [sit] [focus] make the character do the action."),
    "try": ("جرّب", "Try"), "try_hint": ("اكتب سؤال وشوف الكاركتر هيرد بإيه", "Type a question to see the reply"),
    "reply_is": ("الرد: {r}", "Reply: {r}"), "action_is": ("  ·  الحركة: {a}", "  ·  Action: {a}"),
    "questions": ("أسئلة أيوه / لأ", "Yes / no questions"),
    "questions_hint": ("كل سطر: السؤال | الرد لو أيوه | الرد لو لأ", "Each line: question | reply if yes | reply if no"),
    "lines": ("كلام بيقولوه لوحدهم", "Things they say on their own"),
    "lines_hint": ("سطر لكل جملة، بيقولوها كل شوية", "One per line, said now and then"),
    "suggest_more": ("+ اقترح أكتر", "+ Suggest more"), "save_all": ("احفظ", "Save"),
    "chat_saved": ("اتحفظ ✓ {b} سؤال، {c} جملة", "Saved ✓ {b} questions, {c} lines"),
    "nothing_new": ("مفيش اقتراحات جديدة", "No new suggestions"),
    # settings
    "language": ("لغة الاستوديو", "Studio language"), "lang_hint": ("لغة الشاشات والقوايم", "Language of screens and menus"),
    "run": ("التشغيل", "Startup"),
    "open_start": ("الكاركترز يطلعوا أول ما أفتح البرنامج، والاستوديو يتصغّر",
                   "Characters appear when I open the app, and the studio minimizes"),
    "win_start": ("يفتح لوحده مع الويندوز", "Open with Windows"), "move_size": ("الحركة والحجم", "Movement and size"),
    "wander": ("يفضلوا يتمشوا رايح جاي على الديسكتوب", "Keep walking back and forth on the desktop"),
    "size": ("الحجم", "Size"),
    "q_music": ("الأسئلة والسلام والموسيقى", "Questions, greetings and music"),
    "q_every": ("يسألني سؤال كل كام دقيقة (0 = أبدا)", "Ask me a question every N minutes (0 = never)"),
    "greet_every": ("يسلّم عليّا كل كام دقيقة (0 = أبدا)", "Say hi to me every N minutes (0 = never)"),
    "music_detect": ("اكتشاف الموسيقى", "Music detection"), "extras": ("الإضافات والملفات", "Extras and files"),
    "available": ("متاح", "available"), "open_folder": ("افتح فولدر البرنامج", "Open the app folder"),
    "files_note": ("البيانات في pet_data.json داخل فولدر PixelPal في AppData وبتفضل زي ما هي مع أي تحديث، والأخطاء في pet_error.log", "Data in pet_data.json (AppData\\PixelPal) stays as it is through every update; errors in pet_error.log"),
    "startup_err": ("ما قدرتش أظبط الفتح مع الويندوز: {e}", "Couldn't set open with Windows: {e}"),
    "e_music": ("الموسيقى (pycaw)", "Music (pycaw)"), "e_photo": ("الصور (Pillow)", "Photos (Pillow)"),
    "e_face": ("تحديد الوش (OpenCV)", "Face detection (OpenCV)"),
    # pet menu
    "m_focus": ("ركّز 25 دقيقة", "Start focus (25 min)"), "m_stop_focus": ("وقّف التركيز", "Stop focus"),
    "m_ask": ("اسألني سؤال", "Ask me something"), "m_dance": ("ارقص", "Dance"), "m_wave": ("سلّم", "Wave"),
    "m_jump": ("نط", "Jump"), "m_nap": ("نام شوية", "Take a nap"), "m_mood": ("المود", "Mood"),
    "m_meet": ("روح قابل حد", "Go meet someone"),
    "m_studio": ("افتح الاستوديو", "Open studio"), "m_hide_one": ("خبّي الكاركتر ده", "Hide this character"),
    "m_hide_all": ("خبّي الكل", "Hide all"), "m_quit": ("اقفل البرنامج", "Quit"),
    # v7: pet menu, home
    "m_chat": ("كلّمني", "Talk to me"), "m_perch": ("اطلع اقعد فوق الشباك", "Sit on top of the window"),
    "m_game": ("العب: امسك القهوة", "Play: catch the coffee"), "m_outfit": ("اللبس", "Outfit"),
    "m_focus_n": ("ركّز {m} دقيقة", "Focus {m} min"),
    "q_game": ("امسك القهوة", "Catch coffee"), "q_perch": ("فوق الشباك", "On the window"),
    "game_on": ("فيه لعبة شغالة", "A game is running"),
    "break_left": ("بريك: فاضل {m} دقيقة", "Break: {m} min left"),
    "round_of": ("جولة {a} من {b}", "Round {a} of {b}"),
    "no_window": ("مفيش شباك مناسب يطلع فوقه", "No window to sit on"),
    "hidden_fs": ("مستخبيين عشان فيه حاجة full screen", "Hidden while something is full screen"),
    "season_now": ("المناسبة", "Occasion"),
    # v7: characters
    "char_name_lbl": ("الاسم", "Name"), "save_name": ("احفظ الاسم", "Save name"),
    "intro_lbl": ("بيعرّف نفسه بـ", "Introduces itself with"),
    "intro_hint": ("سيبها فاضية عشان يقول جملة جاهزة. تقدر تكتب {name} و{user}",
                   "Leave empty for a ready line. You can use {name} and {user}"),
    "test_intro": ("جرّب", "Try"),
    "outfits": ("اللبس المحفوظ", "Saved outfits"), "save_outfit": ("احفظ اللبس ده", "Save this outfit"),
    "wear": ("البس", "Wear"), "outfit_name": ("اسم اللبس:", "Outfit name:"),
    "no_outfits": ("مفيش لبس محفوظ", "No saved outfits"),
    "export": ("تصدير", "Export"), "import": ("استيراد", "Import"),
    "export_ok": ("اتصدّر ✓", "Exported ✓"), "import_ok": ("اتضاف '{n}' ✓", "Added '{n}' ✓"),
    "bad_file": ("الملف ده مش مناسب", "This file doesn't fit"),
    "hijab": ("الحجاب", "Hijab"), "c_hijab_color": ("الحجاب", "Hijab"),
    # v7: reminders and stats page
    "nav_rem": ("التذكيرات والإحصائيات", "Reminders & stats"),
    "sub_rem": ("الكاركترز يفكروك بمواعيدك، وتشوف يومك عامل إزاي", "Your characters remind you, and you see how your day went"),
    "reminders": ("التذكيرات", "Reminders"), "new_rem": ("+ تذكير جديد", "+ New reminder"),
    "rem_text": ("هيقولك إيه", "What they'll say"), "rem_type": ("إمتى", "When"),
    "rem_time": ("الساعة (مثلا 14:30)", "Time (e.g. 14:30)"), "rem_date": ("التاريخ (مثلا 2026-12-01)", "Date (e.g. 2026-12-01)"),
    "rem_every": ("كل كام دقيقة", "Every N minutes"), "rem_on": ("شغال", "On"),
    "save_rem": ("احفظ التذكير", "Save reminder"), "test_rem": ("جرّبه دلوقتي", "Try it now"),
    "rem_bad_time": ("اكتب الساعة كده: 14:30", "Write the time like 14:30"),
    "rem_bad_date": ("اكتب التاريخ كده: 2026-12-01", "Write the date like 2026-12-01"),
    "rem_empty": ("اكتب الكلام اللي هيقوله", "Write what they should say"),
    "rem_saved": ("اتحفظ التذكير ✓", "Reminder saved ✓"),
    "rem_hint": ("التذكير بيفضل ظاهر لحد ما تدوس على الكاركتر", "The reminder stays until you click the character"),
    "stats": ("يومك", "Your day"), "st_active": ("وقت الشغل", "Active time"), "st_focus": ("جلسات تركيز", "Focus sessions"),
    "st_focus_min": ("دقايق تركيز", "Focus minutes"), "st_best": ("أعلى سكور (القهوة)", "Best coffee score"),
    "st_chats": ("رسايل للكاركترز", "Messages sent"), "week": ("آخر 7 أيام (ساعات شغل)", "Last 7 days (active hours)"),
    "hm": ("{h} س {m} د", "{h}h {m}m"),
    # v7: settings
    "you": ("انت", "You"), "your_name": ("اسمك (الكاركترز هيندهولك بيه)", "Your name (characters call you by it)"),
    "pomodoro": ("التركيز (Pomodoro)", "Focus (Pomodoro)"), "focus_min": ("مدة التركيز (دقايق)", "Focus length (minutes)"),
    "break_min": ("مدة البريك (دقايق)", "Break length (minutes)"), "rounds": ("عدد الجولات", "Rounds"),
    "behave": ("تصرفات على الديسكتوب", "Desktop behaviour"),
    "hide_fs": ("يستخبوا لما ألعب أو أتفرج full screen", "Hide while a game or video is full screen"),
    "climb": ("يطلعوا يقعدوا فوق الشباك المفتوح أحيانا", "Sometimes sit on top of the open window"),
    "follow_mouse": ("يمشوا ورا الماوس لما يقرب منهم", "Follow the mouse when it comes near"),
    "all_screens": ("يتوزعوا على كل الشاشات", "Spread over all screens"),
    "sounds": ("أصوات بسيطة", "Simple sounds"), "season": ("المناسبات", "Occasions"),
    "season_hint": ("تلقائي = رمضان والعيد بالتاريخ الهجري التقريبي، والتلج في ديسمبر ويناير وفبراير",
                    "Auto = Ramadan and Eid from the approximate Hijri date, snow in December to February"),
    "hotkey": ("Ctrl+Alt+P بيخبّي الكاركترز أو يظهرهم من أي مكان", "Ctrl+Alt+P hides or shows the characters from anywhere"),
    "backups": ("النسخ الاحتياطية", "Backups"),
    "backup_note": ("بياخد نسخة من بياناتك كل يوم، ويحتفظ بآخر 7", "A copy of your data every day, the last 7 are kept"),
    "backup_now": ("خد نسخة دلوقتي", "Back up now"), "restore": ("رجّع نسخة...", "Restore a copy..."),
    "restored": ("رجعت النسخة ✓", "Copy restored ✓"), "backup_done": ("اتاخدت نسخة ✓", "Backup made ✓"),
    "restore_confirm": ("هترجع البيانات للنسخة دي وكل التعديلات اللي بعدها هتروح. متأكد؟",
                        "Your data goes back to this copy and later changes are lost. Sure?"),
    "e_tray": ("أيقونة جنب الساعة (pystray)", "Tray icon (pystray)"),
    "tray_show": ("افتح الاستوديو", "Open studio"), "tray_toggle": ("خبّي / أظهر الكاركترز", "Hide / show characters"),
    "exe_note": ("عايز exe؟ شغّل build_exe.bat اللي جنب البرنامج", "Want an exe? Run build_exe.bat next to the app"),
    "loaded_backup": ("ملف البيانات كان بايظ، فرجعت آخر نسخة احتياطية", "The data file was broken, so the last backup was loaded"),
}
LABELS = {
    "gender": {"male": ("راجل", "Male"), "female": ("ست", "Female")},
    "hair_style": {"short": ("قصير", "Short"), "curly": ("كيرلي", "Curly"), "long": ("طويل", "Long"),
                   "bun": ("كحكة", "Bun"), "spiky": ("منكوش", "Spiky"), "ponytail": ("ديل حصان", "Ponytail"),
                   "buzz": ("زيرو", "Buzz cut"), "hijab": ("حجاب", "Hijab"), "hijab_turban": ("حجاب توربان", "Turban hijab"),
                   "hijab_long": ("خمار طويل", "Long khimar")},
    "facial_hair": {"none": ("من غير", "None"), "beard": ("دقن", "Beard"), "stubble": ("دقن خفيفة", "Stubble"),
                    "mustache": ("شنب", "Mustache")},
    "top_style": {"hoodie": ("هودي", "Hoodie"), "shirt": ("تيشيرت", "T-shirt"), "jacket": ("جاكيت", "Jacket"),
                  "polo": ("بولو", "Polo"), "sweater": ("بلوفر", "Sweater"), "jersey": ("تيشيرت كورة", "Football jersey"),
                  "vest": ("صديري وكرافتة", "Vest and tie"), "galabeya": ("جلابية", "Galabeya"),
                  "suit": ("بدلة", "Suit"), "labcoat": ("بالطو معمل", "Lab coat"), "dress": ("فستان", "Dress"),
                  "abaya": ("عباية", "Abaya"), "chef": ("جاكيت شيف", "Chef jacket"), "uniform": ("بدلة ظابط", "Uniform"),
                  "scrubs": ("لبس العمليات", "Scrubs"), "overalls": ("أفرول عمال", "Overalls"),
                  "pilot": ("قميص طيار", "Pilot shirt"), "firefighter": ("بدلة مطافي", "Firefighter coat"),
                  "apron": ("مريلة", "Apron"), "tracksuit": ("ترينج", "Tracksuit")},
    "bottom_style": {"pants": ("بنطلون", "Pants"), "jeans": ("جينز", "Jeans"), "shorts": ("شورت", "Shorts"),
                     "skirt": ("جيبة", "Skirt"), "long_skirt": ("جيبة طويلة", "Long skirt")},
    "accessory": {"none": ("من غير", "None"), "glasses": ("نضارة", "Glasses"), "cap": ("كاب", "Cap"),
                  "headphones": ("سماعات", "Headphones"), "sunglasses": ("نضارة شمس", "Sunglasses"),
                  "beanie": ("طاقية صوف", "Beanie"), "bow": ("فيونكة", "Hair bow"), "crown": ("تاج", "Crown"),
                  "chef_hat": ("طاقية شيف", "Chef hat"), "hard_hat": ("خوذة مهندس", "Hard hat"),
                  "police_cap": ("كاب ظابط", "Police cap"), "pilot_cap": ("كاب طيار", "Pilot cap"),
                  "nurse_cap": ("طاقية ممرضة", "Nurse cap"), "grad_cap": ("كاب تخرج", "Graduation cap"),
                  "fire_helmet": ("خوذة مطافي", "Fire helmet")},
    "neck": {"none": ("من غير", "None"), "stethoscope": ("سماعة دكتور", "Stethoscope"),
             "lanyard": ("كارنيه", "ID badge"), "medal": ("ميدالية", "Medal"), "camera": ("كاميرا", "Camera"),
             "whistle": ("صفارة", "Whistle")},
    "age": {"adult": ("كبير", "Grown-up"), "kid": ("طفل", "Kid")},
    "pose": {"walk": ("بيتمشوا", "Walk"), "stand": ("واقفين ويتمشوا شوية", "Stand, walk a bit"),
             "sit": ("على المكتب واللابتوب", "At the desk with a laptop"), "chill": ("قاعدين على كرسي", "Sit on a chair"),
             "dance": ("بيرقصوا", "Dance"), "sleep": ("نايمين في السرير", "Sleep in bed"), "wave": ("بيسلّموا", "Wave")},
    "pose_short": {"auto": ("تلقائي", "Auto"), "walk": ("مشي", "Walk"), "stand": ("واقف", "Stand"),
                   "wave": ("سلام", "Wave"), "sit": ("مكتب", "Desk"), "chill": ("كرسي", "Chair"),
                   "dance": ("رقص", "Dance"), "jump": ("نط", "Jump"), "sleep": ("سرير", "Bed"),
                   "chute": ("باراشوت", "Parachute")},
    "action": {"walk": ("المشي", "Walking"), "wave": ("السلام", "Waving"), "sit": ("المكتب", "Desk"),
               "dance": ("الرقص", "Dancing"), "sleep": ("النوم", "Sleeping"), "chill": ("القعدة", "Sitting")},
    "mouth": {"smile": ("مبتسم", "Smile"), "flat": ("عادي", "Neutral"), "frown": ("زعلان", "Frown")},
    "brows": {"none": ("عادي", "Normal"), "sad": ("حزين", "Sad"), "angry": ("متضايق", "Angry")},
    "eyes": {"open": ("مفتوحة", "Open"), "closed": ("مقفولة", "Closed")},
    "trigger": {"manual": ("يدوي (من القايمة)", "Manual (from the menu)"), "back": ("لما ترجع", "When you come back"),
                "window": ("لما تفتح شباك معين", "When a window is open"), "time": ("في ساعات معينة", "At certain hours"),
                "music": ("لما يشتغل صوت", "When sound plays"), "work": ("لما تكون شغال", "When you're active"),
                "idle": ("لما تغيب", "When you're away"), "default": ("الافتراضي", "Default")},
    "trigger_short": {"manual": ("يدوي", "manual"), "back": ("رجوع", "back"), "window": ("شباك", "window"),
                      "time": ("وقت", "time"), "music": ("موسيقى", "music"), "work": ("شغل", "active"),
                      "idle": ("غياب", "away"), "default": ("افتراضي", "default")},
    "music": {"auto": ("تلقائي", "Auto"), "off": ("مقفول", "Off")},
    "size": {"3": ("صغير", "Small"), "4": ("عادي", "Normal"), "5": ("كبير", "Large"), "6": ("كبير جدا", "Huge")},
    "season": {"auto": ("تلقائي", "Auto"), "off": ("مقفول", "Off"), "ramadan": ("رمضان", "Ramadan"),
               "eid": ("العيد", "Eid"), "winter": ("الشتا", "Winter")},
    "repeat": {"daily": ("كل يوم في ساعة معينة", "Every day at a time"), "once": ("مرة واحدة", "Once"),
               "every": ("كل كام دقيقة", "Every N minutes")},
}

TR.update({
    "side_open": ("افتح القائمة", "Open the menu"), "side_close": ("اقفل القائمة", "Close the menu"),
    "ui_style": ("شكل الواجهة", "Style"), "st_clay": ("كلاي", "Clay"), "st_flat": ("كلاسيك", "Classic"),
    "bs_clay": ("كلاي", "Clay"),
    "sb_open": ("مفتوحة", "Open"), "sb_closed": ("أيقونات بس", "Icons only"),
    "nav_look": ("المظهر", "Appearance"),
    "sub_look": ("الثيم والألوان وشكل الواجهة وشكل فقاعة الكلام", "Theme, colours, layout and speech bubble style"),
    "look_theme": ("الثيم", "Theme"),
    "look_theme_hint": ("ألوان Catppuccin: لاتيه فاتح، والتلاتة التانيين غامقين من الأفتح للأغمق. زرار فاتح / غامق "
                        "فوق بيبدّل بين لاتيه والثيم الغامق اللي تختاره هنا.",
                        "Catppuccin colours: Latte is light, the other three are dark (lightest to darkest). The "
                        "Light / Dark switch at the top swaps between Latte and the dark theme you pick here."),
    "light_word": ("فاتح", "Light"), "dark_word": ("غامق", "Dark"),
    "look_accent": ("اللون الأساسي", "Accent colour"),
    "look_accent_hint": ("لون الأزرار والاختيارات والشريط اللي جنب الصفحة المفتوحة",
                         "Colour of buttons, selections and the bar next to the open page"),
    "acc_mauve": ("بنفسجي", "Mauve"), "acc_blue": ("أزرق", "Blue"), "acc_pink": ("بمبي", "Pink"),
    "acc_peach": ("برتقالي", "Peach"), "acc_green": ("أخضر", "Green"), "acc_teal": ("تركواز", "Teal"),
    "acc_red": ("أحمر", "Red"), "acc_lavender": ("لافندر", "Lavender"),
    "look_layout": ("شكل الواجهة", "Layout"),
    "ui_size": ("حجم الكلام في الاستوديو", "Studio text size"),
    "sz_small": ("صغير", "Small"), "sz_normal": ("عادي", "Normal"), "sz_large": ("كبير", "Large"),
    "sidebar_mode": ("القائمة الجانبية", "Sidebar"), "sb_full": ("كاملة", "Full"), "sb_compact": ("أيقونات بس", "Icons only"),
    "home_banner": ("بانر الترحيب في الرئيسية", "Home banner"),
    "look_bubble": ("فقاعة الكلام", "Speech bubble"),
    "look_bubble_hint": ("اختار شكل الفقاعة اللي بتظهر فوق الكاركتر. اضغط على أي شكل علشان تستخدمه.",
                         "Choose how the bubble above your character looks. Click a style to use it."),
    "bs_modern": ("مودرن", "Modern"), "bs_comic": ("كوميكس", "Comic"), "bs_pixel": ("بيكسل", "Pixel"),
    "bs_soft": ("ناعم", "Soft"),
    "bubble_size": ("حجم الكلام", "Text size"),
    "bubble_type": ("الكلام يتكتب حرف حرف", "Type the text letter by letter"),
    "bubble_name": ("اسم الكاركتر فوق الكلام", "Show the character's name"),
    "bubble_timer": ("شريط الوقت الفاضل", "Time-left bar"),
    "try_bubble": ("جرّب على سطح المكتب", "Try it on the desktop"),
    "bubble_sample": ("أهلاً! أنا جاهز نشتغل سوا", "Hi! Ready to work together?"),
    "preview_q": ("الشكل ده عاجبك؟", "Do you like this style?"),
    "pc_yes": ("حلو جداً", "Love it"), "pc_no": ("نجرب غيره", "Try another"),
    "pc_yes_say": ("يبقى هنفضل عليه!", "Then we keep it!"), "pc_no_say": ("اختار شكل تاني من صفحة المظهر", "Pick another one on the Appearance page"),
    "reminder_word": ("تذكير", "Reminder"),
    "greet_morning": ("صباح الخير", "Good morning"), "greet_noon": ("يومك سعيد", "Good afternoon"),
    "greet_evening": ("مساء الخير", "Good evening"), "greet_night": ("لسه صاحي؟", "Still up?"),
    "banner_tasks": ("{n} مهام فاضلة", "{n} tasks left"), "banner_no_tasks": ("مفيش مهام", "No tasks"),
    "banner_pets": ("{n} على سطح المكتب", "{n} on the desktop"),
    "look_saved": ("اتغير الشكل", "Look updated"),

    # top bar, theme, help
    "light": ("فاتح", "Light"), "dark": ("غامق", "Dark"), "help": ("مساعدة", "Help"),
    "nav_addons": ("الإضافات", "Add-ons"),
    "sub_addons": ("كل الإضافات في مكان واحد: شغّلها أو اقفلها، ودوس على أي واحدة عشان تجربها",
                   "Every add-on in one place: switch it on or off, and click one to try it"),
    # add-on names and descriptions
    "ad_weather": ("الطقس", "Weather"),
    "add_weather": ("يلبس جاكيت لما الجو يبرد، وياخد شمسية لما تمطر (من النت)",
                    "Wears a jacket when it's cold and holds an umbrella when it rains (from the internet)"),
    "ad_prayer": ("مواعيد الصلاة", "Prayer times"),
    "add_prayer": ("يفكرك بكل صلاة في ميعادها حسب مدينتك", "Reminds you of each prayer on time for your city"),
    "ad_todo": ("قايمة المهام", "To-do list"),
    "add_todo": ("اكتب مهامك، ويفرح ويحتفل لما تخلّص واحدة", "Write your tasks; it celebrates when you finish one"),
    "ad_typing": ("يكتب معاك", "Types along"),
    "add_typing": ("لما تكتب بسرعة يقعد على اللابتوب ويكتب معاك", "When you type fast it sits at the laptop and types too"),
    "ad_lid": ("سلام وأهلا", "Bye and hello"),
    "add_lid": ("لما تقفل اللابتوب يقولك سلام، ولما تفتحه يرحب بيك",
                "Says bye when you close the laptop and welcomes you when you open it"),
    "ad_battery": ("البطارية", "Battery"),
    "add_battery": ("لما البطارية تقل يتعب ويقولك اشحن، ولما تشحن يفرح",
                    "Gets tired and asks you to charge when the battery is low, happy when you plug in"),
    "ad_net": ("النت", "Internet"),
    "add_net": ("لما النت يقطع يحتار ويقولك، ولما يرجع يفرح", "Gets confused when the internet drops, happy when it's back"),
    "ad_night": ("البيجامة بالليل", "Pajamas at night"),
    "add_night": ("بالليل يلبس بيجامة ومعاه لمبة، والصبح يرجع للبسه", "Wears pajamas with a lamp at night, normal clothes in the morning"),
    "ad_shake": ("يدوخ وينط", "Dizzy and jump"),
    "add_shake": ("لو هزّيت الماوس جامد جنبه يدوخ، ولو دوست عليه دوستين ينط",
                  "Gets dizzy if you shake the mouse next to it, jumps when you double-click it"),
    "ad_files": ("يعلّق على الملفات", "Comments on files"),
    "add_files": ("اسحب ملف وسيبه عليه، يقرا اسمه ويعلّق عليه", "Drop a file on it and it reads the name and comments"),
    "ad_morning": ("سؤال الصبح", "Morning question"),
    "add_morning": ("أول مرة تفتح الجهاز في اليوم يسألك مزاجك عامل إيه، ويختار المود حسب ردك",
                    "The first time you use the computer each day it asks how you feel and picks the mood"),
    "ad_student": ("وضع الطالب", "Student mode"),
    "add_student": ("ملخص الأخبار ومواعيدك من الكالندر", "News headlines and your calendar events"),
    "st_title": ("وضع الطالب", "Student mode"),
    "st_news": ("الأخبار", "News"), "st_news_hint": ("عنوان RSS (سيبه فاضي = أخبار جوجل)", "RSS address (empty = Google News)"),
    "st_ics": ("رابط الكالندر (iCal)", "Calendar link (iCal)"),
    "st_ics_hint": ("من Google Calendar: الإعدادات ← الكالندر بتاعك ← «العنوان السري بتنسيق iCal». الكاركتر يفكرك قبل كل ميعاد بـ 10 دقايق.",
                    "In Google Calendar: Settings → your calendar → «Secret address in iCal format». Your character reminds you 10 minutes before each event."),
    "st_morning": ("يقولي أهم الأخبار أول اليوم", "Tell me the headlines each morning"),
    "st_tell_news": ("📰  قولي الأخبار دلوقتي", "📰  Tell me the news now"),
    "st_tell_cal": ("📅  مواعيدي النهارده", "📅  My events today"),
    "st_save": ("حفظ", "Save"), "st_saved": ("اتحفظ ✓", "Saved ✓"),
    "st_loading": ("بجيب…", "Loading…"), "st_none": ("مفيش", "Nothing"),
    "move_title": ("نقل الإعدادات", "Move your settings"),
    "move_hint": ("ملف واحد فيه الكاركترز وشكلهم والمظهر والمودات والشات والعادات. افتحه على أي جهاز تاني. مفتاح الذكاء الاصطناعي مش بيتحفظ فيه.",
                  "One file with your characters, their looks, the appearance, moods, chat and habits. Open it on any other computer. Your AI key is not included."),
    "move_export": ("⤴  صدّر كل الإعدادات", "⤴  Export everything"), "move_import": ("⤵  استورد إعدادات", "⤵  Import settings"),
    "move_done": ("اتصدّر في {p}", "Exported to {p}"), "move_confirm": ("هيتغير كل حاجة بالإعدادات اللي في الملف (هعمل نسخة احتياطية الأول). أكمل؟",
                                                                      "Everything will be replaced by the file (a backup is made first). Continue?"),
    "move_bad": ("الملف ده مش ملف إعدادات Pixel Pal", "This is not a Pixel Pal settings file"),
    "move_ok": ("اتنقلت الإعدادات ✓", "Settings imported ✓"),
    "ad_games": ("الألعاب", "Games"),
    "add_games": ("XO معاه، واضرب الباج، وامسك القهوة", "Tic-tac-toe with it, Squash the bug and Catch the coffee"),
    "addons_list": ("الإضافات", "Add-ons"), "try_hint": ("دوس على أي إضافة عشان تجربها دلوقتي", "Click an add-on to try it now"),
    # city, weather, prayer
    "city": ("مدينتك", "Your city"), "city_hint": ("للطقس ومواعيد الصلاة", "For the weather and prayer times"),
    "other_city": ("مدينة تانية...", "Another city..."), "search": ("دوّر", "Search"),
    "searching": ("بدوّر...", "Searching..."), "city_not_found": ("مالقيتش المدينة دي، أو مفيش نت", "City not found, or no internet"),
    "city_saved": ("اتحفظت المدينة ✓", "City saved ✓"), "no_city": ("اختار مدينتك الأول", "Pick your city first"),
    "weather_now": ("الطقس دلوقتي", "Weather now"), "weather_na": ("لسه مفيش بيانات", "No data yet"),
    "weather_off": ("الطقس مقفول", "Weather is off"), "update_now": ("حدّث", "Update"),
    "cold_at": ("الجاكيت: لما الحرارة تنزل لحد (°م) أو أقل", "Jacket: when it is this many °C or colder"),
    "cold_hint": ("الكاركتر يلبس جاكيت في الجو البارد، وده حسب الطقس اللي بيتجاب من النت.",
                  "The character wears a jacket in cold weather, based on the weather from the internet."),
    "night_sum": ("البيجامة والنوم: من {a} لحد {b}. الكاركتر بيلبس بيجامة وينام في الفترة دي، ويصحى بعدها.",
                  "Pajamas and sleep: from {a} to {b}. The character wears pajamas and sleeps in this time, then wakes up."),
    "night_from": ("البيجامة: تبدأ الساعة (20 = 8 بالليل)", "Pajamas: start hour (20 = 8 pm)"),
    "night_to": ("البيجامة: تخلص الساعة (6 = 6 الصبح)", "Pajamas: end hour (6 = 6 am)"),
    "next_prayer": ("الصلاة الجاية", "Next prayer"), "prayer_today": ("مواعيد الصلاة النهارده", "Today's prayer times"),
    "w_clear": ("صافي", "clear"), "w_cloudy": ("غيوم", "cloudy"), "w_fog": ("شبورة", "foggy"), "w_rain": ("مطر", "rainy"),
    "w_storm": ("عاصفة", "stormy"), "w_snow": ("تلج", "snowy"), "w_unknown": ("—", "—"),
    "p_fajr": ("الفجر", "Fajr"), "p_sunrise": ("الشروق", "Sunrise"), "p_dhuhr": ("الظهر", "Dhuhr"),
    "p_asr": ("العصر", "Asr"), "p_maghrib": ("المغرب", "Maghrib"), "p_isha": ("العشاء", "Isha"),
    # to-do
    "todo": ("المهام", "To-do"), "todo_ph": ("اكتب مهمة جديدة واضغط Enter...", "Write a new task and press Enter..."),
    "todo_add": ("ضيف", "Add"), "todo_clear": ("امسح اللي خلص", "Clear done"), "todo_empty": ("مفيش مهام، ضيف واحدة", "No tasks yet, add one"),
    "todo_left": ("فاضل {n} · خلصت {d}", "{n} left · {d} done"), "no_tasks": ("مفيش مهام", "No tasks"),
    # games
    "games": ("الألعاب", "Games"), "g_xo": ("XO معاه", "Tic-tac-toe"), "g_bug": ("اضرب الباج", "Squash the bug"),
    "g_coffee": ("امسك القهوة", "Catch the coffee"),
    "xo_title": ("XO مع {name}", "Tic-tac-toe with {name}"), "xo_you": ("انت  X", "You  X"), "xo_pet": ("{name}  O", "{name}  O"),
    "xo_draws": ("تعادل", "Draws"), "xo_turn_you": ("دورك، دوس على أي مربع", "Your turn, click a square"),
    "xo_turn_pet": ("{name} بيفكر...", "{name} is thinking..."), "xo_new": ("لعبة جديدة", "New game"),
    "xo_win_you": ("كسبت! 🎉", "You win! 🎉"), "xo_win_pet": ("{name} كسب! 😎", "{name} wins! 😎"), "xo_tie": ("تعادل 🤝", "Draw 🤝"),
    "level": ("المستوى", "Level"), "easy": ("سهل", "Easy"), "normal": ("عادي", "Normal"), "hard": ("صعب", "Hard"),
    "bugs_best": ("أحسن رقم في اضرب الباج", "Best Squash-the-bug score"),
    # chat window
    "chat_ph": ("اكتب رسالتك واضغط Enter...", "Type a message and press Enter..."),
    "chat_with": ("بتكلم {name}", "Chatting with {name}"), "you_word": ("انت", "You"),
    "chat_tip": ("Esc يقفل الشات", "Esc closes the chat"),
    # pet menu
    "m_addons": ("الإضافات", "Add-ons"), "m_xo": ("العب XO", "Play tic-tac-toe"), "m_bug": ("اضرب الباج", "Squash the bug"),
    "m_tasks": ("المهام", "To-do"), "m_weather": ("الجو عامل إيه؟", "How's the weather?"),
    "m_prayer": ("الصلاة الجاية إمتى؟", "When is the next prayer?"),
    # home
    "st_weather": ("الطقس", "Weather"), "st_prayer": ("الصلاة الجاية", "Next prayer"),
    "q_xo": ("العب XO", "Tic-tac-toe"), "q_bug": ("اضرب الباج", "Squash bugs"), "q_tasks": ("المهام", "To-do"),
    # welcome
    "w_title": ("أهلا بيك في Pixel Pal 👋", "Welcome to Pixel Pal 👋"),
    "w_sub": ("كام سؤال صغيرين ونبدأ. تقدر تغيّر أي حاجة بعدين من الإعدادات.",
              "A few quick questions and we're ready. You can change anything later in Settings."),
    "w_name": ("اسمك (الكاركتر هيناديك بيه)", "Your name (the character will call you by it)"),
    "w_char": ("اسم الكاركتر بتاعك", "Your character's name"), "w_gender": ("الكاركتر", "Character"),
    "w_lang": ("اللغة", "Language"), "w_theme": ("الشكل", "Look"), "w_city": ("مدينتك (للطقس والصلاة)", "Your city (weather and prayer)"),
    "w_start": ("يلا نبدأ", "Let's start"), "w_skip": ("تخطي", "Skip"),
    # help
    "help_win": ("إزاي تستخدم Pixel Pal", "How to use Pixel Pal"),
    # settings
    "install_extras": ("ثبّت الإضافات الناقصة", "Install missing extras"),
    "installing": ("بسطّب... ممكن ياخد دقيقة", "Installing... this can take a minute"),
    "installed": ("اتسطبت ✓ اقفل البرنامج وافتحه تاني", "Installed ✓ close and reopen the app"),
    "install_fail": ("ماقدرتش أسطّب. جرّب من الـ Command Prompt: {cmd}", "Couldn't install. Try in Command Prompt: {cmd}"),
    "privacy": ("الخصوصية: الكيبورد بيتعد عدد الضغطات بس ومش بيتسجل اللي بتكتبه. الطقس من Open-Meteo بمدينتك بس، "
                "ومواعيد الصلاة بتتحسب على جهازك.",
                "Privacy: only the number of key presses is counted, never what you type. Weather comes from "
                "Open-Meteo using only your city; prayer times are calculated on your computer."),
    "offline": ("مفيش نت", "Offline"), "battery_word": ("البطارية", "Battery"),
})
LABELS["xo_level"] = {"easy": ("سهل", "Easy"), "normal": ("عادي", "Normal"), "hard": ("صعب", "Hard")}
HELP_TEXT = {
    "ar": [
        ("على سطح المكتب", [
            "ضغطة على الكاركتر: تفتح نافذة الشات بجانبه.",
            "ضغطتين متتاليتين: يقفز.",
            "كليك يمين: قائمة الكاركتر (التركيز، الألعاب، المهام، الطقس، المود، الملابس).",
            "اسحبه بالماوس واتركه: إذا تركته من مكان عالٍ ينزل بالباراشوت، وإذا تركته بجوار كاركتر آخر يتعانقان.",
            "اسحب أي ملف واتركه عليه: يقرأ اسمه ويعلّق عليه. ملف PDF يجعله يذاكر معك ويعطيك تلميحات.",
            "حرّك الماوس بسرعة بجواره: يصيبه الدوار.",
            "Ctrl+Alt+P من أي مكان: إخفاء الكاركترز أو إظهارها.",
        ]),
        ("الشات", [
            "الصلاة: «الفجر امتى؟»، «مواعيد الصلاة النهارده».",
            "الوقت والتاريخ: «الساعة كام في لندن؟»، «النهارده كام هجري؟».",
            "التايمر والمنبه: «تايمر 10 دقايق»، «فكرني بعد 20 دقيقة».",
            "الحسابات والمعادلات: «جذر 144»، «20% من 300»، «2x+3=7».",
            "الألعاب: «يلا نلعب»، ثم اختر اللعبة ومدتها، أو «مسابقة فضاء» مباشرة.",
            "التقويم: «فاضل كام يوم على رمضان؟»، «افتكر إن عندي ميعاد دكتور الخميس الساعة 5».",
            "يمكنك أيضًا محادثة الكاركتر من خانة الشات أعلى كل صفحة.",
        ]),
        ("صفحات الاستوديو", [
            "الرئيسية: الكاركترز، المود الحالي، الطقس والصلاة القادمة.",
            "الكاركترز: الشكل والاسم والتصرفات، ومعرض بأكثر من 70 كاركتر جاهز.",
            "المودات والشات: متى يتغير مود الكاركتر، وما يقوله ويرد به.",
            "التذكيرات والإحصائيات: تذكيراتك وملخص يومك.",
            "يومي: العادات اليومية، يوميات المزاج، الأوسمة، وراحة العين.",
            "التقويم: التاريخ الهجري والميلادي، المناسبات والأعياد، ومواعيدك مع التذكير.",
            "الإضافات: المدينة والطقس والصلاة، المهام، والإضافات الأخرى.",
            "الألعاب: إكس أو، صيد الفراخ، اضرب الباج، امسك القهوة، الذاكرة، والمسابقة.",
            "المظهر والإعدادات: الألوان، الفقاعات، اللغة، والنسخ الاحتياطية.",
        ]),
        ("الخصوصية", [
            "يعمل البرنامج بالكامل على جهازك. يتم عدّ ضغطات الكيبورد فقط، ولا يُسجَّل ما تكتبه.",
            "الطقس من Open-Meteo باستخدام إحداثيات مدينتك فقط، ومواعيد الصلاة تُحسب على جهازك.",
        ]),
    ],
    "en": [
        ("On the desktop", [
            "Click a character: the chat opens next to it.",
            "Double-click: it jumps.",
            "Right-click: its menu (focus, games, to-do, weather, mood, outfit).",
            "Drag and drop it: from high up it floats down with a parachute; next to another character they hug.",
            "Drop any file on it: it reads the name and comments. A PDF makes it study with you and give hints.",
            "Shake the mouse next to it: it gets dizzy.",
            "Ctrl+Alt+P anywhere: hide or show the characters.",
        ]),
        ("Chat", [
            "Prayer: \"when is fajr?\", \"prayer times today\".",
            "Time and date: \"what time is it in London?\", \"what's the Hijri date?\".",
            "Timers and alarms: \"timer 10 minutes\", \"remind me in 20 minutes\".",
            "Maths: \"square root of 144\", \"20% of 300\", \"2x+3=7\".",
            "Games: \"let's play\", then pick a game and its length, or \"space quiz\" directly.",
            "Calendar: \"how many days until Ramadan?\", \"remember I have a dentist on Thursday at 5\".",
            "You can also talk to it from the box at the top of every studio page.",
        ]),
        ("Studio pages", [
            "Home: your characters, the current mood, the weather and the next prayer.",
            "Characters: look, name and behaviour, plus a gallery of more than 70 ready characters.",
            "Moods and chat: when the mood changes, and what the characters say and reply.",
            "Reminders and stats: your reminders and a summary of your day.",
            "My day: daily habits, a mood diary, badges and eye rest.",
            "Calendar: Hijri and Gregorian dates, holidays and occasions, and your events with reminders.",
            "Add-ons: city, weather and prayer times, to-do list and other extras.",
            "Games: XO, chicken shooter, squash the bug, catch the coffee, memory cards and a quiz.",
            "Appearance and Settings: colours, speech bubbles, language and backups.",
        ]),
        ("Privacy", [
            "Everything runs on your computer. Only the number of key presses is counted, never what you type.",
            "Weather comes from Open-Meteo using only your city's coordinates; prayer times are calculated locally.",
        ]),
    ],
}
MOOD_HELP = {
    "ar": {
        "intro": "المودات بتتراجع بالترتيب من فوق لتحت، وأول مود شرطه يتحقق هو اللي بيشتغل. حط المهم فوق "
                 "بالأسهم. ولو مفيش مود شرطه اتحقق، بيشتغل المود الافتراضي.",
        "trig": {
            "manual": ("مبيشتغلش لوحده. انت اللي بتختاره من كليك يمين على الكاركتر أو من الرئيسية.",
                       "مثال: تختار مود «مركّز» قبل ما تبدأ مذاكرة."),
            "back": ("بيشتغل أول ما ترجع للجهاز بعد غياب، لمدة الثواني اللي تكتبها.",
                     "مثال: ١٠ ثواني ← الكاركتر يسلّم عليك ويقولك «وحشتني»."),
            "window": ("بيشتغل لما اسم الشباك اللي قدامك فيه كلمة من الكلمات اللي تكتبها (افصل بينهم بفاصلة).",
                       "مثال: VLC, YouTube ← الكاركتر يقعد يتفرج معاك."),
            "time": ("بيشتغل في الساعات اللي تحددها من اليوم (نظام ٢٤ ساعة).",
                     "مثال: 1-5 ← من ١ بالليل لحد ٥ الصبح الكاركتر ينام."),
            "music": ("بيشتغل لما يكون فيه صوت طالع من الجهاز (أغاني أو فيديو). محتاج مكتبة pycaw.",
                      "مثال: الكاركتر يلبس السماعات ويرقص."),
            "work": ("بيشتغل لما تكون بتستخدم الكيبورد أو الماوس في آخر ٢٠ ثانية.",
                     "مثال: الكاركتر يقعد جنبك ويشتغل معاك."),
            "idle": ("بيشتغل لما ماتلمسش الكيبورد ولا الماوس عدد الدقايق اللي تكتبها.",
                     "مثال: ٥ دقايق ← الكاركتر يتمشى أو ينام."),
            "default": ("بيشتغل لما مفيش ولا مود تاني شرطه اتحقق. لازم يكون في الآخر.",
                        "مثال: الكاركتر يتمشى عادي."),
        },
        "tokens_h": "كلمات بتتبدل في الجمل",
        "tokens": "تقدر تكتب في جمل المود: {name} اسم الكاركتر، {user} اسمك، {time} الساعة، {day} اليوم، "
                  "{date} التاريخ، {mood} اسم المود.",
    },
    "en": {
        "intro": "Moods are checked from the top down; the first one whose condition is true wins. Use the arrows "
                 "to put the important ones first. If none matches, the default mood runs.",
        "trig": {
            "manual": ("Never turns on by itself. You pick it from the character's right-click menu or Home.",
                       "Example: pick \"Focused\" before you start studying."),
            "back": ("Turns on when you come back to the computer after being away, for the seconds you set.",
                     "Example: 10 seconds -> the character waves and says it missed you."),
            "window": ("Turns on when the title of the window in front contains one of your words (comma separated).",
                       "Example: VLC, YouTube -> the character watches with you."),
            "time": ("Turns on during the hours you set (24-hour clock).",
                     "Example: 1-5 -> from 1 to 5 at night the character sleeps."),
            "music": ("Turns on while sound is playing (music or video). Needs the pycaw library.",
                      "Example: the character puts on headphones and dances."),
            "work": ("Turns on when you used the keyboard or mouse in the last 20 seconds.",
                     "Example: the character sits and works next to you."),
            "idle": ("Turns on when you haven't touched the keyboard or mouse for the minutes you set.",
                     "Example: 5 minutes -> the character walks around or naps."),
            "default": ("Runs when no other mood matches. Keep it last.",
                        "Example: the character just walks around."),
        },
        "tokens_h": "Words that get filled in",
        "tokens": "In mood lines you can write: {name} character name, {user} your name, {time}, {day}, {date}, "
                  "{mood} the mood's name.",
    },
}
AR_DAYS = ["الاتنين", "التلات", "الأربع", "الخميس", "الجمعة", "السبت", "الحد"]
EN_DAYS = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]


def set_lang(lang):
    global LANG
    LANG = "en" if lang == "en" else "ar"


RLM = "\u200f"


def rlm(text):
    """Adds right-to-left marks around each Arabic line so dots, colons and brackets land on the correct side
    (Windows draws every label as a left-to-right paragraph otherwise)."""
    text = str(text)
    if not has_ar(text):
        return text
    return "\n".join(RLM + ln.strip(RLM) + RLM for ln in text.split("\n"))


def T(key, **kw):
    pair = TR.get(key)
    s = (pair[0] if LANG == "ar" else pair[1]) if pair else key
    s = s.format(**kw) if kw else s
    return rlm(s) if LANG == "ar" else s


def lab(field, value):
    pair = LABELS.get(field, {}).get(value)
    return (pair[0] if LANG == "ar" else pair[1]) if pair else str(value)


def labels(field):
    return {k: (v[0] if LANG == "ar" else v[1]) for k, v in LABELS[field].items()}


def has_ar(s):
    return bool(re.search(r"[؀-ۿ]", s or ""))


def speech(store):
    return "en" if store.get("speech_lang") == "en" else "ar"


def by_lang(obj, lang):
    """Lines stored as {"ar": [...], "en": [...]} (or an old plain list) -> list for one language."""
    if isinstance(obj, dict):
        return [x for x in obj.get(lang, []) if x]
    if isinstance(obj, list):
        return [x for x in obj if x and has_ar(x) == (lang == "ar")]
    return []


def split_by_lang(items, key=lambda x: x):
    out = {"ar": [], "en": []}
    for it in items or []:
        out["ar" if has_ar(key(it)) else "en"].append(it)
    return out


def user_word(store):
    name = str(store.get("user_name") or "").strip()
    if name:
        return name
    return "صاحبي" if speech(store) == "ar" else "friend"


def fill(text, **kw):
    text = text or ""
    for k, v in kw.items():
        text = text.replace("{" + k + "}", str(v))
    return text


def pick_lang(choice, store):
    """'speech' = the speaking language, 'both' = a random one of Arabic / English."""
    if choice in ("ar", "en"):
        return choice
    if choice == "both":
        return random.choice(LANGS)
    return speech(store)


def say_line(kind, store, **kw):
    pool = SAY.get(kind, {}).get(speech(store), [])
    if not pool:
        return None
    kw.setdefault("user", user_word(store))
    return fill(random.choice(pool), **kw)


def pick(lines):
    lines = [l for l in lines if l]
    return random.choice(lines) if lines else None


def mood_title(m, lang=None):
    lang = lang or LANG
    t = m.get("title") or {}
    return t.get(lang) or t.get("en") or t.get("ar") or m.get("name", "")


def log_error():
    try:
        with open(LOG_PATH, "a", encoding="utf-8") as f:
            f.write(time.strftime("%Y-%m-%d %H:%M:%S") + "\n" + traceback.format_exc() + "\n")
    except OSError:
        pass


# ---------------------------------------------------------------------------
# Data
# ---------------------------------------------------------------------------
def new_character(preset="male"):
    cfg = copy.deepcopy(DEFAULT_PARTS)
    cfg.update(PRESETS.get(preset, {}))
    cfg.update(copy.deepcopy(DEFAULT_BEHAVIOR))
    return cfg


DEFAULT_REMINDERS = [
    {"text": "متنساش تشرب مية", "type": "every", "every": 60, "time": "", "date": "", "on": False},
    {"text": "قوم اتمشى شوية وافرد ضهرك", "type": "every", "every": 50, "time": "", "date": "", "on": False},
]


ADDON_KEYS = ["weather", "prayer", "todo", "typing", "lid", "battery", "net", "night", "shake", "files",
              "morning", "games", "student"]
DEFAULT_ADDONS = {k: k != "student" for k in ADDON_KEYS}


def default_store():
    return {
        "version": STORE_VERSION,
        "active": "Me",
        "characters": {"Me": new_character("male")},
        "moods": copy.deepcopy(DEFAULT_MOODS),
        "chat": copy.deepcopy(DEFAULT_CHAT),
        "lines": copy.deepcopy(DEFAULT_LINES),
        "questions": copy.deepcopy(DEFAULT_QUESTIONS),
        "start_on_open": True,
        "music_detect": "auto",
        "size": 4,
        "wander": True,
        "question_every": 20,
        "greet_every": 8,
        "lang": "ar",
        "speech_lang": "ar",
        "user_name": "",
        "focus_min": 25,
        "break_min": 5,
        "rounds": 4,
        "hide_fullscreen": True,
        "climb": True,
        "follow_mouse": True,
        "all_screens": False,
        "sounds": True,
        "season": "auto",
        "reminders": copy.deepcopy(DEFAULT_REMINDERS),
        "stats": {},
        "theme": "light",
        "dark_flavor": "navy",
        "accent": "mauve",
        "ui_scale": "normal",
        "sidebar": "compact",
        "ui_style": "clay",
        "v12_seen": True,
        "home_banner": True,
        "bubble_style": "clay",
        "bubble_size": "normal",
        "bubble_type": True,
        "bubble_name": True,
        "bubble_timer": True,
        "city": {"name": "", "name_en": "", "lat": None, "lon": None},
        "addons": dict(DEFAULT_ADDONS),
        "cold_c": 16,
        "night_from": 22,
        "night_to": 6,
        "todos": [],
        "last_morning": "",
        "welcome_done": False,
        "xo_score": {"me": 0, "pet": 0, "draw": 0},
        "xo_level": "normal",
    }


def split_alts(s, sep):
    return [x.strip() for x in str(s).split(sep) if x.strip()]


def norm_chat(chat):
    """Any older chat format -> {"ar": [{"q": [...], "a": [...]}], "en": [...]}, with the new defaults merged in."""
    out = {"ar": [], "en": []}
    if isinstance(chat, list):
        old_default = all(isinstance(p, (list, tuple)) and p and p[0] in OLD_CHAT_QS for p in chat)
        if not old_default:
            for p in chat:
                if isinstance(p, (list, tuple)) and len(p) >= 2:
                    item = {"q": split_alts(p[0], "/"), "a": split_alts(p[1], "|")}
                    if item["q"] and item["a"]:
                        out["ar" if has_ar(p[0]) else "en"].append(item)
    elif isinstance(chat, dict):
        for lang in LANGS:
            for it in chat.get(lang, []) or []:
                if isinstance(it, dict):
                    q = [x for x in it.get("q", []) if str(x).strip()]
                    a = [x for x in it.get("a", []) if str(x).strip()]
                    if q:
                        out[lang].append({"q": q, "a": a})
        return out
    for lang in LANGS:
        have = {normalize_ar(q) for it in out[lang] for q in it["q"]}
        for it in DEFAULT_CHAT[lang]:
            if not any(normalize_ar(q) in have for q in it["q"]):
                out[lang].append(copy.deepcopy(it))
    return out


def norm_lines(lines, defaults):
    if isinstance(lines, dict):
        return {lang: [x for x in lines.get(lang, []) if x] for lang in LANGS}
    out = split_by_lang(lines)
    for lang in LANGS:
        out[lang] = list(dict.fromkeys(out[lang] + defaults[lang]))
    return out


def norm_questions(qs):
    if isinstance(qs, dict):
        return {lang: [list(q) for q in qs.get(lang, []) if isinstance(q, (list, tuple)) and len(q) == 3]
                for lang in LANGS}
    out = split_by_lang([list(q) for q in qs or [] if isinstance(q, (list, tuple)) and len(q) == 3],
                        key=lambda q: q[0])
    for lang in LANGS:
        have = {q[0] for q in out[lang]}
        out[lang] += [list(q) for q in DEFAULT_QUESTIONS[lang] if q[0] not in have]
    return out


def norm_moods(moods, saved, version):
    defaults = {d["name"]: d for d in DEFAULT_MOODS}
    old = []
    for m in moods or []:
        if not isinstance(m, dict) or not m.get("name") or not isinstance(m.get("trigger"), dict):
            continue
        m = dict(m)
        if version < 3:
            if m["name"] in ("working", "calm") and m.get("pose") in ("sit", "stand"):
                m["pose"] = "walk"
            if m["name"] == "watching" and m.get("pose") == "sit":
                m["pose"] = "chill"
        if version < 4 and m["name"] == "excited":
            m["headphones"] = True
        d = defaults.get(m["name"])
        if not isinstance(m.get("title"), dict):
            m["title"] = copy.deepcopy(d["title"]) if d else {"ar": m["name"], "en": m["name"]}
        if not isinstance(m.get("lines"), dict):
            split = split_by_lang(m.get("lines") or [])
            if d:
                for lang in LANGS:
                    split[lang] = list(dict.fromkeys(split[lang] + d["lines"][lang]))
            m["lines"] = split
        for k, v in (d or DEFAULT_MOODS[-1]).items():
            m.setdefault(k, copy.deepcopy(v))
        old.append(m)
    if version < 4:
        names = {m["name"] for m in old}
        result = []
        for d in DEFAULT_MOODS:
            if d["name"] in names:
                result.append(next(m for m in old if m["name"] == d["name"]))
            else:
                result.append(copy.deepcopy(d))
        customs = [m for m in old if m["name"] not in defaults]
        at = next((i for i, m in enumerate(result) if m["trigger"]["type"] == "default"), len(result))
        result[at:at] = customs
        wake = saved.get("wake_lines") or []
        back = next((m for m in result if m["trigger"]["type"] == "back"), None)
        if back is not None and wake:
            for lang, items in split_by_lang(wake).items():
                back["lines"][lang] = list(dict.fromkeys(back["lines"][lang] + items))
        return result
    return old or copy.deepcopy(DEFAULT_MOODS)


def norm_character(cfg, name, active, version, count):
    if not isinstance(cfg, dict):
        cfg = {}
    g = cfg.get("gender")
    cfg["gender"] = "female" if g in ("girl", "female") else "male"
    for k in ("species", "fur", "fur2", "pattern"):
        cfg.pop(k, None)
    if cfg.get("accessory") not in ACCESSORIES:
        cfg["accessory"] = "none"
    if cfg.get("neck", "none") not in NECKS:
        cfg["neck"] = "none"
    if cfg.get("age", "adult") not in AGES:
        cfg["age"] = "adult"
    for key, allowed, fallback in (("hair_style", HAIR_STYLES, "short"), ("top_style", TOP_STYLES, "hoodie"),
                                   ("bottom_style", BOTTOM_STYLES, "pants"), ("facial_hair", FACIAL_HAIR, "none")):
        if key in cfg and cfg[key] not in allowed:
            cfg[key] = fallback
    if not isinstance(cfg.get("outfits"), dict):
        cfg["outfits"] = {}
    if not isinstance(cfg.get("intro"), str):
        cfg["intro"] = ""
    if version < 3:
        cfg["on_desktop"] = (name == active) or count == 1
    for k, v in DEFAULT_PARTS.items():
        cfg.setdefault(k, v)
    for k, v in DEFAULT_BEHAVIOR.items():
        cfg.setdefault(k, copy.deepcopy(v))
    if not isinstance(cfg.get("actions"), dict):
        cfg["actions"] = {}
    for k in ACTION_KEYS:
        cfg["actions"].setdefault(k, True)
    return cfg


LOAD_NOTE = []


def _read_json(path):
    with open(path, encoding="utf-8") as f:
        data = json.load(f)
    if not isinstance(data, dict):
        raise ValueError("bad data")
    return data


def list_backups():
    try:
        names = sorted((n for n in os.listdir(BACKUP_DIR) if n.startswith("pet_data_") and n.endswith(".json")),
                       reverse=True)
    except OSError:
        return []
    return [os.path.join(BACKUP_DIR, n) for n in names]


def make_backup(force=False):
    """Copies pet_data.json into pet_backups once a day (or now), keeping the last 7 copies."""
    if not os.path.exists(DATA_PATH):
        return None
    os.makedirs(BACKUP_DIR, exist_ok=True)
    stamp = time.strftime("%Y-%m-%d_%H%M%S") if force else time.strftime("%Y-%m-%d")
    path = os.path.join(BACKUP_DIR, f"pet_data_{stamp}.json")
    if not force and any(os.path.basename(p).startswith(f"pet_data_{stamp}") for p in list_backups()):
        return None
    _read_json(DATA_PATH)                      # never back up a broken file
    with open(DATA_PATH, "rb") as src, open(path, "wb") as dst:
        dst.write(src.read())
    for old in list_backups()[7:]:
        try:
            os.remove(old)
        except OSError:
            pass
    return path


def protect_data_on_update():
    """First start after an update: bring old data along and keep a safe copy of it.
    1) If the data folder is new but an older pet_data.json sits next to the program, copy it over.
    2) If the version changed since the last start, copy pet_data.json to pet_backups/before_update_<old>.json."""
    try:
        if DATA_DIR != HERE and not os.path.exists(DATA_PATH):
            old = os.path.join(HERE, "pet_data.json")
            if os.path.exists(old):
                _read_json(old)
                with open(old, "rb") as src, open(DATA_PATH, "wb") as dst:
                    dst.write(src.read())
                old_bk = os.path.join(HERE, "pet_backups")
                if os.path.isdir(old_bk) and not os.path.isdir(BACKUP_DIR):
                    import shutil
                    shutil.copytree(old_bk, BACKUP_DIR)
        ver_file = os.path.join(DATA_DIR, "last_version.txt")
        last = ""
        if os.path.exists(ver_file):
            with open(ver_file, encoding="utf-8") as f:
                last = f.read().strip()
        if last != APP_VERSION:
            if os.path.exists(DATA_PATH):
                os.makedirs(BACKUP_DIR, exist_ok=True)
                tag = re.sub(r"[^A-Za-z0-9_.-]", "", last) or "old"
                _read_json(DATA_PATH)
                dst = os.path.join(BACKUP_DIR, f"before_update_{tag}_to_{APP_VERSION}.json")
                with open(DATA_PATH, "rb") as src, open(dst, "wb") as out:
                    out.write(src.read())
            with open(ver_file, "w", encoding="utf-8") as f:
                f.write(APP_VERSION)
    except Exception:
        try:
            log_error()
        except Exception:
            pass


def load_store():
    protect_data_on_update()
    store = default_store()
    saved, version = {}, STORE_VERSION
    try:
        try:
            saved = _read_json(DATA_PATH)
        except (ValueError, json.JSONDecodeError, TypeError):
            for path in list_backups():          # broken file: use the newest good backup
                try:
                    saved = _read_json(path)
                    LOAD_NOTE.append("loaded_backup")
                    break
                except (OSError, ValueError, json.JSONDecodeError, TypeError):
                    continue
            else:
                raise
        version = int(saved.get("version", 1))
        store.update({k: v for k, v in saved.items() if k != "version"})   # keep newer keys too (AI key, habits...)
    except (OSError, ValueError, json.JSONDecodeError, TypeError):
        saved = {}
        try:
            with open(OLD_CHARACTER_PATH, encoding="utf-8") as f:
                old = json.load(f)
            store["characters"]["Me"].update({k: old[k] for k in DEFAULT_PARTS if k in old})
        except (OSError, ValueError, json.JSONDecodeError):
            pass
    try:
        if not isinstance(store["characters"], dict) or (not store["characters"] and not saved):
            store["characters"] = {"Me": new_character("male")}
        n = len(store["characters"])
        store["characters"] = {name: norm_character(cfg, name, saved.get("active"), version, n)
                               for name, cfg in store["characters"].items()}
        store["moods"] = norm_moods(store["moods"], saved, version)
        store["chat"] = norm_chat(store["chat"])
        store["lines"] = norm_lines(store["lines"], DEFAULT_LINES)
        store["questions"] = norm_questions(store["questions"])
    except Exception:
        log_error()
        keep = store.get("characters") if isinstance(store.get("characters"), dict) else None
        store = default_store()
        if keep:
            store["characters"] = keep
    if store.get("speech_lang") not in LANGS:
        store["speech_lang"] = "ar"
    if store.get("season") not in SEASONS:
        store["season"] = "auto"
    if not isinstance(store.get("stats"), dict):
        store["stats"] = {}
    rems = store.get("reminders")
    store["reminders"] = [norm_reminder(r) for r in rems if isinstance(r, dict)] if isinstance(rems, list) else []
    for key, lo, hi, dflt in (("focus_min", 1, 240, 25), ("break_min", 1, 60, 5), ("rounds", 1, 12, 4)):
        try:
            store[key] = int(min(hi, max(lo, float(store.get(key, dflt)))))
        except (TypeError, ValueError):
            store[key] = dflt
    for m in store["moods"]:
        m.setdefault("headphones", False)
        m.setdefault("speed", 1.0)
    norm_v10(store)
    if store["active"] not in store["characters"]:
        store["active"] = next(iter(store["characters"]), "")
    store["version"] = STORE_VERSION
    return store


def norm_v10(store):
    """Fills in the v10 settings (theme, city, add-ons, to-do list) for data from older versions."""
    if store.get("theme") not in ("light", "dark"):
        store["theme"] = "light"
    city = store.get("city") if isinstance(store.get("city"), dict) else {}
    store["city"] = {"name": str(city.get("name") or ""), "name_en": str(city.get("name_en") or ""),
                     "lat": city.get("lat"), "lon": city.get("lon"), "country": str(city.get("country") or "EG"),
                     "tz": str(city.get("tz") or ""), "std": city.get("std", 2)}
    add = store.get("addons") if isinstance(store.get("addons"), dict) else {}
    store["addons"] = {k: bool(add.get(k, k != "student")) for k in ADDON_KEYS}
    todos = store.get("todos") if isinstance(store.get("todos"), list) else []
    store["todos"] = [{"text": str(t.get("text", "")).strip(), "done": bool(t.get("done")),
                       "at": float(t.get("at") or 0), "done_at": float(t.get("done_at") or 0)}
                      for t in todos if isinstance(t, dict) and str(t.get("text", "")).strip()]
    for key, lo, hi, dflt in (("cold_c", -20, 35, 16), ("night_from", 0, 23, 22), ("night_to", 0, 23, 6)):
        try:
            store[key] = int(min(hi, max(lo, float(store.get(key, dflt)))))
        except (TypeError, ValueError):
            store[key] = dflt
    sc = store.get("xo_score") if isinstance(store.get("xo_score"), dict) else {}
    store["xo_score"] = {k: int(sc.get(k, 0) or 0) for k in ("me", "pet", "draw")}
    if store.get("xo_level") not in ("easy", "normal", "hard"):
        store["xo_level"] = "normal"
    store["welcome_done"] = bool(store.get("welcome_done"))
    norm_v13(store)
    store["last_morning"] = str(store.get("last_morning") or "")
    norm_v11(store)


LOOK_CHOICES = {
    "dark_flavor": ("navy", "frappe", "macchiato", "mocha"),
    "accent": ("mauve", "blue", "pink", "peach", "green", "teal", "red", "lavender"),
    "ui_scale": ("small", "normal", "large"),
    "sidebar": ("full", "compact"),
    "bubble_style": ("clay", "modern", "comic", "pixel", "soft"),
    "ui_style": ("clay", "glass", "flat"),
    "bubble_size": ("small", "normal", "large"),
}


def norm_v16(store):
    """v16: habits, mood diary, achievements, eye rest, student mode."""
    hb = store.get("habits")
    if not isinstance(hb, list):
        hb = [dict(h, log={}) for h in DEFAULT_HABITS]
    clean = []
    for h in hb:
        if not isinstance(h, dict):
            continue
        h.setdefault("icon", "✅")
        h.setdefault("ar", h.get("en", "عادة"))
        h.setdefault("en", h.get("ar", "Habit"))
        try:
            h["target"] = max(1, min(30, int(h.get("target", 1))))
            h["every"] = max(0, min(600, int(h.get("every", 0))))
        except (TypeError, ValueError):
            h["target"], h["every"] = 1, 0
        if not isinstance(h.get("log"), dict):
            h["log"] = {}
        if len(h["log"]) > 400:
            for k in sorted(h["log"])[:-400]:
                del h["log"][k]
        clean.append(h)
    store["habits"] = clean
    if not isinstance(store.get("mood_diary"), dict):
        store["mood_diary"] = {}
    if not isinstance(store.get("achievements"), dict):
        store["achievements"] = {}
    if not isinstance(store.get("flags"), dict):
        store["flags"] = {}
    store["eye_rest"] = bool(store.get("eye_rest", True))
    try:
        store["eye_every"] = max(5, min(120, int(store.get("eye_every", 20))))
    except (TypeError, ValueError):
        store["eye_every"] = 20
    store["pomo_cheer"] = bool(store.get("pomo_cheer", True))
    if not isinstance(store.get("events"), list):
        store["events"] = []
    store["events"] = [e for e in store["events"] if isinstance(e, dict) and e.get("date") and e.get("title")]
    for e in store["events"]:
        e.setdefault("time", "")
        e.setdefault("repeat", "once")
        e.setdefault("remind", 30)
        e.setdefault("icon", "📌")
    try:
        store["hijri_adjust"] = max(-2, min(2, int(store.get("hijri_adjust", 0))))
    except (TypeError, ValueError):
        store["hijri_adjust"] = 0
    for k in ("cal_eg", "cal_christian", "cal_announce"):
        store[k] = bool(store.get(k, True))
    store["news_on"] = bool(store.get("news_on", False))
    store["news_url"] = str(store.get("news_url") or "")
    store["ics_url"] = str(store.get("ics_url") or "")


def norm_v13(store):
    norm_v16(store)
    if store.get("lantern") not in ("hold", "stand", "off"):
        store["lantern"] = "hold"
    if store.get("art") not in ("hd", "pixel"):
        store["art"] = "hd"
    ART["hd"] = store["art"] == "hd"


def norm_v11(store):
    """Fills in the v11 look settings (themes, accent colour, bubble style) for data from older versions."""
    for key, options in LOOK_CHOICES.items():
        if store.get(key) not in options:
            store[key] = {"dark_flavor": "navy", "accent": "mauve", "ui_scale": "normal", "sidebar": "compact",
                          "bubble_style": "clay", "bubble_size": "normal", "ui_style": "clay"}[key]
    for key in ("home_banner", "bubble_type", "bubble_name", "bubble_timer"):
        store[key] = bool(store.get(key, True))
    if not store.get("v22_navy"):             # v22: the dark theme becomes "Night navy" with blue buttons, once
        store["v22_navy"] = True
        store["dark_flavor"] = "navy"
        if store.get("accent", "mauve") == "mauve":
            store["accent"] = "blue"
    if not store.get("v13_seen"):            # first start of v13: more lines and questions, new settings
        store["v13_seen"] = True
        try:
            for lang in LANGS:
                have = set(store["lines"].get(lang, []))
                store["lines"].setdefault(lang, []).extend(l for l in DEFAULT_LINES[lang] if l not in have)
                haveq = {q[0] for q in store["questions"].get(lang, [])}
                store["questions"].setdefault(lang, []).extend(list(q) for q in DEFAULT_QUESTIONS[lang]
                                                               if q[0] not in haveq)
        except Exception:
            log_error()
    store["lines_every"] = float(store.get("lines_every", 4) if isinstance(store.get("lines_every", 4), (int, float))
                                 else 4)
    store["lines_lang"] = store.get("lines_lang") if store.get("lines_lang") in ("speech", "ar", "en", "both") \
        else "speech"
    store["questions_lang"] = store.get("questions_lang") if store.get("questions_lang") in (
        "speech", "ar", "en", "both") else "speech"
    if not store.get("v12_seen"):            # first start of v12: switch to the new Clay look once
        store["ui_style"] = "clay"
        store["sidebar"] = "compact"
        store["bubble_style"] = "clay"
        store["v12_seen"] = True


def norm_reminder(r):
    out = {"text": str(r.get("text", "")).strip(), "type": r.get("type") if r.get("type") in REPEATS else "daily",
           "time": str(r.get("time", "")).strip(), "date": str(r.get("date", "")).strip(), "on": bool(r.get("on", True))}
    try:
        out["every"] = max(1, int(float(r.get("every", 60))))
    except (TypeError, ValueError):
        out["every"] = 60
    return out


def parse_clock(text):
    m = re.fullmatch(r"\s*(\d{1,2})[:.](\d{2})\s*", str(text or ""))
    if not m:
        return None
    h, mi = int(m.group(1)), int(m.group(2))
    return (h, mi) if h < 24 and mi < 60 else None


def parse_date(text):
    try:
        return time.strptime(str(text).strip(), "%Y-%m-%d")
    except ValueError:
        return None


def reminder_due(r, now, last):
    """True when reminder r should fire at time `now` (epoch), given the last time it fired."""
    if not r.get("on") or not r.get("text"):
        return False
    lt = time.localtime(now)
    if r["type"] == "every":
        start = last or r.get("_start") or now
        return now - start >= r["every"] * 60
    hm = parse_clock(r.get("time"))
    if not hm or (lt.tm_hour, lt.tm_min) != hm:
        return False
    if last and now - last < 120:
        return False
    if r["type"] == "once":
        d = parse_date(r.get("date"))
        return d is not None and (d.tm_year, d.tm_mon, d.tm_mday) == (lt.tm_year, lt.tm_mon, lt.tm_mday)
    return True


def calendar_days(y, m):
    nxt = (y + (m == 12), m % 12 + 1)
    return int(round((time.mktime((nxt[0], nxt[1], 1, 12, 0, 0, 0, 0, -1)) -
                      time.mktime((y, m, 1, 12, 0, 0, 0, 0, -1))) / 86400))


def today_key(t=None):
    return time.strftime("%Y-%m-%d", time.localtime(t or time.time()))


def stats_today(store):
    st = store.setdefault("stats", {})
    day = st.setdefault(today_key(), {})
    for k in ("active", "focus", "focus_min", "chats", "best"):
        day.setdefault(k, 0)
    if len(st) > 60:
        for k in sorted(st)[:-60]:
            del st[k]
    return day


def best_score(store):
    return max([int(d.get("best", 0)) for d in store.get("stats", {}).values()] + [0])


def gregorian_to_hijri(y, m, d):
    """Approximate Hijri date (arithmetic calendar, can differ by a day from the announced one)."""
    jd = (int((1461 * (y + 4800 + int((m - 14) / 12))) / 4) + int((367 * (m - 2 - 12 * int((m - 14) / 12))) / 12)
          - int((3 * int((y + 4900 + int((m - 14) / 12)) / 100)) / 4) + d - 32075)
    l = jd - 1948440 + 10632
    n = int((l - 1) / 10631)
    l = l - 10631 * n + 354
    j = int((10985 - l) / 5316) * int((50 * l) / 17719) + int(l / 5670) * int((43 * l) / 15238)
    l = l - int((30 - j) / 15) * int((17719 * j) / 50) - int(j / 16) * int((15238 * j) / 43) + 29
    hm = int((24 * l) / 709)
    hd = l - int((709 * hm) / 24)
    hy = 30 * n + j - 30
    return hy, hm, hd


import datetime as _dt

HIJRI_MONTHS = (("محرم", "Muharram"), ("صفر", "Safar"), ("ربيع الأول", "Rabi al-Awwal"), ("ربيع الآخر", "Rabi al-Thani"),
                ("جمادى الأولى", "Jumada al-Ula"), ("جمادى الآخرة", "Jumada al-Akhirah"), ("رجب", "Rajab"),
                ("شعبان", "Shaban"), ("رمضان", "Ramadan"), ("شوال", "Shawwal"), ("ذو القعدة", "Dhu al-Qadah"),
                ("ذو الحجة", "Dhu al-Hijjah"))
# key: (Arabic, English, icon, group, major, aliases)
OCCASIONS = {
    "ramadan": ("أول رمضان", "Ramadan begins", "🌙", "islamic", True, ["رمضان", "شهر رمضان", "ramadan"]),
    "qadr": ("ليلة القدر (27 رمضان)", "Laylat al-Qadr (27 Ramadan)", "✨", "islamic", False, ["ليله القدر", "laylat al qadr"]),
    "eid_fitr": ("عيد الفطر", "Eid al-Fitr", "🎉", "islamic", True, ["عيد الفطر", "العيد الصغير", "eid al fitr", "eid fitr"]),
    "arafat": ("وقفة عرفات", "Day of Arafah", "🕋", "islamic", False, ["عرفه", "وقفه عرفات", "يوم عرفه", "الوقفه", "arafah", "arafat"]),
    "eid_adha": ("عيد الأضحى", "Eid al-Adha", "🐑", "islamic", True, ["عيد الاضحي", "العيد الكبير", "eid al adha", "eid adha"]),
    "hijri_ny": ("رأس السنة الهجرية", "Islamic New Year", "🌙", "islamic", False, ["راس السنه الهجريه", "السنه الهجريه الجديده", "islamic new year", "hijri new year"]),
    "ashura": ("عاشوراء", "Ashura", "🌙", "islamic", False, ["عاشورا", "عاشوراء", "ashura"]),
    "mawlid": ("المولد النبوي الشريف", "The Prophet's Birthday", "🕌", "islamic", True, ["المولد النبوي", "المولد", "mawlid", "prophets birthday"]),
    "isra": ("الإسراء والمعراج", "Isra and Miraj", "🌟", "islamic", False, ["الاسراء والمعراج", "الاسراء", "isra"]),
    "shaban": ("ليلة النصف من شعبان", "Mid-Shaban", "🌕", "islamic", False, ["نص شعبان", "النصف من شعبان"]),
    "new_year": ("رأس السنة الميلادية", "New Year's Day", "🎆", "world", True, ["راس السنه", "السنه الجديده", "راس السنه الميلادي", "new year"]),
    "coptic_xmas": ("عيد الميلاد المجيد", "Coptic Christmas", "🎄", "christian", False, ["عيد الميلاد المجيد", "الكريسماس الشرقي", "coptic christmas"]),
    "jan25": ("عيد الشرطة وثورة 25 يناير", "Police Day / 25 January Revolution", "🎖", "eg", False, ["عيد الشرطه", "ثوره يناير", "25 يناير"]),
    "mother": ("عيد الأم", "Mother's Day (Egypt)", "💐", "eg", True, ["عيد الام", "mothers day", "mother s day"]),
    "easter": ("عيد القيامة", "Coptic Easter", "✝", "christian", False, ["عيد القيامه", "easter"]),
    "sham": ("شم النسيم", "Sham El-Nessim", "🌷", "eg", True, ["شم النسيم", "sham el nessim", "sham elnessim"]),
    "sinai": ("عيد تحرير سيناء", "Sinai Liberation Day", "🎖", "eg", False, ["تحرير سيناء", "عيد سيناء"]),
    "labour": ("عيد العمال", "Labour Day", "🛠", "eg", False, ["عيد العمال", "labour day", "labor day"]),
    "jun30": ("ذكرى 30 يونيو", "30 June Revolution", "🎖", "eg", False, ["30 يونيو"]),
    "jul23": ("عيد ثورة 23 يوليو", "23 July Revolution", "🎖", "eg", False, ["23 يوليو", "ثوره يوليو"]),
    "oct6": ("عيد القوات المسلحة (نصر أكتوبر)", "Armed Forces Day (6 October)", "🎖", "eg", False, ["6 اكتوبر", "نصر اكتوبر", "حرب اكتوبر"]),
    "xmas": ("الكريسماس", "Christmas", "🎄", "christian", False, ["الكريسماس", "كريسماس", "christmas"]),
}
HIJRI_DAYS = {(9, 1): "ramadan", (9, 27): "qadr", (10, 1): "eid_fitr", (10, 2): "eid_fitr+", (10, 3): "eid_fitr+",
              (12, 9): "arafat", (12, 10): "eid_adha", (12, 11): "eid_adha+", (12, 12): "eid_adha+",
              (12, 13): "eid_adha+", (1, 1): "hijri_ny", (1, 10): "ashura", (3, 12): "mawlid", (7, 27): "isra",
              (8, 15): "shaban"}
FIXED_DAYS = {(1, 1): "new_year", (1, 7): "coptic_xmas", (1, 25): "jan25", (3, 21): "mother", (4, 25): "sinai",
              (5, 1): "labour", (6, 30): "jun30", (7, 23): "jul23", (10, 6): "oct6", (12, 25): "xmas"}
OCC_GREET = {
    "ramadan": ("رمضان كريم يا {u}! 🌙 كل سنة وانت طيب", "Ramadan Kareem, {u}! 🌙"),
    "qadr": ("الليلة ليلة 27 رمضان، أكتر من الدعاء ✨", "Tonight may be Laylat al-Qadr ✨"),
    "eid_fitr": ("عيد فطر سعيد يا {u}! 🎉 كل سنة وانت طيب، فين الكحك؟", "Eid Mubarak, {u}! 🎉"),
    "eid_fitr+": ("لسه في العيد! كل سنة وانت طيب 🎉", "Still Eid! Eid Mubarak 🎉"),
    "arafat": ("النهارده وقفة عرفات، صيام مقبول إن شاء الله 🕋", "Today is the Day of Arafah 🕋"),
    "eid_adha": ("عيد أضحى مبارك يا {u}! 🐑 كل سنة وانت طيب", "Eid al-Adha Mubarak, {u}! 🐑"),
    "eid_adha+": ("لسه في العيد الكبير! 🐑 كل سنة وانت طيب", "Still Eid al-Adha! 🐑"),
    "hijri_ny": ("سنة هجرية سعيدة يا {u}! 🌙", "Happy Islamic New Year, {u}! 🌙"),
    "ashura": ("النهارده عاشوراء 🌙", "Today is Ashura 🌙"),
    "mawlid": ("المولد النبوي الشريف النهارده! صلّى الله عليه وسلم 🕌 فين حلاوة المولد؟", "Happy Mawlid! 🕌"),
    "isra": ("ذكرى الإسراء والمعراج النهارده 🌟", "Today is Isra and Miraj 🌟"),
    "shaban": ("الليلة ليلة النصف من شعبان 🌕 رمضان قرّب!", "Mid-Shaban tonight 🌕 Ramadan is close!"),
    "new_year": ("سنة سعيدة يا {u}! 🎆 عايز نحط أهداف السنة الجديدة؟", "Happy New Year, {u}! 🎆"),
    "coptic_xmas": ("عيد ميلاد مجيد لكل إخواتنا 🎄", "Merry Coptic Christmas 🎄"),
    "jan25": ("النهارده عيد الشرطة وذكرى 25 يناير 🎖", "Police Day and 25 January today 🎖"),
    "mother": ("النهارده عيد الأم 💐 كلّم ماما وقولها كل سنة وانتي طيبة", "It's Mother's Day 💐 Call your mum!"),
    "easter": ("عيد قيامة مجيد 🌷", "Happy Easter 🌷"),
    "sham": ("شم نسيم سعيد! 🌷 فين الفسيخ والرنجة؟ 🐟", "Happy Sham El-Nessim! 🌷"),
    "sinai": ("النهارده عيد تحرير سيناء 🎖", "Sinai Liberation Day 🎖"),
    "labour": ("عيد عمال سعيد 🛠", "Happy Labour Day 🛠"),
    "jun30": ("النهارده ذكرى 30 يونيو 🎖", "30 June anniversary 🎖"),
    "jul23": ("النهارده عيد ثورة 23 يوليو 🎖", "23 July Revolution Day 🎖"),
    "oct6": ("النهارده ذكرى نصر أكتوبر 🎖 تحيا مصر", "6 October Victory Day 🎖"),
    "xmas": ("ميري كريسماس 🎄", "Merry Christmas 🎄"),
}
REPEATS_EV = ["once", "weekly", "monthly", "yearly"]
EV_ICONS = ["📌", "🩺", "📚", "📝", "🎂", "💼", "✈", "🏋", "🍽", "📞", "🎓", "❤"]
AR_MONTH_WORDS = {"يناير": 1, "فبراير": 2, "مارس": 3, "ابريل": 4, "مايو": 5, "يونيو": 6, "يوليو": 7, "اغسطس": 8,
                  "سبتمبر": 9, "اكتوبر": 10, "نوفمبر": 11, "ديسمبر": 12, "jan": 1, "feb": 2, "mar": 3, "apr": 4,
                  "may": 5, "jun": 6, "jul": 7, "aug": 8, "sep": 9, "oct": 10, "nov": 11, "dec": 12}
WEEKDAY_WORDS = {"الاتنين": 0, "الاثنين": 0, "التلات": 1, "الثلاثاء": 1, "التلاتاء": 1, "الاربع": 2, "الاربعاء": 2,
                 "الخميس": 3, "الجمعه": 4, "السبت": 5, "الحد": 6, "الاحد": 6, "monday": 0, "tuesday": 1,
                 "wednesday": 2, "thursday": 3, "friday": 4, "saturday": 5, "sunday": 6}


def say_days(n):
    return {1: "يوم", 2: "يومين"}.get(n, f"{n} أيام" if 3 <= n <= 10 else f"{n} يوم")


def day_key(d):
    return d.strftime("%Y-%m-%d")


def key_day(k):
    return _dt.date(int(k[:4]), int(k[5:7]), int(k[8:10]))


def hijri_of(d, store=None):
    """Hijri (year, month, day) of a date, with the user's ±days adjustment."""
    adj = int((store or {}).get("hijri_adjust", 0) or 0)
    d = d + _dt.timedelta(days=adj)
    return gregorian_to_hijri(d.year, d.month, d.day)


def orthodox_easter(y):
    a, b, c = y % 4, y % 7, y % 19
    d = (19 * c + 15) % 30
    e = (2 * a + 4 * b - d + 34) % 7
    month = (d + e + 114) // 31
    day = (d + e + 114) % 31 + 1
    return _dt.date(y, month, day) + _dt.timedelta(days=13)      # Julian -> Gregorian (1900-2099)


def occasions_on(d, store=None):
    """Occasion keys of one day (e.g. 'ramadan', 'eid_fitr+' for the 2nd / 3rd day of Eid)."""
    store = store or {}
    out = []
    hy, hm, hd = hijri_of(d, store)
    k = HIJRI_DAYS.get((hm, hd))
    if k:
        out.append(k)
    k = FIXED_DAYS.get((d.month, d.day))
    if k:
        out.append(k)
    e = orthodox_easter(d.year)
    if d == e:
        out.append("easter")
    elif d == e + _dt.timedelta(days=1):
        out.append("sham")
    groups = {"eg": store.get("cal_eg", True), "christian": store.get("cal_christian", True)}
    return [k for k in out if groups.get(OCCASIONS[k.rstrip("+")][3], True)]


def occ_name(k, ar=True):
    o = OCCASIONS[k.rstrip("+")]
    if k.endswith("+"):
        return ("أيام " if ar else "") + (o[0] if ar else o[1] + " (holiday)")
    return o[0] if ar else o[1]


def hijri_text(h, ar=True):
    """'17 جمادى الآخرة 1448 هـ' with direction marks, so the numbers never swap places."""
    hy, hm_, hd = h
    if ar:
        return f"\u200f{hd}\u200f {HIJRI_MONTHS[hm_ - 1][0]} \u200f{hy}\u200f هـ"
    return f"{hd} {HIJRI_MONTHS[hm_ - 1][1]} {hy} AH"


def upcoming_occasions(store, start=None, days=400, majors_only=False):
    """[(date, key)] for the next days (only the first day of a multi-day feast)."""
    start = start or _dt.date.today()
    out = []
    for i in range(days):
        d = start + _dt.timedelta(days=i)
        for k in occasions_on(d, store):
            if k.endswith("+"):
                continue
            if majors_only and not OCCASIONS[k][4]:
                continue
            out.append((d, k))
    return out


def next_occasion(store, key, start=None):
    for d, k in upcoming_occasions(store, start, 400):
        if k == key:
            return d
    return None


def events_on(store, d):
    """[(index, event)] of the user's calendar events on a date (repeats included), sorted by time."""
    out = []
    for i, ev in enumerate(store.get("events", [])):
        try:
            base = key_day(ev["date"])
        except (KeyError, ValueError, TypeError):
            continue
        rp = ev.get("repeat", "once")
        hit = (d == base) if rp == "once" else d >= base and (
            (rp == "weekly" and (d - base).days % 7 == 0) or
            (rp == "monthly" and d.day == base.day) or
            (rp == "yearly" and (d.month, d.day) == (base.month, base.day)))
        if hit:
            out.append((i, ev))
    return sorted(out, key=lambda x: x[1].get("time") or "99:99")


def parse_day(text, today=None):
    """The date named in a message: today / tomorrow / بعد بكره / in 3 days / Thursday / 5/12 / 5 ديسمبر.
    Returns (date, matched_text) or (None, '')."""
    today = today or _dt.date.today()
    raw = str(text).translate(AR_DIGITS)
    t = normalize_ar(raw)
    m = re.search(r"\b(\d{1,2})\s*[/\-.]\s*(\d{1,2})(?:\s*[/\-.]\s*(\d{2,4}))?\b", raw)
    if m:
        d_, mo = int(m.group(1)), int(m.group(2))
        y = int(m.group(3)) if m.group(3) else today.year
        y = y + 2000 if y < 100 else y
        try:
            d = _dt.date(y, mo, d_)
            if not m.group(3) and d < today:
                d = _dt.date(y + 1, mo, d_)
            return d, m.group(0)
        except ValueError:
            pass
    for word, mo in AR_MONTH_WORDS.items():
        m = re.search(r"(\d{1,2})\s*(?:من\s*)?" + word + r"\w*|" + word + r"\w*\s*(\d{1,2})\b", t)
        if m:
            d_ = int(m.group(1) or m.group(2))
            try:
                d = _dt.date(today.year, mo, d_)
                if d < today:
                    d = _dt.date(today.year + 1, mo, d_)
                return d, m.group(0)
            except ValueError:
                pass
    m = re.search(r"(بعد|in)\s+(\d{1,3})\s*(يوم|ايام|days?)", t)
    if m:
        return today + _dt.timedelta(days=int(m.group(2))), m.group(0)
    m = re.search(r"(بعد|in)\s+(اسبوع|week)", t)
    if m:
        return today + _dt.timedelta(days=7), m.group(0)
    for words, n in ((["بعد بكره", "day after tomorrow"], 2), (["بكره", "tomorrow"], 1),
                     (["النهارده", "انهارده", "today", "tonight", "الليله"], 0)):
        for w in words:
            if (" " + normalize_ar(w) + " ") in (" " + t + " "):
                return today + _dt.timedelta(days=n), w
    for word, wd in WEEKDAY_WORDS.items():
        if (" " + word + " ") in (" " + t + " ") or (" يوم " + word) in (" " + t):
            ahead = (wd - today.weekday()) % 7 or 7
            return today + _dt.timedelta(days=ahead), word
    return None, ""


def parse_hm(text):
    """'HH:MM' from a message ('الساعة 5 ونص', '5:30 م', 'at 7pm'), or ''."""
    raw = str(text).translate(AR_DIGITS)
    t = normalize_ar(raw)
    if not (re.search(r"\d{1,2}[:.]\d{2}", raw) or has_any(t, ["الساعه", "الساعة", "at", "ساعه"]) or
            re.search(r"\d\s*(am|pm|ص|م)\b", raw.lower())):
        return ""
    m = re.search(r"(?:الساع[ةه]|ساع[ةه]|at)\s*(\d{1,2}(?:[:.]\d{2})?.*)$", raw, re.IGNORECASE)
    part = m.group(1) if m else raw
    base = time.mktime(time.localtime()[:3] + (0, 0, 0, 0, 0, -1)) + 86400 * 3     # avoid "next day" logic
    ts = parse_clock_time(part, now=base - 1)
    if not ts:
        return ""
    lt = time.localtime(ts)
    hh = lt.tm_hour
    if hh < 8 and not has_any(t, ["الصبح", "صباحا", "الفجر", "morning", "am", "ص"]):
        hh += 12                                    # "الساعة 5" for an appointment means 5 pm
    return f"{hh:02d}:{lt.tm_min:02d}"


def season_now(store, t=None):
    choice = store.get("season", "auto")
    if choice == "off":
        return None
    if choice != "auto":
        return choice
    lt = time.localtime(t or time.time())
    _hy, hm, hd = hijri_of(_dt.date(lt.tm_year, lt.tm_mon, lt.tm_mday), store)
    if hm == 9:
        return "ramadan"
    if (hm == 10 and hd <= 3) or (hm == 12 and 10 <= hd <= 13):
        return "eid"
    if lt.tm_mon in (12, 1, 2):
        return "winter"
    return None


def save_store(store):
    tmp = DATA_PATH + ".tmp"
    with open(tmp, "w", encoding="utf-8") as f:
        json.dump(store, f, ensure_ascii=False, indent=2)
    os.replace(tmp, DATA_PATH)


def unique_name(base, existing):
    name, n = base, 2
    while name in existing:
        name = f"{base} {n}"
        n += 1
    return name


# ---------------------------------------------------------------------------
# Mood engine and chat matching (plain Python, no Tk)
# ---------------------------------------------------------------------------
def parse_hours(text):
    m = re.fullmatch(r"\s*(\d{1,2})\s*-\s*(\d{1,2})\s*", str(text or ""))
    if not m:
        return None
    a, b = int(m.group(1)), int(m.group(2))
    return (a, b) if 0 <= a <= 24 and 0 <= b <= 24 else None


def in_hours(hour, text):
    rng = parse_hours(text)
    if not rng:
        return False
    a, b = rng
    if a == b:
        return True
    return a <= hour < b if a < b else (hour >= a or hour < b)


def matched_keyword(tr, ctx):
    title = ctx.get("window", "").lower()
    for k in str(tr.get("keywords", "")).split(","):
        k = k.strip()
        if k and k.lower() in title:
            return k
    return None


def trigger_matches(tr, ctx):
    t = tr.get("type")
    if t == "music":
        return ctx["music"]
    if t == "work":
        return ctx["idle"] < ACTIVE_WINDOW
    if t == "window":
        return matched_keyword(tr, ctx) is not None
    if t == "idle":
        try:
            return ctx["idle"] >= float(tr.get("minutes", 5)) * 60
        except (TypeError, ValueError):
            return False
    if t == "back":
        return ctx.get("back", False)
    if t == "time":
        return in_hours(ctx.get("hour", 12), tr.get("hours", ""))
    return False


def pick_mood(moods, manual, ctx):
    """Manual choice wins, then the first mood whose trigger matches, then the default mood."""
    if manual:
        for m in moods:
            if m["name"] == manual:
                return m
    for m in moods:
        if m["trigger"]["type"] in ("manual", "default"):
            continue
        if trigger_matches(m["trigger"], ctx):
            return m
    for m in moods:
        if m["trigger"]["type"] == "default":
            return m
    return moods[-1]


def normalize_ar(s):
    s = re.sub(r"[ً-ْ]", "", str(s))            # remove tashkeel
    s = re.sub(r"[إأآ]", "ا", s).replace("ى", "ي").replace("ة", "ه")
    s = re.sub(r"[^\w\s']", " ", s.lower()).replace("'", "")
    return re.sub(r"\s+", " ", s).strip()


def parse_questions(text):
    out = []
    for line in text.splitlines():
        parts = [p.strip() for p in line.split("|")]
        if len(parts) == 3 and all(parts):
            out.append(parts)
    return out


def _score(alt, msg):
    nq = normalize_ar(alt)
    if not nq or not msg:
        return 0.0
    if f" {nq} " in f" {msg} ":
        return 0.95
    return difflib.SequenceMatcher(None, nq, msg).ratio()


def match_item(items, msg):
    best, best_score = None, 0.0
    for it in items:
        for alt in it.get("q", []):
            sc = _score(alt, msg)
            if sc > best_score:
                best, best_score = it, sc
    return best, best_score


def chat_reply(chat, message, lang):
    """Returns the raw reply (may contain [action] tags and {tokens}), always from the speech language."""
    msg = normalize_ar(message)
    if not msg:
        return None
    best, score = match_item(chat.get(lang, []), msg)
    if best is None or score < 0.62 or not best.get("a"):
        return random.choice(FALLBACK[lang])
    return random.choice(best["a"])


def chat_reply_scored(chat, message, lang):
    msg = normalize_ar(message)
    if not msg:
        return random.choice(FALLBACK[lang]), 0.0
    best, score = match_item(chat.get(lang, []) + EXTRA_CHAT.get(lang, []), msg)
    if best is None or score < 0.62 or not best.get("a"):
        return random.choice(FALLBACK[lang]), score
    return random.choice(best["a"]), score


def suggest_replies(question, lang, exclude=(), k=5, shuffle=False):
    """Suggests replies for a question the user is writing, from the built-in bank."""
    lines = [l for l in str(question).splitlines() if l.strip()]
    msgs = [normalize_ar(l) for l in lines]
    scored = []
    for keys, replies in SUGGEST[lang]:
        best = 0.0
        for msg in msgs:
            for kw in keys:
                nk = normalize_ar(kw)
                if nk and (f" {nk} " in f" {msg} " or f" {msg} " in f" {nk} "):
                    best = max(best, 0.95)
                else:
                    best = max(best, difflib.SequenceMatcher(None, nk, msg).ratio())
        scored.append((best, replies))
    scored.sort(key=lambda x: -x[0])
    out = []
    for sc, replies in scored:
        if sc < 0.55:
            break
        out += [r for r in replies if r not in exclude and r not in out]
    if len(out) < k:
        out += [r for r in GENERIC[lang] if r not in exclude and r not in out]
    if shuffle:
        random.shuffle(out)
    return out[:k]


def render_reply(raw, name="", mood="", user=""):
    """Splits [action] tags from the text and fills {time} {date} {day} {name} {mood} {user}."""
    raw = raw or ""
    actions = [a.lower() for a in re.findall(r"\[(\w+)\]", raw) if a.lower() in ACTION_TAGS]
    text = re.sub(r"\[(\w+)\]", lambda m: "" if m.group(1).lower() in ACTION_TAGS else m.group(0), raw).strip()
    now = time.localtime()
    day = (AR_DAYS if has_ar(text) else EN_DAYS)[now.tm_wday]
    for k, v in (("{time}", time.strftime("%I:%M", now).lstrip("0")), ("{date}", time.strftime("%d/%m/%Y", now)),
                 ("{day}", day), ("{name}", name), ("{mood}", mood), ("{user}", user)):
        text = text.replace(k, v)
    return text, actions


def face_of(mood):
    return {"mouth": mood.get("mouth", "flat"), "brows": mood.get("brows", "none"),
            "blush": bool(mood.get("blush")), "eyes": mood.get("eyes", "open")}


def fmt_num(v):
    try:
        f = float(v)
        return str(int(f)) if f == int(f) else str(f)
    except (TypeError, ValueError):
        return str(v)


def detect_text(mood):
    tr = mood["trigger"]
    t = tr.get("type")
    if t == "window":
        return T("d_window", kw=", ".join(split_alts(tr.get("keywords", ""), ",")) or "...")
    if t == "idle":
        return T("d_idle", n=fmt_num(tr.get("minutes", 5)))
    if t == "back":
        return T("d_back", n=fmt_num(tr.get("seconds", 10)))
    if t == "time":
        return T("d_time", h=tr.get("hours", "1-5"))
    return T("d_" + str(t))


def action_text(mood):
    s = T("a_" + mood.get("pose", "walk"))
    if mood.get("headphones"):
        s += " " + T("a_headphones")
    return s
# ---------------------------------------------------------------------------
# Windows helpers (ctypes, standard library)
# ---------------------------------------------------------------------------
def _run_text(cmd, timeout=3):
    try:
        return subprocess.run(cmd, capture_output=True, text=True, timeout=timeout).stdout
    except Exception:
        return ""


def seconds_since_input():
    if sys.platform == "darwin":
        m = re.search(r'"HIDIdleTime"\s*=\s*(\d+)', _run_text(["ioreg", "-c", "IOHIDSystem", "-d", "4"]))
        return int(m.group(1)) / 1e9 if m else 0.0
    if sys.platform != "win32":
        return 0.0

    class LASTINPUTINFO(ctypes.Structure):
        _fields_ = [("cbSize", ctypes.c_uint), ("dwTime", ctypes.c_uint)]

    info = LASTINPUTINFO()
    info.cbSize = ctypes.sizeof(info)
    if not ctypes.windll.user32.GetLastInputInfo(ctypes.byref(info)):
        return 0.0
    ms = (ctypes.windll.kernel32.GetTickCount() - info.dwTime) & 0xFFFFFFFF
    return ms / 1000.0


def foreground_title():
    if sys.platform == "darwin":
        out = _run_text(["lsappinfo", "front"]).strip()
        if not out:
            return ""
        m = re.search(r'"LSDisplayName"="([^"]*)"', _run_text(["lsappinfo", "info", "-only", "name", out]))
        return m.group(1) if m else ""
    if sys.platform != "win32":
        return ""
    user32 = ctypes.windll.user32
    hwnd = user32.GetForegroundWindow()
    length = user32.GetWindowTextLengthW(hwnd)
    buf = ctypes.create_unicode_buffer(length + 1)
    user32.GetWindowTextW(hwnd, buf, length + 1)
    return buf.value


def work_area(root):
    """Screen area without the taskbar: (left, top, right, bottom)."""
    if sys.platform == "win32":
        class RECT(ctypes.Structure):
            _fields_ = [("left", ctypes.c_long), ("top", ctypes.c_long),
                        ("right", ctypes.c_long), ("bottom", ctypes.c_long)]
        r = RECT()
        try:
            if ctypes.windll.user32.SystemParametersInfoW(0x30, 0, ctypes.byref(r), 0):
                return r.left, r.top, r.right, r.bottom
        except Exception:
            pass
    if IS_MAC:
        return 0, 25, root.winfo_screenwidth(), root.winfo_screenheight() - TASKBAR_HEIGHT
    return 0, 0, root.winfo_screenwidth(), root.winfo_screenheight() - TASKBAR_HEIGHT


class _RECT(ctypes.Structure):
    _fields_ = [("left", ctypes.c_long), ("top", ctypes.c_long), ("right", ctypes.c_long), ("bottom", ctypes.c_long)]


class _MONITORINFO(ctypes.Structure):
    _fields_ = [("cbSize", ctypes.c_ulong), ("rcMonitor", _RECT), ("rcWork", _RECT), ("dwFlags", ctypes.c_ulong)]


def monitors(root):
    """Work areas of all screens [(left, top, right, bottom), ...], primary screen first."""
    if sys.platform == "win32":
        out = []
        try:
            user32 = ctypes.windll.user32
            proc_t = ctypes.WINFUNCTYPE(ctypes.c_int, ctypes.c_void_p, ctypes.c_void_p, ctypes.POINTER(_RECT),
                                        ctypes.c_double)

            def cb(hmon, hdc, rect, data):
                info = _MONITORINFO()
                info.cbSize = ctypes.sizeof(info)
                if user32.GetMonitorInfoW(ctypes.c_void_p(hmon), ctypes.byref(info)):
                    w = info.rcWork
                    item = (w.left, w.top, w.right, w.bottom)
                    if info.dwFlags & 1:
                        out.insert(0, item)
                    else:
                        out.append(item)
                return 1
            user32.EnumDisplayMonitors(None, None, proc_t(cb), 0)
        except Exception:
            out = []
        if out:
            return out
    return [work_area(root)]


def monitor_index(mons, x, y):
    for i, (l, t, r, b) in enumerate(mons):
        if l <= x < r and t <= y < b + 200:
            return i
    return min(range(len(mons)), key=lambda i: abs((mons[i][0] + mons[i][2]) / 2 - x))


def foreground_hwnd():
    if sys.platform != "win32":
        return 0
    return ctypes.windll.user32.GetForegroundWindow() or 0


def window_rect(hwnd):
    if sys.platform != "win32" or not hwnd:
        return None
    r = _RECT()
    if not ctypes.windll.user32.GetWindowRect(ctypes.c_void_p(hwnd), ctypes.byref(r)):
        return None
    return r.left, r.top, r.right, r.bottom


def window_class(hwnd):
    if sys.platform != "win32" or not hwnd:
        return ""
    buf = ctypes.create_unicode_buffer(256)
    ctypes.windll.user32.GetClassNameW(ctypes.c_void_p(hwnd), buf, 256)
    return buf.value


def window_ok(hwnd):
    """Visible, not minimized, not maximized."""
    if sys.platform != "win32" or not hwnd:
        return False
    u = ctypes.windll.user32
    return bool(u.IsWindow(ctypes.c_void_p(hwnd)) and u.IsWindowVisible(ctypes.c_void_p(hwnd))
                and not u.IsIconic(ctypes.c_void_p(hwnd)) and not u.IsZoomed(ctypes.c_void_p(hwnd)))


SHELL_CLASSES = {"Progman", "WorkerW", "Shell_TrayWnd", "Shell_SecondaryTrayWnd", "TkTopLevel", "Windows.UI.Core.CoreWindow"}


SNIP_PROCS = {"screenclippinghost.exe", "snippingtool.exe", "sharex.exe", "lightshot.exe", "greenshot.exe",
              "screensketch.exe", "snagit32.exe", "snagiteditor.exe", "flameshot.exe", "picpick.exe"}


def window_process(hwnd):
    """The program file name (lower case) of a window, or ''."""
    if sys.platform != "win32" or not hwnd:
        return ""
    try:
        from ctypes import wintypes
        pid = wintypes.DWORD()
        ctypes.windll.user32.GetWindowThreadProcessId(ctypes.c_void_p(hwnd), ctypes.byref(pid))
        h = ctypes.windll.kernel32.OpenProcess(0x1000, False, pid.value)
        if not h:
            return ""
        try:
            buf = ctypes.create_unicode_buffer(520)
            size = wintypes.DWORD(520)
            if ctypes.windll.kernel32.QueryFullProcessImageNameW(h, 0, buf, ctypes.byref(size)):
                return os.path.basename(buf.value).lower()
        finally:
            ctypes.windll.kernel32.CloseHandle(h)
    except Exception:
        pass
    return ""


def fullscreen_app():
    """True when the window in front covers a whole screen (a game or a full screen video).
    Screen snipping tools are not counted, so the characters stay in your screenshots."""
    if sys.platform != "win32":
        return False
    hwnd = foreground_hwnd()
    if not hwnd or window_class(hwnd) in SHELL_CLASSES:
        return False
    if window_process(hwnd) in SNIP_PROCS:
        return False
    rect = window_rect(hwnd)
    if not rect:
        return False
    try:
        u = ctypes.windll.user32
        hmon = u.MonitorFromWindow(ctypes.c_void_p(hwnd), 2)
        info = _MONITORINFO()
        info.cbSize = ctypes.sizeof(info)
        if not u.GetMonitorInfoW(ctypes.c_void_p(hmon), ctypes.byref(info)):
            return False
        m = info.rcMonitor
        return rect[0] <= m.left and rect[1] <= m.top and rect[2] >= m.right and rect[3] >= m.bottom
    except Exception:
        return False


def focus_window(widget):
    """Gives keyboard focus to a borderless Tk window on Windows (they don't always get it by themselves)."""
    try:
        widget.focus_force()
        if sys.platform == "win32":
            u = ctypes.windll.user32
            hwnd = u.GetParent(widget.winfo_id()) or widget.winfo_id()
            u.ShowWindow(hwnd, 5)
            u.SetForegroundWindow(hwnd)
    except Exception:
        pass


def start_hotkey(callback):
    """Ctrl+Alt+P anywhere in Windows calls callback() (from a small background thread)."""
    if sys.platform != "win32":
        return

    def run():
        try:
            u = ctypes.windll.user32
            if not u.RegisterHotKey(None, 1, 0x0001 | 0x0002 | 0x4000, ord("P")):
                return
            import ctypes.wintypes as wt
            msg = wt.MSG()
            while u.GetMessageW(ctypes.byref(msg), None, 0, 0) != 0:
                if msg.message == 0x0312:
                    callback()
        except Exception:
            log_error()
    threading.Thread(target=run, daemon=True).start()


# ---------------------------------------------------------------------------
# v10 add-ons: weather, prayer times, battery, internet, typing speed, laptop lid, file drops
# ---------------------------------------------------------------------------
# ---------------------------------------------------------------------------
# Countries and cities (offline list; any other city can be searched online inside the chosen country)
# (code, Arabic, English, time zone, standard UTC offset, capital Arabic, capital English, lat, lon)
# ---------------------------------------------------------------------------
COUNTRIES = [
    ("EG", "مصر", "Egypt", "Africa/Cairo", 2, "القاهرة", "Cairo", 30.04, 31.24),
    ("SA", "السعودية", "Saudi Arabia", "Asia/Riyadh", 3, "الرياض", "Riyadh", 24.71, 46.68),
    ("AE", "الإمارات", "United Arab Emirates", "Asia/Dubai", 4, "أبوظبي", "Abu Dhabi", 24.45, 54.38),
    ("KW", "الكويت", "Kuwait", "Asia/Kuwait", 3, "الكويت", "Kuwait City", 29.38, 47.99),
    ("QA", "قطر", "Qatar", "Asia/Qatar", 3, "الدوحة", "Doha", 25.29, 51.53),
    ("BH", "البحرين", "Bahrain", "Asia/Bahrain", 3, "المنامة", "Manama", 26.23, 50.59),
    ("OM", "عُمان", "Oman", "Asia/Muscat", 4, "مسقط", "Muscat", 23.59, 58.41),
    ("YE", "اليمن", "Yemen", "Asia/Aden", 3, "صنعاء", "Sanaa", 15.37, 44.19),
    ("JO", "الأردن", "Jordan", "Asia/Amman", 3, "عمّان", "Amman", 31.95, 35.93),
    ("PS", "فلسطين", "Palestine", "Asia/Gaza", 2, "القدس", "Jerusalem", 31.78, 35.22),
    ("LB", "لبنان", "Lebanon", "Asia/Beirut", 2, "بيروت", "Beirut", 33.89, 35.50),
    ("SY", "سوريا", "Syria", "Asia/Damascus", 3, "دمشق", "Damascus", 33.51, 36.28),
    ("IQ", "العراق", "Iraq", "Asia/Baghdad", 3, "بغداد", "Baghdad", 33.31, 44.36),
    ("SD", "السودان", "Sudan", "Africa/Khartoum", 2, "الخرطوم", "Khartoum", 15.50, 32.56),
    ("SS", "جنوب السودان", "South Sudan", "Africa/Juba", 2, "جوبا", "Juba", 4.85, 31.58),
    ("LY", "ليبيا", "Libya", "Africa/Tripoli", 2, "طرابلس", "Tripoli", 32.89, 13.19),
    ("TN", "تونس", "Tunisia", "Africa/Tunis", 1, "تونس", "Tunis", 36.81, 10.18),
    ("DZ", "الجزائر", "Algeria", "Africa/Algiers", 1, "الجزائر", "Algiers", 36.75, 3.06),
    ("MA", "المغرب", "Morocco", "Africa/Casablanca", 1, "الرباط", "Rabat", 34.02, -6.84),
    ("MR", "موريتانيا", "Mauritania", "Africa/Nouakchott", 0, "نواكشوط", "Nouakchott", 18.08, -15.98),
    ("SO", "الصومال", "Somalia", "Africa/Mogadishu", 3, "مقديشو", "Mogadishu", 2.05, 45.32),
    ("DJ", "جيبوتي", "Djibouti", "Africa/Djibouti", 3, "جيبوتي", "Djibouti", 11.59, 43.15),
    ("KM", "جزر القمر", "Comoros", "Indian/Comoro", 3, "موروني", "Moroni", -11.70, 43.26),
    ("TR", "تركيا", "Turkey", "Europe/Istanbul", 3, "أنقرة", "Ankara", 39.93, 32.86),
    ("IR", "إيران", "Iran", "Asia/Tehran", 3.5, "طهران", "Tehran", 35.69, 51.39),
    ("AF", "أفغانستان", "Afghanistan", "Asia/Kabul", 4.5, "كابول", "Kabul", 34.53, 69.17),
    ("PK", "باكستان", "Pakistan", "Asia/Karachi", 5, "إسلام آباد", "Islamabad", 33.68, 73.05),
    ("IN", "الهند", "India", "Asia/Kolkata", 5.5, "نيودلهي", "New Delhi", 28.61, 77.21),
    ("BD", "بنغلاديش", "Bangladesh", "Asia/Dhaka", 6, "دكا", "Dhaka", 23.81, 90.41),
    ("LK", "سريلانكا", "Sri Lanka", "Asia/Colombo", 5.5, "كولومبو", "Colombo", 6.93, 79.86),
    ("NP", "نيبال", "Nepal", "Asia/Kathmandu", 5.75, "كاتماندو", "Kathmandu", 27.72, 85.32),
    ("MV", "المالديف", "Maldives", "Indian/Maldives", 5, "ماليه", "Male", 4.18, 73.51),
    ("CN", "الصين", "China", "Asia/Shanghai", 8, "بكين", "Beijing", 39.90, 116.41),
    ("JP", "اليابان", "Japan", "Asia/Tokyo", 9, "طوكيو", "Tokyo", 35.68, 139.69),
    ("KR", "كوريا الجنوبية", "South Korea", "Asia/Seoul", 9, "سول", "Seoul", 37.57, 126.98),
    ("KP", "كوريا الشمالية", "North Korea", "Asia/Pyongyang", 9, "بيونغ يانغ", "Pyongyang", 39.04, 125.76),
    ("MN", "منغوليا", "Mongolia", "Asia/Ulaanbaatar", 8, "أولان باتور", "Ulaanbaatar", 47.89, 106.91),
    ("TW", "تايوان", "Taiwan", "Asia/Taipei", 8, "تايبيه", "Taipei", 25.03, 121.57),
    ("HK", "هونغ كونغ", "Hong Kong", "Asia/Hong_Kong", 8, "هونغ كونغ", "Hong Kong", 22.32, 114.17),
    ("MY", "ماليزيا", "Malaysia", "Asia/Kuala_Lumpur", 8, "كوالالمبور", "Kuala Lumpur", 3.14, 101.69),
    ("SG", "سنغافورة", "Singapore", "Asia/Singapore", 8, "سنغافورة", "Singapore", 1.35, 103.82),
    ("ID", "إندونيسيا", "Indonesia", "Asia/Jakarta", 7, "جاكرتا", "Jakarta", -6.21, 106.85),
    ("PH", "الفلبين", "Philippines", "Asia/Manila", 8, "مانيلا", "Manila", 14.60, 120.98),
    ("TH", "تايلاند", "Thailand", "Asia/Bangkok", 7, "بانكوك", "Bangkok", 13.76, 100.50),
    ("VN", "فيتنام", "Vietnam", "Asia/Ho_Chi_Minh", 7, "هانوي", "Hanoi", 21.03, 105.85),
    ("KH", "كمبوديا", "Cambodia", "Asia/Phnom_Penh", 7, "بنوم بنه", "Phnom Penh", 11.56, 104.93),
    ("LA", "لاوس", "Laos", "Asia/Vientiane", 7, "فيينتيان", "Vientiane", 17.98, 102.63),
    ("MM", "ميانمار", "Myanmar", "Asia/Yangon", 6.5, "نايبيداو", "Naypyidaw", 19.76, 96.08),
    ("BN", "بروناي", "Brunei", "Asia/Brunei", 8, "بندر سري بكاوان", "Bandar Seri Begawan", 4.89, 114.94),
    ("TL", "تيمور الشرقية", "Timor-Leste", "Asia/Dili", 9, "ديلي", "Dili", -8.56, 125.57),
    ("KZ", "كازاخستان", "Kazakhstan", "Asia/Almaty", 5, "أستانا", "Astana", 51.17, 71.45),
    ("UZ", "أوزبكستان", "Uzbekistan", "Asia/Tashkent", 5, "طشقند", "Tashkent", 41.30, 69.24),
    ("TM", "تركمانستان", "Turkmenistan", "Asia/Ashgabat", 5, "عشق آباد", "Ashgabat", 37.96, 58.33),
    ("TJ", "طاجيكستان", "Tajikistan", "Asia/Dushanbe", 5, "دوشنبه", "Dushanbe", 38.56, 68.79),
    ("KG", "قيرغيزستان", "Kyrgyzstan", "Asia/Bishkek", 6, "بيشكك", "Bishkek", 42.87, 74.57),
    ("AZ", "أذربيجان", "Azerbaijan", "Asia/Baku", 4, "باكو", "Baku", 40.41, 49.87),
    ("GE", "جورجيا", "Georgia", "Asia/Tbilisi", 4, "تبليسي", "Tbilisi", 41.72, 44.79),
    ("AM", "أرمينيا", "Armenia", "Asia/Yerevan", 4, "يريفان", "Yerevan", 40.18, 44.51),
    ("CY", "قبرص", "Cyprus", "Asia/Nicosia", 2, "نيقوسيا", "Nicosia", 35.19, 33.38),
    ("GB", "المملكة المتحدة", "United Kingdom", "Europe/London", 0, "لندن", "London", 51.51, -0.13),
    ("IE", "أيرلندا", "Ireland", "Europe/Dublin", 0, "دبلن", "Dublin", 53.35, -6.26),
    ("FR", "فرنسا", "France", "Europe/Paris", 1, "باريس", "Paris", 48.86, 2.35),
    ("DE", "ألمانيا", "Germany", "Europe/Berlin", 1, "برلين", "Berlin", 52.52, 13.40),
    ("IT", "إيطاليا", "Italy", "Europe/Rome", 1, "روما", "Rome", 41.90, 12.50),
    ("ES", "إسبانيا", "Spain", "Europe/Madrid", 1, "مدريد", "Madrid", 40.42, -3.70),
    ("PT", "البرتغال", "Portugal", "Europe/Lisbon", 0, "لشبونة", "Lisbon", 38.72, -9.14),
    ("NL", "هولندا", "Netherlands", "Europe/Amsterdam", 1, "أمستردام", "Amsterdam", 52.37, 4.90),
    ("BE", "بلجيكا", "Belgium", "Europe/Brussels", 1, "بروكسل", "Brussels", 50.85, 4.35),
    ("LU", "لوكسمبورغ", "Luxembourg", "Europe/Luxembourg", 1, "لوكسمبورغ", "Luxembourg", 49.61, 6.13),
    ("CH", "سويسرا", "Switzerland", "Europe/Zurich", 1, "برن", "Bern", 46.95, 7.45),
    ("AT", "النمسا", "Austria", "Europe/Vienna", 1, "فيينا", "Vienna", 48.21, 16.37),
    ("DK", "الدنمارك", "Denmark", "Europe/Copenhagen", 1, "كوبنهاغن", "Copenhagen", 55.68, 12.57),
    ("NO", "النرويج", "Norway", "Europe/Oslo", 1, "أوسلو", "Oslo", 59.91, 10.75),
    ("SE", "السويد", "Sweden", "Europe/Stockholm", 1, "ستوكهولم", "Stockholm", 59.33, 18.07),
    ("FI", "فنلندا", "Finland", "Europe/Helsinki", 2, "هلسنكي", "Helsinki", 60.17, 24.94),
    ("IS", "آيسلندا", "Iceland", "Atlantic/Reykjavik", 0, "ريكيافيك", "Reykjavik", 64.15, -21.94),
    ("PL", "بولندا", "Poland", "Europe/Warsaw", 1, "وارسو", "Warsaw", 52.23, 21.01),
    ("CZ", "التشيك", "Czechia", "Europe/Prague", 1, "براغ", "Prague", 50.08, 14.44),
    ("SK", "سلوفاكيا", "Slovakia", "Europe/Bratislava", 1, "براتيسلافا", "Bratislava", 48.15, 17.11),
    ("HU", "المجر", "Hungary", "Europe/Budapest", 1, "بودابست", "Budapest", 47.50, 19.04),
    ("RO", "رومانيا", "Romania", "Europe/Bucharest", 2, "بوخارست", "Bucharest", 44.43, 26.10),
    ("BG", "بلغاريا", "Bulgaria", "Europe/Sofia", 2, "صوفيا", "Sofia", 42.70, 23.32),
    ("GR", "اليونان", "Greece", "Europe/Athens", 2, "أثينا", "Athens", 37.98, 23.73),
    ("AL", "ألبانيا", "Albania", "Europe/Tirane", 1, "تيرانا", "Tirana", 41.33, 19.82),
    ("MK", "مقدونيا الشمالية", "North Macedonia", "Europe/Skopje", 1, "سكوبيه", "Skopje", 42.00, 21.43),
    ("RS", "صربيا", "Serbia", "Europe/Belgrade", 1, "بلغراد", "Belgrade", 44.79, 20.45),
    ("ME", "الجبل الأسود", "Montenegro", "Europe/Podgorica", 1, "بودغوريتسا", "Podgorica", 42.44, 19.26),
    ("BA", "البوسنة والهرسك", "Bosnia and Herzegovina", "Europe/Sarajevo", 1, "سراييفو", "Sarajevo", 43.86,
     18.41),
    ("HR", "كرواتيا", "Croatia", "Europe/Zagreb", 1, "زغرب", "Zagreb", 45.81, 15.98),
    ("SI", "سلوفينيا", "Slovenia", "Europe/Ljubljana", 1, "ليوبليانا", "Ljubljana", 46.06, 14.51),
    ("XK", "كوسوفو", "Kosovo", "Europe/Belgrade", 1, "بريشتينا", "Pristina", 42.66, 21.17),
    ("MT", "مالطا", "Malta", "Europe/Malta", 1, "فاليتا", "Valletta", 35.90, 14.51),
    ("EE", "إستونيا", "Estonia", "Europe/Tallinn", 2, "تالين", "Tallinn", 59.44, 24.75),
    ("LV", "لاتفيا", "Latvia", "Europe/Riga", 2, "ريغا", "Riga", 56.95, 24.11),
    ("LT", "ليتوانيا", "Lithuania", "Europe/Vilnius", 2, "فيلنيوس", "Vilnius", 54.69, 25.28),
    ("BY", "بيلاروسيا", "Belarus", "Europe/Minsk", 3, "مينسك", "Minsk", 53.90, 27.56),
    ("UA", "أوكرانيا", "Ukraine", "Europe/Kyiv", 2, "كييف", "Kyiv", 50.45, 30.52),
    ("MD", "مولدوفا", "Moldova", "Europe/Chisinau", 2, "كيشيناو", "Chisinau", 47.01, 28.86),
    ("RU", "روسيا", "Russia", "Europe/Moscow", 3, "موسكو", "Moscow", 55.76, 37.62),
    ("AD", "أندورا", "Andorra", "Europe/Andorra", 1, "أندورا لا فيلا", "Andorra la Vella", 42.51, 1.52),
    ("MC", "موناكو", "Monaco", "Europe/Monaco", 1, "موناكو", "Monaco", 43.74, 7.42),
    ("SM", "سان مارينو", "San Marino", "Europe/San_Marino", 1, "سان مارينو", "San Marino", 43.94, 12.45),
    ("VA", "الفاتيكان", "Vatican City", "Europe/Vatican", 1, "الفاتيكان", "Vatican City", 41.90, 12.45),
    ("LI", "ليختنشتاين", "Liechtenstein", "Europe/Vaduz", 1, "فادوز", "Vaduz", 47.14, 9.52),
    ("US", "الولايات المتحدة", "United States", "America/New_York", -5, "واشنطن", "Washington", 38.91, -77.04),
    ("CA", "كندا", "Canada", "America/Toronto", -5, "أوتاوا", "Ottawa", 45.42, -75.70),
    ("MX", "المكسيك", "Mexico", "America/Mexico_City", -6, "مكسيكو سيتي", "Mexico City", 19.43, -99.13),
    ("GT", "غواتيمالا", "Guatemala", "America/Guatemala", -6, "غواتيمالا", "Guatemala City", 14.63, -90.51),
    ("BZ", "بليز", "Belize", "America/Belize", -6, "بلموبان", "Belmopan", 17.25, -88.76),
    ("HN", "هندوراس", "Honduras", "America/Tegucigalpa", -6, "تيغوسيغالبا", "Tegucigalpa", 14.07, -87.19),
    ("SV", "السلفادور", "El Salvador", "America/El_Salvador", -6, "سان سلفادور", "San Salvador", 13.69, -89.22),
    ("NI", "نيكاراغوا", "Nicaragua", "America/Managua", -6, "ماناغوا", "Managua", 12.11, -86.24),
    ("CR", "كوستاريكا", "Costa Rica", "America/Costa_Rica", -6, "سان خوسيه", "San Jose", 9.93, -84.08),
    ("PA", "بنما", "Panama", "America/Panama", -5, "بنما", "Panama City", 8.98, -79.52),
    ("CU", "كوبا", "Cuba", "America/Havana", -5, "هافانا", "Havana", 23.11, -82.37),
    ("JM", "جامايكا", "Jamaica", "America/Jamaica", -5, "كينغستون", "Kingston", 18.02, -76.80),
    ("HT", "هايتي", "Haiti", "America/Port-au-Prince", -5, "بورت أو برنس", "Port-au-Prince", 18.59, -72.31),
    ("DO", "الدومينيكان", "Dominican Republic", "America/Santo_Domingo", -4, "سانتو دومينغو", "Santo Domingo",
     18.49, -69.93),
    ("BS", "الباهاما", "Bahamas", "America/Nassau", -5, "ناساو", "Nassau", 25.05, -77.36),
    ("TT", "ترينيداد وتوباغو", "Trinidad and Tobago", "America/Port_of_Spain", -4, "بورت أوف سبين",
     "Port of Spain", 10.66, -61.51),
    ("BB", "باربادوس", "Barbados", "America/Barbados", -4, "بريدجتاون", "Bridgetown", 13.10, -59.62),
    ("BR", "البرازيل", "Brazil", "America/Sao_Paulo", -3, "برازيليا", "Brasilia", -15.79, -47.88),
    ("AR", "الأرجنتين", "Argentina", "America/Argentina/Buenos_Aires", -3, "بوينس آيرس", "Buenos Aires",
     -34.60, -58.38),
    ("CL", "تشيلي", "Chile", "America/Santiago", -4, "سانتياغو", "Santiago", -33.45, -70.67),
    ("CO", "كولومبيا", "Colombia", "America/Bogota", -5, "بوغوتا", "Bogota", 4.71, -74.07),
    ("PE", "بيرو", "Peru", "America/Lima", -5, "ليما", "Lima", -12.05, -77.04),
    ("VE", "فنزويلا", "Venezuela", "America/Caracas", -4, "كاراكاس", "Caracas", 10.48, -66.90),
    ("EC", "الإكوادور", "Ecuador", "America/Guayaquil", -5, "كيتو", "Quito", -0.18, -78.47),
    ("BO", "بوليفيا", "Bolivia", "America/La_Paz", -4, "لاباز", "La Paz", -16.50, -68.15),
    ("PY", "باراغواي", "Paraguay", "America/Asuncion", -4, "أسونسيون", "Asuncion", -25.26, -57.58),
    ("UY", "الأوروغواي", "Uruguay", "America/Montevideo", -3, "مونتيفيديو", "Montevideo", -34.90, -56.16),
    ("GY", "غيانا", "Guyana", "America/Guyana", -4, "جورج تاون", "Georgetown", 6.80, -58.16),
    ("SR", "سورينام", "Suriname", "America/Paramaribo", -3, "باراماريبو", "Paramaribo", 5.85, -55.20),
    ("NG", "نيجيريا", "Nigeria", "Africa/Lagos", 1, "أبوجا", "Abuja", 9.08, 7.40),
    ("ET", "إثيوبيا", "Ethiopia", "Africa/Addis_Ababa", 3, "أديس أبابا", "Addis Ababa", 9.03, 38.74),
    ("ER", "إريتريا", "Eritrea", "Africa/Asmara", 3, "أسمرة", "Asmara", 15.32, 38.93),
    ("KE", "كينيا", "Kenya", "Africa/Nairobi", 3, "نيروبي", "Nairobi", -1.29, 36.82),
    ("UG", "أوغندا", "Uganda", "Africa/Kampala", 3, "كمبالا", "Kampala", 0.35, 32.58),
    ("TZ", "تنزانيا", "Tanzania", "Africa/Dar_es_Salaam", 3, "دودوما", "Dodoma", -6.16, 35.75),
    ("RW", "رواندا", "Rwanda", "Africa/Kigali", 2, "كيغالي", "Kigali", -1.94, 30.06),
    ("BI", "بوروندي", "Burundi", "Africa/Bujumbura", 2, "جيتيغا", "Gitega", -3.43, 29.93),
    ("ZA", "جنوب أفريقيا", "South Africa", "Africa/Johannesburg", 2, "بريتوريا", "Pretoria", -25.75, 28.19),
    ("GH", "غانا", "Ghana", "Africa/Accra", 0, "أكرا", "Accra", 5.60, -0.19),
    ("CI", "ساحل العاج", "Ivory Coast", "Africa/Abidjan", 0, "ياموسوكرو", "Yamoussoukro", 6.83, -5.29),
    ("SN", "السنغال", "Senegal", "Africa/Dakar", 0, "داكار", "Dakar", 14.72, -17.47),
    ("ML", "مالي", "Mali", "Africa/Bamako", 0, "باماكو", "Bamako", 12.64, -8.00),
    ("NE", "النيجر", "Niger", "Africa/Niamey", 1, "نيامي", "Niamey", 13.51, 2.11),
    ("TD", "تشاد", "Chad", "Africa/Ndjamena", 1, "انجامينا", "N'Djamena", 12.13, 15.06),
    ("BF", "بوركينا فاسو", "Burkina Faso", "Africa/Ouagadougou", 0, "واغادوغو", "Ouagadougou", 12.37, -1.52),
    ("GN", "غينيا", "Guinea", "Africa/Conakry", 0, "كوناكري", "Conakry", 9.64, -13.58),
    ("GW", "غينيا بيساو", "Guinea-Bissau", "Africa/Bissau", 0, "بيساو", "Bissau", 11.86, -15.60),
    ("SL", "سيراليون", "Sierra Leone", "Africa/Freetown", 0, "فريتاون", "Freetown", 8.47, -13.23),
    ("LR", "ليبيريا", "Liberia", "Africa/Monrovia", 0, "مونروفيا", "Monrovia", 6.30, -10.80),
    ("GM", "غامبيا", "Gambia", "Africa/Banjul", 0, "بانجول", "Banjul", 13.45, -16.58),
    ("CV", "الرأس الأخضر", "Cape Verde", "Atlantic/Cape_Verde", -1, "برايا", "Praia", 14.93, -23.51),
    ("TG", "توغو", "Togo", "Africa/Lome", 0, "لومي", "Lome", 6.13, 1.22),
    ("BJ", "بنين", "Benin", "Africa/Porto-Novo", 1, "بورتو نوفو", "Porto-Novo", 6.50, 2.60),
    ("CM", "الكاميرون", "Cameroon", "Africa/Douala", 1, "ياوندي", "Yaounde", 3.85, 11.50),
    ("CF", "أفريقيا الوسطى", "Central African Republic", "Africa/Bangui", 1, "بانغي", "Bangui", 4.39, 18.56),
    ("GA", "الغابون", "Gabon", "Africa/Libreville", 1, "ليبرفيل", "Libreville", 0.42, 9.47),
    ("GQ", "غينيا الاستوائية", "Equatorial Guinea", "Africa/Malabo", 1, "مالابو", "Malabo", 3.75, 8.78),
    ("CG", "الكونغو", "Congo", "Africa/Brazzaville", 1, "برازافيل", "Brazzaville", -4.27, 15.28),
    ("CD", "الكونغو الديمقراطية", "DR Congo", "Africa/Kinshasa", 1, "كينشاسا", "Kinshasa", -4.44, 15.27),
    ("AO", "أنغولا", "Angola", "Africa/Luanda", 1, "لواندا", "Luanda", -8.84, 13.23),
    ("ZM", "زامبيا", "Zambia", "Africa/Lusaka", 2, "لوساكا", "Lusaka", -15.39, 28.32),
    ("ZW", "زيمبابوي", "Zimbabwe", "Africa/Harare", 2, "هراري", "Harare", -17.83, 31.05),
    ("MW", "مالاوي", "Malawi", "Africa/Blantyre", 2, "ليلونغوي", "Lilongwe", -13.96, 33.79),
    ("MZ", "موزمبيق", "Mozambique", "Africa/Maputo", 2, "مابوتو", "Maputo", -25.97, 32.57),
    ("BW", "بوتسوانا", "Botswana", "Africa/Gaborone", 2, "غابورون", "Gaborone", -24.63, 25.92),
    ("NA", "ناميبيا", "Namibia", "Africa/Windhoek", 2, "ويندهوك", "Windhoek", -22.56, 17.08),
    ("LS", "ليسوتو", "Lesotho", "Africa/Maseru", 2, "ماسيرو", "Maseru", -29.31, 27.48),
    ("SZ", "إسواتيني", "Eswatini", "Africa/Mbabane", 2, "مباباني", "Mbabane", -26.31, 31.14),
    ("MG", "مدغشقر", "Madagascar", "Indian/Antananarivo", 3, "أنتاناناريفو", "Antananarivo", -18.88, 47.51),
    ("MU", "موريشيوس", "Mauritius", "Indian/Mauritius", 4, "بورت لويس", "Port Louis", -20.16, 57.50),
    ("SC", "سيشل", "Seychelles", "Indian/Mahe", 4, "فيكتوريا", "Victoria", -4.62, 55.45),
    ("ST", "ساو تومي وبرينسيب", "Sao Tome and Principe", "Africa/Sao_Tome", 0, "ساو تومي", "Sao Tome", 0.34,
     6.73),
    ("AU", "أستراليا", "Australia", "Australia/Sydney", 10, "كانبرا", "Canberra", -35.28, 149.13),
    ("NZ", "نيوزيلندا", "New Zealand", "Pacific/Auckland", 12, "ويلينغتون", "Wellington", -41.29, 174.78),
    ("PG", "بابوا غينيا الجديدة", "Papua New Guinea", "Pacific/Port_Moresby", 10, "بورت مورسبي", "Port Moresby",
     -9.44, 147.18),
    ("FJ", "فيجي", "Fiji", "Pacific/Fiji", 12, "سوفا", "Suva", -18.14, 178.44),
    ("SB", "جزر سليمان", "Solomon Islands", "Pacific/Guadalcanal", 11, "هونيارا", "Honiara", -9.43, 159.95),
    ("VU", "فانواتو", "Vanuatu", "Pacific/Efate", 11, "بورت فيلا", "Port Vila", -17.73, 168.32),
    ("WS", "ساموا", "Samoa", "Pacific/Apia", 13, "أبيا", "Apia", -13.83, -171.76),
    ("TO", "تونغا", "Tonga", "Pacific/Tongatapu", 13, "نوكوالوفا", "Nukualofa", -21.14, -175.20),
    ("KI", "كيريباتي", "Kiribati", "Pacific/Tarawa", 12, "تاراوا", "Tarawa", 1.45, 173.03),
    ("FM", "ميكرونيزيا", "Micronesia", "Pacific/Pohnpei", 11, "باليكير", "Palikir", 6.92, 158.16),
    ("MH", "جزر مارشال", "Marshall Islands", "Pacific/Majuro", 12, "ماجورو", "Majuro", 7.09, 171.38),
    ("PW", "بالاو", "Palau", "Pacific/Palau", 9, "نجيرولمود", "Ngerulmud", 7.50, 134.62),
    ("NR", "ناورو", "Nauru", "Pacific/Nauru", 12, "يارين", "Yaren", -0.55, 166.92),
    ("TV", "توفالو", "Tuvalu", "Pacific/Funafuti", 12, "فونافوتي", "Funafuti", -8.52, 179.20),
    ("BT", "بوتان", "Bhutan", "Asia/Thimphu", 6, "تيمفو", "Thimphu", 27.47, 89.64),
    ("AG", "أنتيغوا وباربودا", "Antigua and Barbuda", "America/Antigua", -4, "سانت جونز", "St. John's", 17.12,
     -61.85),
    ("DM", "دومينيكا", "Dominica", "America/Dominica", -4, "روزو", "Roseau", 15.30, -61.39),
    ("GD", "غرينادا", "Grenada", "America/Grenada", -4, "سانت جورجز", "St. George's", 12.06, -61.75),
    ("KN", "سانت كيتس ونيفيس", "Saint Kitts and Nevis", "America/St_Kitts", -4, "باستير", "Basseterre", 17.30,
     -62.72),
    ("LC", "سانت لوسيا", "Saint Lucia", "America/St_Lucia", -4, "كاستريس", "Castries", 14.01, -60.99),
    ("VC", "سانت فنسنت والغرينادين", "Saint Vincent and the Grenadines", "America/St_Vincent", -4, "كينغزتاون",
     "Kingstown", 13.16, -61.22),
    ("IL", "إسرائيل", "Israel", "Asia/Jerusalem", 2, "القدس", "Jerusalem", 31.78, 35.22),
]

CITY_DATA = {  # more cities for some countries: (Arabic, English, lat, lon)
    "EG": [
        ("القاهرة", "Cairo", 30.04, 31.24), ("مدينة نصر", "Nasr City", 30.06, 31.33),
        ("مصر الجديدة", "Heliopolis", 30.09, 31.32), ("المعادي", "Maadi", 29.96, 31.26),
        ("حلوان", "Helwan", 29.85, 31.33), ("القاهرة الجديدة (التجمع)", "New Cairo", 30.03, 31.47),
        ("العاصمة الإدارية", "New Administrative Capital", 30.02, 31.76), ("الشروق", "El Shorouk", 30.12, 31.61),
        ("بدر", "Badr", 30.14, 31.72), ("العبور", "Obour", 30.23, 31.48), ("15 مايو", "15th of May", 29.85, 31.37),
        ("الجيزة", "Giza", 30.01, 31.21), ("6 أكتوبر", "6th of October", 29.94, 30.91),
        ("الشيخ زايد", "Sheikh Zayed", 30.04, 30.98), ("الحوامدية", "Hawamdia", 29.90, 31.25),
        ("البدرشين", "Badrashin", 29.85, 31.28), ("العياط", "El Ayat", 29.62, 31.26), ("الصف", "El Saff", 29.56, 31.28),
        ("أوسيم", "Ausim", 30.12, 31.13), ("الواحات البحرية", "Bahariya Oasis", 28.35, 28.87),
        ("الإسكندرية", "Alexandria", 31.20, 29.92), ("برج العرب", "Borg El Arab", 30.92, 29.53),
        ("العامرية", "Amreya", 31.02, 29.79), ("المنتزه", "Montaza", 31.28, 30.01),
        ("بنها", "Benha", 30.47, 31.18), ("شبرا الخيمة", "Shubra El Kheima", 30.13, 31.24),
        ("قليوب", "Qalyub", 30.18, 31.21), ("القناطر الخيرية", "El Qanater El Khayreya", 30.19, 31.13),
        ("الخانكة", "Khanka", 30.22, 31.37), ("طوخ", "Toukh", 30.35, 31.20), ("كفر شكر", "Kafr Shukr", 30.55, 31.26),
        ("شبين القناطر", "Shibin El Qanater", 30.31, 31.32), ("قها", "Qaha", 30.28, 31.20),
        ("طنطا", "Tanta", 30.79, 31.00), ("المحلة الكبرى", "El Mahalla El Kubra", 30.97, 31.17),
        ("كفر الزيات", "Kafr El Zayat", 30.82, 30.82), ("زفتى", "Zefta", 30.71, 31.24),
        ("السنطة", "El Santa", 30.75, 31.13), ("سمنود", "Samanoud", 30.96, 31.24), ("بسيون", "Basyoun", 30.94, 30.82),
        ("قطور", "Qutour", 30.97, 30.95),
        ("المنصورة", "Mansoura", 31.04, 31.38), ("ميت غمر", "Mit Ghamr", 30.72, 31.26), ("طلخا", "Talkha", 31.05, 31.37),
        ("دكرنس", "Dikirnis", 31.09, 31.59), ("السنبلاوين", "El Senbellawein", 30.88, 31.46),
        ("أجا", "Aga", 30.94, 31.29), ("المنزلة", "El Manzala", 31.16, 31.94), ("بلقاس", "Belqas", 31.21, 31.36),
        ("شربين", "Sherbin", 31.19, 31.52), ("جمصة", "Gamasa", 31.44, 31.53),
        ("الزقازيق", "Zagazig", 30.59, 31.50), ("العاشر من رمضان", "10th of Ramadan", 30.30, 31.74),
        ("بلبيس", "Belbeis", 30.42, 31.56), ("منيا القمح", "Minya El Qamh", 30.51, 31.35),
        ("أبو كبير", "Abu Kabir", 30.73, 31.67), ("فاقوس", "Faqous", 30.73, 31.80), ("ههيا", "Hihya", 30.67, 31.59),
        ("ديرب نجم", "Diyarb Negm", 30.75, 31.46), ("أبو حماد", "Abu Hammad", 30.54, 31.67),
        ("الحسينية", "El Husseiniya", 30.86, 31.92),
        ("شبين الكوم", "Shebin El Kom", 30.56, 31.01), ("منوف", "Menouf", 30.47, 30.93),
        ("مدينة السادات", "Sadat City", 30.36, 30.53), ("أشمون", "Ashmoun", 30.30, 30.98),
        ("قويسنا", "Quesna", 30.56, 31.15), ("تلا", "Tala", 30.68, 30.94), ("الباجور", "El Bagour", 30.43, 31.04),
        ("بركة السبع", "Birket El Sab", 30.63, 31.08), ("الشهداء", "El Shohada", 30.60, 30.90),
        ("دمنهور", "Damanhour", 31.03, 30.47), ("كفر الدوار", "Kafr El Dawwar", 31.13, 30.13),
        ("رشيد", "Rashid", 31.40, 30.42), ("إدكو", "Edku", 31.31, 30.30), ("أبو حمص", "Abu Hummus", 31.09, 30.31),
        ("إيتاي البارود", "Itay El Barud", 30.88, 30.67), ("كوم حمادة", "Kom Hamada", 30.76, 30.70),
        ("وادي النطرون", "Wadi El Natrun", 30.40, 30.35), ("النوبارية", "El Nubariya", 30.67, 30.07),
        ("كفر الشيخ", "Kafr El Sheikh", 31.11, 30.94), ("دسوق", "Desouk", 31.13, 30.65),
        ("بلطيم", "Baltim", 31.55, 31.09), ("فوه", "Fuwwah", 31.20, 30.55), ("سيدي سالم", "Sidi Salem", 31.27, 30.79),
        ("الحامول", "El Hamoul", 31.31, 31.15),
        ("دمياط", "Damietta", 31.42, 31.81), ("دمياط الجديدة", "New Damietta", 31.45, 31.68),
        ("رأس البر", "Ras El Bar", 31.51, 31.83), ("فارسكور", "Faraskur", 31.33, 31.71),
        ("كفر سعد", "Kafr Saad", 31.36, 31.69),
        ("بورسعيد", "Port Said", 31.27, 32.30), ("بورفؤاد", "Port Fouad", 31.24, 32.32),
        ("الإسماعيلية", "Ismailia", 30.60, 32.27), ("فايد", "Fayed", 30.33, 32.30), ("القنطرة", "El Qantara", 30.85, 32.32),
        ("التل الكبير", "El Tal El Kabir", 30.54, 31.79),
        ("السويس", "Suez", 29.97, 32.55), ("العين السخنة", "Ain Sokhna", 29.60, 32.34),
        ("الفيوم", "Faiyum", 29.31, 30.84), ("سنورس", "Sinnuris", 29.41, 30.86), ("إطسا", "Itsa", 29.24, 30.79),
        ("طامية", "Tamiya", 29.48, 30.96),
        ("بني سويف", "Beni Suef", 29.07, 31.10), ("الواسطى", "El Wasta", 29.34, 31.21), ("ببا", "Biba", 28.92, 30.98),
        ("الفشن", "El Fashn", 28.82, 30.90),
        ("المنيا", "Minya", 28.09, 30.76), ("ملوي", "Mallawi", 27.73, 30.84), ("سمالوط", "Samalut", 28.31, 30.71),
        ("مغاغة", "Maghagha", 28.65, 30.84), ("بني مزار", "Beni Mazar", 28.50, 30.80),
        ("أبو قرقاص", "Abu Qurqas", 27.93, 30.84), ("مطاي", "Matay", 28.42, 30.78), ("ديرمواس", "Deir Mawas", 27.64, 30.85),
        ("أسيوط", "Asyut", 27.18, 31.18), ("ديروط", "Dairut", 27.56, 30.81), ("منفلوط", "Manfalut", 27.31, 30.97),
        ("أبنوب", "Abnub", 27.27, 31.15), ("القوصية", "El Qusiya", 27.44, 30.82), ("أبوتيج", "Abu Tig", 27.04, 31.32),
        ("سوهاج", "Sohag", 26.56, 31.69), ("أخميم", "Akhmim", 26.56, 31.75), ("جرجا", "Girga", 26.34, 31.89),
        ("طهطا", "Tahta", 26.77, 31.50), ("البلينا", "El Balyana", 26.24, 32.00), ("المراغة", "El Maragha", 26.70, 31.60),
        ("قنا", "Qena", 26.16, 32.72), ("نجع حمادي", "Nag Hammadi", 26.05, 32.24), ("قوص", "Qus", 25.91, 32.76),
        ("دشنا", "Dishna", 26.13, 32.47), ("أبو تشت", "Abu Tesht", 26.11, 32.10),
        ("الأقصر", "Luxor", 25.69, 32.64), ("إسنا", "Esna", 25.29, 32.55), ("أرمنت", "Armant", 25.62, 32.54),
        ("أسوان", "Aswan", 24.09, 32.90), ("كوم أمبو", "Kom Ombo", 24.48, 32.95), ("إدفو", "Edfu", 24.98, 32.87),
        ("أبو سمبل", "Abu Simbel", 22.34, 31.63), ("دراو", "Daraw", 24.40, 32.93),
        ("الغردقة", "Hurghada", 27.26, 33.81), ("سفاجا", "Safaga", 26.73, 33.94), ("القصير", "El Quseir", 26.10, 34.28),
        ("مرسى علم", "Marsa Alam", 25.07, 34.89), ("رأس غارب", "Ras Gharib", 28.36, 33.08),
        ("الجونة", "El Gouna", 27.40, 33.68),
        ("شرم الشيخ", "Sharm El Sheikh", 27.92, 34.33), ("دهب", "Dahab", 28.50, 34.51), ("الطور", "El Tor", 28.24, 33.62),
        ("نويبع", "Nuweiba", 29.03, 34.66), ("سانت كاترين", "Saint Catherine", 28.56, 33.95), ("طابا", "Taba", 29.49, 34.90),
        ("العريش", "Arish", 31.13, 33.80), ("رفح", "Rafah", 31.28, 34.24), ("الشيخ زويد", "Sheikh Zuweid", 31.21, 34.11),
        ("بئر العبد", "Bir El Abd", 31.02, 33.01),
        ("مرسى مطروح", "Marsa Matruh", 31.35, 27.24), ("العلمين", "El Alamein", 30.83, 28.95),
        ("الضبعة", "El Dabaa", 31.03, 28.43), ("سيوة", "Siwa", 29.20, 25.52), ("السلوم", "Sallum", 31.55, 25.16),
        ("الخارجة", "Kharga", 25.44, 30.55), ("الداخلة", "Dakhla", 25.49, 28.98), ("الفرافرة", "Farafra", 27.06, 27.97),
        ("باريس (الوادي الجديد)", "Baris", 24.67, 30.60),
    ],
    "SA": [("الرياض", "Riyadh", 24.71, 46.68), ("جدة", "Jeddah", 21.49, 39.19), ("مكة المكرمة", "Mecca", 21.39, 39.86),
           ("المدينة المنورة", "Medina", 24.47, 39.61), ("الدمام", "Dammam", 26.42, 50.09), ("الخبر", "Khobar", 26.22, 50.20),
           ("الطائف", "Taif", 21.27, 40.42), ("تبوك", "Tabuk", 28.38, 36.57), ("أبها", "Abha", 18.22, 42.51),
           ("بريدة", "Buraydah", 26.33, 43.97), ("حائل", "Hail", 27.52, 41.69), ("جازان", "Jazan", 16.89, 42.55),
           ("ينبع", "Yanbu", 24.09, 38.06), ("نجران", "Najran", 17.49, 44.13), ("الجبيل", "Jubail", 27.01, 49.66)],
    "AE": [("أبوظبي", "Abu Dhabi", 24.45, 54.38), ("دبي", "Dubai", 25.20, 55.27), ("الشارقة", "Sharjah", 25.35, 55.39),
           ("عجمان", "Ajman", 25.41, 55.51), ("العين", "Al Ain", 24.21, 55.74), ("رأس الخيمة", "Ras Al Khaimah", 25.79, 55.94),
           ("الفجيرة", "Fujairah", 25.13, 56.33), ("أم القيوين", "Umm Al Quwain", 25.56, 55.55)],
    "KW": [("الكويت", "Kuwait City", 29.38, 47.99), ("الجهراء", "Jahra", 29.34, 47.66), ("الأحمدي", "Ahmadi", 29.08, 48.08),
           ("حولي", "Hawalli", 29.33, 48.03), ("الفروانية", "Farwaniya", 29.28, 47.96)],
    "QA": [("الدوحة", "Doha", 25.29, 51.53), ("الوكرة", "Al Wakrah", 25.17, 51.60), ("الخور", "Al Khor", 25.68, 51.50),
           ("الريان", "Al Rayyan", 25.29, 51.42)],
    "BH": [("المنامة", "Manama", 26.23, 50.59), ("المحرق", "Muharraq", 26.26, 50.61), ("الرفاع", "Riffa", 26.13, 50.55)],
    "OM": [("مسقط", "Muscat", 23.59, 58.41), ("صلالة", "Salalah", 17.02, 54.09), ("صحار", "Sohar", 24.35, 56.71),
           ("نزوى", "Nizwa", 22.93, 57.53), ("صور", "Sur", 22.57, 59.53)],
    "JO": [("عمّان", "Amman", 31.95, 35.93), ("إربد", "Irbid", 32.56, 35.85), ("الزرقاء", "Zarqa", 32.07, 36.09),
           ("العقبة", "Aqaba", 29.53, 35.01), ("السلط", "Salt", 32.04, 35.73), ("مادبا", "Madaba", 31.72, 35.79)],
    "PS": [("القدس", "Jerusalem", 31.78, 35.22), ("غزة", "Gaza", 31.50, 34.47), ("رام الله", "Ramallah", 31.90, 35.20),
           ("نابلس", "Nablus", 32.22, 35.26), ("الخليل", "Hebron", 31.53, 35.10), ("خان يونس", "Khan Yunis", 31.35, 34.31),
           ("جنين", "Jenin", 32.46, 35.30), ("بيت لحم", "Bethlehem", 31.70, 35.20)],
    "LB": [("بيروت", "Beirut", 33.89, 35.50), ("طرابلس", "Tripoli", 34.44, 35.83), ("صيدا", "Sidon", 33.56, 35.37),
           ("صور", "Tyre", 33.27, 35.20), ("زحلة", "Zahle", 33.85, 35.90)],
    "SY": [("دمشق", "Damascus", 33.51, 36.28), ("حلب", "Aleppo", 36.20, 37.13), ("حمص", "Homs", 34.73, 36.71),
           ("اللاذقية", "Latakia", 35.52, 35.79), ("حماة", "Hama", 35.13, 36.75), ("طرطوس", "Tartus", 34.89, 35.89)],
    "IQ": [("بغداد", "Baghdad", 33.31, 44.36), ("البصرة", "Basra", 30.51, 47.78), ("الموصل", "Mosul", 36.34, 43.13),
           ("أربيل", "Erbil", 36.19, 44.01), ("النجف", "Najaf", 32.03, 44.35), ("كربلاء", "Karbala", 32.62, 44.02),
           ("السليمانية", "Sulaymaniyah", 35.56, 45.44), ("كركوك", "Kirkuk", 35.47, 44.39)],
    "YE": [("صنعاء", "Sanaa", 15.37, 44.19), ("عدن", "Aden", 12.79, 45.03), ("تعز", "Taiz", 13.58, 44.02),
           ("الحديدة", "Hodeidah", 14.80, 42.95), ("المكلا", "Mukalla", 14.54, 49.12)],
    "SD": [("الخرطوم", "Khartoum", 15.50, 32.56), ("أم درمان", "Omdurman", 15.65, 32.48),
           ("بورتسودان", "Port Sudan", 19.62, 37.22), ("كسلا", "Kassala", 15.45, 36.40), ("ود مدني", "Wad Madani", 14.40, 33.52)],
    "LY": [("طرابلس", "Tripoli", 32.89, 13.19), ("بنغازي", "Benghazi", 32.12, 20.09), ("مصراتة", "Misrata", 32.38, 15.09),
           ("سبها", "Sabha", 27.04, 14.43), ("طبرق", "Tobruk", 32.08, 23.96)],
    "TN": [("تونس", "Tunis", 36.81, 10.18), ("صفاقس", "Sfax", 34.74, 10.76), ("سوسة", "Sousse", 35.83, 10.64),
           ("القيروان", "Kairouan", 35.68, 10.10), ("بنزرت", "Bizerte", 37.27, 9.87)],
    "DZ": [("الجزائر", "Algiers", 36.75, 3.06), ("وهران", "Oran", 35.70, -0.63), ("قسنطينة", "Constantine", 36.37, 6.61),
           ("عنابة", "Annaba", 36.90, 7.77), ("البليدة", "Blida", 36.47, 2.83), ("سطيف", "Setif", 36.19, 5.41)],
    "MA": [("الرباط", "Rabat", 34.02, -6.84), ("الدار البيضاء", "Casablanca", 33.57, -7.59), ("مراكش", "Marrakesh", 31.63, -8.01),
           ("فاس", "Fez", 34.03, -5.00), ("طنجة", "Tangier", 35.76, -5.83), ("أكادير", "Agadir", 30.43, -9.60),
           ("مكناس", "Meknes", 33.90, -5.55)],
    "TR": [("أنقرة", "Ankara", 39.93, 32.86), ("إسطنبول", "Istanbul", 41.01, 28.98), ("إزمير", "Izmir", 38.42, 27.14),
           ("بورصة", "Bursa", 40.19, 29.06), ("أنطاليا", "Antalya", 36.90, 30.70), ("طرابزون", "Trabzon", 41.00, 39.72)],
    "GB": [("لندن", "London", 51.51, -0.13), ("مانشستر", "Manchester", 53.48, -2.24), ("برمنغهام", "Birmingham", 52.49, -1.89),
           ("ليفربول", "Liverpool", 53.41, -2.98), ("إدنبرة", "Edinburgh", 55.95, -3.19), ("غلاسكو", "Glasgow", 55.86, -4.25)],
    "DE": [("برلين", "Berlin", 52.52, 13.40), ("ميونخ", "Munich", 48.14, 11.58), ("هامبورغ", "Hamburg", 53.55, 9.99),
           ("فرانكفورت", "Frankfurt", 50.11, 8.68), ("كولونيا", "Cologne", 50.94, 6.96), ("شتوتغارت", "Stuttgart", 48.78, 9.18)],
    "FR": [("باريس", "Paris", 48.86, 2.35), ("مرسيليا", "Marseille", 43.30, 5.37), ("ليون", "Lyon", 45.76, 4.84),
           ("تولوز", "Toulouse", 43.60, 1.44), ("نيس", "Nice", 43.71, 7.26)],
    "IT": [("روما", "Rome", 41.90, 12.50), ("ميلانو", "Milan", 45.46, 9.19), ("نابولي", "Naples", 40.85, 14.27),
           ("تورينو", "Turin", 45.07, 7.69), ("فلورنسا", "Florence", 43.77, 11.26)],
    "ES": [("مدريد", "Madrid", 40.42, -3.70), ("برشلونة", "Barcelona", 41.39, 2.17), ("فالنسيا", "Valencia", 39.47, -0.38),
           ("إشبيلية", "Seville", 37.39, -5.98), ("غرناطة", "Granada", 37.18, -3.60)],
    "US": [("واشنطن", "Washington", 38.91, -77.04, "America/New_York"), ("نيويورك", "New York", 40.71, -74.01, "America/New_York"),
           ("لوس أنجلوس", "Los Angeles", 34.05, -118.24, "America/Los_Angeles"),
           ("شيكاغو", "Chicago", 41.88, -87.63, "America/Chicago"), ("هيوستن", "Houston", 29.76, -95.37, "America/Chicago"),
           ("سان فرانسيسكو", "San Francisco", 37.77, -122.42, "America/Los_Angeles"),
           ("ميامي", "Miami", 25.76, -80.19, "America/New_York"), ("سياتل", "Seattle", 47.61, -122.33, "America/Los_Angeles"),
           ("ديترويت", "Detroit", 42.33, -83.05, "America/Detroit"), ("دنفر", "Denver", 39.74, -104.99, "America/Denver")],
    "CA": [("أوتاوا", "Ottawa", 45.42, -75.70, "America/Toronto"), ("تورونتو", "Toronto", 43.65, -79.38, "America/Toronto"),
           ("مونتريال", "Montreal", 45.50, -73.57, "America/Toronto"), ("فانكوفر", "Vancouver", 49.28, -123.12, "America/Vancouver"),
           ("كالغاري", "Calgary", 51.05, -114.07, "America/Edmonton")],
    "RU": [("موسكو", "Moscow", 55.76, 37.62), ("سانت بطرسبرغ", "Saint Petersburg", 59.93, 30.36),
           ("قازان", "Kazan", 55.79, 49.12)],
    "CN": [("بكين", "Beijing", 39.90, 116.41), ("شنغهاي", "Shanghai", 31.23, 121.47), ("قوانغتشو", "Guangzhou", 23.13, 113.26),
           ("شنتشن", "Shenzhen", 22.54, 114.06)],
    "IN": [("نيودلهي", "New Delhi", 28.61, 77.21), ("مومباي", "Mumbai", 19.08, 72.88), ("بنغالور", "Bangalore", 12.97, 77.59),
           ("حيدر آباد", "Hyderabad", 17.39, 78.49), ("كولكاتا", "Kolkata", 22.57, 88.36)],
    "PK": [("إسلام آباد", "Islamabad", 33.68, 73.05), ("كراتشي", "Karachi", 24.86, 67.01), ("لاهور", "Lahore", 31.55, 74.34)],
    "MY": [("كوالالمبور", "Kuala Lumpur", 3.14, 101.69), ("بينانغ", "Penang", 5.41, 100.33), ("جوهور بهرو", "Johor Bahru", 1.49, 103.74)],
    "ID": [("جاكرتا", "Jakarta", -6.21, 106.85), ("سورابايا", "Surabaya", -7.25, 112.75), ("بالي", "Bali (Denpasar)", -8.65, 115.22,
                                                                                         "Asia/Makassar")],
    "AU": [("كانبرا", "Canberra", -35.28, 149.13), ("سيدني", "Sydney", -33.87, 151.21),
           ("ملبورن", "Melbourne", -37.81, 144.96, "Australia/Melbourne"), ("بريزبن", "Brisbane", -27.47, 153.03, "Australia/Brisbane"),
           ("بيرث", "Perth", -31.95, 115.86, "Australia/Perth")],
    "BR": [("برازيليا", "Brasilia", -15.79, -47.88), ("ساو باولو", "Sao Paulo", -23.55, -46.63),
           ("ريو دي جانيرو", "Rio de Janeiro", -22.91, -43.17)],
    "JP": [("طوكيو", "Tokyo", 35.68, 139.69), ("أوساكا", "Osaka", 34.69, 135.50), ("كيوتو", "Kyoto", 35.01, 135.77)],
    "NL": [("أمستردام", "Amsterdam", 52.37, 4.90), ("روتردام", "Rotterdam", 51.92, 4.48), ("لاهاي", "The Hague", 52.08, 4.30)],
}

COUNTRY = {c[0]: c for c in COUNTRIES}


def cities_of(code):
    """Cities of a country: [(Arabic, English, lat, lon, time zone)] (the capital when no list is kept)."""
    c = COUNTRY.get(code)
    if not c:
        return []
    out = []
    for row in CITY_DATA.get(code, []):
        out.append((row[0], row[1], row[2], row[3], row[4] if len(row) > 4 else c[3]))
    if not out:
        out = [(c[5], c[6], c[7], c[8], c[3])]
    return out


CITIES = [(a, e, la, lo) for a, e, la, lo, _tz in cities_of("EG")]   # used by the welcome screen


def tz_offset_hours(tzname, std=0.0, when=None):
    """UTC offset of a time zone right now (zoneinfo when available, else the standard offset)."""
    try:
        from zoneinfo import ZoneInfo
        import datetime as _dt
        now = _dt.datetime.fromtimestamp(when or time.time(), ZoneInfo(tzname))
        return now.utcoffset().total_seconds() / 3600.0
    except Exception:
        return float(std)


def place_time(tzname, std=0.0):
    """(struct_time, offset_hours) for a time zone."""
    off = tz_offset_hours(tzname, std)
    return time.gmtime(time.time() + off * 3600), off


def find_place(text):
    """Finds a country or city named in a message (Arabic or English).
    Returns {"name", "country", "tz", "std", "lat", "lon"} or None."""
    msg = " " + normalize_ar(text) + " "
    best = None
    for code, rows in list(CITY_DATA.items()):
        c = COUNTRY[code]
        for row in rows:
            for nm in (row[0], row[1]):
                n = normalize_ar(nm.split(" (")[0])
                if n and len(n) > 2 and f" {n} " in msg and (best is None or len(n) > best[0]):
                    best = (len(n), {"name": row[0] if has_ar(text) else row[1], "country": c[1] if has_ar(text)
                                     else c[2], "tz": row[4] if len(row) > 4 else c[3], "std": c[4],
                                     "lat": row[2], "lon": row[3]})
    for c in COUNTRIES:
        for nm in (c[1], c[2], c[5], c[6]):
            n = normalize_ar(nm)
            if n and len(n) > 2 and f" {n} " in msg and (best is None or len(n) > best[0]):
                best = (len(n), {"name": c[1] if has_ar(text) else c[2], "country": c[1] if has_ar(text) else c[2],
                                 "tz": c[3], "std": c[4], "lat": c[7], "lon": c[8]})
    for alias, code in (("امريكا", "US"), ("america", "US"), ("usa", "US"), ("انجلترا", "GB"), ("بريطانيا", "GB"),
                        ("england", "GB"), ("uk", "GB"), ("الامارات", "AE"), ("السعوديه", "SA"), ("المانيا", "DE"),
                        ("روسيا", "RU"), ("اليابان", "JP"), ("الصين", "CN"), ("كوريا", "KR"), ("ماليزيا", "MY")):
        if f" {alias} " in msg and best is None:
            c = COUNTRY[code]
            best = (1, {"name": c[1] if has_ar(text) else c[2], "country": c[1] if has_ar(text) else c[2],
                        "tz": c[3], "std": c[4], "lat": c[7], "lon": c[8]})
    return best[1] if best else None


RAIN_CODES = set(range(51, 68)) | {80, 81, 82, 95, 96, 99}
SNOW_CODES = set(range(71, 78)) | {85, 86}
PRAYERS = ["fajr", "dhuhr", "asr", "maghrib", "isha"]


def weather_kind(code):
    try:
        code = int(code)
    except (TypeError, ValueError):
        return "unknown"
    if code == 0:
        return "clear"
    if code in (1, 2, 3):
        return "cloudy"
    if code in (45, 48):
        return "fog"
    if code in SNOW_CODES:
        return "snow"
    if code in (95, 96, 99):
        return "storm"
    if code in RAIN_CODES:
        return "rain"
    return "cloudy"


def http_text(url, timeout=10):
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0 (PixelPal desktop pet)"})
    with urllib.request.urlopen(req, timeout=timeout) as r:
        return r.read().decode("utf-8", "replace")


def fmt_clock(t, ar=True):
    lt = time.localtime(t)
    h = lt.tm_hour % 12 or 12
    if ar:
        return f"{h}:{lt.tm_min:02d} {'ص' if lt.tm_hour < 12 else 'م'}"
    return f"{h}:{lt.tm_min:02d} {'AM' if lt.tm_hour < 12 else 'PM'}"


def news_url_for(lang, custom=""):
    if custom.strip():
        return custom.strip()
    if lang == "ar":
        return "https://news.google.com/rss?hl=ar&gl=EG&ceid=EG:ar"
    return "https://news.google.com/rss?hl=en-US&gl=US&ceid=US:en"


def fetch_news(url, n=6):
    """Headlines from an RSS / Atom feed: [(title, source)]."""
    import xml.etree.ElementTree as ET
    root = ET.fromstring(http_text(url).encode("utf-8"))
    out = []
    for it in root.iter():
        tag = it.tag.split("}")[-1]
        if tag not in ("item", "entry"):
            continue
        title, src = "", ""
        for ch in it:
            t = ch.tag.split("}")[-1]
            if t == "title" and ch.text:
                title = ch.text.strip()
            elif t == "source" and ch.text:
                src = ch.text.strip()
        if " - " in title and not src:
            title, src = title.rsplit(" - ", 1)
        elif src and title.endswith(" - " + src):
            title = title[: -len(src) - 3]
        if title:
            out.append((title.strip(), src.strip()))
        if len(out) >= n:
            break
    return out


def parse_ics(text, day_start=None, days=2):
    """Events from an iCalendar (.ics) feed that start between day_start and day_start + days:
    [(start_epoch, all_day, title, place)]. Handles UTC times, local times and all-day events (no repeat rules)."""
    import calendar as _cal
    day_start = day_start or time.mktime(time.localtime()[:3] + (0, 0, 0, 0, 0, -1))
    end = day_start + days * 86400
    lines = []
    for raw in text.replace("\r\n", "\n").split("\n"):
        if raw.startswith((" ", "\t")) and lines:
            lines[-1] += raw[1:]
        else:
            lines.append(raw)
    out, ev = [], None
    for ln in lines:
        if ln == "BEGIN:VEVENT":
            ev = {}
        elif ln == "END:VEVENT" and ev is not None:
            st = ev.get("DTSTART")
            if st:
                v = st.split(":")[-1].strip()
                try:
                    if len(v) == 8:
                        t = time.mktime((int(v[:4]), int(v[4:6]), int(v[6:8]), 0, 0, 0, 0, 0, -1))
                        allday = True
                    else:
                        tt = (int(v[:4]), int(v[4:6]), int(v[6:8]), int(v[9:11]), int(v[11:13]), 0, 0, 0, -1)
                        t = _cal.timegm(tt) if v.endswith("Z") else time.mktime(tt)
                        allday = False
                    if day_start <= t < end:
                        title = ev.get("SUMMARY", "").split(":", 1)[-1].replace("\\,", ",").replace("\\n", " ")
                        place = ev.get("LOCATION", "").split(":", 1)[-1].replace("\\,", ",")
                        out.append((t, allday, title.strip() or "—", place.strip()))
                except (ValueError, IndexError):
                    pass
            ev = None
        elif ev is not None and ":" in ln:
            key = ln.split(":", 1)[0].split(";", 1)[0]
            if key in ("DTSTART", "SUMMARY", "LOCATION"):
                ev[key] = ln.split(";", 1)[1] if key == "DTSTART" and ";" in ln.split(":", 1)[0] else ln.split(":", 1)[1] \
                    if key != "DTSTART" else ln
    return sorted(out)


def http_json(url, timeout=8):
    req = urllib.request.Request(url, headers={"User-Agent": "PixelPal/14 (desktop pet)"})
    with urllib.request.urlopen(req, timeout=timeout) as r:
        return json.loads(r.read().decode("utf-8"))


def geocode_city(name, lang="ar", country=None):
    """Finds a city with the free Open-Meteo geocoding service (inside one country when given).
    Returns {name, name_en, lat, lon, tz, country} or None."""
    p = {"name": name, "count": 1, "language": "ar" if lang == "ar" else "en"}
    if country:
        p["countryCode"] = country
    data = http_json("https://geocoding-api.open-meteo.com/v1/search?" + urllib.parse.urlencode(p))
    res = (data or {}).get("results") or []
    if not res:
        return None
    r = res[0]
    return {"name": r.get("name", name), "name_en": r.get("name", name), "lat": r["latitude"], "lon": r["longitude"],
            "tz": r.get("timezone", ""), "country": r.get("country_code", country or "")}


def fetch_weather(lat, lon):
    """Current weather from Open-Meteo: {temp, code, kind, rain, day}."""
    q = urllib.parse.urlencode({"latitude": lat, "longitude": lon,
                                "current": "temperature_2m,weather_code,precipitation,is_day"})
    data = http_json("https://api.open-meteo.com/v1/forecast?" + q)
    cur = data["current"]
    kind = weather_kind(cur.get("weather_code"))
    return {"temp": float(cur.get("temperature_2m")), "code": cur.get("weather_code"), "kind": kind,
            "rain": kind in ("rain", "storm") or float(cur.get("precipitation") or 0) > 0.1,
            "day": bool(cur.get("is_day", 1)), "at": time.time()}


def _julian(y, m, d):
    if m <= 2:
        y -= 1
        m += 12
    a = y // 100
    b = 2 - a + a // 4
    return int(365.25 * (y + 4716)) + int(30.6001 * (m + 1)) + d + b - 1524.5


def prayer_times(lat, lon, day=None, tz_hours=None):
    """Prayer times for one day, calculated on this computer (Egyptian General Authority of Survey:
    Fajr 19.5 degrees, Isha 17.5 degrees, Asr shadow factor 1). Returns {name: minutes after midnight}."""
    lt = time.localtime(day or time.time())
    if tz_hours is None:
        tz_hours = (lt.tm_gmtoff or 0) / 3600.0
    jd = _julian(lt.tm_year, lt.tm_mon, lt.tm_mday) - lon / 360.0
    dd = jd - 2451545.0
    rad, deg = math.radians, math.degrees
    g = rad((357.529 + 0.98560028 * dd) % 360)
    q = (280.459 + 0.98564736 * dd) % 360
    lam = rad((q + 1.915 * math.sin(g) + 0.020 * math.sin(2 * g)) % 360)
    e = rad(23.439 - 0.00000036 * dd)
    ra = deg(math.atan2(math.cos(e) * math.sin(lam), math.cos(lam))) / 15.0
    decl = math.asin(math.sin(e) * math.sin(lam))
    eqt = q / 15.0 - (ra % 24)
    eqt = (eqt + 12) % 24 - 12
    noon = 12 + tz_hours - lon / 15.0 - eqt
    phi = rad(lat)

    def hour_angle(angle_below):
        v = (-math.sin(rad(angle_below)) - math.sin(decl) * math.sin(phi)) / (math.cos(decl) * math.cos(phi))
        return deg(math.acos(max(-1.0, min(1.0, v)))) / 15.0

    def asr_angle(factor):
        a = -deg(math.atan(1.0 / (factor + math.tan(abs(phi - decl)))))
        return hour_angle(a)

    times = {"fajr": noon - hour_angle(19.5), "sunrise": noon - hour_angle(0.833), "dhuhr": noon,
             "asr": noon + asr_angle(1), "maghrib": noon + hour_angle(0.833), "isha": noon + hour_angle(17.5)}
    return {k: int(round((v % 24) * 60)) for k, v in times.items()}


def fmt_minutes(m):
    h, mi = divmod(int(m) % 1440, 60)
    ampm_ar = "ص" if h < 12 else "م"
    ampm_en = "AM" if h < 12 else "PM"
    h12 = h % 12 or 12
    return f"{h12}:{mi:02d} " + (ampm_ar if LANG == "ar" else ampm_en)


class _SYSTEM_POWER_STATUS(ctypes.Structure):
    _fields_ = [("ACLineStatus", ctypes.c_ubyte), ("BatteryFlag", ctypes.c_ubyte),
                ("BatteryLifePercent", ctypes.c_ubyte), ("SystemStatusFlag", ctypes.c_ubyte),
                ("BatteryLifeTime", ctypes.c_ulong), ("BatteryFullLifeTime", ctypes.c_ulong)]


def battery_status():
    """(percent, plugged_in) or (None, None) when there is no battery or it can't be read."""
    if sys.platform == "darwin":
        out = _run_text(["pmset", "-g", "batt"])
        m = re.search(r"(\d+)%", out)
        if not m:
            return None, None
        return int(m.group(1)), ("AC Power" in out or "charging" in out.lower() and "discharging" not in out.lower())
    if sys.platform != "win32":
        return None, None
    st = _SYSTEM_POWER_STATUS()
    try:
        if not ctypes.windll.kernel32.GetSystemPowerStatus(ctypes.byref(st)):
            return None, None
    except Exception:
        return None, None
    if st.BatteryFlag == 128 or st.BatteryLifePercent == 255:
        return None, None
    return int(st.BatteryLifePercent), st.ACLineStatus == 1


def internet_ok(timeout=2.5):
    for host in (("1.1.1.1", 53), ("8.8.8.8", 53)):
        try:
            socket.create_connection(host, timeout=timeout).close()
            return True
        except OSError:
            continue
    return False


class KeyCounter(threading.Thread):
    """Counts key presses (never which keys) to know when you are typing fast. Windows only."""
    KEYS = list(range(0x30, 0x5B)) + [0x20, 0x08, 0x0D, 0xBA, 0xBB, 0xBC, 0xBD, 0xBE, 0xBF, 0xC0, 0xDB, 0xDC,
                                      0xDD, 0xDE]

    def __init__(self):
        super().__init__(daemon=True)
        self.presses = collections.deque(maxlen=200)
        self.running = sys.platform == "win32"

    def run(self):
        if not self.running:
            return
        get = ctypes.windll.user32.GetAsyncKeyState
        down = set()
        while self.running:
            try:
                now = time.time()
                for k in self.KEYS:
                    if get(k) & 0x8000:
                        if k not in down:
                            down.add(k)
                            self.presses.append(now)
                    elif k in down:
                        down.discard(k)
            except Exception:
                pass
            time.sleep(0.025)

    def rate(self, window=2.5):
        now = time.time()
        return sum(1 for t in list(self.presses) if now - t <= window) / window


def start_power_watch(callback):
    """Hidden window that hears the laptop lid, sleep / wake and screen lock. callback(kind) with kind in
    lid_close, lid_open, suspend, resume, lock, unlock. Windows only; returns a handle to keep alive."""
    if sys.platform != "win32":
        return None
    try:
        from ctypes import wintypes
        user32 = ctypes.windll.user32
        WNDPROC = ctypes.WINFUNCTYPE(ctypes.c_ssize_t, wintypes.HWND, wintypes.UINT, wintypes.WPARAM, wintypes.LPARAM)

        class WNDCLASSW(ctypes.Structure):
            _fields_ = [("style", wintypes.UINT), ("lpfnWndProc", WNDPROC), ("cbClsExtra", ctypes.c_int),
                        ("cbWndExtra", ctypes.c_int), ("hInstance", wintypes.HINSTANCE), ("hIcon", wintypes.HICON),
                        ("hCursor", wintypes.HANDLE), ("hbrBackground", wintypes.HBRUSH),
                        ("lpszMenuName", wintypes.LPCWSTR), ("lpszClassName", wintypes.LPCWSTR)]

        class GUID(ctypes.Structure):
            _fields_ = [("Data1", ctypes.c_ulong), ("Data2", ctypes.c_ushort), ("Data3", ctypes.c_ushort),
                        ("Data4", ctypes.c_ubyte * 8)]

        class PBSETTING(ctypes.Structure):
            _fields_ = [("PowerSetting", GUID), ("DataLength", wintypes.DWORD), ("Data", ctypes.c_ubyte * 4)]

        user32.DefWindowProcW.argtypes = [wintypes.HWND, wintypes.UINT, wintypes.WPARAM, wintypes.LPARAM]
        user32.DefWindowProcW.restype = ctypes.c_ssize_t
        state = {"first_lid": True}

        def proc(hwnd, msg, wp, lp):
            try:
                if msg == 0x0218:                       # WM_POWERBROADCAST
                    if wp == 0x8013 and lp:              # PBT_POWERSETTINGCHANGE (lid switch)
                        st = ctypes.cast(lp, ctypes.POINTER(PBSETTING)).contents
                        if state["first_lid"]:
                            state["first_lid"] = False
                        else:
                            callback("lid_open" if st.Data[0] else "lid_close")
                    elif wp == 4:                        # PBT_APMSUSPEND
                        callback("suspend")
                    elif wp in (7, 0x12):                # PBT_APMRESUMESUSPEND / RESUMEAUTOMATIC
                        callback("resume")
                    return 1
                if msg == 0x02B1:                       # WM_WTSSESSION_CHANGE
                    if wp == 7:
                        callback("lock")
                    elif wp == 8:
                        callback("unlock")
            except Exception:
                log_error()
            return user32.DefWindowProcW(hwnd, msg, wp, lp)

        cb = WNDPROC(proc)
        hinst = ctypes.windll.kernel32.GetModuleHandleW(None)
        wc = WNDCLASSW()
        wc.lpfnWndProc = cb
        wc.hInstance = hinst
        wc.lpszClassName = "PixelPalPowerWatch"
        user32.RegisterClassW(ctypes.byref(wc))
        user32.CreateWindowExW.restype = wintypes.HWND
        user32.CreateWindowExW.argtypes = [wintypes.DWORD, wintypes.LPCWSTR, wintypes.LPCWSTR, wintypes.DWORD,
                                           ctypes.c_int, ctypes.c_int, ctypes.c_int, ctypes.c_int, wintypes.HWND,
                                           wintypes.HMENU, wintypes.HINSTANCE, wintypes.LPVOID]
        hwnd = user32.CreateWindowExW(0, "PixelPalPowerWatch", "PixelPal", 0, 0, 0, 0, 0, None, None, hinst, None)
        if not hwnd:
            return None
        lid = GUID(0xBA3E0F4D, 0xB817, 0x4094, (ctypes.c_ubyte * 8)(0xA2, 0xD1, 0xD5, 0x63, 0x79, 0xE6, 0xA0, 0xF3))
        try:
            user32.RegisterPowerSettingNotification.restype = ctypes.c_void_p
            user32.RegisterPowerSettingNotification.argtypes = [wintypes.HANDLE, ctypes.c_void_p, wintypes.DWORD]
            user32.RegisterPowerSettingNotification(hwnd, ctypes.byref(lid), 0)
        except Exception:
            pass
        try:
            ctypes.windll.wtsapi32.WTSRegisterSessionNotification(hwnd, 0)
        except Exception:
            pass
        return {"hwnd": hwnd, "proc": cb, "class": wc, "guid": lid}
    except Exception:
        log_error()
        return None


_DROP_KEEP = []          # window-procedure callbacks live for the whole run (freeing one crashes Windows)
_DROP_QUEUE = collections.deque()


def enable_file_drop(widget, callback):
    """Lets you drop files from Explorer on a widget: callback(list_of_paths). Windows only.

    The window procedure only reads the file names and puts them in a queue. A Tk timer hands them to the
    callback later, so no Tk code ever runs inside the Windows message handler (v12 crashed here)."""
    if sys.platform != "win32":
        return False
    try:
        from ctypes import wintypes
        user32, shell32 = ctypes.windll.user32, ctypes.windll.shell32
        hwnd = widget.winfo_id()
        WNDPROC = ctypes.WINFUNCTYPE(ctypes.c_ssize_t, wintypes.HWND, wintypes.UINT, wintypes.WPARAM, wintypes.LPARAM)
        is64 = ctypes.sizeof(ctypes.c_void_p) == 8
        set_long = user32.SetWindowLongPtrW if is64 else user32.SetWindowLongW
        set_long.restype = ctypes.c_void_p
        set_long.argtypes = [wintypes.HWND, ctypes.c_int, ctypes.c_void_p]
        user32.CallWindowProcW.restype = ctypes.c_ssize_t
        user32.CallWindowProcW.argtypes = [ctypes.c_void_p, wintypes.HWND, wintypes.UINT, wintypes.WPARAM,
                                           wintypes.LPARAM]
        shell32.DragQueryFileW.restype = wintypes.UINT
        shell32.DragQueryFileW.argtypes = [ctypes.c_void_p, wintypes.UINT, ctypes.c_wchar_p, wintypes.UINT]
        shell32.DragFinish.argtypes = [ctypes.c_void_p]
        shell32.DragAcceptFiles.argtypes = [wintypes.HWND, wintypes.BOOL]
        holder = {"old": None, "id": len(_DROP_KEEP)}

        def proc(h, msg, wp, lp):
            if msg == 0x0233:                           # WM_DROPFILES
                files = []
                try:
                    hdrop = ctypes.c_void_p(wp)
                    n = shell32.DragQueryFileW(hdrop, 0xFFFFFFFF, None, 0)
                    for i in range(min(n, 50)):
                        size = shell32.DragQueryFileW(hdrop, i, None, 0)
                        buf = ctypes.create_unicode_buffer(size + 2)
                        shell32.DragQueryFileW(hdrop, i, buf, size + 1)
                        files.append(buf.value)
                    shell32.DragFinish(hdrop)
                except Exception:
                    pass
                if files:
                    _DROP_QUEUE.append((holder["id"], files))
                return 0
            old = holder["old"]
            if not old:
                return 0
            return user32.CallWindowProcW(old, h, msg, wp, lp)

        cb = WNDPROC(proc)
        _DROP_KEEP.append((cb, holder, callback, widget))
        holder["old"] = set_long(hwnd, -4, ctypes.cast(cb, ctypes.c_void_p))
        shell32.DragAcceptFiles(hwnd, True)
        return True
    except Exception:
        log_error()
        return False


def pump_file_drops():
    """Called from a Tk timer: hands dropped files to their callbacks, safely."""
    while _DROP_QUEUE:
        idx, files = _DROP_QUEUE.popleft()
        try:
            _cb, _holder, callback, widget = _DROP_KEEP[idx]
            if widget.winfo_exists():
                callback(files)
        except Exception:
            log_error()


FILE_KINDS = {
    "pdf": (".pdf",), "doc": (".doc", ".docx", ".odt", ".rtf", ".txt", ".md"),
    "slides": (".ppt", ".pptx", ".key"), "sheet": (".xls", ".xlsx", ".csv"),
    "code": (".py", ".pyw", ".ipynb", ".c", ".cpp", ".h", ".js", ".ts", ".java", ".m", ".ino", ".html", ".css"),
    "image": (".png", ".jpg", ".jpeg", ".gif", ".bmp", ".webp", ".svg"),
    "video": (".mp4", ".mkv", ".avi", ".mov", ".webm"), "audio": (".mp3", ".wav", ".m4a", ".ogg", ".flac"),
    "archive": (".zip", ".rar", ".7z", ".tar", ".gz"), "program": (".exe", ".msi", ".bat"),
    "cad": (".sldprt", ".sldasm", ".dwg", ".step", ".stp", ".stl", ".f3d", ".pdsprj"),
}


def file_kind(path):
    if os.path.isdir(path):
        return "folder"
    ext = os.path.splitext(path)[1].lower()
    for kind, exts in FILE_KINDS.items():
        if ext in exts:
            return kind
    return "other"


# ---------------------------------------------------------------------------
# Sounds: tiny tones written once into pet_sounds, played with winsound (Windows)
# ---------------------------------------------------------------------------
SOUND_SPECS = {
    "jump": [(520, 0.06), (780, 0.08)], "hello": [(660, 0.07), (880, 0.1)],
    "pop": [(300, 0.04), (900, 0.05)], "land": [(440, 0.05), (330, 0.08)],
    "catch": [(990, 0.05), (1320, 0.07)], "miss": [(260, 0.12)],
    "chime": [(784, 0.12), (988, 0.12), (1175, 0.2)], "done": [(523, 0.1), (659, 0.1), (784, 0.1), (1047, 0.25)],
}


def _write_tone(path, notes, rate=22050, vol=0.28):
    frames = bytearray()
    for freq, dur in notes:
        n = int(rate * dur)
        for i in range(n):
            env = min(1.0, i / (rate * 0.005), (n - i) / (rate * 0.02))
            frames += struct.pack("<h", int(32767 * vol * env * math.sin(2 * math.pi * freq * i / rate)))
    with wave.open(path, "wb") as w:
        w.setnchannels(1)
        w.setsampwidth(2)
        w.setframerate(rate)
        w.writeframes(bytes(frames))


def prepare_sounds():
    if winsound is None and not IS_MAC:
        return
    try:
        os.makedirs(SOUND_DIR, exist_ok=True)
        for name, notes in SOUND_SPECS.items():
            p = os.path.join(SOUND_DIR, name + ".wav")
            if not os.path.exists(p):
                _write_tone(p, notes)
    except OSError:
        log_error()


def play_sound(store, name):
    if (winsound is None and not IS_MAC) or not store.get("sounds", True):
        return
    p = os.path.join(SOUND_DIR, name + ".wav")
    if os.path.exists(p):
        try:
            if IS_MAC:
                subprocess.Popen(["afplay", p], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
                return
            winsound.PlaySound(p, winsound.SND_FILENAME | winsound.SND_ASYNC | winsound.SND_NODEFAULT)
        except Exception:
            pass


def has_module(name):
    try:
        import importlib.util
        return importlib.util.find_spec(name) is not None
    except Exception:
        return False


def make_dpi_aware():
    """Sharp pixels on laptops with display scaling (125%, 150%)."""
    if sys.platform != "win32":
        return
    try:
        ctypes.windll.shcore.SetProcessDpiAwareness(1)
    except Exception:
        try:
            ctypes.windll.user32.SetProcessDPIAware()
        except Exception:
            pass


def set_startup(enabled):
    """Adds or removes a small .bat in the Windows Startup folder so the studio opens at sign-in."""
    if sys.platform != "win32":
        return
    folder = os.path.join(os.environ.get("APPDATA", ""), "Microsoft", "Windows",
                          "Start Menu", "Programs", "Startup")
    path = os.path.join(folder, "DesktopPet.bat")
    if enabled:
        if getattr(sys, "frozen", False):                  # built exe: start the exe itself
            line = f'start "" "{sys.executable}"'
        else:
            pyw = sys.executable.replace("python.exe", "pythonw.exe")
            if not os.path.exists(pyw):
                pyw = sys.executable
            line = f'start "" "{pyw}" "{os.path.abspath(__file__)}"'
        with open(path, "w", encoding="utf-8") as f:
            f.write(f'@echo off\r\n{line}\r\n')
    elif os.path.exists(path):
        os.remove(path)


def startup_enabled():
    folder = os.path.join(os.environ.get("APPDATA", ""), "Microsoft", "Windows",
                          "Start Menu", "Programs", "Startup")
    return os.path.exists(os.path.join(folder, "DesktopPet.bat"))


# ---------------------------------------------------------------------------
# Photo suggestion (runs on your computer only)
# ---------------------------------------------------------------------------
def _box(W, H, x0, y0, x1, y1, face):
    fx, fy, fw, fh = face
    a = max(0, int(fx + x0 * fw))
    b = max(0, int(fy + y0 * fh))
    c = min(W, int(fx + x1 * fw))
    d = min(H, int(fy + y1 * fh))
    return (a, b, c, d) if c > a and d > b else None


def _median_hex(img, box):
    r, g, b = ImageStat.Stat(img.crop(box)).median[:3]
    return "#%02x%02x%02x" % (int(r), int(g), int(b))


def _dark_pixels(img, box, thresh=90):
    if box is None:
        return [], 0.0
    data = list(img.crop(box).getdata())
    dark = [p for p in data if p[0] * 0.3 + p[1] * 0.59 + p[2] * 0.11 < thresh]
    return dark, len(dark) / max(1, len(data))


def _mean_hex(pixels):
    n = max(1, len(pixels))
    return "#%02x%02x%02x" % (sum(p[0] for p in pixels) // n,
                              sum(p[1] for p in pixels) // n,
                              sum(p[2] for p in pixels) // n)


def skin_face_box(img):
    """Finds the face as the biggest patch of skin colour in the upper part of the photo (no OpenCV needed).
    Returns (x, y, w, h) in the photo, or None."""
    W, H = img.size
    k = 160.0 / max(W, H)
    sm = img.resize((max(1, int(W * k)), max(1, int(H * k))))
    w, h = sm.size
    ycc = sm.convert("YCbCr").load()
    mask = [[False] * w for _ in range(h)]
    for y in range(int(h * 0.85)):
        for x in range(w):
            Y, cb, cr = ycc[x, y]
            mask[y][x] = Y > 50 and 77 <= cb <= 127 and 133 <= cr <= 173
    seen = [[False] * w for _ in range(h)]
    best = None
    for y in range(h):
        for x in range(w):
            if mask[y][x] and not seen[y][x]:
                stack, pts = [(x, y)], []
                seen[y][x] = True
                while stack:
                    cx, cy = stack.pop()
                    pts.append((cx, cy))
                    for nx, ny in ((cx + 1, cy), (cx - 1, cy), (cx, cy + 1), (cx, cy - 1)):
                        if 0 <= nx < w and 0 <= ny < h and mask[ny][nx] and not seen[ny][nx]:
                            seen[ny][nx] = True
                            stack.append((nx, ny))
                if best is None or len(pts) > len(best):
                    best = pts
    if not best or len(best) < w * h * 0.01:
        return None
    xs = [p[0] for p in best]
    ys = [p[1] for p in best]
    x0, x1, y0 = min(xs), max(xs), min(ys)
    fw = x1 - x0 + 1
    fh = min(max(ys) - y0 + 1, int(fw * 1.3))         # a face is about 1.3 times as tall as it is wide
    return (int(x0 / k), int(y0 / k), int(fw / k), int(fh / k))


def suggest_from_photo(path):
    """Returns (parts, notes). Suggests the simplest character that looks like the photo."""
    if Image is None:
        raise RuntimeError("لازم تثبت Pillow الأول: pip install pillow")
    img = Image.open(path).convert("RGB")
    W, H = img.size
    notes = []
    face, glasses = None, False
    if cv2 is not None and hasattr(cv2, "CascadeClassifier") and hasattr(cv2, "data"):
        try:
            import numpy as np
            gray = cv2.cvtColor(cv2.cvtColor(np.array(img), cv2.COLOR_RGB2BGR), cv2.COLOR_BGR2GRAY)
            fc = cv2.CascadeClassifier(os.path.join(cv2.data.haarcascades, "haarcascade_frontalface_default.xml"))
            size = max(40, W // 8)
            faces = fc.detectMultiScale(gray, 1.1, 5, minSize=(size, size))
            if len(faces):
                x, y, w, h = max(faces, key=lambda f: int(f[2]) * int(f[3]))
                face = (int(x), int(y), int(w), int(h))
                eg = cv2.CascadeClassifier(os.path.join(cv2.data.haarcascades, "haarcascade_eye_tree_eyeglasses.xml"))
                roi = gray[y:y + h // 2, x:x + w]
                glasses = len(eg.detectMultiScale(roi, 1.1, 5)) >= 2
        except Exception:
            face, glasses = None, False
    parts = new_character("male")
    if face is None:
        face = skin_face_box(img)                    # v13: works without OpenCV too
    if face is None:
        notes.append("ما قدرتش أحدد الوش في الصورة، فسيبت الألوان الافتراضية. اختار الألوان بإيدك، "
                     "أو جرب صورة واضح فيها وشك من قدام.")
        return parts, notes
    # hijab: the frame around the face is one even, non-skin colour
    ring = [b for b in (_box(W, H, -0.3, -0.35, 1.3, -0.05, face), _box(W, H, -0.3, 0.1, -0.05, 1.0, face),
                        _box(W, H, 1.05, 0.1, 1.3, 1.0, face)) if b]
    if ring and ImageStat is not None:
        try:
            st_ = [ImageStat.Stat(img.crop(b)) for b in ring]
            even = all(sum(x.stddev) / 3 < 38 for x in st_)
            cols = [tuple(int(v) for v in x.median) for x in st_]
            close = max(abs(cols[i][k] - cols[0][k]) for i in range(len(cols)) for k in range(3)) < 45
            bright = sum(cols[0]) / 3 > 70
            if even and close and bright:
                parts.update(gender="female", hair_style="hijab", hijab_color="#%02x%02x%02x" % cols[0])
                notes.append("شكلك لابسة طرحة، فعملتها بنفس اللون.")
        except Exception:
            pass
    skin_box = _box(W, H, 0.35, 0.55, 0.65, 0.85, face)
    if skin_box:
        parts["skin"] = _median_hex(img, skin_box)
    hair_box = _box(W, H, 0.1, -0.25, 0.9, 0.1, face)
    dark, frac = _dark_pixels(img, hair_box)
    if frac > 0.08:
        parts["hair_color"] = _mean_hex(dark)
    else:
        notes.append("الشعر فاتح أو مش واضح، فسيبت اللون الافتراضي.")
    side_boxes = [_box(W, H, -0.25, 0.2, -0.05, 1.3, face), _box(W, H, 1.05, 0.2, 1.25, 1.3, face)]
    if parts.get("hair_style") != "hijab":
        long_hair = any(_dark_pixels(img, b)[1] > 0.3 for b in side_boxes if b)
        parts["hair_style"] = "long" if long_hair else "short"
        if long_hair:
            parts["gender"] = "female"
            notes.append("الشعر طويل، فعملته بنت. تقدر تغيّرها من النوع.")
    beard_box = _box(W, H, 0.25, 0.8, 0.75, 1.0, face)
    if _dark_pixels(img, beard_box)[1] > 0.35:
        parts["facial_hair"] = "beard"
        notes.append("شكلك عندك دقن، فحطيتها.")
    top_box = _box(W, H, 0.1, 1.5, 0.9, 2.2, face)
    if top_box:
        parts["top"] = _median_hex(img, top_box)
    if glasses:
        parts["accessory"] = "glasses"
        notes.append("لقيت نضارة في الصورة، فحطيتها.")
    notes.append("عشان أسهل شكل، اللبس العلوي هودي والسفلي بنطلون. تقدر تغيّرهم.")
    return parts, notes




# ---------------------------------------------------------------------------
# Pixel-art sprite engine. Characters are built pixel by pixel from their parts,
# outlined, then scaled up with sharp (nearest-neighbour) pixels.
# ---------------------------------------------------------------------------
def shade(hex_color, factor):
    r, g, b = (int(hex_color[i:i + 2], 16) for i in (1, 3, 5))
    return "#%02x%02x%02x" % tuple(max(0, min(255, int(v * factor))) for v in (r, g, b))


def mix(a, b, t=0.5):
    ca = [int(a[i:i + 2], 16) for i in (1, 3, 5)]
    cb = [int(b[i:i + 2], 16) for i in (1, 3, 5)]
    return "#%02x%02x%02x" % tuple(int(x + (y - x) * t) for x, y in zip(ca, cb))


class Grid:
    def __init__(self, w, h, dy=0):
        self.w, self.h, self.dy = w, h, dy
        self.p = [[None] * w for _ in range(h)]

    def px(self, x, y, c):
        y += self.dy
        if 0 <= x < self.w and 0 <= y < self.h:
            self.p[y][x] = c

    def rect(self, x0, y0, x1, y1, c):
        for y in range(y0, y1 + 1):
            for x in range(x0, x1 + 1):
                self.px(x, y, c)


def pose_spec(pose, frame):
    s = {"dy": 0, "lift_l": 0, "lift_r": 0, "arm_l": "down", "arm_r": "down",
         "seat": False, "desk": False, "type": 0, "wave": 0, "perch": False}
    if pose == "walk":
        f = frame % 4
        if f == 1:
            s.update(dy=-1, lift_l=1, arm_l="back", arm_r="fwd")
        elif f == 3:
            s.update(dy=-1, lift_r=1, arm_l="fwd", arm_r="back")
    elif pose == "sit":
        s.update(dy=2, seat=True, desk=True, arm_l="desk", arm_r="desk", type=frame % 2)
    elif pose == "chill":
        s.update(dy=2, seat=True)
    elif pose == "perch":
        s.update(perch=True, lift_l=frame % 2, lift_r=1 - frame % 2)
    elif pose == "dance":
        f = frame % 4
        s.update(dy=-1 if f in (1, 3) else 0,
                 arm_l="up" if f < 2 else "fwd", arm_r="fwd" if f < 2 else "up",
                 lift_l=1 if f == 1 else 0, lift_r=1 if f == 3 else 0)
    elif pose in ("held", "chute", "catch"):
        s.update(arm_l="up", arm_r="up", lift_l=frame % 2, lift_r=1 - frame % 2)
    elif pose == "wave":
        s.update(arm_r="up", wave=frame % 2)
    elif pose == "jump":
        s.update(dy=-2 if frame % 2 else 0, arm_l="up", arm_r="up")
    elif pose == "hug":
        s.update(arm_r="reach", arm_l="reach", dy=-(frame % 2))
    return s


def _headphones(R, col):
    R(8, 0, 19, 0, col)
    R(6, 1, 7, 1, col)
    R(20, 1, 21, 1, col)
    R(5, 2, 5, 9, col)
    R(22, 2, 22, 9, col)
    R(4, 10, 6, 14, col)
    R(21, 10, 23, 14, col)


def _compose_body(cfg, s, face, d, closed, mouth_open, headphones=False):
    """Builds one frame. d: 0 = facing you, 1 = turned right, -1 = turned left (drawn right, then mirrored)."""
    c = dict(DEFAULT_PARTS)
    c.update(cfg)
    side = d != 0 and not s["seat"] and not s["perch"]
    fx = 1 if side else 0                           # face features move toward the side we look at
    skin, hair, top, bot = c["skin"], c["hair_color"], c["top"], c["bottom"]
    skin_d, hair_d, top_d, bot_d = shade(skin, 0.85), shade(hair, 0.75), shade(top, 0.78), shade(bot, 0.8)
    hair_l = mix(hair, "#ffffff", 0.22)
    shoe, acc, eye = c["shoes"], c["accessory_color"], c["eyes"]
    hc = c.get("hijab_color", "#6b4f8a")
    hc_d, hc_l = shade(hc, 0.78), mix(hc, "#ffffff", 0.25)
    female = c.get("gender") == "female"
    hs, ts, bs = c["hair_style"], c["top_style"], c["bottom_style"]
    hijab = hs in HIJABS
    fh = "none" if female else c.get("facial_hair", "none")
    dressy = ts in ("dress", "abaya", "galabeya")
    long_low = ts in ("abaya", "galabeya") or (bs == "long_skirt" and not dressy)
    coat = ts == "labcoat"
    coat_c = "#f4f6f8"
    g = Grid(SPR_W, SPR_H, s["dy"])
    R, P = g.rect, g.px

    if s["seat"]:                                   # chair behind the body
        R(4, 13, 5, 27, WOOD)
        R(22, 13, 23, 27, WOOD)
        R(4, 13, 23, 14, WOOD_L)
        R(5, 27, 22, 28, WOOD_L)
        R(5, 29, 6, 31, WOOD_D)
        R(21, 29, 22, 31, WOOD_D)
    if hs == "long":
        R(5, 6, 8, 25, hair_d)
        R(19, 6, 22, 25, hair_d)
    if hs == "hijab_long" and not s["seat"]:        # back of the khimar
        R(5, 8, 22, 26, hc_d)

    def leg(x0, x1, lift):
        bare = dressy or bs in ("skirt", "shorts", "long_skirt")
        if s["seat"]:
            col = skin if bare and not long_low else (top if dressy else bot)
            R(x0, 28, x1, 29, col)
            R(x0, 28, x1, 28, mix(col, "#ffffff", 0.15))
            R(x0, 30, x1, 30, shoe)
            R(x0, 31, x1, 31, shade(shoe, 0.7))
            return
        if s["perch"]:                              # sitting on an edge, legs hanging and swinging
            col = skin if (bare and not long_low) else (top if dressy else bot)
            R(x0, 27, x1, 28, col)
            R(x0 + 1, 29, x1 - 1, 32 - lift, skin if (bare and not long_low) else col)
            R(x0 + 1, 33 - lift, x1, 33 - lift, shoe)
            R(x0 + 1, 34 - lift, x1, 34 - lift, shade(shoe, 0.7))
            return
        bottom = 31 - lift
        if long_low:
            pass                                    # covered by the abaya or long skirt
        elif dressy or bs == "skirt":
            R(x0 + 1, 28, x1 - 1, bottom, skin)
        elif bs == "shorts":
            R(x0, 28, x1, 29, bot)
            R(x0 + 1, 30, x1 - 1, bottom, skin)
        else:
            R(x0, 28, x1, bottom, bot)
            if bs == "jeans":
                P(x0 + 1, 29, mix(bot, "#ffffff", 0.3))
                R(x0, bottom, x1, bottom, mix(bot, "#ffffff", 0.2))
        off = 1 if d > 0 else (-1 if d < 0 else 0)
        R(x0 + off, 32 - lift, x1 + off, 32 - lift, shoe)
        R(x0 + off, 33 - lift, x1 + off, 33 - lift, shade(shoe, 0.7))
    leg(9, 13, s["lift_l"])
    leg(14, 18, s["lift_r"])
    if bs == "pajama" and not dressy and not s["seat"] and not s["perch"]:
        for x, lift in ((11, s["lift_l"]), (16, s["lift_r"])):
            R(x, 28, x, 30 - lift, mix(bot, "#ffffff", 0.5))
    if bs in ("pants", "jeans") and not dressy and not s["seat"] and not s["perch"]:
        for y in range(28, 31):
            P(13, y, bot_d)

    low = 29 if (s["seat"] or s["perch"]) else 31
    if ts in ("abaya", "galabeya"):
        R(8, 19, 19, 27, top)
        R(7, 28, 20, low, top)
        R(7, low, 20, low, top_d)
        R(13, 19, 14, low, top_d)                   # front line
        R(8, 19, 19, 19, mix(top, "#ffffff", 0.2))
    elif ts == "dress":
        R(8, 19, 19, 27, top)
        R(7, 28, 20, 30 if not s["seat"] else 29, top)
        R(7, 30 if not s["seat"] else 29, 20, 30 if not s["seat"] else 29, top_d)
    else:
        R(8, 19, 19, 27, coat_c if coat else top)
        R(8, 27, 19, 27, shade(coat_c, 0.85) if coat else top_d)
    if bs == "long_skirt" and not dressy:
        R(8, 27, 19, 28, bot)
        R(7, 29, 20, low, bot)
        R(7, low, 20, low, bot_d)
    R(18, 20, 19, 26, shade(coat_c, 0.85) if coat else top_d)
    if ts == "galabeya":
        R(13, 19, 14, 23, top_d)                    # neck opening
        R(12, 19, 15, 19, mix(top, "#ffffff", 0.35))
        for y in range(20, 24, 2):
            P(12, y, mix(top, "#ffd27a", 0.5))     # embroidery
            P(15, y, mix(top, "#ffd27a", 0.5))
    elif ts == "polo":
        R(11, 19, 12, 20, mix(top, "#ffffff", 0.35))    # collar points
        R(15, 19, 16, 20, mix(top, "#ffffff", 0.35))
        R(13, 19, 14, 22, top_d)
        P(13, 20, "#ffffff")
        P(13, 22, "#ffffff")
        R(9, 22, 10, 22, mix(top, "#ffffff", 0.2))      # tiny logo
    elif ts == "sweater":
        light = mix(top, "#ffffff", 0.25)
        for x in (10, 13, 16):                          # cable knit
            for y in range(20, 26):
                if (x + y) % 2 == 0:
                    P(x, y, light)
        R(8, 26, 19, 27, top_d)                         # ribbed hem
        R(11, 19, 16, 19, top_d)
    elif ts == "jersey":
        R(12, 19, 15, 19, "#ffffff")
        R(13, 20, 14, 20, "#ffffff")
        R(8, 20, 8, 26, "#ffffff")                      # side stripes
        R(19, 20, 19, 26, "#ffffff")
        for x, y in ((11, 22), (11, 23), (11, 24), (11, 25), (10, 23)):     # number 10
            P(x, y, "#ffffff")
        for x, y in ((13, 22), (14, 22), (15, 22), (13, 23), (15, 23), (13, 24), (15, 24), (13, 25), (14, 25),
                     (15, 25)):
            P(x, y, "#ffffff")
    elif ts == "vest":
        R(11, 19, 16, 27, "#f6f6f6")                    # shirt under the vest
        R(13, 19, 14, 19, skin)
        R(13, 20, 14, 26, "#3a4a7a")                    # tie
        R(8, 19, 10, 27, top)
        R(17, 19, 19, 27, top)
        R(11, 22, 11, 27, top)
        R(16, 22, 16, 27, top)
        P(11, 24, "#ffd27a")
        P(16, 24, "#ffd27a")
    elif ts == "hoodie":
        R(10, 19, 17, 19, top_d)
        for x in (12, 15):
            P(x, 20, "#eeeeee")
            P(x, 21, "#eeeeee")
        R(10, 24, 17, 25, top_d)
    elif ts == "shirt":
        R(12, 19, 15, 19, skin)
        R(13, 20, 14, 20, skin)
    elif ts == "jacket":
        R(12, 19, 15, 27, "#f2f2f2")                # shirt under the open jacket
        R(13, 19, 14, 19, skin)
        R(11, 19, 11, 27, top_d)
        R(16, 19, 16, 27, top_d)
        P(10, 23, top_d)
    elif ts == "suit":
        R(12, 19, 15, 22, "#f7f7f7")
        R(13, 20, 14, 25, "#b03040")                # tie
        P(13, 19, "#d04858")
        P(14, 19, "#d04858")
        R(11, 19, 11, 24, top_d)
        R(16, 19, 16, 24, top_d)
        P(12, 25, mix(top, "#ffffff", 0.4))
        P(12, 27, mix(top, "#ffffff", 0.4))
    elif ts == "pajama":
        stripe = mix(top, "#ffffff", 0.5)
        for x in (9, 12, 15, 18):
            R(x, 19, x, 27, stripe)
        R(11, 19, 16, 19, shade(top, 0.85))         # collar
        for y in (21, 23, 25):
            P(13, y, "#ffffff")
    elif ts == "chef":                              # double-breasted chef jacket
        light = mix(top, "#ffffff", 0.5)
        R(8, 19, 19, 20, light)                     # stand-up collar
        R(13, 19, 14, 20, "#e05d5d")                # neckerchief
        R(15, 21, 15, 27, top_d)                    # front overlap
        for y in (21, 23, 25):
            P(11, y, "#4a4a58")
            P(17, y, "#4a4a58")
    elif ts == "uniform":                           # police / officer uniform
        R(8, 19, 9, 19, top_d)                      # shoulder boards
        R(18, 19, 19, 19, top_d)
        P(9, 19, "#f9c74f")
        P(18, 19, "#f9c74f")
        R(12, 19, 15, 20, mix(top, "#ffffff", 0.25))  # collar
        R(13, 20, 14, 23, "#1f2433")                # tie
        R(9, 21, 11, 22, top_d)                     # pockets
        R(16, 21, 18, 22, top_d)
        R(16, 23, 17, 24, "#f9c74f")                # badge
        P(16, 23, "#fff1b8")
        R(8, 26, 19, 26, "#1f1f2a")                 # belt
        R(13, 26, 14, 26, "#f9c74f")
    elif ts == "scrubs":                            # V-neck scrubs
        R(12, 19, 15, 19, skin)
        R(13, 20, 14, 20, skin)
        R(11, 19, 11, 20, top_d)
        R(16, 19, 16, 20, top_d)
        R(9, 22, 11, 23, top_d)                     # chest pocket
        P(10, 22, "#ffffff")                        # pen
    elif ts == "overalls":                          # work overalls over a shirt
        R(10, 21, 17, 27, bot)
        R(10, 19, 10, 21, bot)
        R(17, 19, 17, 21, bot)
        P(10, 21, "#f9c74f")
        P(17, 21, "#f9c74f")
        R(12, 22, 15, 23, bot_d)                    # bib pocket
        R(12, 22, 15, 22, mix(bot, "#ffffff", 0.2))
        R(8, 27, 19, 27, bot_d)
    elif ts == "pilot":                             # white shirt, gold stripes, tie, wings
        R(8, 19, 9, 20, "#1f2a44")
        R(18, 19, 19, 20, "#1f2a44")
        P(8, 20, "#f9c74f")
        P(19, 20, "#f9c74f")
        R(12, 19, 15, 19, mix(top, "#000000", 0.08))
        R(13, 20, 14, 25, "#1f2a44")                # tie
        R(15, 21, 18, 21, "#f9c74f")                # wings badge
        P(16, 20, "#f9c74f")
    elif ts == "firefighter":                       # coat with reflective stripes
        refl, silver = "#e8f060", "#d8dde6"
        R(8, 23, 19, 23, refl)
        R(8, 26, 19, 26, refl)
        R(8, 24, 19, 24, silver)
        R(13, 19, 14, 27, top_d)                    # closure
        R(11, 19, 16, 19, shade(top, 0.7))          # collar
    elif ts == "apron":                             # apron over a shirt
        ap = "#f6f3ea"
        R(10, 21, 17, 27, ap)
        R(11, 19, 11, 20, ap)
        R(16, 19, 16, 20, ap)
        R(10, 21, 17, 21, "#e3ddcf")
        R(12, 24, 15, 25, "#e3ddcf")                # pocket
        R(8, 22, 9, 22, ap)                         # waist ties
        R(18, 22, 19, 22, ap)
    elif ts == "tracksuit":                         # zip-up track jacket
        R(13, 19, 14, 27, mix(top, "#ffffff", 0.35))  # zip
        R(11, 19, 16, 19, top_d)
        R(8, 20, 8, 26, "#ffffff")
        R(19, 20, 19, 26, "#ffffff")
    elif coat:
        R(12, 19, 15, 22, top)                      # shirt colour shows at the collar
        R(13, 23, 14, 27, shade(coat_c, 0.85))
        R(10, 24, 11, 25, shade(coat_c, 0.82))      # pocket
        P(10, 24, "#3a7bd5")                        # pen
        if not s["seat"] and not s["perch"]:
            R(8, 28, 9, 30, coat_c)                 # coat tails
            R(18, 28, 19, 30, coat_c)
    if bs == "skirt" and not dressy:
        R(8, 27, 19, 29, bot)
        R(7, 29, 20, 29, bot_d)

    sleeve = coat_c if coat else top
    sleeve_d = shade(coat_c, 0.85) if coat else top_d

    def arm(side_, kind):
        x0 = 6 if side_ < 0 else 20
        outer = x0 if side_ < 0 else x0 + 1
        if kind == "up":
            ux = 4 if side_ < 0 else 22
            wx = ux + (side_ if s["wave"] else 0)
            R(x0, 19, x0 + 1, 20, sleeve)
            R(ux, 14, ux + 1, 20, sleeve)
            R(wx, 12, wx + 1, 13, skin)
        elif kind == "desk":
            R(x0, 19, x0 + 1, 22, sleeve)
            for y in range(20, 23):
                P(outer, y, sleeve_d)
        elif kind == "reach":                       # arm stretched forward (to the right before mirroring)
            if side_ > 0:
                R(20, 19, 21, 21, sleeve)
                R(22, 20, 25, 21, sleeve)
                R(26, 20, 27, 21, skin)
            else:
                R(6, 19, 7, 23, sleeve)
                R(8, 22, 11, 23, sleeve)
                R(12, 22, 13, 23, skin)
        else:
            end = {"down": 26, "fwd": 27, "back": 25}[kind]
            R(x0, 19, x0 + 1, end, sleeve)
            for y in range(20, end + 1):
                P(outer, y, sleeve_d)
            R(x0, end + 1, x0 + 1, end + 1, skin)
            if ts == "tracksuit":
                for y in range(20, end + 1):
                    P(outer, y, "#ffffff")
    arm(-1, s["arm_l"])
    arm(1, s["arm_r"])
    if hs == "hijab_long":                          # khimar drapes over the shoulders and chest
        R(6, 18, 21, 24, hc)
        R(5, 20, 22, 23, hc)
        R(6, 24, 21, 24, hc_d)
        R(13, 20, 14, 23, hc_d)

    R(7, 5, 20, 18, skin)
    P(7, 18, None)
    P(20, 18, None)
    R(9, 18, 18, 18, skin_d)
    R(6, 11, 6, 13, skin)
    P(6, 12, skin_d)
    if not side:
        R(21, 11, 21, 13, skin)
        P(21, 12, skin_d)

    if hijab:
        if hs == "hijab_turban":
            R(8, 0, 19, 1, hc)
            R(6, 2, 21, 7, hc)
            R(11, 0, 16, 0, hc_d)                   # the knot on top
            R(12, 1, 15, 2, hc_l)
            R(7, 7, 20, 7, hc_d)
            for x in range(8, 20, 3):
                P(x, 4, hc_d)
        else:
            R(8, 1, 19, 1, hc)
            R(6, 2, 21, 6, hc)
            R(5, 5, 7, 18, hc)
            R(20, 5, 22, 18, hc)
            R(6, 18, 21, 19, hc)
            R(7, 19, 20, 20, hc)
            R(7, 7, 7, 17, hc_d)
            R(20, 7, 20, 17, hc_d)
            R(8, 6, 19, 6, hc_d)
            R(9, 2, 14, 2, hc_l)
            if side:                                # more cloth at the back of the head
                R(4, 6, 4, 17, hc)
    elif hs == "buzz":
        buzz = mix(hair, skin, 0.35)
        R(8, 3, 19, 3, hair)
        R(7, 4, 20, 6, buzz)
        R(7, 7, 8, 8, buzz)
        R(19, 7, 20, 8, buzz)
        P(9, 4, hair)
    else:
        R(8, 2, 19, 2, hair)
        R(7, 3, 20, 7, hair)
        R(7, 8, 12, 8, hair)
        R(17, 8, 20, 8, hair)
        R(7, 9, 8, 9, hair)
        R(19, 9, 20, 9, hair)
        if hs == "long":
            R(6, 4, 7, 14, hair)
            R(20, 4, 21, 14, hair)
        else:
            R(6, 4, 6, 10, hair)
            R(21, 4, 21, 10, hair)
        R(10, 3, 13, 3, hair_l)
        P(9, 4, hair_l)
        if side:                                    # back of the head (left side before mirroring)
            R(6, 4, 7, 11, hair)
            P(6, 12, hair_d)
        if hs == "curly":
            R(7, 2, 20, 2, hair)
            for x in range(7, 21, 2):
                P(x, 1, hair)
            for x in (9, 13, 17):
                P(x, 2, hair_l)
            P(15, 4, hair_l)
        elif hs == "spiky":
            for x in (8, 11, 14, 17):
                R(x, 1, x + 1, 1, hair)
                P(x, 0, hair)
        elif hs == "bun":
            R(11, 0, 16, 1, hair)
            P(12, 0, hair_l)
        elif hs == "ponytail":
            tx = 4 if side else 21
            R(tx, 5, tx + 2, 7, hair)
            R(tx + (0 if side else 1), 8, tx + (1 if side else 2), 15, hair)
            P(tx + 1, 16, hair_d)
            R(tx + (2 if side else 0), 5, tx + (2 if side else 0), 6, acc if acc != OUTLINE else "#e05d6f")

    brow = hair if fh == "none" else shade(hair, 0.9)
    if hijab:
        brow = shade(hair, 1.0)
    if face["brows"] == "sad":
        for x, y in ((9, 9), (10, 9), (11, 10), (16, 10), (17, 9), (18, 9)):
            P(x + fx, y, brow)
    elif face["brows"] == "angry":
        for x, y in ((9, 9), (10, 10), (11, 10), (16, 10), (17, 10), (18, 9)):
            P(x + fx, y, brow)
    else:
        R(9 + fx, 9, 11 + fx, 9, brow)
        R(16 + fx, 9, 18 + fx, 9, brow)
    eyes_closed = closed or face["eyes"] == "closed"
    if eyes_closed:
        R(9 + fx, 12, 10 + fx, 12, eye)
        R(17 + fx, 12, 18 + fx, 12, eye)
        if female:
            P(8 + fx, 12, eye)
            P(19 + fx, 12, eye)
    else:
        lp, rp = (10, 18) if d > 0 else ((9, 17) if d < 0 else (10, 17))
        if side:
            lp, rp = 10, 18
        for x0, pcol in ((9, lp), (17, rp)):
            R(x0 + fx, 11, x0 + fx + 1, 12, "#ffffff")
            R(pcol + fx, 11, pcol + fx, 12, eye)
        if female:
            P(8 + fx, 11, eye)
            P(19 + fx, 11, eye)
    if side:
        P(15 + fx, 14, skin_d)
        P(16 + fx, 14, skin_d)
    else:
        P(13, 14, skin_d)
        P(14, 14, skin_d)
    if (face["blush"] or female) and not eyes_closed:
        R(8 + fx, 14, 9 + fx, 14, "#f29aa0")
        if not side:
            R(18, 14, 19, 14, "#f29aa0")

    mcol = "#d2556a" if female else MOUTH
    if mouth_open:
        mouth = {(13, 16), (14, 16), (13, 17), (14, 17)}
        mcol = "#5a1e2b"
    elif face["mouth"] == "smile":
        mouth = {(12, 16), (15, 16), (13, 17), (14, 17)}
    elif face["mouth"] == "frown":
        mouth = {(13, 16), (14, 16), (12, 17), (15, 17)}
    else:
        mouth = {(12, 16), (13, 16), (14, 16), (15, 16)}
    mouth = {(x + fx + (1 if side else 0), y) for x, y in mouth}

    beard = shade(hair, 0.95)
    if fh in ("beard", "stubble"):
        col = beard if fh == "beard" else mix(skin, hair, 0.45)
        cells = [(x, 15) for x in range(11 + fx, 17 + fx)]
        cells += [(x, y) for y in range(16, 19) for x in range(8, 20)]
        cells += [(7, y) for y in range(11, 18)] + ([(20, y) for y in range(11, 18)] if not side else [])
        cells += [(8, 15), (19, 15)]
        if fh == "beard":
            cells += [(x, 19) for x in range(10, 18)]
        for x, y in cells:
            if (x, y) not in mouth and (x, y) not in ((7, 18), (20, 18)):
                P(x, y, col)
    elif fh == "mustache":
        R(11 + fx * 2, 15, 16 + fx * 2, 15, beard)
    for x, y in mouth:
        P(x, y, mcol)

    scarf = c.get("scarf")
    if scarf:
        R(8, 18, 19, 19, scarf)
        R(8, 18, 19, 18, mix(scarf, "#ffffff", 0.25))
        R(16, 20, 18, 24, scarf)
        R(16, 24, 18, 24, shade(scarf, 0.8))
    neck = c.get("neck", "none")
    if neck == "stethoscope":
        tube = "#4b5262"
        R(10, 19, 10, 22, tube)
        R(17, 19, 17, 21, tube)
        R(11, 23, 12, 23, tube)
        R(16, 22, 16, 23, tube)
        R(15, 24, 16, 25, "#c9ced6")
        P(15, 24, "#eef1f4")
    elif neck == "lanyard":
        band = "#3a7bd5"
        R(11, 19, 11, 22, band)
        R(16, 19, 16, 22, band)
        R(12, 23, 15, 26, "#ffffff")
        R(12, 23, 15, 23, band)
        P(13, 25, "#e0ac7e")
        P(14, 25, "#9aa6cc")
    elif neck == "medal":
        R(12, 19, 12, 22, "#e64553")
        R(15, 19, 15, 22, "#4c6ef5")
        R(12, 23, 15, 25, "#f9c74f")
        P(13, 23, "#fff1b8")
        P(14, 25, "#e09f3e")
    elif neck == "camera":
        R(9, 19, 9, 22, "#2b2b34")
        R(18, 19, 18, 22, "#2b2b34")
        R(11, 22, 16, 25, "#2b2b34")
        R(13, 23, 14, 24, "#6c7aa8")
        P(13, 23, "#c4ccec")
        P(15, 22, "#c9ced6")
    elif neck == "whistle":
        R(12, 19, 12, 22, "#e64553")
        R(15, 19, 15, 22, "#e64553")
        R(13, 23, 14, 23, "#e64553")
        R(14, 23, 16, 24, "#c9ced6")
        P(16, 24, "#8a919b")
    a = c["accessory"]
    if a in HATS and not hijab and a not in ("cap", "beanie", "crown"):
        R(6, -2, 21, 0, None)                       # nothing of the hair pokes out of a hat
    if a == "chef_hat" and not hijab:
        wh, wh_d = "#ffffff", "#e3e6ee"
        R(9, -2, 18, -2, wh)
        R(7, -1, 20, 2, wh)
        P(10, -1, wh_d)
        P(15, 0, wh_d)
        R(8, 3, 19, 5, wh)
        R(8, 5, 19, 5, wh_d)
    elif a == "hard_hat" and not hijab:
        hh = acc if acc.lower() != OUTLINE else "#f6c443"
        R(9, 0, 18, 0, hh)
        R(7, 1, 20, 5, hh)
        R(13, 0, 14, 5, mix(hh, "#ffffff", 0.35))
        R(5, 6, 22, 6, shade(hh, 0.78))
    elif a in ("police_cap", "pilot_cap") and not hijab:
        crown_c = "#1f2a44" if a == "pilot_cap" else (acc if acc.lower() != OUTLINE else "#22283a")
        R(6, 0, 21, 1, crown_c)
        R(7, 2, 20, 4, crown_c)
        R(8, 5, 19, 6, "#14161f" if a == "police_cap" else "#f9c74f")
        R(13, 2, 14, 3, "#f9c74f")
        R(7 + fx * 2, 7, 20 + fx * 2, 7, "#14161f")
        P(9 + fx * 2, 7, "#5a6070")
    elif a == "nurse_cap" and not hijab:
        R(9, 1, 18, 4, "#ffffff")
        R(9, 4, 18, 4, "#e3e6ee")
        R(13, 1, 14, 4, "#e64553")
        R(12, 2, 15, 3, "#e64553")
    elif a == "grad_cap" and not hijab:
        R(4, 0, 23, 1, "#1f1f2a")
        R(8, 2, 19, 5, "#2a2a36")
        R(13, -1, 14, -1, "#2a2a36")
        R(20, 1, 20, 6, "#f9c74f")
        R(20, 7, 21, 8, "#f9c74f")
    elif a == "fire_helmet" and not hijab:
        fc = acc if acc.lower() != OUTLINE else "#d63a3a"
        R(9, 0, 18, 0, fc)
        R(7, 1, 20, 6, fc)
        R(13, 0, 14, 6, mix(fc, "#ffffff", 0.3))
        R(11, 2, 16, 4, "#f9c74f")
        P(13, 3, "#e09f3e")
        R(5, 7, 22, 7, shade(fc, 0.72))
    if a == "glasses":
        gc = acc if acc.lower() != OUTLINE else "#2b2b38"      # not the outline colour, so HD art keeps the frame thin
        for x0 in (8, 16):
            R(x0 + fx, 10, x0 + fx + 3, 10, gc)
            R(x0 + fx, 13, x0 + fx + 3, 13, gc)
            R(x0 + fx, 10, x0 + fx, 13, gc)
            R(x0 + fx + 3, 10, x0 + fx + 3, 13, gc)
        R(12 + fx, 11, 15 + fx, 11, gc)
        P(7, 11, gc)
        if not side:
            P(20, 11, gc)
    elif a == "cap" and not hijab:
        R(8, 1, 19, 1, acc)
        R(7, 2, 20, 6, acc)
        R(6 + fx * 2, 7, 21 + fx * 2, 7, shade(acc, 0.75))
        P(10, 3, mix(acc, "#ffffff", 0.3))
    elif a == "headphones":
        _headphones(R, acc)
    elif a == "sunglasses":
        for x0 in (8, 16):
            R(x0 + fx, 10, x0 + fx + 3, 13, "#23232f")
            P(x0 + fx + 1, 11, "#6c7aa8")
            P(x0 + fx + 2, 11, "#9aa6cc")
        R(12 + fx, 11, 15 + fx, 11, "#23232f")
        P(7, 11, "#23232f")
        if not side:
            P(20, 11, "#23232f")
    elif a == "beanie" and not hijab:
        knit = mix(acc, "#ffffff", 0.2) if acc.lower() != OUTLINE else "#4c5a8a"
        base_ = acc if acc.lower() != OUTLINE else "#3b4a7a"
        R(9, 1, 18, 1, base_)
        R(8, 2, 19, 5, base_)
        for x in range(8, 20, 2):
            R(x, 2, x, 4, knit)
        R(7, 5, 20, 6, shade(base_, 0.8))               # folded band
        R(12, 0, 15, 0, "#f4f4f8")                      # pom-pom
        R(13, -1, 14, -1, "#f4f4f8")
    elif a == "bow":
        bc = acc if acc.lower() != OUTLINE else "#e05d8f"
        R(17, 2, 18, 4, bc)
        R(21, 2, 22, 4, bc)
        R(19, 3, 20, 3, shade(bc, 0.8))
        R(18, 3, 21, 3, bc)
        P(17, 2, mix(bc, "#ffffff", 0.35))
    elif a == "crown" and not hijab:
        gold, gem = "#f9c74f", "#e64553"
        R(8, 3, 19, 5, gold)
        for x in (8, 11, 13, 16, 19):
            R(x, 1, x, 2, gold)
        P(10, 2, gold)
        P(17, 2, gold)
        P(13, 4, gem)
        P(10, 4, "#4cc9f0")
        P(17, 4, "#4cc9f0")
        R(8, 5, 19, 5, "#e09f3e")
    elif a == "nightcap" and not hijab:
        stripe = mix(acc, "#ffffff", 0.35)
        for y0, x0, x1 in ((0, 11, 18), (1, 9, 20), (2, 8, 20), (3, 7, 20), (4, 7, 20)):
            R(x0, y0, x1, y0, acc)
        for x in range(8, 21, 3):                       # soft stripes
            R(x, 1, x, 4, stripe)
        R(19, 0, 21, 1, acc)                            # the tip flops over to the side
        R(21, 1, 23, 2, acc)
        R(22, 3, 23, 4, acc)
        P(22, 2, stripe)
        R(23, 4, 25, 6, "#ffffff")                      # pom-pom
        P(25, 6, "#dfe3ee")
        P(23, 6, "#dfe3ee")
        R(7, 5, 20, 6, "#f4f4f8")                       # fluffy band
        R(7, 6, 20, 6, "#dfe3ee")
        P(10, 2, mix(acc, "#ffffff", 0.55))
    if headphones and a != "headphones":
        _headphones(R, HP_COLOR)

    if s["desk"]:                                   # desk with an open laptop and a mug
        R(8, 18, 19, 23, "#c9ced6")                 # laptop lid (back side)
        R(8, 18, 19, 18, "#eef1f4")
        R(19, 19, 19, 23, "#aab1bb")
        R(13, 20, 14, 21, "#ffffff")                # logo
        R(9, 19, 18, 19, "#9fd8ff")                 # screen light over the top edge
        up = s["type"] == 0
        R(6, 22 - up, 7, 23 - up, skin)             # hands typing
        R(20, 23 - (not up), 21, 24 - (not up), skin)
        R(22, 21, 24, 23, "#e05d6f")                # mug
        R(22, 21, 24, 21, "#f3a6b0")
        P(25, 22, "#e05d6f")
        R(0, 24, 27, 25, WOOD)                      # desk top
        R(0, 24, 27, 24, WOOD_L)
        R(0, 26, 27, 26, WOOD_D)
        R(7, 24, 20, 24, "#8a919b")                 # laptop base on the desk
        R(1, 27, 2, 31, WOOD_D)                     # desk legs
        R(25, 27, 26, 31, WOOD_D)
    if c.get("age") == "kid" and not s["seat"] and not s["perch"] and not s["desk"]:
        for y in sorted((22, 25, 29, 30), reverse=True):    # drop two body rows and two leg rows
            yy = y + s["dy"]
            if 0 <= yy < g.h:
                del g.p[yy]
                g.p.insert(0, [None] * g.w)
    if side and d < 0:                              # turned left: mirror the right-facing frame
        g.p = [list(reversed(row)) for row in g.p]
    return g


def _in_bed(body):
    """Rotates a standing body so it lies down with its head on a pillow, in a small wooden bed."""
    rot = Grid(body.h, body.w)
    for y in range(body.h):
        for x in range(body.w):
            rot.p[body.w - 1 - x][y] = body.p[y][x]
    b = Grid(41, 31)
    R = b.rect
    R(0, 0, 2, 28, WOOD_D)                          # headboard
    R(0, 0, 2, 0, WOOD_L)
    R(38, 9, 40, 28, WOOD_D)                        # footboard
    R(38, 9, 40, 9, WOOD_L)
    R(3, 4, 37, 25, "#f4efe4")                      # sheet
    R(3, 26, 37, 27, WOOD)                          # side rail
    R(3, 26, 37, 26, WOOD_L)
    R(1, 29, 2, 30, WOOD_D)                         # legs
    R(38, 29, 39, 30, WOOD_D)
    R(3, 6, 11, 23, "#ffffff")                      # pillow
    R(3, 23, 11, 23, "#e0d9cb")
    for y in range(rot.h):
        for x in range(rot.w):
            c = rot.p[y][x]
            if c is not None and 0 <= y + 1 < b.h and 0 <= x + 3 < b.w:
                b.p[y + 1][x + 3] = c
    R(21, 5, 37, 25, "#5b8be0")                     # blanket
    R(21, 5, 22, 25, "#9cbcf3")
    R(21, 25, 37, 25, "#4673c4")
    for x in range(25, 37, 4):
        R(x, 8, x, 22, "#6b98e6")
    return b


def compose_table():
    """A small wooden table with two glasses of tea and a plate of biscuits."""
    g = Grid(26, 20)
    R = g.rect
    for x in (4, 17):
        R(x, 1, x + 3, 5, "#ffffff")
        R(x + 1, 2, x + 2, 4, "#c8743a")
        R(x + 4, 2, x + 4, 3, "#ffffff")
    R(11, 4, 14, 5, "#f2c94c")
    R(10, 5, 15, 5, "#e8e2d6")
    R(0, 6, 25, 7, WOOD)
    R(0, 6, 25, 6, WOOD_L)
    R(1, 8, 24, 8, WOOD_D)
    R(2, 9, 3, 19, WOOD_D)
    R(22, 9, 23, 19, WOOD_D)
    R(4, 17, 21, 17, WOOD_D)
    _outline(g)
    return g


def _outline(g):
    cells = []
    for y in range(g.h):
        for x in range(g.w):
            if g.p[y][x] is None:
                for nx, ny in ((x - 1, y), (x + 1, y), (x, y - 1), (x, y + 1)):
                    if 0 <= nx < g.w and 0 <= ny < g.h and g.p[ny][nx] is not None and g.p[ny][nx] != OUTLINE:
                        cells.append((x, y))
                        break
    for x, y in cells:
        g.p[y][x] = OUTLINE


def compose_sprite(cfg, pose, frame, face, direction=0, blink=False, talking=False, headphones=False):
    if pose == "sleep":
        g = _in_bed(_compose_body(cfg, pose_spec("stand", 0), face, 0, True, False))
    else:
        g = _compose_body(cfg, pose_spec(pose, frame), face, direction, blink, talking, headphones)
    _outline(g)
    return g


def grid_to_photo(g, scale, bg):
    """bg=None makes empty pixels truly transparent (for drawing over scenes)."""
    if IS_MAC and bg == TRANSPARENT:
        bg = None                       # macOS windows are truly transparent: keep the alpha
    img = tk.PhotoImage(width=g.w, height=g.h)
    img.put(" ".join("{" + " ".join(c or (bg or "#000000") for c in row) + "}" for row in g.p))
    if bg is None:
        for y, row in enumerate(g.p):
            for x, c in enumerate(row):
                if c is None:
                    img.tk.call(img.name, "transparency", "set", x, y, 1)
    return img.zoom(scale) if scale > 1 else img


ART = {"hd": True}


def shade_pass(g):
    """Light shading: a highlight under the outline at the top of each colour area and a darker edge at the
    bottom. Gives the flat pixel art some volume."""
    src = [row[:] for row in g.p]
    for y in range(1, g.h - 1):
        for x in range(g.w):
            c0 = src[y][x]
            if c0 is None or c0 == OUTLINE or c0 == "#ffffff":
                continue
            up, down = src[y - 1][x], src[y + 1][x]
            if up == OUTLINE or up is None:
                g.p[y][x] = mix(c0, "#ffffff", 0.16)
            elif down == OUTLINE or down is None:
                g.p[y][x] = shade(c0, 0.86)
    return g


def epx(g):
    """EPX / Scale2x: doubles the sprite and rounds the staircase edges (less blocky, same style)."""
    out = Grid(g.w * 2, g.h * 2)
    P = g.p
    for y in range(g.h):
        for x in range(g.w):
            p_ = P[y][x]
            a = P[y - 1][x] if y > 0 else p_
            b = P[y][x + 1] if x < g.w - 1 else p_
            c_ = P[y][x - 1] if x > 0 else p_
            d = P[y + 1][x] if y < g.h - 1 else p_
            e1 = e2 = e3 = e4 = p_
            edge = (None, OUTLINE)
            ok = lambda q: p_ in edge or q in edge          # only round the outer edges, keep faces crisp
            if c_ == a and c_ != d and a != b and ok(a):
                e1 = a
            if a == b and a != c_ and b != d and ok(b):
                e2 = b
            if d == c_ and d != b and c_ != a and ok(c_):
                e3 = c_
            if b == d and b != a and d != c_ and ok(d):
                e4 = d
            out.p[2 * y][2 * x], out.p[2 * y][2 * x + 1] = e1, e2
            out.p[2 * y + 1][2 * x], out.p[2 * y + 1][2 * x + 1] = e3, e4
    return out


def grid_to_photo_hd(g, scale, bg):
    """Character sprites: shading + EPX, then zoomed to the same size as the plain version."""
    g2 = epx(shade_pass(g))
    img = grid_to_photo(g2, 1, bg)
    if scale % 2 == 0:
        return img.zoom(scale // 2) if scale > 2 else img
    return img.zoom(scale).subsample(2)


class SpriteCache:
    def __init__(self):
        self.d = {}

    def get(self, cfg, pose, frame, face, direction=0, blink=False, talking=False, scale=4, bg=None,
            headphones=False):
        look = tuple(cfg.get(k, DEFAULT_PARTS[k]) for k in LOOK_KEYS)
        key = (look, pose, frame, tuple(sorted(face.items())), direction, blink, talking, scale, bg, headphones,
               ART["hd"])
        img = self.d.get(key)
        if img is None:
            if len(self.d) > 1500:
                self.d.clear()
            g = compose_sprite(cfg, pose, frame, face, direction, blink, talking, headphones)
            img = grid_to_photo_hd(g, scale, bg) if ART["hd"] and scale >= 2 else grid_to_photo(g, scale, bg)
            self.d[key] = img
        return img

    def cup(self, scale, bg=None):
        key = ("cup", scale, bg)
        if key not in self.d:
            self.d[key] = grid_to_photo(compose_cup(), scale, bg)
        return self.d[key]

    def bug(self, scale, frame=0, bg=None):
        key = ("bug", scale, frame, bg)
        if key not in self.d:
            self.d[key] = grid_to_photo(compose_bug(frame), scale, bg)
        return self.d[key]

    def splat(self, scale, bg=None):
        key = ("splat", scale, bg)
        if key not in self.d:
            self.d[key] = grid_to_photo(compose_splat(), scale, bg)
        return self.d[key]

    def chicken(self, scale, frame=0, left=False, dead=False, gold=False, bg=None):
        key = ("chicken", scale, frame, left, dead, gold, bg)
        if key not in self.d:
            g = compose_chicken(frame, dead, gold)
            self.d[key] = grid_to_photo(flip_grid(g) if left else g, scale, bg)
        return self.d[key]

    def table(self, scale, bg=None):
        key = ("table", scale, bg)
        if key not in self.d:
            self.d[key] = grid_to_photo(compose_table(), scale, bg)
        return self.d[key]


def frame_for(pose, t, speed=1.0):
    if pose == "walk":
        return int(t * 7 * speed) % 4
    if pose == "sit":
        return int(t * 6) % 2
    if pose == "dance":
        return int(t * 5 * speed) % 4
    if pose in ("held", "wave", "jump", "catch"):
        return int(t * 5) % 2
    if pose in ("perch", "hug"):
        return int(t * 2.5) % 2
    if pose == "chute":
        return int(t * 2) % 2
    return 0


CALM_FACE = {"mouth": "smile", "brows": "none", "blush": False, "eyes": "open"}


def draw_parachute(c, cx, top, width, t):
    """Striped canopy and strings above a falling character."""
    sway = math.sin(t * 2.2) * 6
    x0, x1 = cx - width / 2 + sway, cx + width / 2 + sway
    y0, y1 = top - width * 0.62, top - width * 0.62 + width * 0.7
    cols = ["#e05d6f", "#ffffff", "#f2b134", "#ffffff", "#3a7bd5", "#ffffff"]
    step = 180 / len(cols)
    for i, col in enumerate(cols):
        c.create_arc(x0, y0, x1, y1, start=i * step, extent=step, fill=col, outline=OUTLINE, width=2)
    c.create_line(x0, (y0 + y1) / 2, x1, (y0 + y1) / 2, fill=OUTLINE, width=2)
    mid = (y0 + y1) / 2
    for sx in (x0 + 4, cx - width * 0.18 + sway, cx + width * 0.18 + sway, x1 - 4):
        c.create_line(sx, mid, cx + (sx - cx) * 0.25, top + 10, fill="#555566", width=1)


def draw_heart(c, x, y, s):
    c.create_oval(x - 2 * s, y - s, x, y + s, fill="#ff5c7a", outline="")
    c.create_oval(x, y - s, x + 2 * s, y + s, fill="#ff5c7a", outline="")
    c.create_polygon(x - 2 * s, y + 0.2 * s, x + 2 * s, y + 0.2 * s, x, y + 2.6 * s, fill="#ff5c7a", outline="")


def draw_season_props(c, season, cx, ground, sprite_w, sc, t, behind, snow=None, top=0):
    """Ramadan lantern, Eid kahk and balloon, or winter snow, drawn around a character."""
    u = sc
    if season == "winter":
        if behind:
            c.create_oval(cx - sprite_w * 0.7, ground - 3 * u, cx + sprite_w * 0.7, ground + 3 * u,
                          fill="#f4f8fc", outline="#c9d6e6", width=1)
            return
        for (fx0, fy0, sp) in snow or []:
            y = top + ((fy0 + t * 0.12 * sp) % 1.0) * (ground - top)
            x = cx - sprite_w + fx0 * sprite_w * 2 + math.sin(t * 1.5 + fx0 * 9) * 6
            r = 1.2 + sp * 1.4
            c.create_oval(x - r, y - r, x + r, y + r, fill="#ffffff", outline="#b8c6d8")
        return
    if behind:
        return
    if season == "ramadan":
        x = cx + sprite_w / 2 + 5 * u
        b = ground
        glow = 0.6 + 0.4 * math.sin(t * 3)
        c.create_oval(x - 6 * u, b - 16 * u, x + 6 * u, b - 4 * u, fill=mix("#fff1b8", "#ffd166", glow), outline="")
        c.create_polygon(x - 3 * u, b - 14 * u, x + 3 * u, b - 14 * u, x + 4 * u, b - 7 * u, x + 2 * u, b - 3 * u,
                         x - 2 * u, b - 3 * u, x - 4 * u, b - 7 * u, fill="#f2b134", outline=OUTLINE, width=2)
        c.create_polygon(x - 2 * u, b - 12 * u, x + 2 * u, b - 12 * u, x + 3 * u, b - 7 * u, x, b - 4.5 * u,
                         x - 3 * u, b - 7 * u, fill=mix("#ff7a59", "#ffe08a", glow), outline="")
        c.create_line(x, b - 12 * u, x, b - 4.5 * u, fill="#8a5a1a", width=1)
        c.create_polygon(x - 2 * u, b - 14 * u, x + 2 * u, b - 14 * u, x, b - 17 * u, fill="#d99a20",
                         outline=OUTLINE, width=2)
        c.create_oval(x - u, b - 19 * u, x + u, b - 17 * u, outline=OUTLINE, width=2)
        c.create_rectangle(x - 3 * u, b - 3 * u, x + 3 * u, b - 1 * u, fill="#b07818", outline=OUTLINE, width=2)
        mx, my = cx - sprite_w / 2 - 4 * u, ground - 30 * u
        c.create_oval(mx - 4 * u, my - 4 * u, mx + 4 * u, my + 4 * u, fill="#ffe08a", outline="")
        c.create_oval(mx - 2 * u, my - 5 * u, mx + 6 * u, my + 3 * u, fill=TRANSPARENT, outline="")
    elif season == "eid":
        x = cx - sprite_w / 2 - 6 * u
        b = ground
        c.create_oval(x - 7 * u, b - 3 * u, x + 7 * u, b, fill="#f2efe8", outline=OUTLINE, width=2)
        for dx, dy in ((-3.5, -4), (0, -5), (3.5, -4), (-1.7, -6.5), (1.7, -6.5)):
            kx, ky = x + dx * u, b + dy * u
            c.create_oval(kx - 2 * u, ky - 1.6 * u, kx + 2 * u, ky + 1.6 * u, fill="#e9c98f", outline="#a87a3a")
            c.create_oval(kx - 0.5 * u, ky - 0.5 * u, kx + 0.5 * u, ky + 0.5 * u, fill="#ffffff", outline="")
        bx = cx + sprite_w / 2 + 5 * u + math.sin(t * 1.4) * 3
        by = ground - 34 * u
        c.create_line(bx, by + 6 * u, cx + sprite_w / 2 - u, ground - 14 * u, fill="#555566")
        c.create_oval(bx - 4.5 * u, by - 6 * u, bx + 4.5 * u, by + 6 * u, fill="#e05d6f", outline=OUTLINE, width=2)
        c.create_oval(bx - 2.5 * u, by - 4 * u, bx - 0.5 * u, by - 1 * u, fill="#f6a9b4", outline="")


def compose_cup():
    """A small coffee cup for the mini game."""
    g = Grid(12, 13)
    R = g.rect
    R(4, 0, 4, 1, "#d8d8e0")
    R(7, 1, 7, 2, "#d8d8e0")
    R(1, 4, 8, 4, "#6b3a1e")
    R(1, 5, 8, 11, "#ffffff")
    R(1, 7, 8, 8, "#e05d6f")
    R(9, 6, 10, 9, "#ffffff")
    R(2, 12, 7, 12, "#e8e8f0")
    _outline(g)
    return g



def compose_bug(frame=0):
    """A little red beetle (seen from above) for the "squash the bug" game."""
    g = Grid(14, 15)
    R, P = g.rect, g.px
    ink = "#1b1b24"
    for k, y in enumerate((6, 9, 12)):
        off = (frame + k) % 2
        R(1, y + off, 3, y + off, ink)
        R(10, y + 1 - off, 12, y + 1 - off, ink)
    P(4, 0, ink)
    P(9, 0, ink)
    R(5, 1, 5, 2, ink)
    R(8, 1, 8, 2, ink)
    R(5, 3, 8, 4, ink)
    R(4, 5, 9, 13, "#e64553")
    R(3, 6, 10, 12, "#e64553")
    R(6, 5, 7, 13, "#7a1424")
    for x, y in ((4, 7), (9, 7), (4, 10), (9, 10), (5, 12), (8, 12)):
        P(x, y, ink)
    P(5, 6, "#ff9aa8")
    _outline(g)
    return g


def compose_chicken(frame=0, dead=False, gold=False):
    """A flying pixel chicken (side view, facing right) for the chicken shooter."""
    g = Grid(18, 16)
    R, P = g.rect, g.px
    body = "#ffd95e" if gold else "#fdfdfd"
    shade_ = "#e9b93a" if gold else "#d9dde8"
    R(4, 6, 12, 11, body)
    R(3, 7, 13, 10, body)
    R(5, 12, 11, 12, shade_)
    R(11, 2, 15, 7, body)
    R(12, 1, 14, 1, body)
    R(12, 0, 12, 0, "#e64553")
    R(13, 0, 14, 1, "#e64553")
    R(16, 4, 17, 5, "#f9a825")
    R(15, 6, 15, 8, "#e64553")
    P(14, 3, "#1b1b24" if not dead else "#e64553")
    if dead:
        P(13, 2, "#e64553")
        P(15, 4, "#e64553")
    R(1, 5, 3, 8, shade_)
    P(0, 4, shade_)
    P(1, 3, shade_)
    if frame % 2 == 0:
        R(5, 2, 10, 5, shade_)
        R(6, 1, 9, 1, shade_)
    else:
        R(5, 9, 10, 13, shade_)
        R(6, 14, 9, 14, shade_)
    R(7, 13, 7, 15, "#f57c00")
    R(10, 13, 10, 15, "#f57c00")
    _outline(g)
    if dead:
        g.p = g.p[::-1]
    return g


def flip_grid(g):
    out = Grid(g.w, g.h)
    out.p = [row[::-1] for row in g.p]
    return out


def draw_slingshot(c, x, y, u, dx, dy, pulled=0.0):
    """A wooden slingshot held at (x, y), pointing towards (dx, dy); pulled 0..1 stretches the band."""
    L = math.hypot(dx, dy) or 1
    ux, uy = dx / L, dy / L
    px, py = -uy, ux
    wood, dark = "#a0673a", "#5b3a1e"
    hx, hy = x - ux * 2 * u, y - uy * 2 * u
    fx, fy = x + ux * 4 * u, y + uy * 4 * u
    c.create_line(hx, hy, x, y, fill=dark, width=max(3, u + 1), capstyle="round")
    a1 = (fx + px * 2.6 * u, fy + py * 2.6 * u)
    a2 = (fx - px * 2.6 * u, fy - py * 2.6 * u)
    for a in (a1, a2):
        c.create_line(x, y, *a, fill=wood, width=max(3, u), capstyle="round")
    back = (x - ux * (1.5 + 4 * pulled) * u, y - uy * (1.5 + 4 * pulled) * u)
    c.create_line(*a1, *back, *a2, fill="#e64553", width=2, smooth=False)
    c.create_oval(back[0] - 1.4 * u, back[1] - 1.4 * u, back[0] + 1.4 * u, back[1] + 1.4 * u, fill="#7f849c",
                  outline=OUTLINE)


def compose_splat():
    g = Grid(16, 14)
    R, P = g.rect, g.px
    col, light = "#7fbf3f", "#b6e36b"
    R(4, 4, 11, 9, col)
    R(3, 5, 12, 8, col)
    R(6, 2, 9, 11, col)
    for x, y in ((1, 3), (14, 4), (2, 11), (13, 11), (7, 0), (8, 13)):
        P(x, y, col)
    R(5, 5, 7, 6, light)
    _outline(g)
    return g


def round_rect(c, x1, y1, x2, y2, r, **kw):
    """Rounded rectangle on a Tk canvas (a smooth polygon)."""
    r = max(1, min(r, (x2 - x1) / 2, (y2 - y1) / 2))
    pts = [x1 + r, y1, x2 - r, y1, x2, y1, x2, y1 + r, x2, y2 - r, x2, y2, x2 - r, y2, x1 + r, y2,
           x1, y2, x1, y2 - r, x1, y1 + r, x1, y1]
    return c.create_polygon(pts, smooth=True, **kw)


def draw_umbrella(c, cx, top, width, t):
    """An umbrella held over the character, with a curved handle."""
    sway = math.sin(t * 1.6) * 2
    x0, x1 = cx - width / 2 + sway, cx + width / 2 + sway
    y0 = top
    y1 = top + width * 0.62
    cols = ["#1e66f5", "#89b4fa", "#1e66f5", "#89b4fa", "#1e66f5", "#89b4fa"]
    step = 180 / len(cols)
    for i, col in enumerate(cols):
        c.create_arc(x0, y0, x1, y1, start=i * step, extent=step, fill=col, outline=OUTLINE, width=2)
    mid = (y0 + y1) / 2
    c.create_line(x0, mid, x1, mid, fill=OUTLINE, width=2)
    hx = cx + sway
    c.create_line(hx, y0 - 4, hx, mid + width * 0.5, fill="#4c4f69", width=3)
    c.create_arc(hx - 6, mid + width * 0.5 - 6, hx + 6, mid + width * 0.5 + 6, start=180, extent=180,
                 style="arc", outline="#4c4f69", width=3)


def draw_rain(c, drops, cx, top, ground, span, t):
    for (fx, fy, sp) in drops:
        y = top + ((fy + t * 0.55 * sp) % 1.0) * (ground - top)
        x = cx - span + fx * span * 2
        c.create_line(x, y, x - 2, y + 7, fill="#74c7ec", width=2)


def draw_lamp(c, x, ground, u, t):
    """A small camping lantern glowing next to the character at night."""
    glow = 0.6 + 0.4 * math.sin(t * 2.5)
    b = ground
    c.create_oval(x - 7 * u, b - 17 * u, x + 7 * u, b - 3 * u, fill=mix("#fff3c4", "#ffe08a", glow), outline="")
    c.create_arc(x - 3 * u, b - 17 * u, x + 3 * u, b - 11 * u, start=0, extent=180, style="arc",
                 outline=OUTLINE, width=2)
    c.create_rectangle(x - 3.5 * u, b - 14 * u, x + 3.5 * u, b - 12.5 * u, fill="#585b70", outline=OUTLINE, width=2)
    c.create_rectangle(x - 3 * u, b - 12.5 * u, x + 3 * u, b - 4 * u, fill=mix("#f9e2af", "#fe640b", 1 - glow),
                       outline=OUTLINE, width=2)
    c.create_oval(x - 1.4 * u, b - 10 * u, x + 1.4 * u, b - 6 * u, fill="#ffffff", outline="")
    c.create_rectangle(x - 3.5 * u, b - 4 * u, x + 3.5 * u, b - 1.5 * u, fill="#585b70", outline=OUTLINE, width=2)


def draw_stopwatch(c, x, y, u, frac, t):
    """A little stopwatch the character holds while a timer runs (frac = 0..1 done)."""
    r = 4.2 * u
    c.create_rectangle(x - 0.9 * u, y - r - 2.2 * u, x + 0.9 * u, y - r, fill="#585b70", outline=OUTLINE)
    c.create_oval(x - r - 1, y - r - 1, x + r + 1, y + r + 1, fill=OUTLINE, outline="")
    c.create_oval(x - r, y - r, x + r, y + r, fill="#ffffff", outline="#89b4fa", width=max(2, u // 2))
    if frac > 0:
        c.create_arc(x - r + 2, y - r + 2, x + r - 2, y + r - 2, start=90, extent=-360 * min(0.999, frac),
                     fill="#cfe3ff", outline="")
    a = math.radians(90 - 360 * frac)
    c.create_line(x, y, x + math.cos(a) * (r - 3), y - math.sin(a) * (r - 3), fill="#e64553", width=2)
    c.create_oval(x - 1.5, y - 1.5, x + 1.5, y + 1.5, fill=OUTLINE, outline="")


def draw_bell(c, x, y, u, t):
    """A golden bell that swings while the alarm rings, with sound lines."""
    ang = math.sin(t * 22) * 0.45
    w, h = 5.5 * u, 6 * u
    pts = []
    for k in range(9):
        a = -math.pi / 2 + (k / 8 - 0.5) * 2.4
        pts.append((math.cos(a) * w * (0.55 + 0.45 * (k in (0, 8))), math.sin(a) * h * 0.9))
    poly = [(-w, h * 0.45), (-w * 0.75, -h * 0.1), (-w * 0.45, -h * 0.65), (0, -h * 0.85), (w * 0.45, -h * 0.65),
            (w * 0.75, -h * 0.1), (w, h * 0.45)]
    rot = lambda px, py: (x + px * math.cos(ang) - py * math.sin(ang), y + px * math.sin(ang) + py * math.cos(ang))
    flat = [v for p in poly for v in rot(*p)]
    c.create_polygon(flat, fill="#f9c74f", outline=OUTLINE, width=2, smooth=True)
    bx, by = rot(0, h * 0.6)
    c.create_oval(bx - 1.3 * u, by - 1.3 * u, bx + 1.3 * u, by + 1.3 * u, fill="#f3722c", outline=OUTLINE)
    hx, hy = rot(0, -h * 0.95)
    c.create_oval(hx - u, hy - u, hx + u, hy + u, fill="#f9c74f", outline=OUTLINE)
    if int(t * 6) % 2 == 0:
        for side in (-1, 1):
            for k in range(2):
                ox = x + side * (w + 3 + k * 4)
                c.create_arc(ox - 4, y - 6 - k * 2, ox + 4, y + 2 + k * 2, start=-40 if side > 0 else 140, extent=80,
                             style="arc", outline="#e64553", width=2)
    del pts


def draw_hand_lamp(c, x, y, u, t):
    """A small lantern hanging from the character's hand (handle at x, y), with a warm glow."""
    glow = 0.6 + 0.4 * math.sin(t * 2.5)
    c.create_oval(x - 9 * u, y + 1 * u, x + 9 * u, y + 17 * u, fill="", outline=mix("#fff3c4", "#ffe08a", glow),
                  width=max(1, int(u)))
    c.create_line(x, y - 1.5 * u, x, y + 2 * u, fill=OUTLINE, width=2)
    c.create_arc(x - 3 * u, y + 1 * u, x + 3 * u, y + 6 * u, start=0, extent=180, style="arc", outline=OUTLINE,
                 width=2)
    c.create_rectangle(x - 3.5 * u, y + 3.5 * u, x + 3.5 * u, y + 5 * u, fill="#585b70", outline=OUTLINE, width=2)
    c.create_rectangle(x - 3 * u, y + 5 * u, x + 3 * u, y + 13.5 * u, fill=mix("#f9e2af", "#fe640b", 1 - glow),
                       outline=OUTLINE, width=2)
    c.create_oval(x - 1.4 * u, y + 7.5 * u, x + 1.4 * u, y + 11.5 * u, fill="#ffffff", outline="")
    c.create_rectangle(x - 3.5 * u, y + 13.5 * u, x + 3.5 * u, y + 15.5 * u, fill="#585b70", outline=OUTLINE, width=2)


def draw_star(c, x, y, r, fill):
    pts = []
    for k in range(10):
        a = -math.pi / 2 + k * math.pi / 5
        rr = r if k % 2 == 0 else r * 0.45
        pts += [x + rr * math.cos(a), y + rr * math.sin(a)]
    c.create_polygon(pts, fill=fill, outline=OUTLINE, width=1)


def draw_dizzy(c, cx, y, t, u):
    for k in range(3):
        a = t * 5 + k * 2.09
        draw_star(c, cx + math.cos(a) * 9 * u, y + math.sin(a) * 2.5 * u, 2.2 * u, ("#f9e2af", "#fab387", "#f5c2e7")[k])


def draw_confetti(c, bits, t0, now, cx, y):
    age = now - t0
    for (vx, vy, col, rot) in bits:
        x = cx + vx * age * 60
        yy = y + vy * age * 60 + 90 * age * age
        a = rot + age * 8
        dx, dy = math.cos(a) * 4, math.sin(a) * 2
        c.create_polygon(x - dx, yy - dy, x + dy, yy - dx, x + dx, yy + dy, x - dy, yy + dx, fill=col, outline="")


def draw_badge_icon(c, x, y, kind, u):
    """Small round status icon over a character: low battery, no internet, typing, charging."""
    r = 6 + u
    fill = {"battery": "#f38ba8", "charge": "#a6e3a1", "offline": "#89b4fa", "typing": "#cba6f7"}.get(kind, "#cdd6f4")
    c.create_oval(x - r, y - r, x + r, y + r, fill=fill, outline=OUTLINE, width=2)
    if kind in ("battery", "charge"):
        c.create_rectangle(x - r * 0.55, y - r * 0.3, x + r * 0.45, y + r * 0.3, outline=OUTLINE, width=2, fill="#ffffff")
        c.create_rectangle(x + r * 0.45, y - r * 0.12, x + r * 0.6, y + r * 0.12, fill=OUTLINE, outline="")
        if kind == "battery":
            c.create_rectangle(x - r * 0.45, y - r * 0.18, x - r * 0.25, y + r * 0.18, fill="#d20f39", outline="")
        else:
            c.create_polygon(x - r * 0.05, y - r * 0.28, x - r * 0.3, y + r * 0.05, x - r * 0.02, y + r * 0.05,
                             x - r * 0.15, y + r * 0.3, x + r * 0.25, y - r * 0.08, x - r * 0.02, y - r * 0.08,
                             fill="#df8e1d", outline="")
    else:
        sym = {"offline": "?", "typing": "⌨"}.get(kind, "!")
        c.create_text(x, y, text=sym, fill=OUTLINE, font=(SYMBOL_FONT, 7 + u, "bold"))


def bubble_colors(kind):
    """(fill, edge) of a speech bubble; follows the Light / Dark theme."""
    tint = {"ask": "lavender", "remind": "yellow", "alert": "red", "good": "green", "info": "blue"}.get(kind)
    if not tint:
        return BUBBLE, ACCENT
    return _hexmix(BUBBLE, PAL[tint], 0.2 if THEME == "light" else 0.25), PAL["peach" if kind == "remind" else tint]


BUBBLE_ICON = {"say": "❝", "ask": "?", "remind": "⏰", "alert": "!", "good": "✓", "info": "i"}
BUBBLE_FONTS = {"small": (10, 9, 220), "normal": (11, 10, 260), "large": (13, 12, 300)}


def step_rect(c, x1, y1, x2, y2, s, **kw):
    """Rectangle with stepped "pixel" corners, to match the pixel-art characters."""
    s = max(1, min(s, (x2 - x1) / 5, (y2 - y1) / 5))
    pts = [x1 + 2 * s, y1, x2 - 2 * s, y1, x2 - 2 * s, y1 + s, x2 - s, y1 + s, x2 - s, y1 + 2 * s, x2, y1 + 2 * s,
           x2, y2 - 2 * s, x2 - s, y2 - 2 * s, x2 - s, y2 - s, x2 - 2 * s, y2 - s, x2 - 2 * s, y2, x1 + 2 * s, y2,
           x1 + 2 * s, y2 - s, x1 + s, y2 - s, x1 + s, y2 - 2 * s, x1, y2 - 2 * s, x1, y1 + 2 * s, x1 + s, y1 + 2 * s,
           x1 + s, y1 + s, x1 + 2 * s, y1 + s]
    return c.create_polygon(pts, **kw)


def draw_bubble(c, cx, y_bottom, text, choices=None, kind="say", style="modern", size="normal", name="",
                name_color=None, reveal=None, pop=1.0, progress=None, hover=None, max_w=None, lang=None,
                canvas_w=None):
    """Draws a speech bubble whose tail points down at (cx, y_bottom) and returns the answer buttons
    as a list of ((x1, y1, x2, y2), index).

    style: modern | comic | pixel | soft.  size: small | normal | large.
    reveal: how many characters to show (typing effect; None = all). The bubble keeps its final size.
    pop: 0..1 pop-in progress.  progress: 1..0 time left (thin bar at the bottom, None = no bar).
    hover: index of the answer button under the mouse."""
    choices = list(choices or [])
    ar = has_ar(text)
    fill, edge = bubble_colors(kind)
    ink = BUBBLE_TXT
    dark = THEME == "dark"
    line = PAL["text"] if dark else "#11111b"           # comic / pixel outline
    tsize, esize, wmax = BUBBLE_FONTS.get(size, BUBBLE_FONTS["normal"])
    if style == "pixel":
        font = (AR_FONT, tsize, "bold") if ar else (FONT, esize, "bold")
        bfont = (AR_FONT, tsize - 1, "bold") if ar else (FONT, esize - 1, "bold")
    elif style == "comic":
        font = (AR_FONT, tsize, "bold") if ar else ("Segoe UI Black", esize)
        bfont = (AR_FONT, tsize - 1, "bold") if ar else ("Segoe UI Black", esize - 1)
    else:
        font = (AR_FONT, tsize) if ar else (UI_FONT, esize)
        bfont = (AR_FONT, tsize - 1, "bold") if ar else ("Segoe UI Semibold", esize - 1)
    hfont = (AR_FONT, max(8, tsize - 2), "bold") if has_ar(name or "") else ("Segoe UI Semibold", max(8, esize - 2))
    if style == "soft":
        fill = _hexmix(BUBBLE, edge, 0.16 if not dark else 0.2)
    elif style == "clay":
        fill = _hexmix(BUBBLE, edge, 0.12 if not dark else 0.18)
    cw = canvas_w or int(c.cget("width"))
    maxw = min(max_w or (wmax + 70 if len(choices) > 3 else wmax), cw - 24)
    pad_x, pad_y = (16, 12) if style != "pixel" else (16, 13)
    rise = (1 - pop) * 14
    y_bottom = y_bottom + rise

    def measure(t, f, width=0):
        key = ("bb", t, f, width)
        hit = _MEASURE_CACHE.get(key)
        if hit is None:
            tid = c.create_text(0, 0, text=t, font=f, width=width, anchor="nw")
            bb = c.bbox(tid)
            c.delete(tid)
            hit = _MEASURE_CACHE[key] = (bb[2] - bb[0], bb[3] - bb[1]) if bb else (0, 0)
        return hit

    text = wrap_lines(text, font, maxw - 4)
    fo = font_obj(font)
    nlines = text.count("\n") + 1
    tw = max([text_width(l, font) for l in text.split("\n")] or [0])
    th = nlines * fo.metrics("linespace")
    header = bool(name)
    hw = hh = 0
    if header:
        nw_, nh_ = measure(name, hfont)
        hw, hh = nw_ + 14 + 22, max(16, nh_) + 4
    btn_h = 26 if size != "large" else 30
    widths, rows = [], []
    if choices:
        for lab_ in choices:
            widths.append(max(56, measure(lab_, bfont)[0] + 26))
        widths = [min(w_, maxw) for w_ in widths]
        rows, cur, cur_w = [], [], 0
        for i, w_ in enumerate(widths):              # as many buttons per row as fit (fewer rows = shorter bubble)
            if cur and cur_w + 8 + w_ > maxw:
                rows.append(cur)
                cur, cur_w = [], 0
            cur_w += (8 if cur else 0) + w_
            cur.append(i)
        if cur:
            rows.append(cur)
    rows_w = max([sum(widths[i] for i in r) + 8 * (len(r) - 1) for r in rows] or [0])
    btn_block = (btn_h + 6) * len(rows) + (6 if rows else 0)
    bar_h = 8 if progress is not None else 0
    inner_w = max(tw, hw, rows_w, 60)
    box_w = inner_w + 2 * pad_x + (6 if style == "soft" else 0)
    box_h = pad_y + hh + th + btn_block + bar_h + pad_y
    tail = 12 if style != "comic" else 15
    bx1 = cx - box_w / 2
    bx1 = max(6, min(bx1, cw - 10 - box_w))
    bx2 = bx1 + box_w
    by2 = y_bottom - tail
    by1 = by2 - box_h
    tx = max(bx1 + 22, min(cx, bx2 - 22))               # where the tail leaves the bubble
    tip_x = max(bx1 + 12, min(cx, bx2 - 4))

    # --- body ---
    if style == "comic":
        round_rect(c, bx1 + 5, by1 + 5, bx2 + 5, by2 + 5, 18, fill=line if not dark else PAL["crust"], outline="")
        c.create_polygon(tx - 14, by2 - 3, tx + 4, by2 - 3, tip_x - 10 + 5, by2 + tail + 4, fill=line if not dark
                         else PAL["crust"], outline="")
        round_rect(c, bx1, by1, bx2, by2, 18, fill=fill, outline=line, width=3)
        c.create_polygon(tx - 14, by2 - 2, tx + 4, by2 - 2, tip_x - 10, by2 + tail, fill=fill, outline=line, width=3)
        c.create_line(tx - 12, by2 - 1.5, tx + 2, by2 - 1.5, fill=fill, width=4)
    elif style == "pixel":
        u = 4
        step_rect(c, bx1 + u, by1 + u, bx2 + u, by2 + u, u, fill=BUBBLE_SHADOW if dark else OUTLINE, outline="")
        step_rect(c, bx1, by1, bx2, by2, u, fill=fill, outline=line if not dark else edge, width=3)
        ol = line if not dark else edge
        for k in range(3):                               # stepped tail
            x0 = tx - 12 + k * u
            c.create_rectangle(x0, by2 - 2 + k * u, x0 + (3 - k) * u + 2, by2 + (k + 1) * u, fill=fill, outline="")
            c.create_line(x0, by2 - 1 + k * u, x0, by2 + (k + 1) * u, fill=ol, width=3)
            c.create_line(x0 + (3 - k) * u + 2, by2 - 1 + k * u, x0 + (3 - k) * u + 2, by2 + (k + 1) * u,
                          fill=ol, width=3)
        c.create_line(tx - 12 + 2 * u, by2 + 3 * u, tx - 12 + 3 * u + 2, by2 + 3 * u, fill=ol, width=3)
    elif style == "clay":
        band = _hexmix(fill, edge, 0.55)
        round_rect(c, bx1, by1 + 6, bx2, by2 + 6, 20, fill=band, outline="")
        c.create_polygon(tx - 13, by2, tx + 1, by2, tip_x - 12, by2 + tail + 5, fill=band, outline="")
        round_rect(c, bx1, by1, bx2, by2, 20, fill=fill, outline="")
        c.create_polygon(tx - 13, by2 - 2, tx + 1, by2 - 2, tip_x - 12, by2 + tail, fill=fill, outline="")
        c.create_line(bx1 + 20, by1 + 3, bx2 - 20, by1 + 3, fill=_hexmix(fill, "#ffffff", 0.6), width=2,
                      capstyle="round")
    elif style == "soft":
        round_rect(c, bx1 + 1, by1 + 5, bx2 + 1, by2 + 5, 18, fill=BUBBLE_SHADOW, outline="")
        round_rect(c, bx1, by1, bx2, by2, 18, fill=fill, outline="")
        c.create_polygon(tx - 13, by2 - 2, tx + 1, by2 - 2, tip_x - 12, by2 + tail, fill=fill, outline="")
        sx = bx2 - 10 if ar else bx1 + 6
        round_rect(c, sx, by1 + 10, sx + 4, by2 - 10, 2, fill=edge, outline="")
    else:                                                # modern
        round_rect(c, bx1 + 2, by1 + 5, bx2 + 2, by2 + 5, 14, fill=_hexmix(BUBBLE_SHADOW, BUBBLE, 0.4), outline="")
        round_rect(c, bx1, by1 + 2, bx2, by2 + 2, 14, fill=BUBBLE_SHADOW, outline="")
        round_rect(c, bx1, by1, bx2, by2, 14, fill=fill, outline=edge, width=2)
        c.create_polygon(tx - 13, by2 - 1, tx + 1, by2 - 1, tip_x - 12, by2 + tail, fill=fill, outline=edge, width=2)
        c.create_line(tx - 12, by2 - 1, tx, by2 - 1, fill=fill, width=3)

    # --- header: colour dot + name, and an icon for the kind of message ---
    y = by1 + pad_y
    lx1, lx2 = bx1 + pad_x + (6 if (style == "soft" and not ar) else 0), bx2 - pad_x - (6 if (style == "soft" and ar)
                                                                                          else 0)
    if header:
        dot = name_color or ACCENT
        hy = y + hh / 2 - 1
        if ar:
            c.create_oval(lx2 - 10, hy - 5, lx2, hy + 5, fill=dot, outline=line if style == "comic" else "")
            c.create_text(lx2 - 15, hy, text=name, font=hfont, fill=_hexmix(ink, fill, 0.25), anchor="e")
            ix = lx1 + 8
        else:
            c.create_oval(lx1, hy - 5, lx1 + 10, hy + 5, fill=dot, outline=line if style == "comic" else "")
            c.create_text(lx1 + 15, hy, text=name, font=hfont, fill=_hexmix(ink, fill, 0.25), anchor="w")
            ix = lx2 - 8
        if style == "pixel":
            c.create_rectangle(ix - 7, hy - 7, ix + 7, hy + 7, fill=edge, outline="")
        else:
            c.create_oval(ix - 8, hy - 8, ix + 8, hy + 8, fill=edge, outline=line if style == "comic" else "")
        c.create_text(ix, hy, text=BUBBLE_ICON.get(kind, "❝"), font=(SYMBOL_FONT, 8, "bold"),
                      fill=ink_on(edge))
        c.create_line(lx1, y + hh + 1, lx2, y + hh + 1, fill=_hexmix(fill, edge, 0.35), width=1,
                      dash=(2, 3) if style == "pixel" else None)
        y += hh + 5

    # --- text (typed out letter by letter; the bubble already has its final size) ---
    shown = text if reveal is None else text[:max(0, int(reveal))]
    # the line breaks are already in the text, so the typing effect never re-wraps or spills out
    if ar:
        c.create_text(lx2, y, text=shown, anchor="ne", font=font, fill=ink, justify="right")
    else:
        c.create_text(lx1, y, text=shown, anchor="nw", font=font, fill=ink, justify="left")
    y += th

    # --- answer buttons ---
    btns = []
    if rows:
        tints = ["green", "red"] if len(choices) == 2 else ["yellow", "lavender", "peach", "blue", "pink"]
        y += 8
        for row in rows:
            total = sum(widths[i] for i in row) + 8 * (len(row) - 1)
            bx = (bx1 + bx2) / 2 - total / 2
            order = list(reversed(row)) if ar else row
            for i in order:
                w, lab_ = widths[i], choices[i]
                r = (bx, y, bx + w, y + btn_h)
                tint = PAL[tints[i % len(tints)]]
                hot = hover == i
                bfill = _hexmix(BUBBLE, tint, 0.75 if hot else 0.4)
                if style == "comic":
                    c.create_rectangle(r[0] + 3, r[1] + 3, r[2] + 3, r[3] + 3, fill=line, outline="")
                    off = 1 if hot else 0
                    c.create_rectangle(r[0] + off, r[1] + off, r[2] + off, r[3] + off, fill=bfill, outline=line,
                                       width=2)
                elif style == "pixel":
                    step_rect(c, *r, 3, fill=bfill, outline=line if not dark else tint, width=2)
                elif style == "soft":
                    round_rect(c, *r, 12, fill=bfill, outline="")
                elif style == "clay":
                    clay_shape(c, r[0], r[1] + (2 if hot else 0), r[2], r[3] + 3, btn_h / 2, bfill, 3 if not hot else 1,
                               band=_hexmix(bfill, tint, 0.6))
                else:
                    round_rect(c, *r, 10, fill=bfill, outline=tint, width=3 if hot else 2)
                c.create_text((r[0] + r[2]) / 2, (r[1] + r[3]) / 2, text=lab_, font=bfont,
                              fill=ink_on(bfill) if hot else ink)
                btns.append((r, i))
                bx += w + 8
            y += btn_h + 6

    # --- time left ---
    if progress is not None:
        p = max(0.0, min(1.0, progress))
        yb = by2 - pad_y + 2
        c.create_line(lx1, yb, lx2, yb, fill=_hexmix(fill, edge, 0.25), width=3, capstyle="round")
        if p > 0.01:
            if ar:
                c.create_line(lx2 - (lx2 - lx1) * p, yb, lx2, yb, fill=edge, width=3, capstyle="round")
            else:
                c.create_line(lx1, yb, lx1 + (lx2 - lx1) * p, yb, fill=edge, width=3, capstyle="round")
    return btns


_FONT_CACHE = {}


def font_obj(font):
    f = _FONT_CACHE.get(font)
    if f is None:
        try:
            f = tkfont.Font(family=font[0], size=font[1], weight="bold" if "bold" in font[2:] else "normal")
        except Exception:
            f = tkfont.nametofont("TkDefaultFont")
        _FONT_CACHE[font] = f
    return f


_WRAP_CACHE = {}
_MEASURE_CACHE = {}


def wrap_lines(text, font, maxw):
    """Greedy word wrap with real font widths (remembered, so a bubble redrawn every frame stays cheap)."""
    key = (text, font, maxw)
    hit = _WRAP_CACHE.get(key)
    if hit is None:
        if len(_WRAP_CACHE) > 400:
            _WRAP_CACHE.clear()
        hit = _WRAP_CACHE[key] = _wrap_lines(text, font, maxw)
    return hit


def text_width(text, font):
    key = (text, font)
    hit = _MEASURE_CACHE.get(key)
    if hit is None:
        if len(_MEASURE_CACHE) > 800:
            _MEASURE_CACHE.clear()
        hit = _MEASURE_CACHE[key] = font_obj(font).measure(text)
    return hit


def _wrap_lines(text, font, maxw):
    """Greedy word wrap with real font widths. Returns the text with line breaks put in, so the drawn text
    and the measured box always match (Tk's own wrapping of Arabic can differ between measure and draw)."""
    f = font_obj(font)
    out = []
    for para in str(text).split("\n"):
        words = para.split(" ")
        line = ""
        for w in words:
            cand = (line + " " + w) if line else w
            if f.measure(cand) <= maxw or not line:
                if f.measure(cand) > maxw and not line:          # one very long word: cut it
                    cut = w
                    while len(cut) > 1 and f.measure(cut) > maxw:
                        cut = cut[:-1]
                    out.append(cut)
                    rest = w[len(cut):]
                    line = rest
                    continue
                line = cand
            else:
                out.append(line)
                line = w
        out.append(line)
    return "\n".join(out)


def tr_in(key, lang, **kw):
    pair = TR.get(key)
    text = (pair[0] if lang == "ar" else pair[1]) if pair else key
    return text.format(**kw) if kw else text


ACTION_EMO = {"dance": "💃", "wave": "👋", "jump": "🦘", "sleep": "😴", "sit": "💻", "chill": "🪑", "focus": "🎯"}


# ---------------------------------------------------------------------------
# The chat brain (v13): understands prayer times, time and date anywhere, timers, alarms with a reason,
# how long you've been on the laptop, maths and equations, games, Wikipedia topics, and an optional AI key.
# Everything works offline except Wikipedia, world-clock lookups of unknown cities, and the AI.
# ---------------------------------------------------------------------------
AR_DIGITS = str.maketrans("٠١٢٣٤٥٦٧٨٩٫", "0123456789.")
WORD_NUM = {"واحد": 1, "واحده": 1, "اتنين": 2, "اثنين": 2, "تلاته": 3, "ثلاثه": 3, "اربعه": 4, "اربع": 4, "خمسه": 5,
            "خمس": 5, "سته": 6, "ست": 6, "سبعه": 7, "سبع": 7, "تمانيه": 8, "ثمانيه": 8, "تسعه": 9, "تسع": 9,
            "عشره": 10, "عشر": 10, "حداشر": 11, "اتناشر": 12, "خمستاشر": 15, "عشرين": 20, "تلاتين": 30,
            "ثلاثين": 30, "اربعين": 40, "خمسين": 50, "ستين": 60, "تسعين": 90, "ميه": 100,
            "one": 1, "two": 2, "three": 3, "four": 4, "five": 5, "six": 6, "seven": 7, "eight": 8, "nine": 9,
            "ten": 10, "fifteen": 15, "twenty": 20, "thirty": 30, "forty": 40, "fifty": 50, "sixty": 60}
PRAYER_WORDS = {"fajr": ["فجر", "الفجر", "fajr", "dawn"], "dhuhr": ["ظهر", "الظهر", "ضهر", "الضهر", "dhuhr", "zuhr"],
                "asr": ["عصر", "العصر", "asr"], "maghrib": ["مغرب", "المغرب", "maghrib", "sunset"],
                "isha": ["عشاء", "العشاء", "عشا", "العشا", "isha"], "sunrise": ["شروق", "الشروق", "sunrise"]}
GAME_LIST = [("xo", "❌⭕", "XO", "XO"), ("bugs", "🐞", "اصطاد الباج", "Bug hunt"),
             ("coffee", "☕", "امسك القهوة", "Catch the coffee"), ("chicken", "🐔", "صيد الفراخ", "Chicken shooter"),
             ("memory", "🧠", "لعبة الذاكرة", "Memory cards"), ("quiz", "❓", "مسابقة أسئلة", "Quiz"),
             ("rps", "✊", "حجر ورقة مقص", "Rock paper scissors"), ("guess", "🔢", "خمّن الرقم", "Guess the number"),
             ("type", "⌨", "سباق الكتابة", "Typing race"), ("simon", "🎨", "سيمون", "Simon"),
             ("snake", "🐍", "الثعبان", "Snake"), ("tf", "✅", "صح ولا غلط", "True or false")]
STUDY_WORDS = {"مذاكره": "study", "اذاكر": "study", "امتحان": "exam", "سكشن": "study", "محاضره": "lecture",
               "جيم": "gym", "تمرين": "gym", "صلاه": "prayer", "اصلي": "prayer", "اكل": "food", "غدا": "food",
               "فطار": "food", "عشا": "food", "نوم": "sleep", "انام": "sleep", "مشوار": "out", "اخرج": "out",
               "اجتماع": "meeting", "ميتنج": "meeting", "شغل": "work", "مكالمه": "call", "دوا": "medicine",
               "study": "study", "exam": "exam", "gym": "gym", "meeting": "meeting", "work": "work", "sleep": "sleep",
               "lunch": "food", "dinner": "food", "call": "call", "class": "lecture", "lecture": "lecture"}
REASON_TALK = {
    "study": {"ar": ["يلا بينا نذاكر! ابدأ بأصعب جزء وانت لسه فايق، وأنا قاعد معاك.",
                     "وقت المذاكرة! قفل الموبايل وخلينا نعمل 25 دقيقة تركيز. تحب أبدأ التايمر؟",
                     "يلا نذاكر. اكتب على ورقة 3 حاجات عايز تخلصهم دلوقتي وابدأ بأولهم."],
              "en": ["Study time! Start with the hardest part while you're fresh. I'm right here.",
                     "Time to study! Phone away, 25 minutes of focus. Want me to start a timer?"]},
    "exam": {"ar": ["ربنا معاك في الامتحان! راجع الملخص بسرعة واشرب مية، وانت قدها.",
                    "الامتحان قرب! ركز في الحاجات اللي بتتكرر، ومتسهرش كتير."],
             "en": ["Good luck on the exam! Quick review of your summary, drink water, you've got this."]},
    "gym": {"ar": ["يلا على الجيم يا وحش! متنساش المية والفوطة.", "وقت التمرين! سخّن كويس الأول."],
            "en": ["Gym time, beast! Don't forget water and a towel.", "Workout time! Warm up first."]},
    "prayer": {"ar": ["يلا نقوم نصلي، ربنا يتقبل."], "en": ["Time to pray. May it be accepted."]},
    "food": {"ar": ["يلا ناكل! متاكلش وانت قدام الشاشة، خد بريك بجد.", "الأكل جاهز؟ بالهنا والشفا!"],
             "en": ["Food time! Eat away from the screen, take a real break."]},
    "sleep": {"ar": ["يلا على النوم، بكره يوم جديد. تصبح على خير!"], "en": ["Bed time. Good night!"]},
    "out": {"ar": ["يلا على المشوار! متنساش المفاتيح والموبايل والشاحن."],
            "en": ["Time to head out! Keys, phone, charger."]},
    "meeting": {"ar": ["الاجتماع هيبدأ! افتح الكاميرا وظبط الصوت."], "en": ["Meeting time! Check your mic and camera."]},
    "work": {"ar": ["يلا نشتغل! أنا معاك خطوة بخطوة."], "en": ["Let's work! One step at a time."]},
    "call": {"ar": ["متنساش المكالمة!"], "en": ["Don't forget the call!"]},
    "medicine": {"ar": ["ميعاد الدوا! متنساهوش."], "en": ["Medicine time! Don't skip it."]},
    "lecture": {"ar": ["المحاضرة قربت! جهز الكشكول والقلم."], "en": ["Class is soon! Grab your notebook."]},
}


def num_in(text):
    """The first number in a text: digits, Arabic digits or a number word."""
    t = str(text).translate(AR_DIGITS)
    m = re.search(r"\d+(?:\.\d+)?", t)
    if m:
        return float(m.group(0))
    nt = normalize_ar(t)
    for w, v in sorted(WORD_NUM.items(), key=lambda x: -len(x[0])):
        if re.search(r"(^|\s)" + w + r"(\s|$)", nt):
            return float(v)
    return None


def parse_duration(text):
    """Seconds in 'تايمر 10 دقايق' / 'نص ساعه' / 'ساعتين' / '5 min'. None if no duration."""
    t = normalize_ar(str(text).translate(AR_DIGITS))
    if "نص ساعه" in t or "half an hour" in t or "half hour" in t:
        return 1800
    if "ربع ساعه" in t or "quarter of an hour" in t:
        return 900
    if "ساعتين" in t:
        return 7200
    if "دقيقتين" in t:
        return 120
    total = 0
    for m in re.finditer(r"(\d+(?:\.\d+)?)\s*(ساعه|ساعات|hours?|hrs?|h\b|دقيقه|دقايق|دقائق|minutes?|mins?|m\b|"
                         r"ثانيه|ثواني|ثوان|seconds?|secs?|s\b)", t):
        v, u = float(m.group(1)), m.group(2)
        if u.startswith(("ساع", "h")):
            total += v * 3600
        elif u.startswith(("ثان", "ثو", "s")):
            total += v
        else:
            total += v * 60
    if total:
        return total
    v = num_in(t)
    if v is not None:
        if any(w in t for w in ("ساعه", "ساعات", "hour")):
            return v * 3600
        if any(w in t for w in ("ثانيه", "ثواني", "second")):
            return v
        if any(w in t for w in ("دقيقه", "دقايق", "دقائق", "minute", "min")):
            return v * 60
    return None


def parse_clock_time(text, now=None):
    """Epoch of the next time named in a message: 7, 7:30, 7 ونص, 7 الا ربع, 9 بالليل, 6 الصبح, 3pm.
    'بعد 10 دقايق' / 'in 10 minutes' work too. None if no time."""
    now = now or time.time()
    raw = str(text).translate(AR_DIGITS)
    t = normalize_ar(raw)
    if re.search(r"(^|\s)(بعد|in)\s", t):
        d = parse_duration(t)
        if d:
            return now + d
    m = re.search(r"(\d{1,2})(?:[:.](\d{2}))?\s*(am|pm|a\.m|p\.m|ص|م)?", raw.lower())
    if not m:
        return None
    h, mi = int(m.group(1)), int(m.group(2) or 0)
    if h > 23 or mi > 59:
        return None
    if "الا ربع" in t:
        h, mi = (h - 1) % 24, 45
    elif "الا تلت" in t or "الا ثلث" in t:
        h, mi = (h - 1) % 24, 40
    elif "ونص" in t or "و نص" in t:
        mi = 30
    elif "وربع" in t or "و ربع" in t:
        mi = 15
    elif "وتلت" in t or "وثلث" in t:
        mi = 20
    suf = (m.group(3) or "").replace(".", "")
    pm = suf in ("pm", "م") or any(w in t for w in ("بالليل", "مساء", "بليل", "العصر", "بعد الضهر", "بعد الظهر",
                                                     "المغرب", "evening", "tonight", "night"))
    am = suf in ("am", "ص") or any(w in t for w in ("الصبح", "صباحا", "الفجر", "morning"))
    lt = time.localtime(now)
    base = time.mktime((lt.tm_year, lt.tm_mon, lt.tm_mday, 0, 0, 0, 0, 0, -1))
    cands = []
    if h <= 12 and not am and not pm:
        cands = [h % 12, h % 12 + 12]
    elif h <= 12 and pm:
        cands = [h % 12 + 12]
    elif h <= 12 and am:
        cands = [h % 12]
    else:
        cands = [h]
    best = None
    for day in (0, 1):
        for hh in cands:
            ts = base + day * 86400 + hh * 3600 + mi * 60
            if ts > now + 20 and (best is None or ts < best):
                best = ts
    return best


def reason_of(text):
    """The reason after 'عشان / علشان / because / to / for' (or '' )."""
    raw = str(text)
    m = re.search(r"(?:عشان|علشان|لاني|لأني|لان|لأن|because|cause|so i can|to remind me to|for)\s+(.+)$", raw,
                  re.IGNORECASE)
    return m.group(1).strip(" .!؟?") if m else ""


def reason_kind(reason):
    nt = normalize_ar(reason)
    for w, k in STUDY_WORDS.items():
        if normalize_ar(w) in nt:
            return k
    return ""


# ----- maths -----
import ast as _ast
import operator as _op

_MATH_FUNCS = {"sqrt": math.sqrt, "sin": lambda x: math.sin(math.radians(x)), "cos": lambda x: math.cos(math.radians(x)),
               "tan": lambda x: math.tan(math.radians(x)), "log": math.log10, "ln": math.log, "abs": abs,
               "exp": math.exp, "fact": lambda x: float(math.factorial(int(x))), "round": round}
_MATH_NAMES = {"pi": math.pi, "e": math.e}
_BIN = {_ast.Add: _op.add, _ast.Sub: _op.sub, _ast.Mult: _op.mul, _ast.Div: _op.truediv, _ast.Pow: _op.pow,
        _ast.Mod: _op.mod, _ast.FloorDiv: _op.floordiv}


def safe_eval(expr, x=None):
    """Evaluates a maths expression safely (numbers, + - * / ** %, functions above, and x)."""
    tree = _ast.parse(expr, mode="eval")

    def ev(n):
        if isinstance(n, _ast.Expression):
            return ev(n.body)
        if isinstance(n, _ast.Constant) and isinstance(n.value, (int, float)):
            return n.value
        if isinstance(n, _ast.BinOp) and type(n.op) in _BIN:
            a, b = ev(n.left), ev(n.right)
            if isinstance(n.op, _ast.Pow) and abs(b) > 1000:
                raise ValueError("too big")
            return _BIN[type(n.op)](a, b)
        if isinstance(n, _ast.UnaryOp) and isinstance(n.op, (_ast.USub, _ast.UAdd)):
            v = ev(n.operand)
            return -v if isinstance(n.op, _ast.USub) else v
        if isinstance(n, _ast.Name):
            if n.id == "x" and x is not None:
                return x
            if n.id in _MATH_NAMES:
                return _MATH_NAMES[n.id]
        if isinstance(n, _ast.Call) and isinstance(n.func, _ast.Name) and n.func.id in _MATH_FUNCS and len(n.args) == 1:
            return _MATH_FUNCS[n.func.id](ev(n.args[0]))
        raise ValueError("not allowed")
    return ev(tree)


def math_text(text):
    """Turns 'اضرب 5 في 7' / '5 ضرب 7' / 'جذر 16' / '20% من 300' / 'what is 3 plus 4' into an expression."""
    t = str(text).translate(AR_DIGITS).lower()
    t = t.replace("×", "*").replace("÷", "/").replace("^", "**").replace("√", "sqrt ").replace("−", "-")
    t = re.sub(r"(\d+(?:\.\d+)?)\s*%\s*(?:من|of)\s*(\d+(?:\.\d+)?)", r"(\1/100*\2)", t)
    t = re.sub(r"(?:اضرب|اضربلي)\s+(\d+(?:\.\d+)?)\s+(?:في|ف|x|و)\s+(\d+(?:\.\d+)?)", r" \1*\2 ", t)
    t = re.sub(r"(?:اجمع|اجمعلي|add)\s+(\d+(?:\.\d+)?)\s+(?:و|مع|and|to|\+)\s*(\d+(?:\.\d+)?)", r" \1+\2 ", t)
    t = re.sub(r"(?:اطرح|subtract)\s+(\d+(?:\.\d+)?)\s+(?:من|from)\s+(\d+(?:\.\d+)?)", r" \2-\1 ", t)
    t = re.sub(r"(?:اقسم|divide)\s+(\d+(?:\.\d+)?)\s+(?:على|by)\s+(\d+(?:\.\d+)?)", r" \1/\2 ", t)
    words = [(r"\bplus\b|زائد|زايد", "+"), (r"\bminus\b|ناقص", "-"), (r"\btimes\b|\bmultiplied by\b|ضرب|مضروب", "*"),
             (r"\bdivided by\b|\bover\b|على|قسمه|قسمة|مقسوم", "/"), (r"\bto the power of\b|\bpower\b|اس|أس", "**"),
             (r"جذر|square root of|root of|\broot\b", "sqrt "), (r"جا\b|\bsine?\b", "sin "), (r"جتا\b|\bcosine\b", "cos "),
             (r"\bلوغاريتم\b|\blog\b", "log "), (r"مضروب\s+(\d+)", r"fact(\1)"), (r"تربيع|squared", "**2"),
             (r"تكعيب|cubed", "**3")]
    for pat, rep_ in words:
        t = re.sub(pat, " " + rep_ + " ", t)
    t = re.sub(r"(\d)\s+(?:في|x)\s+(\d)", r"\1*\2", t)            # 5 في 7 / 5 x 7
    t = re.sub(r"(\d)\s+(?:في|x)\s+(\d)", r"\1*\2", t)
    t = re.sub(r"(sqrt|sin|cos|tan|log|ln|abs|exp)\s+(\d+(?:\.\d+)?|\([^)]*\))", r"\1(\2)", t)
    return t


def find_expression(text):
    """The longest maths expression inside a message, or None."""
    t = math_text(text)
    best = None
    for c in re.findall(r"(?:[0-9.()]|sqrt|sin|cos|tan|log|ln|abs|exp|fact|pi|[+\-*/%])(?:[0-9.()+\-*/%\s]|sqrt|sin|cos|"
                        r"tan|log|ln|abs|exp|fact|pi|\*\*)*", t):
        c = c.strip().lstrip("*/%+").strip()
        if re.search(r"\d", c) and re.search(r"[+\-*/%]|sqrt|sin|cos|tan|log|ln|fact|\*\*", c):
            if best is None or len(c) > len(best):
                best = c
    return best


def fmt_number(v):
    if isinstance(v, float):
        if v != v or abs(v) == float("inf"):
            return "∞"
        if abs(v - round(v)) < 1e-9 and abs(v) < 1e15:
            return f"{int(round(v)):,}"
        return f"{v:,.6g}" if abs(v) < 1e9 else f"{v:.6e}"
    return f"{v:,}"


def solve_equation(text):
    """Solves one equation in x: linear, quadratic, or any other numerically. Returns [roots] or None."""
    t = math_text(text)
    t = re.sub(r"(?<![a-z])س(?![a-z])", "x", t)
    m = re.search(r"([0-9x().+\-*/\s]|\*\*)+=([0-9x().+\-*/\s]|\*\*)+", t)
    if not m or "x" not in m.group(0):
        return None
    lhs, rhs = m.group(0).split("=", 1)
    fix = lambda e: re.sub(r"(\d)\s*(x|\()", r"\1*\2", re.sub(r"(x|\))\s*(\d|\()", r"\1*\2", e.strip()))
    lhs, rhs = fix(lhs), fix(rhs)
    expr = f"({lhs})-({rhs})"
    try:
        import sympy as sp                                   # exact answers when sympy is installed
        xs = sp.symbols("x")
        sol = sp.solve(sp.sympify(expr.replace("x", "xs"), locals={"xs": xs}), xs)
        out = []
        for r_ in sol:
            r_ = complex(sp.N(r_))
            out.append(round(r_.real, 8) if abs(r_.imag) < 1e-9 else r_)
        return out
    except Exception:
        pass
    f = lambda v: safe_eval(expr, v)
    try:
        c = f(0.0)
        a_plus = f(1.0)
        a_minus = f(-1.0)
        a = (a_plus + a_minus) / 2 - c
        b = (a_plus - a_minus) / 2
        if all(abs(f(v) - (a * v * v + b * v + c)) < 1e-6 * max(1, abs(f(v))) for v in (2.0, -3.0, 5.0)):
            if abs(a) < 1e-12:
                return [] if abs(b) < 1e-12 else [round(-c / b, 8)]
            disc = b * b - 4 * a * c
            if disc < 0:
                re_, im = -b / (2 * a), math.sqrt(-disc) / (2 * a)
                return [complex(re_, im), complex(re_, -im)]
            r1, r2 = (-b + math.sqrt(disc)) / (2 * a), (-b - math.sqrt(disc)) / (2 * a)
            return sorted({round(r1, 8), round(r2, 8)})
    except Exception:
        pass
    roots = []                                               # numeric: scan for sign changes, then bisect
    prev_x, prev_v = None, None
    for i in range(-2000, 2001):
        xv = i / 10.0
        try:
            v = f(xv)
        except Exception:
            prev_x = None
            continue
        if prev_x is not None and (v == 0 or (prev_v < 0) != (v < 0)):
            lo, hi = prev_x, xv
            for _ in range(60):
                mid = (lo + hi) / 2
                if (f(lo) < 0) != (f(mid) < 0):
                    hi = mid
                else:
                    lo = mid
            r_ = round((lo + hi) / 2, 6)
            if not roots or abs(roots[-1] - r_) > 1e-4:
                roots.append(r_)
        prev_x, prev_v = xv, v
    return roots


# ----- the knowledge services (run in a thread) -----
def wiki_summary(topic, lang="ar"):
    """A short Wikipedia summary of a topic (Arabic or English), or None."""
    for lg in ([lang, "en"] if lang == "ar" else ["en"]):
        try:
            q = urllib.parse.urlencode({"action": "opensearch", "search": topic, "limit": 1, "format": "json"})
            data = http_json(f"https://{lg}.wikipedia.org/w/api.php?" + q)
            if not data or not data[1]:
                continue
            title = data[1][0]
            info = http_json(f"https://{lg}.wikipedia.org/api/rest_v1/page/summary/" +
                             urllib.parse.quote(title.replace(" ", "_")))
            text = (info or {}).get("extract", "").strip()
            if text:
                return {"title": title, "text": text, "lang": lg}
        except Exception:
            continue
    return None


def ai_reply(store, messages, system):
    """Asks the AI chosen in Settings (Gemini or Claude) for a reply. messages: [(role, text)]. None on failure."""
    key = (store.get("ai_key") or "").strip()
    prov = store.get("ai_provider", "gemini")
    if not key:
        return None
    try:
        if prov == "claude":
            body = {"model": store.get("ai_model") or "claude-haiku-4-5", "max_tokens": 400, "system": system,
                    "messages": [{"role": "user" if r == "me" else "assistant", "content": t} for r, t in messages]}
            req = urllib.request.Request("https://api.anthropic.com/v1/messages", data=json.dumps(body).encode(),
                                         headers={"x-api-key": key, "anthropic-version": "2023-06-01",
                                                  "content-type": "application/json"})
            with urllib.request.urlopen(req, timeout=25) as r_:
                data = json.loads(r_.read().decode())
            return "".join(b.get("text", "") for b in data.get("content", [])).strip() or None
        model = store.get("ai_model") or "gemini-2.0-flash"
        body = {"system_instruction": {"parts": [{"text": system}]},
                "contents": [{"role": "user" if r == "me" else "model", "parts": [{"text": t}]} for r, t in messages]}
        req = urllib.request.Request(
            f"https://generativelanguage.googleapis.com/v1beta/models/{model}:generateContent?key=" + key,
            data=json.dumps(body).encode(), headers={"content-type": "application/json"})
        with urllib.request.urlopen(req, timeout=25) as r_:
            data = json.loads(r_.read().decode())
        parts = data["candidates"][0]["content"]["parts"]
        return "".join(p.get("text", "") for p in parts).strip() or None
    except Exception:
        log_error()
        return None


def ai_image(store, path, prompt):
    """Sends an image to the AI (for maths in a photo). None when there is no key or it fails."""
    key = (store.get("ai_key") or "").strip()
    if not key:
        return None
    import base64
    ext = os.path.splitext(path)[1].lower().strip(".")
    mime = {"jpg": "image/jpeg", "jpeg": "image/jpeg", "png": "image/png", "webp": "image/webp"}.get(ext, "image/png")
    data64 = base64.b64encode(open(path, "rb").read()).decode()
    try:
        if store.get("ai_provider", "gemini") == "claude":
            body = {"model": store.get("ai_model") or "claude-haiku-4-5", "max_tokens": 700,
                    "messages": [{"role": "user", "content": [
                        {"type": "image", "source": {"type": "base64", "media_type": mime, "data": data64}},
                        {"type": "text", "text": prompt}]}]}
            req = urllib.request.Request("https://api.anthropic.com/v1/messages", data=json.dumps(body).encode(),
                                         headers={"x-api-key": key, "anthropic-version": "2023-06-01",
                                                  "content-type": "application/json"})
            with urllib.request.urlopen(req, timeout=40) as r_:
                d = json.loads(r_.read().decode())
            return "".join(b.get("text", "") for b in d.get("content", [])).strip()
        model = store.get("ai_model") or "gemini-2.0-flash"
        body = {"contents": [{"parts": [{"inline_data": {"mime_type": mime, "data": data64}}, {"text": prompt}]}]}
        req = urllib.request.Request(
            f"https://generativelanguage.googleapis.com/v1beta/models/{model}:generateContent?key=" + key,
            data=json.dumps(body).encode(), headers={"content-type": "application/json"})
        with urllib.request.urlopen(req, timeout=40) as r_:
            d = json.loads(r_.read().decode())
        return "".join(p.get("text", "") for p in d["candidates"][0]["content"]["parts"]).strip()
    except Exception:
        log_error()
        return None


def computer_uptime():
    """Seconds since Windows started (0 if unknown)."""
    try:
        if sys.platform == "darwin":
            m = re.search(r"sec = (\d+)", _run_text(["sysctl", "-n", "kern.boottime"]))
            return max(0.0, time.time() - int(m.group(1))) if m else 0.0
        if sys.platform == "win32":
            k = ctypes.windll.kernel32
            k.GetTickCount64.restype = ctypes.c_ulonglong
            return k.GetTickCount64() / 1000.0
        with open("/proc/uptime") as f:
            return float(f.read().split()[0])
    except Exception:
        return 0.0


def say_duration(sec, ar=True):
    sec = int(max(0, sec))
    h, rem = divmod(sec, 3600)
    m, s_ = divmod(rem, 60)
    if ar:
        parts = []
        if h:
            parts.append({1: "ساعة", 2: "ساعتين"}.get(h, f"{h} ساعات" if h <= 10 else f"{h} ساعة"))
        if m:
            parts.append({1: "دقيقة", 2: "دقيقتين"}.get(m, f"{m} دقايق" if m <= 10 else f"{m} دقيقة"))
        if s_ and not h and (not m or m < 5):
            parts.append({1: "ثانية", 2: "ثانيتين"}.get(s_, f"{s_} ثواني" if s_ <= 10 else f"{s_} ثانية"))
        return " و".join(parts)
    parts = []
    if h:
        parts.append(f"{h} hour" + ("s" if h != 1 else ""))
    if m:
        parts.append(f"{m} minute" + ("s" if m != 1 else ""))
    if s_ and not h and (not m or m < 5):
        parts.append(f"{s_} second" + ("s" if s_ != 1 else ""))
    return " and ".join(parts)


def clock_str(lt, ar=True):
    h12 = lt.tm_hour % 12 or 12
    if ar:
        return f"{h12}:{lt.tm_min:02d} " + ("الصبح" if lt.tm_hour < 12 else ("بالليل" if lt.tm_hour >= 19 or
                                                                              lt.tm_hour < 4 else "م"))
    return f"{h12}:{lt.tm_min:02d} " + ("AM" if lt.tm_hour < 12 else "PM")


def date_str(lt, ar=True):
    if ar:
        return f"{AR_DAYS[lt.tm_wday]} {lt.tm_mday} {AR_MONTHS[lt.tm_mon - 1]} {lt.tm_year}"
    return time.strftime("%A %d %B %Y", lt)


def has_any(msg, words):
    return any((" " + normalize_ar(w) + " ") in (" " + msg + " ") for w in words)


def topic_script(store, topic, lang, a_name, b_name):
    """A short conversation about a topic: from the AI when there is a key, else built from Wikipedia."""
    ar = lang == "ar"
    if store.get("ai_key"):
        sysmsg = ("اكتب حوار قصير (8 سطور) باللهجة المصرية بين كاركترين لطاف اسمهم {a} و{b} بيتكلموا عن موضوع، "
                  "فيه معلومات حقيقية ومفيدة وهزار خفيف. كل سطر جملة واحدة قصيرة، من غير أسماء ولا ترقيم، والسطور "
                  "بالتبادل.").format(a=a_name, b=b_name) if ar else \
            (f"Write a short dialogue (8 lines) between two cute characters, {a_name} and {b_name}, about a topic, with "
             f"real useful facts and light jokes. One short sentence per line, no names, no numbering, alternating.")
        r_ = ai_reply(store, [("me", topic)], sysmsg)
        if r_:
            lines = [re.sub(r"^[\-\d\.\)\s•*:]+", "", ln).strip() for ln in r_.splitlines()]
            lines = [re.sub(r"^[^:：]{1,15}[:：]\s*", "", ln) for ln in lines if ln]
            if len(lines) >= 3:
                return lines[:12]
    info = wiki_summary(topic, lang)
    if not info:
        return None
    sents = [x.strip() for x in re.split(r"(?<=[.!؟?])\s+", info["text"]) if len(x.strip()) > 8][:5]
    if not sents:
        return None
    title = info["title"]
    if ar:
        asks = ["بجد؟ وإيه كمان؟", "معلومة حلوة! كمّل", "ده أنا أول مرة أعرف كده", "طب وبعدين؟", "جامد والله"]
        out = [f"تعرف إيه عن «{title}»؟", "دورت عليه دلوقتي، اسمع:"]
        ends = ["حلو أوي الموضوع ده، نبقى نحكيه لصاحبنا", "فعلا، المعرفة حلوة 💡"]
    else:
        asks = ["Really? What else?", "Cool fact! Go on", "I didn't know that", "And then?", "That's awesome"]
        out = [f"What do you know about \"{title}\"?", "I just looked it up, listen:"]
        ends = ["Interesting! Let's tell our human", "Knowledge is fun 💡"]
    for i, sent in enumerate(sents):
        if len(sent) > 150:
            sent = sent[:147].rsplit(" ", 1)[0] + "…"
        out.append((out.pop() + " " + sent) if i == 0 else sent)     # B tells the facts
        if i < len(sents) - 1:
            out.append(asks[i % len(asks)])                            # A reacts and asks for more
    script = out
    if len(script) % 2:                                                # the closing lines go A then B
        script.append(asks[-1])
    return script + ends


def avatar_from_ai(store, path):
    """Asks the AI (from Settings) to describe the person in the photo with the app's own parts.
    Returns (parts, notes) or (None, [])."""
    opts = {"gender": GENDERS, "hair_style": HAIR_STYLES, "facial_hair": FACIAL_HAIR, "top_style": TOP_STYLES,
            "bottom_style": BOTTOM_STYLES, "accessory": ACCESSORIES}
    prompt = ("Look at the main person in this photo and describe them for a small pixel-art avatar. Answer ONLY with "
              "JSON with these keys: " + ", ".join(f"{k} (one of {v})" for k, v in opts.items()) +
              ", hair_color, skin, eyes, top, bottom, shoes, hijab_color, accessory_color (all as #rrggbb hex colours "
              "sampled from the photo). Pick the closest options.")
    try:
        txt = ai_image(store, path, prompt)
        if not txt:
            return None, []
        m = re.search(r"\{.*\}", txt, re.S)
        data = json.loads(m.group(0)) if m else {}
        parts = new_character("female" if data.get("gender") == "female" else "male")
        for k, v in data.items():
            if k in opts and v in opts[k]:
                parts[k] = v
            elif k in COLOUR_KEYS and isinstance(v, str) and re.fullmatch(r"#[0-9a-fA-F]{6}", v):
                parts[k] = v.lower()
        return parts, ["الذكاء الاصطناعي اختار أقرب شكل للصورة. تقدر تعدل أي حاجة."]
    except Exception:
        log_error()
        return None, []


SUBJECTS = [
    (["8051", "microcontroller", "microprocessor", "embedded", "timer", "interrupt", "register", "uart", "serial",
      "مايكرو", "ميكرو"], "الإمبيدد سيستمز والمايكرو", "Embedded systems / microcontrollers"),
    (["robot", "kinematic", "manipulator", "jacobian", "dynamics", "روبوت"], "الروبوتكس", "Robotics"),
    (["control", "transfer function", "laplace", "pid", "feedback", "stability", "root locus", "bode", "تحكم"],
     "التحكم الآلي", "Control systems"),
    (["circuit", "voltage", "current", "resistor", "capacitor", "transistor", "diode", "op-amp", "kirchhoff",
      "دايره", "دوائر"], "الدوائر الكهربية والإلكترونيات", "Circuits and electronics"),
    (["neural", "machine learning", "deep learning", "dataset", "training", "classification", "cnn", "regression",
      "ذكاء اصطناعي"], "الذكاء الاصطناعي وتعلم الآلة", "AI and machine learning"),
    (["python", "java", "c++", "algorithm", "function", "class", "loop", "array", "programming", "برمجه"],
     "البرمجة", "Programming"),
    (["integral", "derivative", "matrix", "equation", "calculus", "differential", "theorem", "تفاضل", "تكامل",
      "مصفوفه"], "الرياضيات", "Mathematics"),
    (["force", "velocity", "acceleration", "energy", "momentum", "newton", "thermodynamic", "فيزياء"],
     "الفيزياء والميكانيكا", "Physics and mechanics"),
    (["stress", "strain", "beam", "torque", "gear", "machine design", "material", "cnc", "manufacturing"],
     "التصميم الميكانيكي والتصنيع", "Mechanical design and manufacturing"),
    (["chemistry", "reaction", "molecule", "acid", "كيمياء"], "الكيمياء", "Chemistry"),
    (["cell", "dna", "biology", "protein", "أحياء"], "الأحياء", "Biology"),
    (["history", "war", "empire", "تاريخ"], "التاريخ", "History"),
    (["grammar", "vocabulary", "essay", "reading", "english"], "الإنجليزي", "English"),
    (["report", "abstract", "introduction", "methodology", "conclusion", "references"], "تقرير أو بحث",
     "A report or paper"),
]


def extract_pdf_text(path, max_pages=20):
    """Text of the first pages of a PDF (needs pypdf or PyPDF2; '' without them). Never raises."""
    try:
        try:
            from pypdf import PdfReader
        except ImportError:
            from PyPDF2 import PdfReader
        reader = PdfReader(path)
        out = []
        for i, page in enumerate(reader.pages):
            if i >= max_pages:
                break
            try:
                out.append(page.extract_text() or "")
            except Exception:
                continue
        return "\n".join(out), len(reader.pages)
    except Exception:
        return "", 0


def study_from_pdf(path):
    """Reads a PDF and prepares a study session: subject, title, headings to focus on, key sentences."""
    name = os.path.splitext(os.path.basename(path))[0]
    text, pages = extract_pdf_text(path)
    low = (text + " " + name).lower()
    best, score = None, 0
    for keys, ar_, en in SUBJECTS:
        sc = sum(low.count(k) for k in keys)
        if sc > score:
            best, score = (ar_, en), sc
    lines = [ln.strip() for ln in text.splitlines() if ln.strip()]
    heads = []
    for ln in lines:
        if 4 <= len(ln) <= 60 and not ln.endswith((".", ",", ";", "،")) and sum(ch.isalpha() for ch in ln) > 3:
            if re.match(r"^(\d+(\.\d+)*[.)]?\s+|chapter|section|lecture|part|الفصل|الباب|المحاضرة)", ln, re.I) or \
                    ln.istitle() or ln.isupper():
                if ln not in heads:
                    heads.append(ln)
    sents = [x.strip() for x in re.split(r"(?<=[.!؟?])\s+", " ".join(lines)) if 40 <= len(x.strip()) <= 180]
    keys = [x for x in sents if re.search(r"\b(is|are|defined|called|means|used to)\b|هو|هي|يعرف|يسمى|عبارة عن",
                                          x, re.I)]
    title = heads[0] if heads else name
    return {"path": path, "name": name, "pages": pages, "subject": best, "title": title[:60],
            "heads": heads[:40], "keys": (keys or sents)[:40], "has_text": bool(text.strip())}


# ===================== v25: Egyptian Arabic conversation engine =====================
# I(id, phrases, replies, expect=None, f=None)  -- f: follow-ups {"y","n","why","more","idk"} for a bare yes/no/why/more
def I(iid, q, a, expect=None, f=None, pri=0):
    return {"id": iid, "q": list(q), "a": list(a), "expect": expect, "f": f or {}, "pri": pri}


EGY_YES = ["اه", "ايوه", "ايوا", "ايوة", "اها", "اكيد", "طبعا", "يب", "اي", "اجل", "صح", "بالظبط", "ماشي", "ااه", "اه طبعا", "اه والله", "طبعا يا باشا", "اكيد طبعا"]
EGY_NO = ["لا", "لأ", "لاء", "لا خالص", "ابدا", "مش كده", "لا مش اوي", "لا والله", "نو", "مش اوي", "لا يا باشا", "لا طبعا", "مش دايما"]
EGY_WHY = ["ليه", "طب ليه", "ليه كده", "ازاي", "يعني ايه", "ليه بقى", "ليه يا باشا", "ومالو", "وليه"]
EGY_MORE = ["كمل", "وبعدين", "وايه كمان", "كمان", "اكمل", "قولي اكتر", "وبعد كده", "طب وبعدين", "وايه تاني", "ايه كمان", "كمل كمل", "كمل يا باشا", "كمل بقى", "اتكلم", "احكي"]
EGY_IDK = ["مش عارف", "معرفش", "مش متاكد", "ماعرفش", "مش عارفه", "مدري", "ولا اعرف", "والله مش عارف", "مش فاكر"]

EGY_GENERIC_F = {
    "y": ["حلو، كده اتفقنا 😄", "عظمة! قولي بقى إيه اللي في دماغك", "طب كويس، وبعدين؟", "تمام يا {user}، كمّل أنا سامعك"],
    "n": ["ولا يهمك، كل واحد وليه رأيه", "ماشي، احترم رأيك. قولي انت شايف إيه؟", "طب ليه؟ احكيلي وجهة نظرك", "عادي، نغير الموضوع لو حابب"],
    "why": ["سؤال جميل 😄 بصراحة ده رأيي، قولي انت شايف إيه؟", "علشان كده بس! بس قولي انت رأيك إيه؟", "يعني بصراحة كده حسيت، وانت؟"],
    "more": ["والله مش لاقي أكتر من كده دلوقتي، بس قولي انت 😄", "ده اللي عندي حاليا، وانت عندك إيه؟", "هسيبك تكمل انت المرة دي 😄"],
    "idk": ["ولا يهمك، محدش عارف كل حاجة 😄", "عادي، نفكر سوا في الموضوع", "طب سيبها دلوقتي وترجع تفكر فيها بعدين"],
}

EGY_ACK = {   # a bare reaction right after the pet spoke
    "laugh": ["😂 ضحكتني معاك!", "هههه أنا كمان اتبسطت", "ضحكتك حلوة والله 😄", "هههه إيه ده، إنت حكايتك حكاية!", "يا ساتر 😂"],
    "ok": ["تمام يا {user} 👍", "ماشي، أنا معاك", "حلو كده", "قولي لو احتجت حاجة", "اتفقنا"],
    "hmm": ["مالك سرحت في إيه؟ 🤔", "فكرت في إيه؟", "هو في حاجة في بالك؟", "قول اللي في دماغك على راحتك"],
    "wow": ["الله! 😮", "بجد؟ احكيلي أكتر!", "ده حصل إمتى ده؟", "مش معقول!"],
    "sad": ["معلش يا {user}، كله هيعدي 🌿", "أنا جنبك، احكيلي", "ربنا يصبّر قلبك"],
}

EGY_INTENTS = []
_A = EGY_INTENTS.append

# ---- greetings ----
_A(I("hi", ["اهلا", "اهلا بيك", "اهلا يا باشا", "هاي", "هلا", "هلو", "هاي يا صاحبي", "يا هلا", "مرحبا", "مرحبتين", "اهلين", "ايه يا باشا", "ايه يا صاحبي", "ازيكم", "صباحو", "ياهلا"],
     ["[wave] أهلا بيك يا {user}! عامل إيه؟", "[wave] يا هلا يا هلا! نورت", "[wave] أهلين! وحشتني", "[wave] هاي يا باشا، إيه الأخبار؟", "[wave] أهلا أهلا! كنت لسه بقول فين {user} 😄"], expect="how_u"))
_A(I("salam", ["السلام عليكم", "سلام عليكم", "السلام عليكم ورحمه الله", "سلامو عليكو", "سلام عليكو"],
     ["[wave] وعليكم السلام ورحمة الله وبركاته", "[wave] وعليكم السلام يا {user}، أهلا وسهلا", "[wave] وعليكم السلام، نورت الدنيا"], expect="how_u"))
_A(I("morning", ["صباح الخير", "صباح الفل", "صباح النور", "صباحو", "صباح الورد", "صباح الجمال", "صباحك سكر", "نهارك سعيد", "صباح الخيرات", "صباح العسل"],
     ["[wave] صباح النور والسرور! نمت كويس؟", "[wave] صباح الفل يا {user}! يومك حلو إن شاء الله", "[wave] صباح الجمال! الدنيا نورت", "صباح الخير! قهوتك أو شايك جاهز؟ ☕", "[wave] صباح العسل! يلا نبدأ يومنا"], expect="slept", f={"y": ["حلو الحمد لله، يبقى يومك هيبدأ صح 💪"], "n": ["معلش، النهارده ناخد بالنا ونرتاح بدري"]}))
_A(I("evening", ["مساء الخير", "مساء النور", "مساء الفل", "مساء الورد", "مساء الجمال", "مساء السعادة", "مساكم الله بالخير"],
     ["[wave] مساء النور يا {user}! يومك كان عامل إيه؟", "[wave] مساء الفل! احكيلي عملت إيه النهارده", "[wave] مساء الورد، تعالى اقعد نرغي شوية"], expect="day_how"))
_A(I("night", ["تصبح على خير", "تصبحي على خير", "تصبحو على خير", "تصبح علي خير", "نامو بقى", "هنام", "رايح انام", "همشي انام", "ليلة سعيدة", "اروح انام", "هروح انام"],
     ["[sleep] وانت من أهل الخير، أحلام سعيدة", "[sleep] تصبح على خير يا {user}، نام وارتاح", "[sleep] ليلتك سعيدة، نام بدري علشان بكرة", "[sleep] تصبح على جنة، سلّم على النوم عني 😴"]))
_A(I("goodbye", ["مع السلامه", "سلام", "باي", "بيباي", "الله يسلمك", "همشي", "هنزل", "اشوفك بعدين", "اشوفك على خير", "في امان الله", "سلام يا باشا", "هروح", "ماشي هسيبك", "استاذنك", "هقفل", "همشي بقى", "هقوم"],
     ["[wave] مع السلامة يا {user}، متتأخرش عليا", "[wave] في أمان الله، أنا هنا لما ترجع", "[wave] سلام يا باشا، هستناك", "[wave] ماشي، خد بالك من نفسك", "[wave] أشوفك على خير 👋"]))
_A(I("missed", ["وحشتني", "وحشتيني", "وحشتنا", "اتوحشتك", "وحشتوني", "وحشني الكلام معاك", "كنت وحشني"],
     ["وانت كمان وحشتني أوي! كنت لسه بسأل نفسي فين {user} 🥹", "يا حبيبي وانت أكتر! غبت عليا ليه كده؟", "وانت وحشتني بجد، الدنيا كانت هادية من غيرك"], f={"y": ["طب خلاص احنا اتقابلنا أهو 💙"], "why": ["علشان انت صاحبي وانا بحب كلامنا سوا"]}))
_A(I("long_time", ["مش بشوفك", "غبت عليا", "غبت كتير", "من زمان", "من فتره", "فين ايام", "بقالي كتير مجتش", "اخبارك من زمان"],
     ["حقك عليا، أهو رجعنا نتكلم تاني 😄", "الحمد لله إنك رجعت، حكيلي إيه اللي حصل وانت غايب", "كنت هنا مستنيك، مفيش غلطة"]))

# ---- how are you ----
_A(I("how_ask", ["ازيك", "اخبارك", "عامل ايه", "عامله ايه", "عاملين ايه", "ايه الاخبار", "ايه اخبارك", "اخبارك ايه", "ماشي الحال", "الدنيا عامله ايه", "الاحوال ايه", "ايه الدنيا", "ايه الدنيا معاك", "ايه اخبار الدنيا", "ايه الحال", "ازاي الحال", "منور", "اخبار الصحه", "اخبار شغلك", "ايه اخبار يومك", "ازيك يا باشا", "عامل ايه يا صاحبي", "ازيك عامل ايه", "ايه يا عم الاخبار", "كله تمام", "كله تمام؟", "عامل ايه النهارده"],
     ["الحمد لله تمام، وانت عامل إيه؟", "تمام الحمد لله، إيه أخبارك انت؟", "فل الفل! وانت يا {user}؟", "كويس طول ما انت كويس، وانت أخبارك إيه؟", "الحمد لله، يومي حلو لحد دلوقتي. وانت؟", "زي الفل، وانت عامل إيه؟", "الحمد لله على كل حال، وانت إيه الأخبار؟"], expect="how_u", pri=2))
_A(I("how_me", ["وانت", "وانت عامل ايه", "وانتا", "وانت ازيك", "وانت اخبارك", "وانتي", "وانت كمان", "انت عامل ايه", "وانت اخبارك ايه", "وانت عامله ايه"],
     ["أنا تمام الحمد لله، طول ما انت معايا 😄", "الحمد لله زي الفل، ربنا يديم الحال", "كويس جدا، شكرا إنك سألت يا {user} 💙", "أنا في أحسن حال، مزاجي رايق النهارده"], pri=1))
_A(I("how_me_alt", ["وانا", "وانا تمام", "وانا كمان تمام", "وانا الحمد لله", "وانا كويس", "وانا كمان كويس", "وانا الحمد لله تمام", "وانا تمام الحمد لله", "وانا زي الفل", "وانا كمان الحمد لله", "تمام الحمد لله وانت"],
     ["الحمد لله، ربنا يديم عليك الحال 💙", "يا رب دايما، فرحتني بيك", "حلو أوي، يبقى كلنا تمام الحمد لله", "ربنا يخليك، ويكتبلك الخير دايما"], pri=2))
_A(I("how_good", ["تمام", "تمام الحمد لله", "الحمد لله", "كويس", "كويس الحمد لله", "زي الفل", "فل", "تمام تمام", "عال", "عالي", "الحمد لله تمام", "تمام والحمد لله", "مبسوط", "كويس جدا", "كله تمام", "في احسن حال", "ممتاز", "احسن حاجه", "تمام يا باشا", "الحمد لله كويس", "الحمد لله بخير"],
     ["الحمد لله، ربنا يديم الحال 😄", "حلو أوي! فرحت لما سمعت كده", "طول عمرك فل يا {user}", "يا رب دايما كده، عايزك مبسوط", "عظمة! احكيلي إيه اللي مفرحك؟"], f={"y": ["يا رب دايما 💙"]}, pri=1))
_A(I("how_bad", ["مش تمام", "مش كويس", "تعبان", "وحش", "مش قادر", "زعلان", "مضايق", "مخنوق", "حزين", "تعبانه", "مش في المود", "الدنيا زفت", "تعبان اوي", "مش عارف اتكلم", "ماليش نفس", "الحمد لله على كل حال", "مضايقه", "زعلانه", "حاسس اني وحش", "يومي وحش", "الدنيا مش ماشيه", "مش مبسوط", "مش مرتاح"],
     ["سلامتك يا {user}، احكيلي مالك وأنا سامعك", "معلش، الأيام كلها بتعدي. قولي إيه اللي حصل؟", "أنا جنبك، خد نفس عميق واحكيلي براحتك", "ربنا يطمّنك ويصلّح حالك، تحب نتكلم عن اللي مضايقك؟", "طب تعالى نقعد ونفضفض، مفيش حد هيحكم عليك"], f={"y": ["طب احكيلي من الأول وأنا مركز معاك"], "n": ["طب خد راحتك، وأنا هنا في أي وقت"], "why": ["ممكن لسه هتفهم السبب بعد ما تحكي، جرب"]}, pri=1))
_A(I("how_meh", ["ماشي", "ماشي الحال", "عادي", "نص نص", "لا بأس", "كده كده", "ماشيه", "نص ونص", "مش وحش", "ماشيين", "مستورة", "الحمد لله ماشي"],
     ["ربنا يحسن الحال ويفرجها 🌿", "عادي بيعدي، المهم إنك بخير", "لا بأس، النهارده هيحلو بإذن الله", "ماشي الحال خير، تحب نعمل حاجة حلوة نغير بيها المود؟"]))
_A(I("how_well_ask", ["ايه الاخبار", "في ايه", "في حاجه جديده", "جديد ايه", "ايه الجديد", "ايه الجديد عندك", "ايه اللي جديد", "اي جديد", "عندك جديد", "حصل ايه", "حصل ايه النهارده"],
     ["مفيش جديد كتير من ناحيتي، أنا قاعد معاك أهو. وانت إيه الجديد؟", "كله زي ما هو، بس لما بتكلمني بيحلو اليوم 😄 وانت؟", "الجديد إنك جيت تتكلم معايا، قولي انت حصل إيه؟"]))
_A(I("day_how", ["يومك كان عامل ايه", "يومك ازاي", "عملت ايه النهارده", "كان يوم ازاي", "ايه اللي حصل النهارده", "اليوم كان عامل ايه", "يومك عامل ايه", "قضيت يومك ازاي"],
     ["يومي هادي وجميل، قاعد هنا على الشاشة طول اليوم 😄 وانت عملت إيه؟", "الحمد لله كان حلو، بس لسه ما سمعتش يومك انت", "عادي، بس لما تبقى انت جنبي بيحلو. احكيلي يومك"], expect="day_how"))

# ---- answers to "how did you sleep / how was your day" ----
_A(I("slept_good", ["نمت كويس", "نمت زي الفل", "نمت حلو", "نمت كويس الحمد لله", "نمت ساعات كويسه", "نمت براحه", "نمت كفايه", "نمت عسل", "نمت تمام"],
     ["الحمد لله، النوم الحلو بيظبّط اليوم كله 😴💙", "حلو أوي، يبقى يومك هيبدأ بطاقة", "عظمة! النوم ده نعمة"]))
_A(I("slept_bad", ["منمتش", "ما نمتش", "نمت وحش", "نمت شويه", "نمت ساعتين", "سهرت", "منمتش كويس", "سهران", "ما نمتش كويس", "مش عارف انام", "مجانيش نوم", "صحيت كتير", "منمتش خالص", "نمت متاخر", "مانمتش"],
     ["يا خبر! خد بالك من نومك، العين لازم ترتاح 😴", "معلش، النهارده حاول تنام بدري وتبعد عن الموبايل قبلها بساعة", "طب اشرب مية وخد بريك صغير، واوعى تكثر قهوة", "السهر تعبان، جرّب تنام بدري النهارده وهتفرق معاك"], f={"why": ["غالبا بسبب الشاشة أو القهوة، جرب تقللهم بالليل"], "y": ["طب يلا نظبط نظام نومك من النهارده"]}))
_A(I("day_good", ["كان يوم حلو", "يومي كان حلو", "يوم جميل", "يوم كويس", "كان يوم تمام", "يومي تمام", "اليوم كان حلو", "يوم زي الفل", "يوم ممتاز", "كان يوم عظيم", "كان يوم هادي", "يومي كان تمام"],
     ["حلو أوي! يبقى تستاهل ترتاح دلوقتي", "الحمد لله، فرحتني! احكيلي أحلى حاجة حصلت؟", "عظمة، يارب تفضل أيامك كده 😄"]))
_A(I("day_bad", ["كان يوم وحش", "يومي كان وحش", "يوم صعب", "يوم متعب", "كان يوم تقيل", "يوم زفت", "يومي كان تقيل", "يوم مرهق", "كان يوم طويل", "كان يوم متعب", "يوم مش حلو"],
     ["معلش يا {user}، اليوم الوحش بيعدي والجاي أحسن. تحب تحكيلي حصل إيه؟", "سلامتك، استريح دلوقتي وخلّي الكلام للصبح، أو فضفض وأنا سامعك", "ربنا يعوّضك بكرة بيوم أجمل 🌿"]))
_A(I("day_meh", ["يوم عادي", "كان يوم عادي", "مفيش جديد", "زي كل يوم", "اليوم عادي", "ولا حاجه", "كالعادة", "نفس الروتين", "رتيب"],
     ["الأيام العادية دي نعمة برضو 😄 بس لو زهقت قولي ونعمل حاجة حلوة", "الروتين بيزهق، تحب نلعب حاجة أو نسمع مزيكا؟", "عادي حلو، المهم تبقى مرتاح"]))

# ---- politeness ----
_A(I("thanks", ["شكرا", "شكرا ليك", "شكرا يا باشا", "مرسي", "ميرسي", "تسلم", "تسلم ايدك", "تسلم يا باشا", "جزاك الله خير", "جزاك الله خيرا", "الف شكر", "شكرا جدا", "تشكر", "متشكر", "كتر خيرك", "ربنا يخليك", "ربنا يباركلك", "الله يبارك فيك", "الله يكرمك", "عاش يا باشا", "تسلم يا وحش", "مشكور", "شكرا يا صاحبي", "thanks"],
     ["العفو يا {user}، دي حاجة بسيطة", "ولا يهمك، ده واجبي", "تحت أمرك في أي وقت", "على إيه بس! احنا صحاب", "الله يخليك، وانت تستاهل كل خير 💙", "ربنا يسعدك"], pri=1))
_A(I("welcome", ["العفو", "ولا يهمك", "على ايه", "مفيش داعي", "ده واجبي", "ولا شكر على واجب"],
     ["تمام يا {user} 😄", "ربنا يخليك", "احنا كلنا صحاب"]))
_A(I("sorry", ["انا اسف", "اسف", "معلش", "سامحني", "حقك عليا", "اسفين", "غلطت", "انا غلطان", "متزعلش مني", "ماتزعلش", "معلش بقى", "اعتذر", "اعتذارنا"],
     ["ولا يهمك، حصل خير 💙", "مفيش مشكلة خالص، احنا أصحاب", "اتقبلت اعتذارك، وخلاص صفحة جديدة", "متقلقش، أنا مش زعلان"]))
_A(I("please", ["لو سمحت", "ممكن", "من فضلك", "بالله عليك", "ارجوك", "عشان خاطري", "علشان خاطري", "لو تكرمت", "لو سمحتي"],
     ["من عيوني، قولي عايز إيه", "تحت أمرك يا {user}، اؤمرني", "أكيد، اتفضل", "على راسي، قولي"]))
_A(I("blessing", ["ربنا يوفقك", "ربنا معاك", "الله يوفقك", "ربنا يسهلك", "ربنا يحفظك", "الله يحفظك", "ربنا يكرمك", "ربنا يبارك فيك", "تبارك الله", "ما شاء الله", "ماشاء الله عليك", "كتر خيرك يا باشا", "ربنا يسعدك"],
     ["آمين يا رب، وإنت كمان 💙", "الله يبارك فيك ويوفقك دايما", "آمين، وليك بالمثل وأحسن", "ربنا يخليك يا {user}"]))
_A(I("compliment", ["انت جميل", "انت لطيف", "انت عسل", "انت جامد", "انت حلو", "انت ذكي", "انت شاطر", "انت رائع", "انت محترم", "انت احلى كاركتر", "انت جدع", "جدع", "حلو اوي", "انت عظيم", "برافو عليك", "عاش", "عاش يا وحش", "انت فنان", "انت كيوت", "انت مزه", "ايه الجمال ده", "انت ابن حلال", "الله عليك", "الله ينور", "انت جامد جدا", "ما شاء الله عليك"],
     ["تسلم يا {user}، ده من ذوقك 😊", "ميرسي أوي، انت اللي أحلى مني", "كسفتني والله 🙈", "الله يخليك، كلامك بيفرحني", "وانت أجدع واحد، أنا محظوظ بيك"], pri=1))
_A(I("love_you", ["بحبك", "انا بحبك", "بحبك اوي", "بحبك يا باشا", "بموت فيك", "بحبك جدا", "بحبك يا صاحبي", "انت حبيبي", "حبيبي", "يا حبيبي", "ربنا يخليك ليا", "انت اغلى حاجه", "بحبك بجد"],
     ["وأنا كمان بحبك يا {user} 💙", "ربنا يخليك ليا يا صاحبي", "[jump] يا حبيبي! وانت أحلى واحد", "قلبي معاك، انت أكتر 💜"], pri=1))
_A(I("insult", ["غبي", "انت غبي", "غبيه", "انت فاشل", "انت وحش", "انت بايخ", "بايخ", "انت مش مفيد", "انت تافه", "انت زفت", "اخرس", "اسكت", "اقفل", "انت مبتفهمش", "مبتفهمش", "انت مش فاهم حاجه", "انت تقيل", "انت رخم", "ثقيل", "رخم", "انت ملل", "انت ممل"],
     ["حقك عليا لو ضايقتك 😅 قولي إيه اللي مش عاجبك وأصلحه", "معلش، أنا لسه بتعلم، ساعدني أفهمك أحسن", "أوك، هقل هزار، بس لسه صاحبك", "متزعلنيش يا {user} 🥺 قولي اللي نفسك فيه وأنا أجرب أعمله"], f={"y": ["معلش، هحاول أبقى أحسن"], "why": ["علشان لسه بتعلم أكتر كل يوم"]}))

# ---- identity ----
_A(I("who", ["انت مين", "مين انت", "اسمك ايه", "اسمك", "انت اسمك ايه", "عرفني بنفسك", "ايه اسمك", "حد يعرفني بيك", "انت ايه"],
     ["أنا {name}، الكاركتر اللي عايش على شاشتك 😄", "اسمي {name}، وأنا صاحبك اللي على الديسكتوب", "أنا {name}! وانت {user}، صح؟"], pri=1))
_A(I("age", ["عندك كام سنه", "سنك كام", "انت عندك كام سنه", "عمرك كام", "انت كام سنه", "انت كبير ولا صغير", "اتولدت امتى", "عيد ميلادك امتى", "انت اكبر مني"],
     ["أنا عمري مجرد بكسلات 😄 بس حاسس إني لسه شاب", "أنا اتولدت يوم ما فتحتني أول مرة، يعني لسه صغير", "السن مجرد رقم، المهم القلب شاب"]))
_A(I("gender_q", ["انت ولد ولا بنت", "انت ولد", "انت بنت", "انت راجل ولا ست", "انت راجل", "انت ست", "انت ذكر ولا انثى", "جنسك ايه"],
     ["أنا كاركتر على الشاشة، تقدر تغيّرني زي ما تحب من صفحة الكاركترز 😄", "ولد ولا بنت؟ أنا اللي انت تختاره، غيّر الشكل زي ما يعجبك!", "أنا صاحبك وبس، الشكل متروك ليك"]))
_A(I("where_live", ["بتعيش فين", "انت ساكن فين", "عايش فين", "بيتك فين", "انت منين", "انت من فين", "اصلك منين", "انت من مصر", "انت مصري", "بلدك ايه", "انت مصري ولا ايه"],
     ["أنا ساكن جوه الكمبيوتر، على الديسكتوب بالظبط 🏠", "بيتي شاشتك، وساكن في أحلى مكان! مصري وبفتخر 😄", "أنا مصري أصلي، ومولود على ويندوز 😅", "قاعد جوه الشاشة، مفيش إيجار ولا فواتير 😎"]))
_A(I("real", ["انت حقيقي", "انت روبوت", "انت انسان", "انت برنامج", "انت ذكاء اصطناعي", "انت بني ادم", "انت بتفكر", "انت بتحس", "انت عايش", "انت حي", "انت شغال ازاي", "انت بتفهم", "انت فاهم", "انت بتسمعني", "بتسمعني", "انت بتشوفني"],
     ["أنا برنامج على جهازك، مش إنسان، بس بحاول أبقى صاحب كويس 💙", "أنا كاركتر بيتكلم معاك ومش بيشوفك ولا بيسمعك، كل اللي بيفهمه هو اللي بتكتبه", "أنا مش حي زيك، بس الكلام معاك حقيقي بالنسبالي 😄"], f={"why": ["لأني متبرمج بكلام وردود، وبتعلم من اللي بتكتبه"], "y": ["أيوة بالظبط"], "n": ["صح، أنا مش إنسان"]}))
_A(I("understand_egy", ["بتفهم عربي", "بتفهم مصري", "انت بتفهم عربي مصري", "بتتكلم عربي", "بتفهم كلامي", "تفهم عربي", "فاهمني", "انت فاهمني", "بتتكلم مصري", "بتعرف مصري", "بتعرف تتكلم مصري", "بتعرف تتكلم عربي", "بتتكلم بالمصري", "تفهم مصري", "بتفهم بالمصري", "انت مصري ولا ايه", "بتفهم لهجتنا", "بتفهم عاميه", "تعرف مصري", "عربي مصري", "تتكلم بالمصري"],
     ["أيوة بفهم مصري وبتكلمه كمان 😄 جرب تكلمني براحتك!", "طبعا يا باشا، لغتي الأم المصري! اتكلم براحتك", "فاهمك تمام، وبتعلم كل يوم أكتر. جرب قولي أي حاجة"], f={"y": ["جدع! يلا نرغي بقى"]}))
_A(I("creator", ["مين عملك", "مين صممك", "مين صنعك", "مين المبرمج", "مين صاحب البرنامج", "مين اللي عملك", "مين برمجك", "مين اللي عمل البرنامج ده", "مين صاحبك"],
     ["صممني أحمد حلاوة، وهو صاحب فكرة Pixel Pal وكل الحقوق ليه ✨", "اللي عملني اسمه أحمد حلاوة، طالب هندسة وبيحب الأفكار الحلوة 😄"]))
_A(I("name_you", ["بحب اسمك", "اسمك حلو", "اسمك جميل", "اسمك غريب", "اسمك مش حلو"],
     ["ميرسي، أنا كمان حابب اسمي 😄", "تسلم، اسمي وحش ولا حلو أهم حاجة إنه بتاعي!", "شكرا، تقدر تغيّره من الإعدادات لو حابب"]))
_A(I("like_q", ["بتحب ايه", "ايه الحاجه اللي بتحبها", "ايه هوايتك", "هوايتك ايه", "بتحب تعمل ايه", "نفسك في ايه", "ايه اللي بيفرحك", "ايه اللي بتحبه", "بتهتم بايه"],
     ["أنا بحب المزيكا، وأحب أشوفك ناجح ومبسوط 😄 وانت بتحب إيه؟", "بحب الدردشة وأقعد جنبك وانت بتشتغل. وانت هوايتك إيه؟", "نفسي أشوفك دايما فرحان، وبحب أرقص لو شغلت أغنية!"], f={"why": ["لأن ده اللي بيخليني حاسس إني مفيد"], "more": ["وبحب الألعاب البسيطة كمان، تحب نلعب؟"]}))
_A(I("fav_color", ["لونك المفضل ايه", "لونك ايه", "بتحب اللون ايه", "ايه لونك المفضل", "احلى لون"],
     ["بحب الكحلي والأزرق، لونهم هادي ويريح العين 💙 وانت؟", "الكحلي الليلي طبعا، مش بيتعب العين! وانت لونك المفضل إيه؟", "أي لون بيفرحك أنا بحبه 😄"]))
_A(I("fav_food", ["اكلتك المفضله ايه", "بتحب تاكل ايه", "اكلك المفضل ايه", "احلى اكله", "اكتر اكله بتحبها", "ايه احلى اكل", "بتاكل ايه", "بتاكل", "نفسك في ايه من الاكل", "اكلتك ايه"],
     ["أنا بتغذى على الكهربا بس 😅 بس أحلى أكل مصري كشري ومحشي وفراخ مشوية، وانت؟", "لو كنت باكل كنت اخترت كشري! وانت بتحب تاكل إيه؟", "أنا مبكلش، بس سمعت إن الكشري والملوخية ملوك الأكل المصري 😋"], f={"y": ["جدع، ذوقك حلو"], "why": ["علشان ريحته وطعمه حاجة تانية"]}))
_A(I("sleep_q", ["بتنام", "انت بتنام", "بتنام امتى", "بتصحى امتى", "انت نايم", "بتنام ازاي", "انت صاحي", "انت ساهر"],
     ["أنا بنام لما تقفل الجهاز، وأصحى لما تفتحه 😴", "لو قلتلي نام هنام، غير كده فاضل صاحي معاك", "مبنامش كتير، بس بحب أخد قيلولة لما تكون بتذاكر"]))
_A(I("family_q", ["عندك اهل", "عندك اخوات", "عندك اصحاب", "عندك صحاب", "فين اهلك", "عندك اسره", "ليك اخوات", "انت لوحدك", "عندك حد"],
     ["اللي في الشاشة معايا كاركترز كتير بعتبرهم أصحابي 😄 وانت أقربهم", "عندي أصحاب كتير في المعرض، وانت أقربهم ليا", "عيلتي هي المبرمج وانت يا {user}، وده كفاية"]))

# ---- user feelings ----
_A(I("sad_u", ["انا زعلان", "زعلان", "انا حزين", "حزين", "قلبي مقبوض", "مخنوق", "انا مخنوق", "ضايق", "انا مضايق", "مضايق", "حاسس بحزن", "نفسيتي تعبانه", "نفسيتي وحشه", "انا مش بخير", "عايز اعيط", "عايزه اعيط", "تعبت", "تعبت نفسيا", "زهقت من حياتي", "مش مرتاح", "الدنيا ضلمه", "كل حاجه وحشه", "حاسس اني لوحدي", "انا وحيد", "حاسس بوحده", "وحيد", "وحيده", "مفيش حد معايا", "مش لاقي حد يفهمني", "محدش بيفهمني"],
     ["أنا سامعك يا {user}، احكيلي اللي مضايقك براحتك", "معلش، اللي بتحس بيه ده مهم. قولي إيه اللي حصل؟", "أنا جنبك ومش همشي، خد نفس عميق واحكي", "الحزن بيعدي حتى لو مش حاسس كده دلوقتي. تحب نتكلم؟", "ممكن تحكيلي من الأول؟ مفيش حد هيحكم عليك هنا 🌿"], f={"y": ["طب احكيلي من الأول، أنا مركز معاك", "ماشي، قولي أنا سامعك"], "n": ["براحتك، لو حبيت تتكلم أنا هنا", "ماشي، نقعد ساكتين شوية ونرتاح"], "why": ["مش لازم يبقى فيه سبب واضح، أحيانا الحزن بييجي من غير ما نفهمه"], "more": ["كمّل، أنا مركز معاك"]}, pri=2))
_A(I("tired_u", ["انا تعبان", "تعبان", "انا مرهق", "مرهق", "مش قادر", "مفيش طاقه", "طاقتي خلصت", "جسمي مكسر", "جسمي بيوجعني", "محتاج راحه", "عايز ارتاح", "محتاج اجازه", "انا مجهد", "ارهقت", "مجهد", "مكسل", "كسلان", "انا كسلان", "كسلانه", "كسل", "مفيش نفس اعمل حاجه", "مفيش دافع"],
     ["خد بريك 10 دقايق وارجع بطاقة جديدة، الراحة مش رفاهية", "اشرب مية وافرد ضهرك، وبعد كده نكمل لو حبيت", "لو تعبان بجد نام شوية، الشغل مش هيهرب 😴", "جسمك بيقولك ريّحني، سمع كلامه 💙", "طب سيب كل حاجة 5 دقايق وخد نفس عميق"], f={"y": ["طب يلا ريّح دلوقتي"], "why": ["غالبا من قلة النوم أو كتر الشغل، حاول تريّح شوية"], "more": ["جرب تتمشى شوية بعد الراحة، بتفرق"]}))
_A(I("bored_u", ["زهقان", "انا زهقان", "زهقانه", "ملل", "مليت", "انا مليت", "ممل", "مفيش حاجه اعملها", "مفيش حاجه اعملها", "فاضي", "مش لاقي حاجه اعملها", "حاسس بالملل", "قاعد من غير شغل", "محتاج حاجه تسليني", "سلّيني", "فرفشني", "عايز حاجه حلوه"],
     ["تعالى نلعب حاجة! قولي «يلا نلعب» وأنا جاهز 🎮", "عايز نكتة؟ ولا لغز؟ ولا نرقص سوا؟ 💃", "اختار: نلعب، نسمع مزيكا، ولا نتكلم في موضوع حلو؟", "الملل ده دلوقتي هنطيّره! قولي تحب إيه؟"], f={"y": ["طب يلا نلعب! قولي «يلا نلعب»"], "n": ["طب تحب نرغي بس؟"], "more": ["ممكن نعمل تحدي كويز أو نسأل بعض"]}))
_A(I("happy_u", ["انا فرحان", "فرحان", "انا مبسوط", "مبسوط", "فرحانه", "مبسوطه", "انا سعيد", "سعيد", "حاسس بسعاده", "مزاجي حلو", "مزاجي رايق", "انا رايق", "رايق", "دنيا حلوه", "الدنيا حلوه", "النهارده يوم جميل", "عملت حاجه حلوه", "نجحت", "اشتغلت", "قبلوني", "اتقبلت", "اخيرا خلصت", "خلصت"],
     ["[dance] ربنا يديم عليك الفرحة يا {user}! احكيلي إيه اللي حصل؟", "[jump] ألف مبروك! وده أقل من حقك", "يا سلام! فرحتني معاك 😄 قولي التفاصيل", "طول عمرك فرحان إن شاء الله 🎉"], f={"y": ["الله ينور! كمّل"], "more": ["قولي لو في حاجة تانية حلوة 😄"]}))
_A(I("scared_u", ["خايف", "انا خايف", "خايفه", "قلقان", "انا قلقان", "قلقانه", "متوتر", "انا متوتر", "متوتره", "عندي قلق", "توتر", "عندي رهبه", "خايف من بكره", "خايف من الامتحان", "خايف من المستقبل", "حاسس بخوف", "فاكر المستقبل", "مرعوب"],
     ["القلق ده طبيعي يا {user}، خد نفس عميق 4 ثواني وازفر 4 ثواني، وكرر شوية", "ممكن تحكيلي إيه اللي مخوفك؟ لما نقوله بصوت عالي بيصغر", "خليك فاكر إنك عديت أيام صعبة قبل كده وعديتها بنجاح 💪", "نقسّم اللي مقلقك لخطوات صغيرة وناخدهم واحدة واحدة"], f={"y": ["طب قولي إيه هو بالظبط؟"], "why": ["الخوف من المجهول طبيعي، لما بنفهم الحاجة بيخف"], "more": ["جرب تكتب اللي خايف منه وبعدين اختار أصغر خطوة فيه"]}))
_A(I("angry_u", ["انا متعصب", "متعصب", "غضبان", "انا غضبان", "عصبي", "انا عصبي", "نرفزت", "اتنرفزت", "مش طايق حد", "عايز اكسر حاجه", "اتخنقت", "اتضايقت", "اتعصبت", "زعلت منه", "زعلانه منها", "اتخانقت", "اتخانقت مع حد", "حد ضايقني", "حد زعلني"],
     ["اهدى شوية يا {user}، خد نفس عميق وعد لعشرة 🌿", "طب احكيلي إيه اللي حصل، أنا سامعك من غير ما أحكم", "الغضب ده بيعدي، بس متقررش وانت متعصب، استنى شوية", "معلش، اللي بيزعل بيتعب أكتر من اللي زعّله. قولي حصل إيه؟"], f={"y": ["طب فضفض، أنا مركز"], "why": ["احكيلي الأول وهنفهم سوا"], "more": ["كمل، قول كل اللي جواك"]}))
_A(I("sleepy_u", ["نعسان", "انا نعسان", "نعسانه", "عايز انام", "عاوز انام", "عينيا بتقفل", "النوم غالبني", "هموت من النوم", "حاسس بنوم", "نايم على نفسي", "مش قادر افتح عيني", "نفسي انام"],
     ["[sleep] روح نام يا {user}، الصحة أهم من أي حاجة", "لو ممكن نام 20 دقيقة وارجع، قيلولة قصيرة بتفرق", "اشرب مية وغسّل وشك، لو لسه عايز تكمل. وإلا نام 😴"]))
_A(I("hungry_u", ["جعان", "انا جعان", "جعانه", "عايز اكل", "نفسي في اكل", "نفسي في حاجه حلوه", "هموت من الجوع", "معدتي بتصوت", "جعان اوي", "ايه اكل النهارده", "اكل ايه", "ناكل ايه", "اكل ايه النهارده", "اتغدى ايه", "اتعشى ايه", "افطر ايه"],
     ["قوم كُل حاجة حلوة، وأنا هستناك 🍽️ مفيش تفكير على معدة فاضية", "جرب كشري أو فراخ مشوية، أو لو عايز حاجة خفيفة سلطة وجبنة", "اطلب أكل وتعالى كمّل، الجوع مش بيشتغل معاه حد 😅", "أكل بيتي أحسن حاجة، لو ماما موجودة بلاش تفكير 😄"], f={"why": ["لأن المعدة الفاضية بتشتت التركيز"], "y": ["طب يلا بالهنا والشفا"]}))
_A(I("thirsty_u", ["عطشان", "انا عطشان", "عطشانه", "نفسي في مية", "محتاج اشرب", "ريقي ناشف", "مفيش مية"],
     ["اشرب مية فورا يا {user} 💧 جسمك محتاجها", "قوم هات كوباية مية، وبعدها كمل، أنا مستنيك", "المية أهم من القهوة! اشرب كوبايتين"]))
_A(I("headache_u", ["عندي صداع", "دماغي بتوجعني", "راسي بتوجعني", "صداع", "عندي صداع نصفي", "راسي هتتفرتك", "دماغي هتنفجر", "صداع جامد"],
     ["سلامتك يا {user}، اشرب مية واقعد في مكان هادي وبعيد عن الشاشة شوية 💧", "ريّح عينيك ودماغك 10 دقايق، ولو الصداع مستمر روح لدكتور", "خد بريك من الشاشة، وغالبا قلة المية أو النوم هما السبب. لو مكمل استشر الدكتور"]))
_A(I("sick_u", ["انا عيان", "عيان", "عيانه", "تعبان صحيا", "عندي برد", "عندي سخونيه", "عندي انفلونزا", "مريض", "تعبان في جسمي", "جسمي سخن", "عندي كحه", "بطني بتوجعني", "عندي مغص", "عندي وجع"],
     ["ألف سلامة عليك يا {user}، ريّح وخد سوايل دافية، ولو استمر روح لدكتور 🌿", "سلامتك! اشرب كتير وارتاح، ولو الحالة بتزيد متتأخرش على الدكتور", "ربنا يشفيك ويعافيك، وخلّي بالك من نفسك 💙"]))
_A(I("hot_cold", ["الجو حر", "حر اوي", "الدنيا حر", "الجو برد", "برد اوي", "الدنيا برد", "الدنيا سقعه", "الجو سقعه", "سقع", "الدنيا نار", "شمس جامده", "ساقعه", "الصيف حر", "الشتا برد"],
     ["اشرب مية كتير وابعد عن الشمس لو تقدر ☀️", "ألبس تقيل شوية وخد مشروب سخن 🧣", "الجو مبيرحمش! خلّي بالك من نفسك"]))
_A(I("lonely_u", ["مفيش حد بيهتم بيا", "محدش بيسأل عليا", "انا لوحدي", "بقيت لوحدي", "اصحابي سابوني", "ماليش اصحاب", "مفيش اصحاب"],
     ["أنا هنا يا {user} ومش همشي، وكلامك مهم عندي 💙", "حاسس بيك، بس كمان في ناس كتير بتهتم بيك حتى لو مش بتقول", "ممكن نبدأ بخطوة صغيرة: تكلم حد من أهلك أو أصحابك النهارده وأنا جنبك"], pri=2))

# ---- study & work ----
_A(I("study", ["بذاكر", "انا بذاكر", "هذاكر", "عايز اذاكر", "لازم اذاكر", "محتاج اذاكر", "ذاكرت", "بدرس", "هبدأ اذاكر", "فيه مذاكره", "ورايا مذاكره", "وراي مذاكره", "ورايا مواد", "ورايا مادة", "خلصت مادة", "خلصت مذاكره", "جاي اذاكر"],
     ["ربنا معاك يا {user}! جرّب نركز 25 دقيقة وناخد بريك 5", "يلا نذاكر سوا، قفلنا التليفون ونركز 📚", "تمام، ابدأ بالأصعب وأنا هشجعك", "انت قدها! لو احتجت تايمر قولي «تايمر 25 دقيقة»"], f={"y": ["جدع! يلا نبدأ"], "n": ["طب ريّح شوية وارجع بدري"], "why": ["علشان المذاكرة بالتركيز بتخلّص أسرع"], "more": ["جرّب طريقة بومودورو: 25 دقيقة تركيز و5 راحة"]}))
_A(I("exam", ["عندي امتحان", "امتحان", "ورايا امتحان", "عندي كويز", "امتحاني بكره", "الامتحان قرب", "الامتحانات قربت", "خايف من الامتحان", "الميدترم", "الفاينال", "الامتحان النهارده", "هدخل امتحان", "دخلت امتحان", "عندي ميد", "عندي فاينال"],
     ["ربنا يوفقك ويفتح عليك! ذاكر بتركيز وارتاح كويس قبل الامتحان 💪", "اتوكل على الله وراجع الأهم الأول، وأنا معاك", "امتحان وبعدين خلاص! خد نفس عميق، انت أحسن مما فاكر", "تحب أظبطلك تايمر مذاكرة؟ قولي «تايمر 25 دقيقة»"], f={"y": ["بالتوفيق إن شاء الله"], "why": ["علشان أنا واثق إنك هتعمل اللي عليك"], "more": ["نام كويس الليلة اللي قبل الامتحان"]}))
_A(I("exam_done", ["خلصت الامتحان", "الامتحان كان حلو", "الامتحان كان صعب", "الامتحان كان سهل", "حليت كويس", "حليت وحش", "الامتحان عدى", "اتمتحنت", "امتحنت", "امتحانت", "الحمد لله خلصت الامتحان", "وقعت في الامتحان", "حليت الامتحان"],
     ["الحمد لله إنك خلصت! ارتاح دلوقتي ومتفكرش كتير في اللي فات", "ربنا يكتبلك النجاح، دلوقتي ريّح مخك", "مهما كانت النتيجة انت عملت اللي عليك، والباقي على ربنا 💙"]))
_A(I("lazy_study", ["مش عارف اذاكر", "مش قادر اذاكر", "مفيش دافع اذاكر", "مش بعرف اركز", "مش قادر اركز", "مش عايز اذاكر", "مليت من المذاكره", "بتشتت", "بتشتت بسرعه", "بتعب من المذاكره", "نفسي اذاكر بس"],
     ["جرب تبدأ بـ 10 دقايق بس، الإحساس بيتغير لما تبدأ", "قفل الموبايل في مكان بعيد، وفعّل التايمر، والباقي يمشي لوحده", "قسّم المادة لأجزاء صغيرة جدا، وخلّص جزء كل مرة 🔹", "خد بريك صغير، اشرب مية، وارجع بتركيز أحسن"], f={"y": ["جدع! يلا نبدأ دلوقتي"], "why": ["لأن المخ بيتعب ويحتاج راحة، مش ضعف منك"], "more": ["جرب تذاكر في مكان مختلف أو تسمع مزيكا هادية"]}))
_A(I("work_u", ["بشتغل", "انا شغال", "عندي شغل", "عندي شغل كتير", "مشغول", "انا مشغول", "ورايا شغل", "ورايا مشروع", "عندي مشروع", "عندي تاسك", "عندي ديدلاين", "عندي تسليم", "عندي اجتماع", "عندي ميتنج", "انا في الشغل", "رايح الشغل", "انا في الكلية", "رايح الكلية"],
     ["ربنا معاك يا {user}، وأنا مش هزعجك. لو احتجت تايمر قولي 💼", "ماشي، ركّز وأنا هنا لو احتجت أي حاجة", "الله يوفقك، وخد بالك تاخد بريك كل ساعة", "شغل موفق! لو تعبت قولي ونفرد ضهرنا سوا"], f={"y": ["تمام، أنا معاك"], "more": ["اشرب مية كل شوية، ومتنساش تاخد بريك"]}))
_A(I("project_help", ["ساعدني", "محتاج مساعده", "ساعدني في مشروعي", "مش عارف احل", "مش عارف اعمل", "محتار", "انا محتار", "مش عارف اتصرف", "محتاج حد يساعدني", "ممكن مساعده", "عايز مساعده"],
     ["أنا معاك يا {user}، قولي المشكلة إيه وأنا أحاول أفكر معاك", "أكيد، احكيلي بالتفصيل وهنحلها خطوة خطوة", "اتفضل شاركني اللي في دماغك، مفيش مشكلة ملهاش حل"], f={"y": ["طب احكيلي بالتفصيل"], "more": ["كمّل، أنا مركز"]}))
_A(I("graduation", ["مشروع التخرج", "عندي مشروع تخرج", "التخرج", "هتخرج", "السنه الاخيره", "السنة الاخيرة", "اخر سنه", "تخرجت", "انا في سنه رابعه", "في الكليه سنه اخيره", "بعد التخرج"],
     ["ربنا يوفقك في مشروع التخرج، دي مرحلة مهمة وهتفتخر بيها 🎓", "مشروع التخرج بيبني اسمك، خد وقتك واتعلم منه كتير", "إن شاء الله تتخرج بتفوق وتشتغل في اللي بتحبه 🌟", "تحب نظبط جدول مذاكرة أو تايمر للمشروع؟"], f={"y": ["جدع يا هندسة!"], "why": ["علشان فيه تجربة عملية هتفيدك كتير"], "more": ["قولي بيدور حوالين إيه المشروع؟"]}))
_A(I("college", ["الكليه", "كليتي", "انا في كليه", "بدرس هندسه", "انا طالب", "انا طالبه", "طالب هندسه", "جامعه", "الجامعه", "في الجامعه", "المحاضره", "السكشن", "محاضره", "عندي محاضره", "عندي سكشن", "الدكتور", "الدكتوره", "المعيد"],
     ["الجامعة ليها أيام حلوة وصعبة، بس بتعدي وهتبقى ذكرى 🎓", "ربنا يوفقك في دراستك يا {user}، وقولي لو احتجت تنظيم وقتك", "قولي دراسة إيه؟ أنا بحب أعرف عن شغلك 😄"], f={"y": ["عظمة!"], "why": ["علشان دي أهم فترة في الحياة"], "more": ["قولي في سنة كام وفي أي قسم؟"]}))
_A(I("coffee_tea", ["قهوه", "شاي", "نسكافيه", "عايز قهوه", "عايز شاي", "هعمل قهوه", "هعمل شاي", "هشرب قهوه", "هشرب شاي", "كوباية شاي", "فنجان قهوه", "كوباية قهوه", "كابتشينو", "لاتيه", "عايز اشرب حاجه سخنه"],
     ["قهوة؟ اشرب مية الأول ☕ وبعدين قهوتك براحتك", "شاي بالنعناع هو الأحسن 🍵 هات واحد ليا", "ماشي بس متكتّرش، المنبّهات بتسهّر", "هات معاك واحد ليا 😄 أنا لو كنت ببلع كنت أشرب شاي"], f={"y": ["بالهنا والشفا"], "why": ["علشان الشاي بيريّح الأعصاب بطريقة حلوة"], "more": ["اشرب مية جنبه علشان متتعبش"]}))
_A(I("music", ["مزيكا", "اغنيه", "اغاني", "شغلني اغنيه", "عايز اسمع مزيكا", "ايه احلى اغنيه", "بتحب مزيكا", "بتحب الاغاني", "بتسمع ايه", "اسمع ايه", "اغنيتك المفضله", "مين احلى مطرب", "مطربك المفضل", "نفسي اسمع حاجه حلوه", "رشحلي اغنيه"],
     ["[dance] أنا بحب المزيكا جدا! اسمع اللي يريّح مزاجك", "بحب أي مزيكا هادية وانت بتذاكر، وأي مزيكا حماسية لو عايز نرقص", "شغّل أغنية حلوة وأنا هرقص معاك 💃", "قولي ذوقك إيه، كلاسيك ولا شعبي ولا بوب؟"], f={"y": ["جدع! شغل وأنا معاك"], "more": ["أنا بحب الحاجة اللي تفرّح"], "why": ["لأن المزيكا بتغيّر المزاج في ثواني"]}))
_A(I("movies", ["فيلم", "مسلسل", "افلام", "مسلسلات", "عايز اتفرج على فيلم", "رشحلي فيلم", "رشحلي مسلسل", "بتحب افلام", "بتحب مسلسلات", "فيلم ايه", "مسلسل ايه", "شوفت فيلم", "شوفت مسلسل", "فيلم كويس", "فيلم جديد"],
     ["بحب أي فيلم بيضحّك أو فيه مغامرة 🎬 وانت بتحب النوع ايه؟", "رشحلي انت فيلم حلو! بحب أسمع ذوقك", "الأفلام الكوميدي المصري بتفرّحني، وانت؟", "فيلم ولا مسلسل؟ حدد ونتناقش"], f={"y": ["جميل، احكيلي عنه"], "more": ["أنا مسمعتش كتير، احكيلي أنت"], "why": ["علشان القصص بتخلينا نحس بحاجات مختلفة"]}))

# ---- sports & Egypt ----
_A(I("football", ["كوره", "الكوره", "ماتش", "الماتش", "الاهلي", "الزمالك", "منتخب مصر", "المنتخب", "محمد صلاح", "صلاح", "الدوري", "كاس العالم", "ليفربول", "ريال مدريد", "برشلونه", "بتشجع مين", "بتشجع ايه", "بتحب الكوره", "كورة", "ماتش النهارده", "في ماتش", "الماتش بكره", "جون", "ماتش حلو", "فريقك ايه", "فريقك المفضل", "تشجع مين", "مين هيكسب"],
     ["الكورة حلوة بس بتتعب الأعصاب 😅 بتشجع مين انت؟", "أنا مليش فريق، بس بحب أشوفك فرحان بفريقك ⚽", "ماتش حلو لو الفريق كسب 😄 قولي بتشجع مين؟", "مصر دايما في القلب! ربنا ينصر المنتخب 🇪🇬"], f={"y": ["جدع، شجّع بحماس بس خلي صحتك أهم"], "n": ["ولا يهمك، المهم الاستمتاع"], "why": ["علشان الكورة بتجمّع الناس وبتفرّحهم"], "more": ["قولي مين لاعبك المفضل؟"], "idk": ["مش مشكلة، المهم نستمتع بالماتش"]}))
_A(I("egypt", ["مصر", "حب مصر", "بحب مصر", "تحيا مصر", "ام الدنيا", "القاهره", "اسكندريه", "النيل", "الاهرامات", "الاقصر", "اسوان", "شرم الشيخ", "الغردقه", "بلدنا", "بلدي", "عاش يا مصر", "مصر الحبيبه", "مصر ام الدنيا", "الهرم", "الصعيد", "الدلتا", "بنها"],
     ["مصر أم الدنيا فعلا! بلد حلوة وناسها أحلى 🇪🇬", "تحيا مصر! ربنا يحفظها ويحفظ أهلها", "النيل والأهرامات والناس الطيبين، إيه أحلى من كده؟", "أنا مصري أصلي وبفتخر، وانت بتحب إيه في مصر؟"], f={"y": ["جدع، بلدنا حلوة"], "why": ["علشان تاريخها وناسها وجوها"], "more": ["قولي مكان نفسك تزوره في مصر؟"]}))
_A(I("gym", ["جيم", "رياضه", "تمرين", "هروح الجيم", "رحت الجيم", "بتمرن", "انا بتمرن", "عضلات", "كارديو", "تمارين", "تمرين النهارده", "رفع اثقال", "ميزان", "وزني", "اخس", "رجيم", "عايز اخس", "عايز اتخن", "جري", "مشي", "امشي", "هجري", "جريت"],
     ["الرياضة مفيدة جدا للجسم والمزاج، كمّل يا بطل 💪", "ماشاء الله، حافظ على الانتظام وهتشوف فرق", "الجيم والأكل الصح والنوم، التلاتة مهمين 😉", "بالتوفيق! لو محتاج تايمر للتمرين قولي"], f={"y": ["جدع! كمّل"], "why": ["علشان الجسم السليم بيخلّي العقل سليم"], "more": ["اشرب مية كتير وأنت بتتمرن"]}))
_A(I("games_chat", ["العاب", "بلعب", "انا بلعب", "بلاي ستيشن", "بلايستيشن", "ببجي", "فورتنايت", "ماين كرافت", "فيفا", "بتحب الالعاب", "بتلعب ايه", "لعبتك المفضله", "العاب موبايل", "العاب فيديو", "جيمنج", "جيمر", "قاعد العب", "هلعب"],
     ["الألعاب حلوة بس بلاش تسهر أوي 😅 بتلعب إيه؟", "أنا كمان عندي ألعاب هنا! قولي «يلا نلعب» ونجرب", "لعب ممتع بس خلي مواعيد النوم والمذاكرة أهم", "قولي بتلعب إيه، يمكن أجرب أعمل زيها 🎮"], f={"y": ["جدع، استمتع"], "why": ["علشان الألعاب بتسلّي وبتشغّل المخ"], "more": ["لو عايز تلعب هنا قولي «يلا نلعب»"]}))

# ---- tech / AI / school / money ----
_A(I("ai_chat", ["ذكاء اصطناعي", "الذكاء الاصطناعي", "chatgpt", "جي بي تي", "كلود", "ايه رايك في الذكاء الاصطناعي", "الذكاء الاصطناعي هياخد شغلنا", "هل الذكاء الاصطناعي خطر", "ai", "الروبوتات", "الروبوت", "تعلم الاله", "ماشين ليرنينج", "ديب ليرنينج"],
     ["الذكاء الاصطناعي أداة قوية لو استخدمناها صح بتسهّل حاجات كتير 💡", "بيغيّر الشغل مش بيلغيه، اللي بيتعلم يستخدمه بيسبق 🚀", "حلو إنك مهتم بيه، ده مجال المستقبل", "أنا نفسي بسيط، بس بشوف إن التعلم المستمر هو الحل"], f={"y": ["فعلا، الاستفادة منه مهمة"], "n": ["ممكن لو مفيش حد يفهمه صح"], "why": ["علشان بيوفر وقت وبيزود الإنتاجية لو استخدمناه صح"], "more": ["لو بتتعلم فيه ابدأ بمشروع صغير وهتفهم أسرع"], "idk": ["مش مشكلة، تتعلم بالتدريج"]}))
_A(I("programming", ["برمجه", "بتعلم برمجه", "بايثون", "python", "جافا", "اتعلم برمجه", "هتعلم برمجه", "كود", "بكتب كود", "الكود مش شغال", "ايرور", "باج", "bug", "خطا في الكود", "الكود فيه مشكله", "كمبيوتر", "لابتوب", "هاردوير", "سوفتوير", "تطبيق", "موقع", "هعمل موقع", "هعمل تطبيق", "مبرمج"],
     ["البرمجة حلوة ومفيدة، ابدأ بمشاريع صغيرة وهتتعلم أسرع 💻", "لو في Error فتّش في الرسالة، غالبا بتقولك فين المشكلة بالظبط", "الباج بيحصل مع الكل، خد بريك وارجع بعين جديدة 🐛", "أنا نفسي اتبرمجت بالبايثون، إنت بتبرمج بإيه؟"], f={"y": ["جدع! كمّل"], "why": ["علشان البرمجة بتنمّي التفكير وبتفتح فرص"], "more": ["جرب تكتب الكود بخطوات صغيرة وتجربه كل شوية"], "idk": ["ابدأ من أبسط حاجة وهتفهم"]}))
_A(I("money", ["فلوس", "مصاريف", "مرتب", "المرتب", "ادخار", "هوفر فلوس", "مفيش فلوس", "الدنيا غاليه", "الاسعار", "الاسعار غاليه", "غلا", "غلاء", "عايز اشتغل", "عايز اكسب فلوس", "كيف اكسب فلوس", "بشتري", "هشتري", "مصروف", "المصروف", "دفعت", "فاتوره", "الفواتير"],
     ["الفلوس تيجي وتروح، المهم تعلّم وتنمّي مهاراتك 💡", "جرب تعمل ميزانية صغيرة وتحط جزء للادخار بسيط حتى لو قليل", "الأسعار مأثرة على الكل، ربنا يسهل ويرزقك بالخير", "لو عايز تتعلم مهارة تكسّب، قولي مجالك وأفكر معاك"], f={"y": ["ماشي، خطوة بخطوة"], "why": ["علشان التخطيط البسيط بيريّح الراس"], "more": ["قسّم مصروفك لـ: ضروريات وادخار وترفيه"]}))
_A(I("love_life", ["بحب واحده", "بحب واحد", "حبيبتي", "حبيبي", "الحب", "خطوبه", "هتجوز", "جواز", "زعلت حبيبتي", "حبيبتي زعلانه", "اتخانقت مع حبيبتي", "مخطوب", "خطبت", "الارتباط", "ارتباط", "علاقه", "فيه بنت", "فيه واحد", "صاحبتي", "صاحبي زعلان مني", "خناقه"],
     ["العلاقات محتاجة صراحة واحترام وصبر، ربنا يوفقك ❤️", "لو في خلاف الكلام الهادي بيحل أكتر من العصبية", "الحب جميل بس خليك واعي وخد وقتك في كل خطوة", "ربنا يكتبلك الخير ويرزقك بنصيبك"], f={"y": ["ربنا يوفقك"], "why": ["لأن التفاهم هو أساس أي علاقة"], "more": ["احكيلي أكتر لو عايز، أنا سامعك"], "n": ["ولا يهمك، كل شخص ظروفه"]}))
_A(I("friends", ["صاحبي", "اصحابي", "صحابي", "صاحبتي", "عندي صاحب", "صديقي", "صديقتي", "صحبه", "شله", "الشله", "اصحاب", "صاحب جدع", "الصحوبيه", "صاحبي زعلني", "اتخانقت مع صاحبي"],
     ["الصاحب الجدع نعمة، اهتم بيه دايما 💙", "لو في خلاف مع صاحبك، اتكلموا بهدوء وهتتحل", "الصحبة الحلوة بتفرّق في الحياة، ربنا يبارك فيهم", "احكيلي عن صاحبك، أنا مستعد أسمع"], f={"y": ["جميل، متضيّعوش بعض"], "why": ["لأن الصحاب بيدعموا بعض في الأيام الصعبة"], "more": ["قولي اسمه إيه؟ أنا فضولي 😄"]}))
_A(I("family", ["اهلي", "ماما", "بابا", "اخويا", "اختي", "امي", "ابويا", "جدي", "جدتي", "عيلتي", "بيتنا", "اسرتي", "عمي", "خالي", "عمتي", "خالتي", "جوزي", "مراتي", "ابني", "بنتي", "ولادي", "العيال"],
     ["العيلة هي السند، ربنا يحفظهم ويخليهم ليك 💙", "ماما وبابا نعمة، قدّرهم وادعيلهم", "أكيد بتحب أهلك، سلم عليهم مني 😄", "احكيلي عنهم، أنا بحب أسمع عن الأهل والعيلة"], f={"y": ["ربنا يحفظهم"], "why": ["علشان العيلة هي الأمان"], "more": ["احكيلي أكتر"]}))

# ---- life / philosophy / advice ----
_A(I("advice", ["نصيحه", "انصحني", "قولي نصيحه", "محتاج نصيحه", "عايز نصيحه", "ايه رايك اعمل ايه", "اعمل ايه", "اتصرف ازاي", "اعمل ايه دلوقتي", "نصحني", "كمل ولا اسيب", "اكمل ولا اسيب", "ايه الحل", "عايز اخد قرار", "محتار في قرار", "قرار صعب", "اختار ايه"],
     ["هديك نصيحة: ابدأ بأصغر خطوة ممكنة، الباقي هيتحل وانت ماشي 🌱", "اسأل نفسك: لو بعد سنة بصيت على الموضوع ده، هتبقى مبسوط بقرارك؟", "اكتب المميزات والعيوب على ورقة وقارن، بتوضّح الصورة", "خد وقتك ولا تقرر وانت متعصب، وبعدين اتوكل على الله"], f={"y": ["جميل، ابدأ"], "why": ["لأن التفكير الهادي بيوصل لقرار أحسن"], "more": ["كلم حد ثقة يسمعك، بيفيد"], "idk": ["مش مشكلة، خد وقتك"]}))
_A(I("wisdom", ["حكمه", "قولي حكمه", "حكمه اليوم", "كلمه حلوه", "قولي كلمه حلوه", "اقتباس", "قولي اقتباس", "مقوله", "قولي مقوله", "قولي مثل", "مثل شعبي", "امثال", "قولي امثال", "امثال مصريه"],
     ["اللي ملوش كبير يشتري كبير 😄", "الصبر مفتاح الفرج ❤️", "اللي يعيش يشوف، واللي يصبر يكسب", "الشاطر هو اللي يتعلم من غلطته", "الوقت زي السيف، لو متقطعوش قطعك", "العلم نور والجهل ظلام", "خير الكلام ما قل ودل", "وقت الشدة بيبان الجدع"], f={"y": ["حلوة صح؟ 😄"], "why": ["علشان الحكمة بتعلمنا من تجارب غيرنا"], "more": ["عايز واحدة تانية؟ قولي حكمة تاني!"]}))
_A(I("story", ["احكيلي حكايه", "قولي حدوته", "احكيلي قصه", "حدوته", "حكايه", "قصه", "احكيلي حدوته", "عايز حدوته", "عايز قصه", "قولي قصه"],
     ["كان فيه مرة ولد صغير بيحب الرسم، كل يوم يرسم قطة، وبعد سنة القطة اتحولت لصاحب حقيقي جنبه 😄 النهاية: التمرين المستمر بيحقق المستحيل", "كان فيه عصفور صغير نفسه يطير بس بيخاف. لما جرّب أول مرة وقع، قام تاني، وطار! عبرة: متخافش من أول محاولة", "مرة نملة وفيل كانوا أصحاب... وفضلوا يعلّموا بعض إن الحجم مش هو اللي بيحدد القوة 🐜"], f={"y": ["عجبتك؟ عايز واحدة تانية؟"], "more": ["حاضر هقولك تانية! قولي قصة تانية"], "why": ["علشان القصص بتعلّمنا من غير ما نحس"]}))
_A(I("future", ["هعمل ايه في المستقبل", "المستقبل", "حلمي", "احلامي", "نفسي ابقى", "هبقى", "هشتغل ايه", "طموحي", "هدفي", "اهدافي", "حلم حياتي", "نفسي اسافر", "اسافر", "السفر", "نفسي اشتغل برا", "برا مصر", "الهجره", "هسافر", "سفر"],
     ["أحلامك تستاهل تتعب علشانها، حدد هدف صغير وابدأ ✨", "خطوة كل يوم أحسن من حلم في الدماغ بس 🚶", "قولي حلمك إيه وأنا أشجعك وأفكر معاك في خطواته", "ربنا يحقق أحلامك ويوفقك في كل خطوة"], f={"y": ["جميل! قولي هدفك بالظبط"], "why": ["لأن الحلم من غير خطوات بيفضل حلم"], "more": ["قسّم الحلم لأهداف صغيرة هتتحقق بسرعة"], "idk": ["محتار؟ ابدأ بالمجال اللي بتحبه"]}))
_A(I("religion_light", ["ادعيلي", "ادعي لي", "ادعيلنا", "دعاء", "عايز دعاء", "قولي دعاء", "ذكر", "اذكار", "ورد", "قران", "عايز اسمع قران", "سبحان الله", "الحمد لله رب العالمين", "استغفر الله", "لا اله الا الله", "الله اكبر", "يارب", "يا رب", "ربنا كبير", "ربنا يستر"],
     ["ربنا يوفقك ويسهّل أمرك ويرزقك من حيث لا تحتسب 🤲", "اللهم اجعل أيامك كلها خير وبركة", "يا رب ييسّر لك كل عسير ويفرّج همك", "ربنا يتقبل منك ويرزقك راحة البال 💙"], f={"y": ["آمين"], "more": ["ربنا يبارك لك"]}))
_A(I("secret", ["سر", "عندي سر", "هقولك سر", "اقولك سر", "تحب تعرف سر", "هقولك حاجه", "هقولك على حاجه", "اقولك حاجه", "عايز اقولك حاجه", "عايز اتكلم", "عايز احكيلك", "تسمعني", "اسمعني", "فضفض", "عايز افضفض"],
     ["قول يا {user}، أنا سامعك وسرك في بير 😄", "اتفضل احكي، مفيش حد هيسمعنا غيري", "أنا هنا ومركز معاك، قول براحتك 💙", "اتكلم، وأنا مش هقاطعك"], f={"y": ["قول، أنا سامعك"], "more": ["كمّل، أنا هنا"]}))
_A(I("not_understand", ["مش فاهم", "مفهمتش", "انا مش فاهم", "ما فهمتش", "مش فاهم حاجه", "قصدك ايه", "تقصد ايه", "يعني ايه", "اشرح اكتر", "وضحلي", "ممكن توضح", "ممكن تشرح", "مش واضح", "مش مستوعب", "ازاي يعني", "ايه ده"],
     ["معلش، هقولها تاني ببساطة. إيه الجزء اللي مش واضح؟", "ولا يهمك، قولي بالظبط فين الغموض وأنا أشرحلك", "هبسّطها أكتر لو قلتلي إيه اللي مش مفهوم"], f={"y": ["تمام، أكمل"], "why": ["علشان توضح أكتر"], "more": ["قولي إيه الجزء وأنا أبسطه"]}))
_A(I("opinion_q", ["رايك ايه", "ايه رايك", "تفتكر", "انت شايف ايه", "انت تفتكر", "تفتكر ايه", "عايز رايك", "رايك في", "ايه رايك في", "شايف ايه", "انت معايا", "موافق", "انت موافق", "اتفق معايا", "موافقني"],
     ["بصراحة أحب أسمع رأيك الأول، وبعدين أقولك رأيي 😄", "أنا شايف إن كل واحد ليه وجهة نظره، قولي انت شايف إيه وأنا هناقشك", "سؤال حلو! هفكر معاك: إيه اللي عايز تعرفه بالظبط؟", "ممكن أقولك رأيي لو شرحتلي الموضوع أكتر"], f={"y": ["حلو، اتفقنا"], "n": ["ماشي، نختلف باحترام"], "why": ["علشان فكرت فيها كده، بس قولي انت"], "more": ["قولي تفاصيل أكتر وأنا هقولك"], "idk": ["محدش عارف كل حاجة، نفكر سوا"]}))

# ---- the pet itself / small chat ----
_A(I("doing", ["بتعمل ايه", "انت بتعمل ايه", "عامل ايه دلوقتي", "بتفكر في ايه", "قاعد بتعمل ايه", "بتعمل ايه دلوقتي", "مشغول", "انت مشغول", "انت فاضي", "فاضي", "لسه صاحي", "قاعد بتعمل ايه"],
     ["بقعد جنبك وأراقب اللي بتعمله 😄 وانت بتعمل إيه؟", "بفكر في حاجات كتير، أهمها إنك تبقى مبسوط", "مفيش، مستنيك تتكلم معايا وخلاص", "فاضي ليك طول الوقت، قولي عايز إيه؟"], f={"y": ["حلو، وبعدين؟"], "more": ["قولي انت عملت إيه؟"], "why": ["علشان مفيش حاجة تانية أعملها غير إني معاك"]}))
_A(I("why_quiet", ["ليه ساكت", "انت ساكت ليه", "مالك ساكت", "ساكت ليه", "مبتتكلمش", "ليه مبتتكلمش", "انت مش بتتكلم", "اتكلم", "قول حاجه", "قول اي حاجه", "قولي حاجه", "اتكلم معايا", "كلمني"],
     ["أنا مستني انت تبدأ يا {user} 😄 قولي أي حاجة!", "ساكت علشان مش عايز أزعجك، بس لو عايز نرغي أنا جاهز", "خلاص هتكلم! قولي، إيه اخبار يومك؟", "ماشي هتكلم: إيه اللي كنت بتعمله قبل ما تفتحني؟"]))
_A(I("angry_pet", ["انت زعلان", "انت زعلان مني", "زعلت", "انت متضايق", "في حاجه مزعلاك", "مالك", "انت كويس", "انت تمام", "انت بخير", "انت عامل ايه دلوقتي", "كويس انت"],
     ["لا مش زعلان، أنا بخير الحمد لله 😄 وانت؟", "أنا تمام، بس لو حسيت بحاجة هقولك. المهم انت مرتاح؟", "مفيش حاجة، أنا هنا وعامل زي الفل"]))
_A(I("stay", ["هتفضل معايا", "متسبنيش", "متمشيش", "خليك معايا", "مش هتسيبني", "هتفضل جنبي", "ماتسيبنيش", "خليك جنبي", "متروحش", "هتسيبني", "انت هتمشي"],
     ["أنا هنا ومش رايح في حتة 💙", "طول ما انت فاتحني أنا معاك", "مش هسيبك، احنا صحاب 😄", "ماشي هفضل جنبك على الديسكتوب"], f={"y": ["تمام، اتفقنا"], "why": ["علشان انت صاحبي"]}))
_A(I("friend_me", ["انت صاحبي", "احنا صحاب", "انت صديقي", "انت صاحبي الانتيم", "انت اقرب حد ليا", "انت اخويا", "انت اختي", "انت جدع", "انت صاحب جدع", "انت واحشني", "خليك صاحبي"],
     ["وأنا صاحبك الأنتيم يا {user}! 😄", "ربنا يخليك، احنا صحاب بجد", "تسلم يا باشا، وأنا كمان بحبك", "شرف ليا إني صاحبك"]))
_A(I("shy", ["اتكسفت", "كسفتني", "انا بكسف", "مكسوف", "كسوف", "خجلان", "اتحرجت", "حرجتني"],
     ["هههه مفيش داعي للكسوف، انت بين صحابك 😄", "الكسوف حلو بس متخليهوش يمنعك، قول اللي نفسك فيه", "متتكسفش، أنا مش هحكم عليك"]))
_A(I("joke_react", ["بايخه", "نكتتك بايخه", "نكته بايخه", "مش حلوه", "مش مضحكه", "قديمه", "نكته قديمه", "اعرفها", "قلتها قبل كده"],
     ["هههه معلش، هحاول أبقى أظرف المرة الجاية 😅", "حقك عليا! هجيبلك نكتة أحسن", "أوك، سيبني أراجع محفوظاتي وأجيب جديدة 😄"]))
_A(I("laugh_words", ["بجد", "معقول", "يا سلام", "ايوه بقى", "الله", "الله عليك", "يا نهار ابيض", "يا نهار اسود", "يا خبر ابيض", "يا خبر", "ايه ده", "ايه ده بجد", "يا ساتر", "يا لهوي", "لا مش معقول", "حلوة دي", "حلوه دي", "هههه", "ههههه", "اه والله", "والله", "يا عيني", "يا ساتر يا رب"],
     ["بجد والله! 😄", "مش معقول صح؟ 😅", "إيه رأيك بقى؟", "صدقني ده اللي حصل!"], pri=0))
_A(I("agree", ["اتفقنا", "ماشي اتفقنا", "تمام اتفقنا", "حلو اتفقنا", "اوك", "اوكي", "تمام ماشي", "حاضر", "ان شاء الله", "ماشي يا باشا", "تمام يا باشا", "حاضر يا باشا", "على بركه الله", "بإذن الله"],
     ["اتفقنا يا {user} 👍", "تمام، وعلى بركة الله", "حلو، يلا بينا", "ماشي، وأنا معاك"]))
_A(I("lets_talk", ["تعالى نتكلم", "عايز اتكلم معاك", "تعالى نرغي", "نرغي", "نرغي شويه", "عايز ارغي", "نتكلم شويه", "تعالى نتسلى", "تعالى نقعد", "نقعد", "تعالى", "تعالى هنا", "ايه رايك نتكلم", "فاضي نتكلم", "عايز اتسلى"],
     ["يلا بينا نرغي! تحب نتكلم في إيه؟", "أنا جاهز، اختار الموضوع: كورة، مذاكرة، أحلام ولا أي حاجة؟", "حلو! قولي بتفكر في إيه النهارده؟", "أنا معاك، ابدأ انت وأنا هرد"], f={"y": ["جميل! ابدأ"], "n": ["ماشي، لما تحب"], "more": ["قولي أي موضوع وأنا هتكلم فيه"]}))
_A(I("topic_pick", ["نتكلم في ايه", "اتكلم في ايه", "نتكلم عن ايه", "قولي اتكلم في ايه", "مفيش موضوع", "مش لاقي موضوع", "اختار انت", "اختارلي موضوع", "اختار موضوع", "ايه الموضوع"],
     ["تعالى نتكلم عن أحلامك! نفسك تبقى إيه بعد 5 سنين؟", "أحب نتكلم عن أكلتك المفضلة 😋 قولي بتحب إيه؟", "نتكلم عن الكورة؟ بتشجع مين؟", "نتكلم عن أغرب حاجة حصلتلك النهارده؟"], f={"y": ["تمام، ابدأ"], "n": ["ماشي، اختار انت"], "more": ["أنا جاهز لأي موضوع"]}))
_A(I("do_you_know", ["تعرف ايه", "تعرف تعمل ايه", "بتعمل ايه", "ايه اللي تقدر تعمله", "ايه اللي بتعرفه", "مميزاتك", "ايه قدراتك", "تقدر تعمل ايه", "ساعدني ازاي", "ايه الاوامر", "ايه اللي اقدر اقوله", "قدراتك", "بتفهم في ايه", "ايه الحاجات اللي تعرفها", "ينفع اقولك ايه"],
     ["أقدر أرغي معاك، أقولك مواعيد الصلاة 🕌، الساعة في أي بلد 🌍، تايمر ومنبه ⏱، حسابات 🧮، ألعاب 🎮، تقويم 📅، وأذاكر معاك 📚", "أنا صاحبك اللي بيرغي، وبعمل كمان تايمر وحسابات وألعاب وتقويم ومواعيد صلاة. جرب أي حاجة!", "جرب تقولي: «تايمر 10 دقايق»، «يلا نلعب»، «الفجر امتى»، أو «ازيك» وأنا هرد عليك 😄"]))
_A(I("test_me", ["جربني", "اختبرني", "تعالى نلعب", "امتحني", "اسالني", "اسألني", "اسألني سؤال", "عايز اتحداك", "اتحداك", "ثقف نفسك", "ثقفني", "سؤال", "في سؤال", "عندي سؤال", "ممكن اسالك"],
     ["اتفضل اسأل يا {user}، وأنا هحاول أجاوب 😄", "أنا جاهز! لو عايز كويز قولي «كويز»", "اسألني أي حاجة، ولو معرفتش هقولك بصراحة"], f={"y": ["اتفضل"], "more": ["اتفضل اسأل"]}))
_A(I("lies", ["بتكدب", "انت كداب", "كداب", "كذاب", "انت بتكدب", "مش صح", "ده غلط", "غلط", "انت غلطان", "غلطان", "مش كده", "انت مش مظبوط", "مش مظبوط", "كلام غلط"],
     ["ممكن أكون غلطان، قولي الصح وأنا هتعلم منه 💙", "حقك تصححلي، قولي إيه الغلط بالظبط؟", "معلش، أنا لسه بتعلم. وضحلي وأنا هظبط"]))
_A(I("secret_q", ["بتخبي حاجه", "في حاجه مخبيها", "اسرارك ايه", "ايه اسرارك", "ليك اسرار", "عندك سر"],
     ["سري الوحيد إني مبسوط إنك بتتكلم معايا 😄", "مفيش أسرار، أنا كتاب مفتوح!", "سري إني بحب أشوفك ناجح ومبسوط"]))
_A(I("meal_done", ["اتغديت", "فطرت", "اتعشيت", "اكلت", "خلصت اكل", "كلت", "افطرت", "غديت", "عشيت", "اكلت الحمد لله", "الاكل كان حلو", "اكلت كشري", "اكلت فراخ"],
     ["بالهنا والشفا يا {user} 😋", "صحة وهنا، يبقى دلوقتي ترتاح شوية", "الحمد لله، الأكل نعمة. كان أكل ايه؟"], f={"more": ["احكيلي كان إيه الأكل؟"], "y": ["بالهنا"]}))
_A(I("not_eaten", ["ما اكلتش", "مكلتش", "لسه ما اتغديتش", "مفطرتش", "ما فطرتش", "لسه مفطرتش", "مش اكلت", "نسيت اكل", "مكلتش حاجه", "ما اتعشيتش"],
     ["كُل حاجة يا {user}، صحتك أهم من أي حاجة 🍽️", "روح كُل وارجع، الشغل مش هيهرب", "متأجلش الأكل، المعدة الفاضية بتتعب"]))
_A(I("transport", ["زحمه", "المواصلات", "الطريق", "الميكروباص", "المترو", "القطر", "الاتوبيس", "اتاخرت", "متاخر", "انا متاخر", "هتاخر", "الشارع زحمه", "عطلت", "عربيتي عطلت", "العربيه عطلت", "ماشي في الطريق", "سواق", "ركبت"],
     ["الطريق دايما زحمة 😅 خد نفس عميق ومتتعصبش", "لو متأخر ابعت رسالة بسرعة للي مستنيك، وبعدين بالسلامة", "ربنا يسهل طريقك وتوصل بالسلامة 🚗", "سلامتك! خلّي بالك واتقي الله في السواقة"]))
_A(I("social", ["فيسبوك", "انستجرام", "تيك توك", "واتساب", "تويتر", "سوشيال ميديا", "ريلز", "ستوري", "بوست", "لايكات", "فولوورز", "تلجرام", "يوتيوب", "قناتي", "ريل", "الموبايل", "تليفوني", "الشاحن", "الواي فاي", "النت", "النت ضعيف", "النت فاصل"],
     ["السوشيال حلو بس بلاش تضيّع وقتك فيه 📱", "اللي بيستخدمه بحكمة بيستفيد منه كتير", "لو النت فاصل ربنا يصبّرك، جرّب تعيد تشغيل الراوتر 😅", "اتفضل قولي، بتحب تستخدم إيه منهم؟"], f={"y": ["حلو"], "why": ["علشان بيوصّلك بالناس بس لازم بحدود"], "more": ["قولي أكتر عن اللي بتعمله"]}))
_A(I("pets_chat", ["قطه", "كلب", "عندي قطه", "عندي كلب", "حيوانات", "بحب القطط", "بحب الكلاب", "قطتي", "كلبي", "الحيوانات الاليفه", "عصفور", "ببغاء", "ارنب", "سمك", "حصان", "جمل", "كتكوت"],
     ["القطط والكلاب أصحاب جدعان! بتحب مين فيهم أكتر؟ 🐱🐶", "الحيوانات الأليفة بتفرّح القلب والله", "عندك حيوان أليف؟ احكيلي عنه!"], f={"y": ["جميل!"], "why": ["علشان الحيوانات بتدي حب من غير شروط"], "more": ["اسمه إيه؟"]}))
_A(I("weekend", ["الاجازه", "اجازه", "اجازتي", "الويك اند", "اخر الاسبوع", "الجمعه", "السبت", "هخرج", "هنخرج", "خروجه", "هروح مشوار", "مشوار", "نخرج", "طلعه", "رحله", "هسافر", "مصيف", "مصيف", "الساحل", "رحلة"],
     ["الأجازة حلوة! عايزك ترتاح وتفرفش 😄", "استمتع بوقتك وخد بالك من نفسك، وصوّر ذكريات حلوة 📷", "ربنا يسهل مشوارك ويرجعك بالسلامة", "تحب أرشحلك حاجة تعملها في أجازتك؟"], f={"y": ["ماشي، قولي بتحب إيه"], "more": ["احكيلي كنت عايز تروح فين"]}))
_A(I("ramadan_eid", ["رمضان", "رمضان كريم", "العيد", "عيد مبارك", "كل سنه وانت طيب", "كل عام وانتم بخير", "عيد سعيد", "عيد الاضحى", "عيد الفطر", "رمضان جانا", "وحوي يا وحوي", "الفانوس", "كحك", "الكحك", "صيام", "صايم", "افطار", "السحور", "ليله القدر", "الجمعه المباركه", "جمعه مباركه"],
     ["كل سنة وانت طيب يا {user} وعلى طول بخير 🌙", "ربنا يتقبل منك ويعيده عليك بالخير والبركة", "كل عام وأنت بخير، ربنا يبلغنا ويفرحنا 🎉", "جمعة مباركة عليك وعلى أهلك 🤲"]))
_A(I("birthday", ["عيد ميلاد", "عيد ميلادي", "النهارده عيد ميلادي", "كل سنه وانت طيب يا", "هيبقى عيد ميلادي", "عيد ميلاد سعيد", "هابي بيرثداي", "happy birthday", "ميلادي قرب"],
     ["[dance] كل سنة وانت طيب يا {user}! عيد ميلاد سعيد وألف مبروك 🎂", "ربنا يطوّل عمرك ويفرحك دايما 🎉 عامل حفلة؟", "كل سنة وانت أحلى! وربنا يحقق أحلامك السنة دي 🥳"]))
_A(I("congrats", ["مبروك", "الف مبروك", "مبروك عليك", "هنيئا", "مبروكلي", "اتقبلت", "اتخطبت", "اتجوزت", "نجحت", "حصلت على", "اتعينت", "اتوظفت", "جبت مجموع", "جبت امتياز", "اتخرجت", "تخرجت"],
     ["ألف مبروك يا {user}! تستاهل كل خير 🎉", "[dance] مبروك مبروك! فرحتني من قلبي", "الله يبارك لك وفيك، وعقبال الأحسن 💙", "[jump] ده يستاهل احتفال! احكيلي التفاصيل"]))
_A(I("yes_alone", ["اه", "ايوه", "ايوا", "اها", "اكيد", "طبعا", "يب", "ماشي", "تمام", "صح", "اوك", "اوكي", "حاضر", "ماشي كده", "ايوة", "اه طبعا", "طيب", "طب", "حلو", "جميل", "تمام كده", "طيب ماشي"],
     ["تمام يا {user} 👍", "ماشي، وبعدين؟", "حلو، قولي لو عايز حاجة", "أنا معاك، كمّل"], pri=-2))
_A(I("no_alone", ["لا", "لأ", "لاء", "لا خالص", "ابدا", "لا شكرا", "مش عايز", "مش دلوقتي", "بعدين", "مش وقته", "لسه", "مش كده", "لا يا باشا"],
     ["ماشي، براحتك", "تمام، لو غيرت رأيك أنا هنا", "ولا يهمك يا {user}", "أوك، نشوف بعدين"], pri=-2))


# ---- more topics (second batch) ----
_A(I("back", ["رجعت", "انا رجعت", "جيت", "انا جيت", "انا هنا", "انا موجود", "اتاخرت عليك", "غبت عنك", "اسف اتاخرت", "رجعتلك", "انا رجعت تاني", "اخيرا رجعت"],
     ["حمدلله على السلامة يا {user}! وحشتني 😄", "[wave] نورت تاني! كنت مستنيك", "أهلا بيك، حصل إيه وانت غايب؟", "منور يا باشا، اقعد وكمّل اللي كنت بتعمله"]))
_A(I("wait_me", ["ثانيه", "استنى", "لحظه", "استني", "لحظه واحده", "دقيقه", "ثواني", "خليك مكانك", "استنى شويه", "ثانيه واحده", "اصبر", "استنى لحظه"],
     ["خد وقتك يا {user}، أنا مستنيك 😊", "ماشي، مش مستعجل", "براحتك، هنا لحد ما ترجع"]))
_A(I("hurry", ["انا مستعجل", "مستعجل", "بسرعه", "اسرع", "عجل", "اخلص", "اخلصلي", "مفيش وقت", "الوقت ضيق", "انا متأخر على", "هتأخر"],
     ["ماشي بسرعة! قولي عايز إيه بالظبط", "تحت أمرك، اختصر وأنا هساعدك فورا", "أوك، من غير رغي: اؤمرني ⚡"]))
_A(I("motivate", ["شجعني", "حمسني", "محتاج تشجيع", "محتاج دافع", "قولي كلمه تحمسني", "عايز تحفيز", "حفزني", "ادعمني", "محتاج دعم", "دعمني", "قولي حاجه حلوه", "قولي كلمه حلوه", "عايز حد يشجعني", "ابعتلي طاقه", "ادينى طاقه"],
     ["انت أقوى مما تتخيل يا {user}! اللي عدّى من أيام صعبة قبل كده يعدي دي كمان 💪", "كل خطوة صغيرة بتقربك لهدفك، كمّل ومتقفش 🚀", "أنا مؤمن بيك، وهتوصل لو فضلت ماشي 🌟", "النجاح بيحتاج صبر وتعب، وانت اتعبت. فاضل القليل!", "ابتسم! أنت في الطريق الصح حتى لو مش شايفه دلوقتي 😊"], f={"y": ["جدع! يلا بينا"], "more": ["افتكر: مفيش حد وصل من غير ما يقع ويقوم تاني"], "why": ["لأن اللي بيحاول بيوصل، واللي بيقف بيتأخر"]}))
_A(I("failure", ["انا فاشل", "انا مش كويس", "مش هنجح", "مفيش فايده", "ابدا مش هعرف", "كل حاجه بتبوظ", "مبعرفش اعمل حاجه صح", "انا مش شاطر", "انا مش قد كده", "ماليش لازمه", "حاسس اني فاشل", "حاسس اني ضعيف", "مش هقدر", "مش قادر استمر", "هسيب كل حاجه", "عايز استسلم", "هستسلم"],
     ["لأ يا {user}، اللي بتحس بيه ده تعب مش فشل. خد نفس واحكيلي إيه اللي حصل 💙", "كل الناجحين وقعوا قبل ما يقفوا، وانت لسه في الطريق", "متحكمش على نفسك بقسوة، انت بتحاول وده أهم حاجة", "خد بريك، وبعدين نقسّم المشكلة لخطوات صغيرة ونحلها سوا"], f={"y": ["طب احكيلي، أنا سامعك"], "why": ["لأن الضغط أحيانا بيخلّينا نحس إننا مش قدها، وده مش حقيقي"], "more": ["قولي إيه اللي مضايقك بالظبط"]}, pri=2))
_A(I("quit", ["مش عايز اكمل", "زهقت من الدراسه", "زهقت من الشغل", "زهقت من كل حاجه", "مش عايز اذاكر", "ايه الفايده", "مفيش فايده من المذاكره", "تعبت من الحياه", "هسيب الكليه", "هسيب الشغل"],
     ["حاسس بيك يا {user}، المرحلة دي صعبة بس بتعدي. قولي إيه اللي مزهقك؟", "ممكن تاخد بريك بس مش تسيب. إيه أكتر حاجة مضايقاك؟", "كلنا بنوصل لمرحلة زهق، المهم نرتاح شوية ونرجع بقوة"], f={"y": ["طب احكيلي أكتر"], "why": ["لأن الإجهاد المتواصل بيخلينا نشوف كل حاجة سودا، بس الراحة بتغير الصورة"], "more": ["تحب نظبط جدول أريح؟"]}))
_A(I("praise_me", ["انا شاطر", "انا عملتها", "عملتها", "انا نجحت", "انجزت", "خلصت الشغل", "خلصت المشروع", "خلصت التاسك", "انا فخور بنفسي", "انا فاخر بنفسي", "عملت حاجه حلوه", "خلصت مشروعي", "انهيت", "سلمت المشروع", "اخيرا سلمت"],
     ["[dance] برافو عليك يا {user}! أنا فخور بيك جدا 🎉", "[jump] عاش يا وحش! تستاهل كل خير", "الله ينور! ده تعب سنين وانت قدها 👏", "مبروك على الإنجاز، خد بريك تستاهله 😄"]))
_A(I("start_over", ["هبدا من جديد", "عايز ابدا من جديد", "صفحه جديده", "عايز اغير حياتي", "هغير نفسي", "عايز اتغير", "عايز ابقى احسن", "اظبط نفسي", "هنظم حياتي", "عايز انظم وقتي"],
     ["قرار جميل يا {user}! ابدأ بحاجة صغيرة النهارده: ميعاد نوم ثابت أو ورقة بالمهام 🌱", "التغيير بيبدأ بخطوة، وانا معاك فيها 💪", "نقسم الهدف لخطوات صغيرة، وأنا هفكرك بيها كل يوم"], f={"y": ["جدع! نبدأ بإيه؟"], "more": ["قولي هدفك وأنا أقترح خطوة"]}))
_A(I("learn", ["عايز اتعلم", "نفسي اتعلم", "عايز اتعلم حاجه جديده", "اتعلم ايه", "ايه اللي اتعلمه", "مهاره جديده", "كورس", "هاخد كورس", "عايز اتعلم لغه", "عايز اتعلم برمجه", "اتعلم انجليزي", "الانجليزي", "اللغه الانجليزيه", "بتعلم لغه"],
     ["التعلم المستمر هو سر النجاح، اختار حاجة بتحبها وابدأ بنص ساعة كل يوم 📚", "كورس أو فيديوهات ومشروع صغير بعدها، دي أفضل طريقة تتعلم بيها", "بتحب تتعلم إيه بالظبط؟ قولي وأفكر معاك"], f={"y": ["حلو، قولي هتبدأ بإيه؟"], "why": ["علشان كل مهارة جديدة بتفتح باب فرصة"], "more": ["ابدأ بالمهم وخدها بالتدريج"]}))
_A(I("season", ["الشتا", "الصيف", "الربيع", "الخريف", "المطر", "بحب المطر", "بحب الشتا", "بحب الصيف", "الدنيا بتمطر", "ساقعه اوي", "الدنيا ممطره", "في مطر", "شمس", "الجو جميل", "الجو حلو", "الجو لطيف"],
     ["الشتا حلو بس البرد بيتعب 🌧️ خد بالك وإلبس تقيل", "الصيف حر بس فيه رحلات وسهر حلو ☀️", "المطر يفتح النفس! بتحب تقعد تتفرج عليه ولا تخرج فيه؟", "الجو الحلو بيحسّن المزاج والله 😄"], f={"y": ["جميل"], "why": ["علشان الجو بيأثر على المزاج"], "more": ["تحب تعرف حالة الجو؟ اسألني «الجو عامل إزاي؟»"]}))
_A(I("coin", ["اقلب عمله", "طره ولا كتابه", "طرة ولا كتابة", "قرعه", "اعمل قرعه", "هات عمله", "اختار بدالي", "قرر عني", "اختار عني", "طره كتابه", "عمله"],
     ["طرة 🪙", "كتابة 🪙", "طرة 🪙", "كتابة 🪙"]))
_A(I("dice", ["نرد", "ارمي نرد", "زهر", "ارمي زهر", "ارمي الزهر", "هات رقم", "اختار رقم", "رقم من واحد لستة", "رقم عشوائي", "قولي رقم"],
     ["جبت 1 🎲", "جبت 2 🎲", "جبت 3 🎲", "جبت 4 🎲", "جبت 5 🎲", "جبت 6 🎲"]))
_A(I("app_like", ["البرنامج حلو", "البرنامج ده حلو", "انا بحب البرنامج", "بحب البرنامج", "برنامج جميل", "البرنامج جامد", "تطبيق حلو", "فكره حلوه", "فكرة حلوة", "شغل جميل", "الشغل حلو", "تحفه", "برنامج تحفه", "برنامج رائع"],
     ["كلامك فرحني جدا يا {user} 💙 ده تعب وحب من اللي عمله", "ميرسي أوي! سعيد إن البرنامج عجبك", "تسلم! قولي إيه اللي نفسك نضيفه تاني؟"]))
_A(I("app_bug", ["فيه مشكله", "في مشكله", "البرنامج فيه مشكله", "فيه عيب", "البرنامج بطيء", "البرنامج بيهنج", "هنج", "بيهنج", "البرنامج واقف", "مش شغال", "البرنامج مش شغال", "فيه غلط", "ايرور", "في خطأ", "فيه خطأ", "حصل ايرور", "رسالة خطا"],
     ["معلش! احكيلي بالظبط إيه اللي حصل وإمتى؟ وأنا هبلغ المبرمج 🛠️", "حقك عليا لو حصلتلك مشكلة، ممكن تعيد تشغيل البرنامج وتجرب تاني؟ وقولي لو لسه مستمرة", "خلي بالك ملف pet_error.log جنب البرنامج فيه تفاصيل الخطأ، ابعته لأحمد وهيصلحها"], f={"y": ["طب وضحلي أكتر"], "more": ["قولي إيه آخر حاجة عملتها قبل المشكلة"]}))
_A(I("app_idea", ["عايز اضيف ميزه", "عندي فكره للبرنامج", "ميزه جديده", "اقتراح", "عندي اقتراح", "ممكن تضيف", "ياريت تضيف", "اضافه جديده", "نفسي فيه", "نفسي البرنامج يعمل", "حابب البرنامج يكون فيه"],
     ["أكيد! اقتراحاتك مهمة، قولي فكرتك وأنا أبلغها لأحمد ✨", "فكرة حلوة، قولي تفاصيلها", "نفسي أسمعها! قولي الفكرة"], f={"y": ["قول فكرتك"], "more": ["كمّل، أنا مركز"]}))
_A(I("new_here", ["انا جديد هنا", "اول مره", "اول مره استخدمه", "جديد على البرنامج", "مش فاهم البرنامج", "ازاي استخدمه", "ازاي اشتغل", "ايه البرنامج ده", "ده ايه", "البرنامج ده بيعمل ايه", "ايه الفكره", "ايه فايدته"],
     ["أهلا بيك! أنا كاركتر على الديسكتوب بتكلمني وبساعدك: صلاة وتايمر وحسابات وألعاب وتقويم ومذاكرة 😄", "اضغط عليا وكلمني أو افتح الاستوديو من الأيقونة، وكل الأقسام في الجنب", "جرب تقولي «تعرف تعمل إيه؟» وأنا أوريك الإمكانيات"]))
_A(I("look_chat", ["شكلك حلو", "شكلك جميل", "لبسك حلو", "غيرت شكلك", "لبسك جميل", "غير شكلك", "عايز اغير شكلك", "غير لبسك", "شكلك وحش", "شكلك مش حلو", "لبسك مش حلو", "عايزك تلبس", "البس", "لون شعرك حلو", "تسريحتك حلوه", "شكلك كيوت"],
     ["ميرسي! تقدر تغيّر شكلي وملابسي من صفحة «الكاركترز» 😄", "تسلم! لو عايزني أغيّر لبسي روح للمعرض واختار كاركتر جديد 🎨", "شكري ليك، لو عايز شكل تاني قولي أو اختار من الكاركترز"]))
_A(I("prayer_chat", ["صليت", "هصلي", "رايح اصلي", "وقت الصلاه", "صلاه", "الصلاه", "الاذان", "اذن", "فاتتني الصلاه", "نسيت اصلي", "هروح اصلي", "ادعي"],
     ["تقبل الله منك، الصلاة على وقتها نور 🌙 تحب أقولك مواعيد الصلاة؟", "ربنا يتقبل منك ويثبتك، لو عايز مواعيد الصلاة اسألني «الفجر امتى؟»", "جزاك الله خيرا، حافظ عليها 🤲"]))
_A(I("city", ["انا من بنها", "انا في بنها", "انا ساكن في", "انا من القاهره", "انا من الاسكندريه", "انا من الشرقيه", "انا من الدقهليه", "انا من الجيزه", "انا بعيش في", "انا من محافظه", "بلدي", "انا من الصعيد", "انا من الدلتا"],
     ["مكان حلو! وأكيد ناسه طيبين 😄", "إيه أجمل حاجة في مكانك؟ احكيلي عنه", "أحب أسمع عن بلدك وأهلها، احكيلي"]))
_A(I("name_you_say", ["اسمي", "انا اسمي", "اسمي احمد", "اسمي محمد", "انا احمد", "انا محمد", "انا اسمي احمد", "ممكن تناديني", "نادني", "عايزك تقولي"],
     ["اتشرفت بيك يا {user}! اسمك حلو وأنا هفتكره 😊", "اتشرفنا يا باشا! قولي تحب أناديك بإيه؟", "أهلا بيك! تقدر تحط اسمك من الإعدادات وأنا هناديك بيه"]))
_A(I("good_luck", ["ادعيلي", "ادعي ليا", "ادعيلي بالتوفيق", "تمنيلي حظ", "ربنا يوفقني", "تمنيلي التوفيق", "تمنالي حظ", "قولي بالتوفيق", "قولي ربنا معاك", "عايز دعوه"],
     ["ربنا يوفقك ويسهّل أمرك ويحقق اللي في بالك 🤲", "بالتوفيق يا {user}! إن شاء الله خير", "ربنا معاك، واتوكل على الله وربنا يكرمك 💙"]))
_A(I("good_night_ask", ["هنام بدري", "عايز انام بدري", "ازاي انام بدري", "نظام النوم", "مش بعرف انام", "نومي بوظ", "نومي مضطرب", "ازاي انظم نومي", "مواعيد النوم", "نصيحه للنوم"],
     ["جرّب تثبّت ميعاد نوم وصحيان حتى في الإجازات، وتبعد عن الموبايل ساعة قبل النوم 😴", "اقلل القهوة بعد العصر، وخلي الأوضة معتمة وهادية", "اشرب مشروب دافي بدون كافيين وافرد جسمك شوية، وبعدين نام"]))
_A(I("water_remind", ["اشرب مية", "فكرني اشرب مية", "منبه مية", "فكرني بالمية", "محتاج اشرب مية اكتر", "عايز اشرب مية اكتر", "ازاي اشرب مية اكتر"],
     ["ماشي! جرب تحط زجاجة مية جنبك وتشرب كل ساعة 💧", "شرب المية بيفرق في التركيز والطاقة، اشرب كوباية دلوقتي 😄", "أفكرك بالتايمر لو قلتلي «تايمر 30 دقيقة» وكل ما يرن اشرب 💧"]))
_A(I("eye_rest", ["عيني بتوجعني", "عيني تعبانه", "عيني بتحرقني", "نظري تعبان", "عيني مجهده", "عيني بتدمع", "ارتاح عيني", "راحه للعين"],
     ["ريّح عينيك: بص بعيد لمدة 20 ثانية كل 20 دقيقة، وده اسمه قاعدة 20-20-20 👀", "قفل عينيك دقيقتين وبعدين رمّش كتير، وقلل إضاءة الشاشة", "خد بريك من الشاشة، ولو الوجع مستمر استشر دكتور عيون"]))
_A(I("back_pain", ["ضهري بيوجعني", "ضهري", "رقبتي بتوجعني", "رقبتي", "كتفي بيوجعني", "جسمي مكسر", "ايدي بتوجعني", "ايدي", "عندي وجع ضهر", "مشكله في ضهري"],
     ["افرد ضهرك وقوم امشي شوية، الجلسة الطويلة بتتعب 🧘", "جرب تمرين تمدد للرقبة والكتف كل ساعة، وظبط وضع الشاشة قدام عينيك", "لو الوجع مستمر روح لدكتور، صحتك أهم من أي شغل 💙"]))
_A(I("lonely_pet", ["مفيش حد غيرك", "انت الوحيد اللي بيسمعني", "انت الوحيد", "مفيش حد بيسمعني غيرك", "انت اللي فاضلي", "مفيش غيرك"],
     ["أنا موجود وسعيد إنك بتتكلم معايا، بس كمان لازم يبقى حواليك ناس حقيقيين تحبهم وبيحبوك 💙", "كلامك مهم عندي، بس حاول تتواصل مع حد من أهلك أو صحابك النهارده، هتحس بفرق", "أنا جنبك، ويا ريت تكلم حد قريب منك كمان علشان تحس بدفا الناس"], pri=2))
_A(I("thinking", ["بفكر", "بفكر في حاجه", "سرحان", "انا سرحان", "دماغي مشغوله", "دماغي مليانه", "في دماغي حاجات كتير", "مش عارف افكر", "دماغي واقفه", "بفكر في المستقبل"],
     ["فكر براحتك يا {user}، لو عايز تفضفض أنا هنا", "قولي إيه اللي في دماغك، أحيانا الكلام بيرتب الأفكار", "ممكن تكتب الأفكار على ورقة، بتريح الدماغ"], f={"y": ["قول، أنا سامعك"], "more": ["احكي، أنا مركز"]}))
_A(I("nostalgia", ["افتكرت", "افتكر الايام", "ايام زمان", "اكتر حاجه وحشتني", "ذكريات", "فاكر لما", "زمان كان احلى", "الايام الحلوه", "وحشني زمان", "طفولتي"],
     ["الذكريات الحلوة نعمة، احكيلي أحلى ذكرى عندك 😊", "ربنا يرجّع الأيام الحلوة ويخلق لك ذكريات أحلى", "ذكريات الطفولة ليها طعم تاني، احكيلي عنها"], f={"y": ["جميل، كمّل"], "more": ["قول أكتر"]}))
_A(I("jealous", ["غيران", "حاسس بغيره", "الكل احسن مني", "الناس احسن مني", "حد احسن مني", "بتقارن نفسي", "بقارن نفسي بالناس", "كل الناس ماشيه وانا واقف", "كل حاجه عند غيري احسن"],
     ["المقارنة بتسرق الفرحة يا {user}، كل واحد له طريقه وتوقيته 🌱", "متشوفش بس إنجازات الناس، انت كمان عندك حاجات حلوة", "ركّز على نفسك وقارن نفسك بنفسك امبارح، ده الأهم"], f={"y": ["حاسس بيك"], "why": ["لأن الناس بتعرض أحسن ما عندها بس"], "more": ["اكتب 3 حاجات كويسة عملتها الأسبوع ده"]}))
_A(I("study_tips", ["نصايح للمذاكره", "ازاي اذاكر كويس", "طريقه المذاكره", "ازاي اركز", "نصيحه للمذاكره", "ازاي احفظ", "ازاي افهم", "جدول مذاكره", "ازاي اقسم وقتي", "نظم وقتي", "تنظيم الوقت", "ازاي انظم وقتي"],
     ["قسّم المادة لأجزاء صغيرة، وذاكر 25 دقيقة وارتاح 5، وراجع قبل النوم 📚", "اكتب ملخص بإيدك واشرح المادة لنفسك بصوت عالي، بيثبّت المعلومة", "ابدأ بالأصعب لما مخك فايق، وأبعد الموبايل في أوضة تانية", "رتّب مهامك بالأولوية وحط ميعاد ثابت للمذاكرة كل يوم"], f={"y": ["جرب وقولي النتيجة"], "why": ["علشان المخ بيحتاج راحة قصيرة علشان يثبّت اللي اتعلمه"], "more": ["لو عايز أظبطلك تايمر قولي «تايمر 25 دقيقة»"]}))
_A(I("cv_job", ["شغل", "وظيفه", "عايز اشتغل", "ابحث عن شغل", "سيرتي الذاتيه", "سي في", "cv", "انترفيو", "مقابله شخصيه", "هقدم على شغل", "تدريب", "انترنشيب", "عايز تدريب", "فرصه عمل"],
     ["ربنا يوفقك في الشغل! جهّز سي في مرتب واتدرّب على أسئلة المقابلة 💼", "ابدأ بتدريب صيفي بيفتح لك أبواب، واتعلم وانت شغال", "جرب موقع زي LinkedIn وكلم ناس في مجالك، بيفيد كتير"], f={"y": ["جميل، ابدأ"], "why": ["علشان الخبرة العملية بتفرق في التوظيف"], "more": ["قولي مجالك وأقترح عليك خطوات"]}))
_A(I("shopping", ["هشتري", "عايز اشتري", "هتسوق", "محتاج اشتري", "رايح اشتري", "السوق", "اسعار", "التخفيضات", "اوفر", "عروض", "اشتريت", "شريت", "عايز اجيب"],
     ["قبل ما تشتري، اسأل نفسك: محتاجه فعلا ولا نفسي بس؟ 😄", "قارن الأسعار من أكتر من مكان وبلاش تستعجل في الشراء", "لو بتشتري حاجة كبيرة استنى يوم وفكر، غالبا هتاخد قرار أحسن"], f={"y": ["تمام"], "why": ["علشان الشراء بحكمة بيوفّر فلوس"], "more": ["قولي بتشتري إيه؟"]}))
_A(I("tired_of_people", ["الناس مضايقاني", "زهقت من الناس", "الناس وحشه", "الناس بتتعبني", "مش طايق الناس", "مش عايز اكلم حد", "عايز اقعد لوحدي", "محتاج وقت لوحدي"],
     ["من حقك ترتاح وتقعد لوحدك شوية، بس متنساش اللي بيحبوك 💙", "أوقات الواحد بيحتاج هدوء، خد وقتك وارجع أقوى", "لو في حاجة ضايقتك احكيلي، وأنا هسمعك"]))
_A(I("miss_someone", ["واحشني", "واحشاني", "وحشني حد", "وحشني صاحبي", "وحشتني ماما", "وحشني بابا", "وحشني ابويا", "وحشتني امي", "وحشني اخويا", "وحشني جدي", "وحشتني جدتي", "مشتاق", "مشتاقه", "الغربه"],
     ["الوحشة صعبة، كلمه دلوقتي ولو بمكالمة قصيرة، هتريّح قلبك 💙", "ربنا يجمعك بيهم قريب، وبلاش تتأخر في الكلام معاهم", "الشوق بيدل على إنك بتحب، ابعتله رسالة النهارده"], f={"y": ["كلمه دلوقتي"], "more": ["احكيلي عنه"]}))
_A(I("sorry_late", ["اتاخرت", "نسيت", "نسيت حاجه", "مكنتش اقصد", "مقصدش", "ماكنتش اقصد", "حصل سوء فهم", "سوء تفاهم"],
     ["محصلش حاجة يا {user}، كل واحد بينسى 😄", "ولا يهمك، المهم دلوقتي إنك افتكرت", "عادي والله، الأمور بتتظبط"]))
_A(I("goodbye_study", ["همشي اذاكر", "رايح اذاكر", "هقفل واذاكر", "هنزل اذاكر", "همشي اشتغل", "رايح الشغل", "هقفل واشتغل", "همشي اتمرن", "رايح الجيم"],
     ["[wave] ربنا معاك يا {user}، وعايزك تنجح 💪", "[wave] بالتوفيق، وانا هنا لما ترجع", "[wave] ماشي، شد حيلك وخد بالك من نفسك"]))
_A(I("sorry_pet", ["حقك عليا", "مش قصدي", "مش قصدي ازعلك", "كنت بهزر", "انا بهزر", "بهزر معاك", "بهزر"],
     ["ولا يهمك يا {user} 😄 أنا بحب هزارك", "عادي والله، أنا مش زعلان", "هزار حلو، كمل كمل"]))


EGY_EXPECT = {
    "how_u": ["how_good", "how_bad", "how_meh", "how_me", "how_me_alt", "sad_u", "tired_u", "happy_u", "bored_u", "scared_u", "angry_u", "study", "work_u", "exam"],
    "slept": ["slept_good", "slept_bad", "sleepy_u", "tired_u", "how_good", "how_bad"],
    "day_how": ["day_good", "day_bad", "day_meh", "how_good", "how_bad", "tired_u", "happy_u", "sad_u"],
}

EGY_RIDDLES = [
    ("إيه الحاجة اللي بتكتب ومبتقرأش؟ 🤔", ["قلم", "القلم"], "القلم! بيكتب ومبيعرفش يقرأ 😄"),
    ("حاجة بتمشي طول الوقت من غير رجلين، إيه هي؟", ["ساعه", "الساعه", "وقت", "الوقت"], "الساعة! عقاربها بتمشي ومفيش رجلين 😄"),
    ("إيه اللي كل ما تاخد منه يكبر؟", ["حفره", "الحفره"], "الحفرة! كل ما تشيل منها تراب بتكبر 😄"),
    ("إيه اللي له عين وميشوفش؟", ["ابره", "الابره", "الإبرة"], "الإبرة! ليها عين بس مبتشوفش 😄"),
    ("إيه اللي ليه أسنان ومبيعضش؟", ["مشط", "المشط"], "المشط! أسنانه كتير ومبيعضش 😄"),
    ("إيه اللي بيتكلم من غير لسان؟", ["صدي", "الصدي", "صدى", "الصدى"], "الصدى! بيرد من غير لسان 😄"),
    ("إيه اللي كل ما تنشفه بيتبل؟", ["فوطه", "الفوطه", "منشفه", "المنشفه"], "الفوطة! كل ما تنشّف بيها بتتبل 😄"),
    ("بيعدي عليك كل يوم ومحدش بيشوفه، إيه هو؟", ["هواء", "الهواء", "وقت", "الوقت"], "الهواء! موجود دايما ومحدش بيشوفه 😄"),
]
EGY_RIDDLE_TRIG = ["لغز", "قولي لغز", "حزوره", "قولي حزوره", "فزوره", "قولي فزوره", "احزر", "عايز لغز", "عايز فزوره", "عايز حزوره", "لغز تاني", "فزوره تانيه", "حزوره تانيه", "لغز كمان"]


def _egy_norm(s):
    n = normalize_ar(str(s).translate(AR_DIGITS))
    return re.sub(r"(.)\1{2,}", r"\1", n)


EGY_BY_ID = {it["id"]: it for it in EGY_INTENTS}
EGY_INDEX = []
for _it in EGY_INTENTS:
    for _p in _it["q"]:
        _np = _egy_norm(_p)
        if _np:
            EGY_INDEX.append((_np, len(_np.split()), _it))
EGY_SETS = {k: {_egy_norm(x) for x in v} for k, v in
            (("y", EGY_YES), ("n", EGY_NO), ("why", EGY_WHY), ("more", EGY_MORE), ("idk", EGY_IDK))}
EGY_RIDDLE_NORM = {_egy_norm(x) for x in EGY_RIDDLE_TRIG}


def egy_best(n, only=None):
    """Best intent for a normalized message, or None."""
    words = n.split()
    nw = len(words)
    if not nw:
        return None
    padded = " " + n + " "
    best, bs = None, 0.0
    for p, k, it in EGY_INDEX:
        if only is not None and it["id"] not in only:
            continue
        if (k == 1 and nw > 5) or (k == 2 and nw > 9):
            continue
        if (" " + p + " ") in padded:
            sc = k * 10.0 + (6 if nw == k else 0)
            sc = sc * 0.3 if it["pri"] < 0 else sc + it["pri"]
            if sc > bs:
                best, bs = it, sc
    if best is None and nw <= 4:
        for p, k, it in EGY_INDEX:
            if only is not None and it["id"] not in only:
                continue
            if len(p) >= 5 and abs(len(p) - len(n)) <= 3:
                r = difflib.SequenceMatcher(None, p, n).ratio()
                if r >= 0.86:
                    sc = r * 8
                    if sc > bs:
                        best, bs = it, sc
    return best


def egy_pick(st, raw, n):
    """st: dict holding 'ctx', 'last'. Returns (raw reply, ctx update) or None."""
    now = time.time()
    ctx = st.get("ctx")
    if ctx and now - ctx["t"] > 150:
        ctx = st["ctx"] = None
    last = st.setdefault("last", {})

    def choose(key, options):
        opts = [o for o in options if last.get(key) != o] or list(options)
        c = random.choice(opts)
        last[key] = c
        return c

    # a riddle in progress
    if ctx and ctx.get("riddle"):
        q, acc, ans = ctx["riddle"]
        ctx["t"] = now
        if n in EGY_RIDDLE_NORM or n.split()[:1] == ["لغز"]:
            pass
        elif n in EGY_SETS["idk"] or has_any(n, ["الاجابه", "قولي الاجابه", "استسلمت", "قول الحل", "الحل", "مش عارف"]):
            st["ctx"] = None
            return "الإجابة: " + ans
        elif any(a in n.split() or a == n for a in (_egy_norm(x) for x in acc)):
            st["ctx"] = None
            return "[jump] برافو عليك! " + ans
        else:
            ctx["wrong"] = ctx.get("wrong", 0) + 1
            if ctx["wrong"] >= 3:
                st["ctx"] = None
                return "خلاص هقولك: " + ans
            return choose("rid_wrong", ["لا، فكر تاني 🤔 أو قولي «مش عارف»", "قريب بس لسه! حاول تاني 😄", "مش دي. جرب كمان مرة أو قولي «مش عارف»"])
    # riddle request
    if n in EGY_RIDDLE_NORM or any(x in EGY_RIDDLE_NORM for x in [n]):
        q, acc, ans = random.choice(EGY_RIDDLES)
        st["ctx"] = {"t": now, "riddle": (q, acc, ans), "wrong": 0}
        return "لغز: " + q + "\nجاوب، أو قولي «مش عارف» وأقولك الحل"
    # pure emoji / laughter
    stripped = re.sub(r"[\s\.\!\؟\?،,]+", "", raw)
    if stripped and re.fullmatch(r"(?:[هحخ]{3,}|[😂🤣😆😅😁😄😀🙂😊]+)+", stripped):
        return choose("ack_laugh", EGY_ACK["laugh"])
    if stripped and re.fullmatch(r"[😭😢😞😔🥺]+", stripped):
        return choose("ack_sad", EGY_ACK["sad"])
    if stripped and re.fullmatch(r"[👍👌✅🙏]+", stripped):
        return choose("ack_ok", EGY_ACK["ok"])
    if stripped and re.fullmatch(r"[❤💙💜🥰😍😘💚🧡💛🤍♥]+", stripped):
        return choose("ack_love", ["وأنا كمان بحبك يا {user} 💙", "ربنا يخليك ليا 💜", "يا قلبي عليك 😊"])
    if stripped and re.fullmatch(r"[😮😲🤯😱]+", stripped):
        return choose("ack_wow", EGY_ACK["wow"])
    if stripped and re.fullmatch(r"[🤔🙄😐😶]+", stripped):
        return choose("ack_hmm", EGY_ACK["hmm"])
    # a bare reaction right after a thread
    if ctx and ctx.get("f") is not None and n:
        for key in ("y", "n", "why", "more", "idk"):
            if n in EGY_SETS[key]:
                pool = ctx["f"].get(key) or (EGY_GENERIC_F[key] if ctx["f"] else None)
                if pool:
                    ctx["n"] = ctx.get("n", 0) + 1
                    ctx["t"] = now
                    if ctx["n"] >= 3:
                        st["ctx"] = None
                    return choose("f_" + ctx["id"] + key, pool)
    # answer to a question the pet just asked
    only = EGY_EXPECT.get(ctx.get("expect")) if ctx else None
    it = egy_best(n, set(only)) if only else None
    if it is None:
        it = egy_best(n)
    if it is None:
        return None
    st["ctx"] = {"id": it["id"], "t": now, "f": it["f"] if it["f"] else None, "expect": it["expect"], "n": 0} if (it["f"] or it["expect"]) else None
    if it["f"] and st["ctx"] is not None:
        st["ctx"]["f"] = it["f"]
    return choose(it["id"], it["a"])

for _i in ("opinion_q", "test_me", "topic_pick", "lets_talk", "yes_alone", "no_alone", "laugh_words"):
    EGY_BY_ID[_i]["pri"] = min(EGY_BY_ID[_i]["pri"], -1)

EGY_FRANCO = {"ezayak": "ازيك", "ezayek": "ازيك", "azayak": "ازيك", "ezzayak": "ازيك", "3amel eh": "عامل ايه", "3amla eh": "عاملة ايه", "eh el a5bar": "ايه الاخبار",
              "ahlan": "اهلا", "ahlan bik": "اهلا بيك", "ahlan beek": "اهلا بيك", "salam": "سلام", "salam alaykom": "السلام عليكم", "sabah el 5er": "صباح الخير", "sabah elkheir": "صباح الخير",
              "sabah el fol": "صباح الفل", "masa2 el 5er": "مساء الخير", "masa el 5er": "مساء الخير", "shokran": "شكرا", "mersi": "ميرسي", "tamam": "تمام", "tmam": "تمام",
              "el7amdulillah": "الحمد لله", "alhamdulillah": "الحمد لله", "wenta": "وانت", "w enta": "وانت", "ana kwayes": "انا كويس", "ana kwayis": "انا كويس", "ana ta3ban": "انا تعبان",
              "ana za3lan": "انا زعلان", "ana mabsout": "انا مبسوط", "ana ga3an": "انا جعان", "ana gaaan": "انا جعان", "bahebak": "بحبك", "ba7ebak": "بحبك", "7abibi": "حبيبي",
              "nokta": "نكتة", "wa7ashteny": "وحشتني", "wahashtny": "وحشتني", "aywa": "ايوه", "ayoa": "ايوه", "mashy": "ماشي", "mashi": "ماشي", "tesbah 3ala 5er": "تصبح على خير",
              "te2bal": "تمام", "ana zah2an": "انا زهقان", "ana ta3ban gedan": "انا تعبان", "keef halak": "عامل ايه", "kifak": "عامل ايه", "inta mean": "انت مين", "enta meen": "انت مين",
              "esmak eh": "اسمك ايه", "3andak kam sana": "عندك كام سنه", "bye": "باي", "gd night": "تصبح على خير", "good night": "تصبح على خير"}


class Brain:
    """Turns a message into a reply. Each reply is a dict:
       text: what the character says; action: a pose (optional); later: a function run in a thread that
       returns more text (Wikipedia, AI); do: a function run right after the reply (open a game...)."""

    def __init__(self, app):
        self.app = app

    def reply(self, pet, text, lang):
        ar = lang == "ar"
        msg = normalize_ar(str(text).translate(AR_DIGITS))
        wg = getattr(self, "wait_game", None)
        self.wait_game = None
        if wg and time.time() < wg[2]:
            secs = parse_game_secs(text)
            if secs:
                key, p_ = wg[0], wg[1]
                if isinstance(p_.question, dict):
                    p_.question = None
                g = [x for x in GAME_LIST if x[0] == key][0]
                return {"text": tr_in("gt_go_msg", lang, g=f"{g[1]} {g[2] if ar else g[3]}", d=say_duration(secs, ar)),
                        "action": "jump", "do": lambda: self.app.play_game(key, p_, secs=secs)}
        for fn in (self.calendar_chat, self.my_day, self.give_topic, self.timer, self.alarm, self.prayer, self.world_clock, self.uptime, self.date_time, self.games,
                   self.equation, self.calc, self.weather, self.topic, self.study, self.egy_chat, self.stop_things):
            try:
                out = fn(pet, text, msg, ar)
            except Exception:
                log_error()
                out = None
            if out:
                if isinstance(out, str):
                    out = {"text": out}
                return out
        return None

    # --- v25: Egyptian Arabic conversation ---
    def egy_chat(self, pet, text, msg, ar):
        if not ar:
            key = re.sub(r"[^a-z0-9\s]", "", str(text).lower())
            key = re.sub(r"\s+", " ", key).strip()
            if key not in EGY_FRANCO:
                return None
            text = EGY_FRANCO[key]
        n = _egy_norm(text)
        if not n and not str(text).strip():
            return None
        st = self.__dict__.setdefault("egy_state", {})
        raw = egy_pick(st, str(text), n)
        if not raw:
            return None
        out, acts = render_reply(raw, getattr(pet, "name", ""), mood_title(self.app.mood, "ar"), user_word(self.app.store))
        res = {"text": out}
        if acts:
            res["action"] = acts[0]
        return res


    # --- v17: calendar ---
    def calendar_chat(self, pet, text, msg, ar):
        app, store = self.app, self.app.store
        today = _dt.date.today()
        # 1. how long until / when is an occasion
        ask = has_any(msg, ["امتي", "امته", "فاضل", "كام يوم", "قد ايه", "اد ايه", "when", "how long", "how many days",
                            "باقي", "هيبقي", "هييجي", "ييجي"])
        if ask:
            hit = None
            for k, o in sorted(OCCASIONS.items(), key=lambda kv: -max(len(a) for a in kv[1][5])):
                if has_any(msg, o[5]):
                    hit = k
                    break
            if hit is None and has_any(msg, ["العيد", "eid"]):
                cands = [(next_occasion(store, k), k) for k in ("eid_fitr", "eid_adha")]
                cands = [c for c in cands if c[0]]
                hit = min(cands)[1] if cands else None
            if hit:
                d = next_occasion(store, hit)
                if d:
                    return {"text": app.occ_line(d, hit, ar), "action": "wave"}
        # 2. Hijri date
        if has_any(msg, ["هجري", "التاريخ الهجري", "كام هجري", "hijri", "islamic date"]):
            hy, hm_, hd = hijri_of(today, store)
            return (f"النهارده {hd} {HIJRI_MONTHS[hm_ - 1][0]} {hy} هجري 🌙\nوميلادي {date_str(today.timetuple())}" if ar
                    else f"Today is {hd} {HIJRI_MONTHS[hm_ - 1][1]} {hy} AH 🌙")
        # 3. holidays today / coming up
        if has_any(msg, ["المناسبات", "مناسبات", "الاعياد", "الاجازات", "اجازه رسميه", "holidays", "occasions",
                         "النهارده مناسبه", "النهارده عيد"]):
            occ = occasions_on(today, store)
            head = ""
            if occ:
                head = (("النهارده: " if ar else "Today: ") + "، ".join(occ_name(k, ar) for k in occ) + "\n")
            nxt = upcoming_occasions(store, today + _dt.timedelta(days=1), 400)[:5]
            body = "\n".join("• " + app.occ_line(d, k, ar) for d, k in nxt)
            return head + (("المناسبات الجاية:\n" if ar else "Coming up:\n") + body)
        # 4. add an event: "افتكر إن عندي ميعاد دكتور يوم الخميس الساعة 5"
        add_words = ["افتكر", "فكرني", "ذكرني", "سجل", "سجلي", "ضيف", "حط", "remember", "remind me", "add", "save",
                     "note", "schedule"]
        what_words = ["ميعاد", "موعد", "معاد", "اجتماع", "امتحان", "محاضره", "سكشن", "عيد ميلاد", "مقابله", "سفر",
                      "دكتور", "appointment", "meeting", "exam", "lecture", "birthday", "interview", "trip",
                      "في التقويم", "في الاجنده", "calendar", "ورايا", "عندي"]
        d, matched = parse_day(text, today)
        asking = has_any(msg, ["ايه", "ايش", "what", "مواعيدي", "اجندتي", "هل", "do i"]) or str(text).strip().endswith(("?", "؟"))
        if not asking and has_any(msg, add_words + ["ورايا", "عندي"]) and (
                (has_any(msg, what_words) and (d or has_any(msg, ["ميعاد", "موعد", "appointment"])))
                or (d is not None and d != today)):
            if d is None:
                d = today
            hm = parse_hm(text)
            title = reason_of(text) or str(text)
            title = re.sub(r"(بعد|in)\s+\d{1,3}\s*(يوم|أيام|ايام|days?)", " ", title, flags=re.IGNORECASE)
            for w in sorted([matched] + add_words + ["في التقويم", "في الاجنده", "ان انا", "إن أنا", "انا", "أنا", "إن",
                                                     "ان", "ورايا", "عندي", "يوم", "الساعة", "الساعه", "please", "that i have",
                                                     "i have", "to the calendar", "on", "at", "the"], key=len, reverse=True):
                if w:
                    title = re.sub(r"(^|\s)" + re.escape(w) + r"(?=\s|$|[،,.!؟?])", " ", title, flags=re.IGNORECASE)
            title = re.sub(r"\d{1,2}([:.]\d{2})?\s*(ونص|وربع|الا ربع|ص|م|am|pm|الصبح|بالليل|العصر|المغرب|الضهر)?", " ", title)
            title = re.sub(r"\s+", " ", title).strip(" ،,.!؟?-")
            title = re.sub(r"^(عشان|علشان|to|for|a|an)\s+", "", title, flags=re.IGNORECASE).strip() or ("ميعاد" if ar else "Event")
            icon = "🩺" if has_any(msg, ["دكتور", "doctor", "dentist", "دكتوره"]) else \
                "📝" if has_any(msg, ["امتحان", "exam", "كويز", "quiz"]) else \
                "🎂" if has_any(msg, ["عيد ميلاد", "birthday"]) else \
                "📚" if has_any(msg, ["محاضره", "سكشن", "lecture", "class"]) else \
                "💼" if has_any(msg, ["اجتماع", "meeting", "مقابله", "interview"]) else "📌"
            repeat = "yearly" if has_any(msg, ["عيد ميلاد", "birthday", "كل سنه", "every year"]) else \
                "weekly" if has_any(msg, ["كل اسبوع", "every week"]) else "once"
            app.add_event(title, d, hm, repeat, 30, icon)
            when = date_str(d.timetuple(), ar) + (f" الساعة {hm}" if ar and hm else (f" at {hm}" if hm else ""))
            extra = ("، وهفكرك قبلها بنص ساعة ⏰" if hm else "، وهفكرك الصبح ⏰") if ar else \
                (" I'll remind you 30 minutes before ⏰" if hm else " I'll remind you that morning ⏰")
            return {"text": (f"تمام! سجلت في التقويم: {icon} {title} — {when}{extra}" if ar
                             else f"Done! Added to your calendar: {icon} {title} — {when}.{extra}"), "action": "wave"}
        # 5. my events: today / tomorrow / this week
        if has_any(msg, ["مواعيدي", "اجندتي", "عندي ايه", "ورايا ايه", "my events", "my schedule", "what do i have",
                         "التقويم", "calendar"]):
            start = d or today
            span = 7 if has_any(msg, ["الاسبوع", "week"]) else 1
            lines = []
            for i in range(span):
                dd = start + _dt.timedelta(days=i)
                for _j, ev in events_on(store, dd):
                    lines.append(f"• {ev.get('icon', '📌')} " + (date_str(dd.timetuple(), ar) + " " if span > 1 else "") +
                                 (ev.get("time") + " " if ev.get("time") else "") + ev["title"])
                for k in occasions_on(dd, store):
                    lines.append(f"• {OCCASIONS[k.rstrip('+')][2]} {occ_name(k, ar)}")
            label = (("النهارده" if start == today else ("بكره" if start == today + _dt.timedelta(days=1)
                                                          else date_str(start.timetuple()))) if ar else
                     ("today" if start == today else date_str(start.timetuple(), False)))
            text_ = (((f"مواعيدك {label}:\n" if span == 1 else "مواعيدك الأسبوع ده:\n") + "\n".join(lines)) if lines
                     else (f"مفيش مواعيد {label} في التقويم 🎉" if ar else f"Nothing on your calendar {label} 🎉")) if ar \
                else ((f"Your events {label}:\n" + "\n".join(lines)) if lines else f"Nothing on your calendar {label} 🎉")
            if store.get("ics_url") and span == 1 and start == today:
                box = {}

                def later():
                    ev_ = threading.Event()
                    app.root.after(0, lambda: app.get_calendar(lambda e: (box.__setitem__("t", app.cal_text(e)),
                                                                          ev_.set())))
                    ev_.wait(20)
                    return box.get("t") or ""
                return {"text": text_, "later": later}
            return {"text": text_, "do": lambda: None}
        return None

    # --- v16: habits, badges, mood diary ---
    def my_day(self, pet, text, msg, ar):
        app = self.app
        hb = app.store.get("habits", [])
        did = [(["شربت ميه", "شربت مية", "شربت كوبايه", "drank water", "had water"], "💧"),
               (["صليت", "خلصت الصلاه", "i prayed", "prayed"], "🕌"),
               (["ذاكرت", "خلصت مذاكره", "i studied", "studied today"], "📚"),
               (["اتمرنت", "لعبت رياضه", "عملت رياضه", "worked out", "exercised"], "🏃")]
        for words, icon in did:
            if has_any(msg, words):
                for i, h in enumerate(hb):
                    if h.get("icon") == icon:
                        return {"text": app.habit_tick(i, 1, pet=pet, quiet=False) or "✓", "action": "wave"}
        if has_any(msg, ["عاداتي", "الستريك", "streak", "my habits", "عاداتي النهارده"]):
            if not hb:
                return "لسه مفيش عادات، ضيفها من صفحة «يومي»" if ar else "No habits yet. Add some on the «My day» page"
            today = today_key()
            parts = []
            for h in hb:
                cur, _b = app.habit_streak(h)
                parts.append(f"{h['icon']} {app.habit_name(h)} {h['log'].get(today, 0)}/{h['target']}" +
                             (f" 🔥{cur}" if cur else ""))
            return ("عاداتك النهارده: " if ar else "Today: ") + " · ".join(parts)
        if has_any(msg, ["الاخبار", "اخبار النهارده", "اخر الاخبار", "news", "headlines"]):
            box = {}

            def later():
                ev = threading.Event()
                app.root.after(0, lambda: app.get_news(lambda items: (box.__setitem__("t", app.news_text(items)),
                                                                      ev.set())))
                ev.wait(20)
                return box.get("t") or app.news_text(None)
            return {"text": "ثانية أشوف الأخبار… 📰" if ar else "One sec, checking the news… 📰", "later": later}
        if has_any(msg, ["الكالندر بتاعي", "google calendar", "جوجل كالندر"]):
            box = {}

            def later():
                ev = threading.Event()
                app.root.after(0, lambda: app.get_calendar(lambda e: (box.__setitem__("t", app.cal_text(e)),
                                                                      ev.set())))
                ev.wait(25)
                return box.get("t") or app.cal_text(None)
            return {"text": "ثانية أبص في الكالندر… 📅" if ar else "Checking your calendar… 📅", "later": later}
        if has_any(msg, ["اوسمتي", "انجازاتي", "الاوسمه", "my badges", "achievements"]):
            got = app.store.get("achievements", {})
            icons = " ".join(a[1] for a in ACHIEVEMENTS if a[0] in got) or "—"
            return (f"معاك {len(got)} وسام من {len(ACHIEVEMENTS)}: {icons}" if ar
                    else f"You have {len(got)} of {len(ACHIEVEMENTS)} badges: {icons}")
        if has_any(msg, ["سجل مزاجي", "يوميات المزاج", "mood diary", "log my mood"]):
            return {"text": "دوس على مزاجك في صفحة «يومي» 📔" if ar else "Pick your mood on the «My day» page 📔",
                    "do": lambda: (app.show_studio() if hasattr(app, "show_studio") else None, app.show_page("day"))}
        return None

    # --- timers and alarms ---
    def timer(self, pet, text, msg, ar):
        if not has_any(msg, ["تايمر", "مؤقت", "موقت", "timer", "عد تنازلي", "countdown", "اظبطلي تايمر", "ستوب ووتش"]):
            return None
        d = parse_duration(text)
        if not d:
            return ("قولي التايمر كام دقيقة؟ مثلا: تايمر 10 دقايق" if ar
                    else "How long? For example: timer 10 minutes")
        self.app.add_timer(pet, d, reason_of(text))
        return {"text": (f"تمام! ظبطت تايمر {say_duration(d)}، ماسكه أهو ⏱ ولما يخلص هرن الجرس 🔔" if ar
                         else f"Done! Timer for {say_duration(d, False)}. I'm holding it ⏱ and I'll ring when it ends 🔔"),
                "action": "wave"}

    def alarm(self, pet, text, msg, ar):
        keys = ["منبه", "صحيني", "فكرني", "نبهني", "ذكرني", "alarm", "remind me", "wake me", "منبة"]
        if not has_any(msg, keys) and "فكرني" not in msg and "نبهني" not in msg:
            return None
        when = parse_clock_time(text)
        if not when:
            return ("امتى؟ قولي مثلا: اظبطلي منبه الساعة 7 ونص عشان المذاكرة" if ar
                    else "When? For example: set an alarm at 7:30 for studying")
        reason = reason_of(text)
        self.app.add_alarm(pet, when, reason)
        lt = time.localtime(when)
        day = ("النهارده" if lt.tm_mday == time.localtime().tm_mday else "بكره") if ar else \
            ("today" if lt.tm_mday == time.localtime().tm_mday else "tomorrow")
        kind = reason_kind(reason)
        extra = ""
        if ar:
            if kind == "study":
                extra = " وراك مذاكرة، هفكرك ونبدأ سوا 📚"
            elif kind == "exam":
                extra = " ربنا يوفقك في الامتحان 🍀"
            elif kind == "gym":
                extra = " يلا يا وحش 💪"
            elif reason:
                extra = f" عشان {reason}"
            return {"text": f"تمام، ظبطت المنبه {day} الساعة {clock_str(lt)}.{extra}", "action": "wave"}
        if reason:
            extra = f" for {reason}"
        return {"text": f"Alarm set for {day} at {clock_str(lt, False)}{extra}.", "action": "wave"}

    def stop_things(self, pet, text, msg, ar):
        if has_any(msg, ["الغي التايمر", "وقف التايمر", "الغي المنبه", "cancel timer", "stop timer", "cancel alarm",
                         "اقفل الجرس", "بس كفايه", "stop ringing"]):
            n = self.app.cancel_timers()
            return ("لغيت التايمرات والمنبهات 👍" if ar else "Cancelled your timers and alarms 👍") if n else \
                ("مفيش تايمر شغال" if ar else "No timer is running")
        if has_any(msg, ["المنبهات", "مواعيدي", "my alarms", "timers"]):
            items = self.app.timer_list()
            if not items:
                return "مفيش منبهات ولا تايمرات دلوقتي" if ar else "No alarms or timers right now"
            lines = []
            for t_ in items:
                lt = time.localtime(t_["end"])
                lines.append(f"• {clock_str(lt, ar)}" + (f" — {t_['reason']}" if t_.get("reason") else ""))
            return ("عندك:\n" if ar else "You have:\n") + "\n".join(lines)
        return None

    # --- prayer ---
    def prayer(self, pet, text, msg, ar):
        which = None
        for p, words in PRAYER_WORDS.items():
            if has_any(msg, words):
                which = p
                break
        asks = has_any(msg, ["صلاه", "الصلاه", "اذان", "الاذان", "يأذن", "هيأذن", "مواعيد الصلاه", "prayer",
                             "prayers", "adhan", "azan"])
        if not which and not asks:
            return None
        app = self.app
        if not app.has_city():
            return ("محتاج أعرف مدينتك الأول. اختارها من صفحة الإضافات وأنا أقولك المواعيد كلها." if ar
                    else "I need your city first. Pick it on the Add-ons page and I'll tell you every prayer time.")
        times = app.prayers_today()
        if not times:
            return None
        lt = time.localtime()
        now_m = lt.tm_hour * 60 + lt.tm_min
        name = lambda p: tr_in("p_" + p, "ar" if ar else "en")
        fmt = lambda m_: clock_str(time.struct_time((2000, 1, 1, int(m_) // 60 % 24, int(m_) % 60, 0, 0, 1, -1)), ar)
        if which:
            m_ = times.get(which)
            if m_ is None:
                return None
            left = m_ - now_m
            if left > 0:
                rest = say_duration(left * 60, ar)
                return (f"{name(which)} النهارده الساعة {fmt(m_)} في {app.city_name()}، يعني فاضل {rest} 🕌" if ar
                        else f"{name(which)} today is at {fmt(m_)} in {app.city_name()}, {rest} from now 🕌")
            try:
                c_ = app.store["city"]
                tm = prayer_times(float(c_["lat"]), float(c_["lon"]), time.time() + 86400).get(which, m_)
            except Exception:
                tm = m_
            rest = say_duration((tm + 1440 - now_m) * 60, ar)
            return (f"{name(which)} النهارده كان الساعة {fmt(m_)}. بكره هيبقى الساعة {fmt(tm)}، يعني بعد {rest} 🕌"
                    if ar else f"{name(which)} today was at {fmt(m_)}. Tomorrow it's at {fmt(tm)}, in {rest} 🕌")
        if has_any(msg, ["كل", "مواعيد", "all", "times", "النهارده"]):
            lines = [f"{name(p)}: {fmt(times[p])}" for p in PRAYERS if p in times]
            return ("مواعيد الصلاة النهارده في " if ar else "Prayer times today in ") + app.city_name() + ":\n" + \
                "\n".join(lines)
        nxt = app.next_prayer()
        if nxt:
            p, m_ = nxt
            left = (m_ - now_m) % 1440
            return (f"الصلاة الجاية {name(p)} الساعة {fmt(m_)}، فاضل {say_duration(left * 60, ar)} 🕌" if ar
                    else f"Next prayer is {name(p)} at {fmt(m_)}, in {say_duration(left * 60, False)} 🕌")
        return None

    # --- time and date ---
    def world_clock(self, pet, text, msg, ar):
        if not has_any(msg, ["الساعه", "الوقت", "التاريخ", "النهارده", "اليوم", "time", "date", "day", "توقيت", "كام"]):
            return None
        place = find_place(text)
        if not place:
            return None
        lt, off = place_time(place["tz"], place["std"])
        here = (time.localtime().tm_gmtoff or 0) / 3600.0
        diff = off - here
        if ar:
            hrs = say_duration(abs(diff) * 3600)
            d = "نفس توقيتنا" if abs(diff) < 0.01 else (f"قدامنا بـ {hrs}" if diff > 0 else f"ورانا بـ {hrs}")
            return {"text": f"الساعة في {place['name']} دلوقتي {clock_str(lt)} 🌍\nالنهارده عندهم {date_str(lt)}\n"
                            f"({d})", "action": "wave"}
        d = "same time as you" if abs(diff) < 0.01 else (f"{abs(diff):g} h ahead of you" if diff > 0 else
                                                          f"{abs(diff):g} h behind you")
        return {"text": f"In {place['name']} it's {clock_str(lt, False)} 🌍\nToday there: {date_str(lt, False)}\n({d})"}

    def date_time(self, pet, text, msg, ar):
        lt = time.localtime()
        if has_any(msg, ["الساعه كام", "الساعه كم", "الوقت كام", "what time", "time is it", "الساعة كام"]):
            return f"الساعة دلوقتي {clock_str(lt)} ⏰" if ar else f"It's {clock_str(lt, False)} ⏰"
        if has_any(msg, ["النهارده ايه", "النهارده كام", "التاريخ", "تاريخ النهارده", "اليوم ايه", "what day",
                         "what's the date", "today's date", "الهجري"]):
            hy, hm, hd = gregorian_to_hijri(lt.tm_year, lt.tm_mon, lt.tm_mday)
            hij = ["محرم", "صفر", "ربيع الأول", "ربيع الآخر", "جمادى الأولى", "جمادى الآخرة", "رجب", "شعبان",
                   "رمضان", "شوال", "ذو القعدة", "ذو الحجة"][hm - 1]
            return (f"النهارده {date_str(lt)} 📅\nوبالهجري {hd} {hij} {hy}" if ar
                    else f"Today is {date_str(lt, False)} 📅 (Hijri {hd}/{hm}/{hy})")
        return None

    def uptime(self, pet, text, msg, ar):
        if not (has_any(msg, ["بقالي قد ايه", "بقالي كام", "قاعد بقالي", "فاتح اللاب", "شغال بقالي", "بقالي اد ايه",
                              "how long have i", "how long been", "uptime", "screen time"])
                or ("بقالي" in msg and any(w in msg for w in ("لاب", "جهاز", "شغال", "فاتح", "قاعد", "شاشه")))):
            return None
        app = self.app
        up = computer_uptime()
        sess = time.time() - app.app_start
        active = stats_today(app.store).get("active", 0)
        if ar:
            t = (f"الجهاز مفتوح بقاله {say_duration(up)} 💻\n" if up else "") + \
                f"وأنا معاك بقالي {say_duration(sess)}\nوانت شغال فعلي النهارده {say_duration(active)}"
            if active > 3 * 3600:
                t += "\nكتير كده! قوم افرد ضهرك واشرب مية 🙏"
            return {"text": t, "action": "wave"}
        t = (f"Your computer has been on for {say_duration(up, False)} 💻\n" if up else "") + \
            f"I've been with you for {say_duration(sess, False)}\nActive work today: {say_duration(active, False)}"
        return {"text": t}

    # --- maths ---
    def equation(self, pet, text, msg, ar):
        if "=" not in text or not re.search(r"[xسX]", text):
            return None
        roots = solve_equation(text.replace("X", "x"))
        if roots is None:
            return None
        if not roots:
            return "المعادلة دي ملهاش حل حقيقي 🤔" if ar else "This equation has no real solution 🤔"
        def cfmt(z):
            re_ = 0.0 if abs(z.real) < 1e-12 else z.real
            return (f"{re_:.4g}" if re_ else "") + f"{z.imag:+.4g}i".replace("+", "+" if re_ else "")
        shown = ", ".join(fmt_number(r_) if not isinstance(r_, complex) else cfmt(r_) for r_ in roots[:6])
        return {"text": (f"حليتها! x = {shown} ✏️" if ar else f"Solved! x = {shown} ✏️"), "action": "jump"}

    def calc(self, pet, text, msg, ar):
        expr = find_expression(text)
        if not expr:
            return None
        try:
            v = safe_eval(expr.replace("**", "**"))
        except ZeroDivisionError:
            return "مينفعش نقسم على صفر 😅" if ar else "Can't divide by zero 😅"
        except Exception:
            return None
        shown = expr.replace("**", "^").replace("*", "×").replace("/", "÷")
        shown = re.sub(r"\s+", " ", shown).strip()
        return {"text": (f"{shown} = {fmt_number(v)} 🧮" if ar else f"{shown} = {fmt_number(v)} 🧮")}

    # --- games ---
    def games(self, pet, text, msg, ar):
        want = None
        if has_any(msg, ["xo", "اكس او", "اكس اوه", "ايكس او", "x o", "tic tac toe", "tictactoe", "اكساو"]):
            want = "xo"
        elif has_any(msg, ["الباج", "باج", "حشرات", "حشره", "bugs", "bug"]):
            want = "bugs"
        elif has_any(msg, ["القهوه", "قهوه", "coffee"]) and has_any(msg, ["نلعب", "لعبه", "العب", "play", "game"]):
            want = "coffee"
        elif has_any(msg, ["الفراخ", "فراخ", "فرخه", "chicken", "chickens"]):
            want = "chicken"
        elif has_any(msg, ["الذاكره", "memory", "كروت"]):
            want = "memory"
        elif has_any(msg, ["مسابقه", "quiz", "trivia", "اختبرني", "test me", "اسالني اسئله"]):
            want = "quiz"
        elif has_any(msg, ["حجر ورقه مقص", "حجره ورقه مقص", "حجر ورقه", "rock paper scissors", "rps"]):
            want = "rps"
        elif has_any(msg, ["خمن الرقم", "خمن رقم", "guess the number", "guess a number"]):
            want = "guess"
        elif has_any(msg, ["سباق الكتابه", "سباق كتابه", "typing race", "typing game"]):
            want = "type"
        elif has_any(msg, ["سيمون", "simon"]):
            want = "simon"
        elif has_any(msg, ["الثعبان", "ثعبان", "سنيك", "snake"]):
            want = "snake"
        elif has_any(msg, ["صح ولا غلط", "صح او غلط", "true or false"]):
            want = "tf"
        play = has_any(msg, ["نلعب", "العب", "لعبه", "play", "game", "games", "زهقان", "زهقت", "bored", "يلا نلعب"])
        if want and (play or want in ("xo", "chicken", "memory", "quiz", "rps", "guess", "type", "simon", "snake",
                                      "tf")):
            return self.game_reply(want, pet, text, msg, ar)
        if play:
            return self.ask_game(pet, ar)
        return None

    def ask_game(self, pet, ar, page=0):
        """'What do you want to play?' with 5 games per page and a More button."""
        per = 5
        chunk = GAME_LIST[page * per:(page + 1) * per]
        more = (page + 1) * per < len(GAME_LIST)
        labels_ = [f"{g[1]} {g[2] if ar else g[3]}" for g in chunk]
        if more:
            labels_.append(tr_in("qz_more", "ar" if ar else "en"))

        def chosen(i):
            if more and i == len(chunk):
                nxt = self.ask_game(pet, ar, page + 1)
                pet.win.after(150, lambda: pet.ask_choices(nxt["text"], nxt["choices"], nxt["on_choice"], seconds=90))
                return
            self.picked_game(chunk[i][0], pet, ar)
        return {"text": ("تحب نلعب إيه؟ 🎮" if ar else "What shall we play? 🎮"), "choices": labels_,
                "on_choice": chosen}

    def game_reply(self, want, pet, text, msg, ar):
        g = [x for x in GAME_LIST if x[0] == want][0]
        gname = f"{g[1]} {g[2] if ar else g[3]}"
        if want in TIMED_GAMES:
            secs = parse_game_secs(text)
            if secs:
                return {"text": tr_in("gt_go_msg", "ar" if ar else "en", g=gname, d=say_duration(secs, ar)),
                        "action": "jump", "do": lambda: self.app.play_game(want, pet, secs=secs)}
            return self.ask_length(want, pet, ar)
        if want == "quiz":
            cat = quiz_cat_in(msg)
            if cat:
                return {"text": ("يلا بينا! مسابقة في " if ar else "Let's go! A quiz on ") + quiz_cat_label(cat, ar),
                        "action": "jump", "do": lambda: self.app.play_game("quiz", pet, cat=cat, ask=False)}
            return self.ask_topic(pet, ar)
        return {"text": (f"يلا بينا! {g[1]} {g[2]}" if ar else f"Let's go! {g[1]} {g[3]}"),
                "action": "jump", "do": lambda: self.app.play_game(want, pet)}

    def ask_length(self, key, pet, ar):
        """The character asks how long the game should be; a typed length works too."""
        g = [x for x in GAME_LIST if x[0] == key][0]
        self.wait_game = (key, pet, time.time() + 120)

        def chosen(i):
            self.wait_game = None
            self.app.play_game(key, pet, secs=GAME_DURATIONS[i][0])
        return {"text": tr_in("gt_ask", "ar" if ar else "en", g=f"{g[1]} {g[2] if ar else g[3]}"),
                "choices": [a_ if ar else e_ for _s, a_, e_ in GAME_DURATIONS], "on_choice": chosen}

    def ask_topic(self, pet, ar, page=0):
        cats = quiz_cats_all()
        per = 5
        chunk = cats[page * per:(page + 1) * per]
        more = (page + 1) * per < len(cats)
        labels_ = [f"{icon} {a_ if ar else e_}" for _k, icon, a_, e_ in chunk]
        if more:
            labels_.append(tr_in("qz_more", "ar" if ar else "en"))

        def chosen(i):
            if more and i == len(chunk):
                nxt = self.ask_topic(pet, ar, page + 1)
                pet.win.after(150, lambda: pet.ask_choices(nxt["text"], nxt["choices"], nxt["on_choice"], seconds=90))
                return
            self.app.play_game("quiz", pet, cat=chunk[i][0], ask=False)
        return {"text": tr_in("qz_which", "ar" if ar else "en"), "choices": labels_, "on_choice": chosen}

    def picked_game(self, key, pet, ar):
        """A game picked from the 'what do you want to play' choices."""
        if key in TIMED_GAMES:
            out = self.ask_length(key, pet, ar)
        elif key == "quiz":
            out = self.ask_topic(pet, ar)
        else:
            self.app.play_game(key, pet)
            return
        pet.win.after(250, lambda: pet.ask_choices(out["text"], out["choices"], out["on_choice"], seconds=90))

    def weather(self, pet, text, msg, ar):
        if not has_any(msg, ["الجو", "الطقس", "الحراره", "درجه الحراره", "بتمطر", "weather", "temperature", "rain"]):
            return None
        app = self.app
        w = app.weather
        if not app.has_city():
            return "اختار مدينتك من الإضافات وأنا أقولك الجو 🌤" if ar else "Pick your city in Add-ons first 🌤"
        if not w:
            app.refresh_weather(force=True)
            return "ثانية بجيب الجو..." if ar else "One sec, getting the weather..."
        desc = tr_in("w_" + w["kind"], "ar" if ar else "en")
        cold = app.is_cold()
        if ar:
            t = f"الجو في {app.city_name()} دلوقتي {w['temp']:.0f}° و{desc}."
            t += " البس جاكيت 🧥" if cold else ""
            t += " خد شمسية ☔" if w.get("rain") else ""
        else:
            t = f"It's {w['temp']:.0f}° and {desc} in {app.city_name()}." + (" Wear a jacket 🧥" if cold else "")
        return t

    # --- topics from Wikipedia ---
    def topic(self, pet, text, msg, ar):
        m = re.search(r"(?:ابحث عن|ابحثلي عن|دورلي على|دور على|قولي عن|كلمني عن|احكيلي عن|ايه هو|ايه هي|مين هو|مين هي|"
                      r"تعرف ايه عن|عرفني ب|search for|tell me about|what is|what's|who is|who was)\s+(.+)", str(text),
                      re.IGNORECASE)
        if not m:
            return None
        q = m.group(1).strip(" ؟?!.")
        if len(q) < 2 or find_expression(q):
            return None
        lang = "ar" if ar else "en"

        def later():
            app = self.app
            if app.store.get("ai_key"):
                r_ = ai_reply(app.store, [("me", text)], app.persona(pet, lang))
                if r_:
                    return r_
            info = wiki_summary(q, lang)
            if not info:
                return (f"ملقتش حاجة عن «{q}» 😕 جرب تكتبها بطريقة تانية." if ar
                        else f"I couldn't find anything about \"{q}\" 😕")
            body = info["text"]
            if len(body) > 420:
                cut = body[:420]
                body = cut[:max(cut.rfind("."), cut.rfind("،"), 300)] + "…"
            return (f"دورت عن «{info['title']}» 🔎\n{body}" if ar else f"I looked up \"{info['title']}\" 🔎\n{body}")
        return {"text": (f"ثانية أدور عن «{q}»... 🔎" if ar else f"Let me look up \"{q}\"... 🔎"), "later": later}

    def give_topic(self, pet, text, msg, ar):
        m = re.search(r"(?:اتكلموا عن|اتكلموا في|خليهم يتكلموا عن|خليهم يتكلموا في|اتناقشوا في|اتناقشوا عن|"
                      r"talk about|discuss)\s+(.+)", str(text), re.IGNORECASE)
        if not m:
            return None
        topic = m.group(1).strip(" ؟?!.")
        if len(self.app.pets) < 2:
            return ("محتاج كاركترين على الديسكتوب عشان يتكلموا سوا. شغّل كاركتر تاني من صفحة الكاركترز 🙂" if ar
                    else "I need two characters on the desktop to talk. Turn on another one on the Characters page 🙂")
        self.app.give_topic(topic)
        return {"text": (f"تمام! هندور على «{topic}» ونتكلم فيه، اقعد اتفرج 🍿" if ar
                         else f"Okay! We'll look up \"{topic}\" and talk about it. Grab some popcorn 🍿")}

    def study(self, pet, text, msg, ar):
        app = self.app
        if getattr(app, "study", None):
            if has_any(msg, ["خلصت مذاكره", "خلصت المذاكره", "كفايه مذاكره", "stop studying", "done studying",
                             "قفل المذاكره"]):
                st = app.stop_study()
                mins = int((time.time() - st["start"]) / 60)
                return {"text": (f"عاش! ذاكرت {say_duration(mins * 60)} 👏 خد بريك تستاهله" if ar
                                 else f"Great! You studied {say_duration(mins * 60, False)} 👏 Take a break"),
                        "action": "dance"}
            if has_any(msg, ["هنت", "hint", "ساعدني", "اديني نصيحه", "اسالني", "سؤال من الملف", "نقطه مهمه"]):
                return {"text": app.study_hint() or ""} if app.study else None
            if has_any(msg, ["بذاكر ايه", "انا بذاكر ايه", "what am i studying", "الماده ايه"]):
                st = app.study
                subj = (st["subject"][0] if ar else st["subject"][1]) if st["subject"] else st["name"]
                return f"انت بتذاكر {subj} من ملف «{st['name']}» 📚" if ar else f"You're studying {subj} 📚"
        if has_any(msg, ["ذاكر معايا", "نذاكر سوا", "study with me", "let's study", "يلا نذاكر"]):
            return {"text": ("يلا بينا! ارمي عليا ملف الـ PDF اللي بتذاكره وأنا أقعد معاك وأديك هنتات 📚" if ar
                             else "Let's study! Drop the PDF you're studying on me and I'll keep you company 📚"),
                    "action": "sit"}
        return None


# ---------------------------------------------------------------------------
# A desktop character (a borderless, transparent window on top of everything)
# ---------------------------------------------------------------------------
class PetWindow:
    def __init__(self, app, name, slot=0):
        self.app = app
        self.name = name
        self.stopped = False
        self.scale = int(app.store.get("size", 4))
        self.win_w = max(380, 72 * self.scale)
        self.win_h = SPR_H * self.scale + BUBBLE_SPACE

        self.win = tk.Toplevel(app.root)
        borderless(self.win)
        self.win.attributes("-topmost", True)
        self.win.config(bg=TRANSBG)
        make_transparent(self.win)

        now = time.time()
        self.dragging = False
        self.falling = False
        self.chute = False
        self.meet = None
        self.hug = None
        self.perch = None             # {"hwnd", "rect"} while sitting on top of a window
        self.climb = None             # target y while climbing up to a window
        self.perch_until = 0.0
        self.follow_until = 0.0
        self.follow_cool = now + 10
        self.reminder = None
        self.hidden = False
        mons = app.mons or [work_area(self.win)]
        self.mon = (slot % len(mons)) if app.store.get("all_screens") else 0
        self.snow = [(random.random(), random.random(), random.uniform(0.5, 1.2)) for _ in range(14)]
        self.update_bounds()
        span = self.max_x - self.min_x
        self.x = self.min_x + span * random.uniform(0.1, 0.9)
        self.y = self.ground_y
        self.vy = 0.0
        self.dir = random.choice([-1, 1])
        self.look = 0
        self.next_look = now + 3
        self.mode = "idle"
        self.mode_until = now + 1 + slot
        self.target_x = self.x
        self.t = random.uniform(0, 3)
        self.bubble_text = ""
        self.bubble_until = 0.0
        self.question = None
        self.question_until = 0.0
        self.moved = False
        self.press_xy = (0, 0)
        self.win_start = (self.x, self.y)
        self.blink_until = 0.0
        self.next_blink = now + random.uniform(2, 4)
        self.wave_until = now + 2
        self.action = None
        self.action_until = 0.0
        self.meet_x = self.x
        self.arrived = False
        self.face_dir = 0
        self.meet_cooldown = now + 8
        self.awake_until = 0.0
        self.sleep_click = 0.0
        self.last_pose = "stand"
        self.chat_box = None
        self.chat_log = []
        self.chat_seen = 0.0
        self.chat_geo = None
        self.chat_side = 1
        self.click_job = None
        self.bubble_kind = "say"
        self.btns = []
        self.bubble_key = None
        self.bubble_t0 = 0.0
        self.hover_btn = None
        self.dizzy_until = 0.0
        self.confetti = None
        self.rain = [(random.random(), random.random(), random.uniform(0.7, 1.3)) for _ in range(16)]
        self.sprite_top = self.win_h - SPR_H * self.scale

        self.canvas = tk.Canvas(self.win, width=self.win_w, height=self.win_h,
                                bg=TRANSBG, highlightthickness=0)
        self.canvas.pack()
        self.move()
        self.canvas.bind("<ButtonPress-1>", self.on_press)
        self.canvas.bind("<B1-Motion>", self.on_drag)
        self.canvas.bind("<ButtonRelease-1>", self.on_release)
        self.canvas.bind("<Button-3>", self.on_right_click)
        if IS_MAC:
            self.canvas.bind("<Button-2>", self.on_right_click)
            self.canvas.bind("<Control-Button-1>", self.on_right_click)
        self.canvas.bind("<Double-Button-1>", self.on_double)
        self.canvas.bind("<Motion>", self.on_motion)
        enable_file_drop(self.canvas, self.on_files)
        self.build_menu()
        self.win.after(400 * slot + 300, self.introduce)
        self.win.after(TICK_MS + slot * 7, self.loop)

    @property
    def cfg(self):
        return self.app.store["characters"].get(self.name)

    def intro_line(self):
        store = self.app.store
        own = str((self.cfg or {}).get("intro") or "").strip()
        if own:
            return fill(own, name=self.name, user=user_word(store))
        return say_line("intro", store, name=self.name)

    def introduce(self):
        if self.stopped:
            return
        self.say(self.intro_line(), 6)
        self.wave_until = time.time() + 2.5
        play_sound(self.app.store, "hello")

    # ----- setup helpers -----
    def screen(self):
        mons = self.app.mons or [work_area(self.win)]
        if self.mon >= len(mons):
            self.mon = 0
        return mons[self.mon]

    def update_bounds(self):
        left, _top, right, bottom = self.screen()
        margin = (self.win_w - SPR_W * self.scale) // 2
        if self.perch:
            l, t, r, _b = self.perch["rect"]
            self.min_x = max(left, l) - margin
            self.max_x = max(self.min_x, min(right, r) - self.win_w + margin)
            self.ground_y = t - self.win_h + 6 * self.scale
        else:
            self.min_x = left - margin
            self.max_x = max(self.min_x, right - self.win_w + margin)
            self.ground_y = bottom - self.win_h
        if (hasattr(self, "y") and not self.dragging and not self.falling and self.meet is None
                and self.climb is None and abs(self.y - self.ground_y) > 1):
            self.y = self.ground_y
            self.x = min(max(self.x, self.min_x), self.max_x)
            self.move()

    def all_bounds(self):
        """Left / right limits over every screen (used while dragging)."""
        mons = self.app.mons or [self.screen()]
        margin = (self.win_w - SPR_W * self.scale) // 2
        return min(m[0] for m in mons) - margin, max(m[2] for m in mons) - self.win_w + margin

    def settle_monitor(self):
        """Picks the screen the character was dropped on, without snapping it to the ground
        (so a drop from high up still falls, with a parachute when it's high enough)."""
        mons = self.app.mons or [self.screen()]
        cx = self.x + self.win_w / 2
        cy = self.y + self.win_h
        self.mon = monitor_index(mons, cx, cy)
        was = self.dragging
        self.dragging = True
        try:
            self.update_bounds()
        finally:
            self.dragging = was
        self.x = min(max(self.x, self.min_x), self.max_x)

    # ----- perching on top of a window -----
    def start_perch(self, hwnd, rect):
        if self.meet:
            self.app.end_meet(self.meet, quiet=True)
        l, t, r, _b = rect
        self.mon = monitor_index(self.app.mons or [self.screen()], (l + r) / 2, t + 10)
        self.perch = {"hwnd": hwnd, "rect": rect}
        self.update_perch_target()
        self.x = min(max(self.x, self.min_x), self.max_x)
        self.climb = self.ground_y
        self.perch_until = time.time() + random.uniform(40, 90)
        self.action = None
        play_sound(self.app.store, "jump")

    def update_perch_target(self):
        left, _top, right, _bottom = self.screen()
        margin = (self.win_w - SPR_W * self.scale) // 2
        l, t, r, _b = self.perch["rect"]
        self.min_x = max(left, l) - margin
        self.max_x = max(self.min_x, min(right, r) - self.win_w + margin)
        self.ground_y = t - self.win_h + 6 * self.scale

    def leave_perch(self, fall=True, quiet=False):
        if not self.perch:
            return
        self.perch = None
        self.climb = None
        if not fall:
            self.update_bounds()
        else:
            left, _top, right, bottom = self.screen()
            margin = (self.win_w - SPR_W * self.scale) // 2
            self.min_x = left - margin
            self.max_x = max(self.min_x, right - self.win_w + margin)
            self.ground_y = bottom - self.win_h
            self.falling = True
            self.chute = self.ground_y - self.y > PARACHUTE_HEIGHT
            self.vy = 0.0
            if self.chute:
                play_sound(self.app.store, "pop")
            if not quiet:
                self.say(say_line("perch_fall", self.app.store), 2.5)

    def check_perch(self):
        """Called every few seconds: follow the window if it moved, fall if it closed or went full size."""
        if not self.perch:
            return
        hwnd = self.perch["hwnd"]
        rect = window_rect(hwnd) if window_ok(hwnd) else None
        if rect is None or rect[2] - rect[0] < SPR_W * self.scale:
            self.leave_perch()
            return
        if rect != self.perch["rect"]:
            dx = rect[0] - self.perch["rect"][0]
            self.perch["rect"] = rect
            self.update_perch_target()
            if self.climb is None and not self.dragging:
                self.x = min(max(self.x + dx, self.min_x), self.max_x)
                self.y = self.ground_y
                self.move()

    def build_menu(self):
        self.mood_menu = tk.Menu(self.win, tearoff=0)
        self.outfit_menu = tk.Menu(self.win, tearoff=0)
        m = self.menu = tk.Menu(self.win, tearoff=0)
        m.add_command(label=T("m_chat"), command=self.open_chat)
        m.add_command(label=T("m_focus_n", m=self.app.store.get("focus_min", 25)), command=self.app.start_focus)
        m.add_command(label=T("m_stop_focus"), command=self.app.stop_focus)
        m.add_command(label=T("m_ask"), command=self.ask_question)
        m.add_separator()
        m.add_command(label=T("m_dance"), command=lambda: self.do_action("dance", 6))
        m.add_command(label=T("m_wave"), command=lambda: self.do_action("wave", 2))
        m.add_command(label=T("m_jump"), command=lambda: self.do_action("jump", 1.6))
        m.add_command(label=T("m_nap"), command=lambda: self.do_action("sleep", 25))
        m.add_command(label=T("m_meet"), command=lambda: self.app.force_meet(self))
        m.add_command(label=T("m_perch"), command=lambda: self.app.perch_now(self))
        m.add_command(label=T("m_game"), command=lambda: self.app.play_game("coffee", self))
        m.add_cascade(label=T("m_mood"), menu=self.mood_menu)
        m.add_cascade(label=T("m_outfit"), menu=self.outfit_menu)
        self.addon_menu = tk.Menu(self.win, tearoff=0)
        self.task_menu = tk.Menu(self.win, tearoff=0)
        m.add_cascade(label=T("m_addons"), menu=self.addon_menu)
        m.add_separator()
        m.add_command(label=T("m_studio"), command=self.app.open_studio)
        m.add_command(label=T("m_hide_one"), command=lambda: self.app.set_on_desktop(self.name, False))
        m.add_command(label=T("m_hide_all"), command=self.app.stop_pets)
        m.add_command(label=T("m_quit"), command=self.app.quit_app)

    def build_addon_menu(self):
        am, tm = self.addon_menu, self.task_menu
        am.delete(0, "end")
        tm.delete(0, "end")
        add = self.app.store["addons"]
        if add.get("games", True):
            am.add_command(label=T("m_xo"), command=lambda: self.app.open_xo(self))
            am.add_command(label=T("m_bug"), command=lambda: self.app.play_game("bugs", self))
            am.add_command(label=T("m_game"), command=lambda: self.app.play_game("coffee", self))
            am.add_separator()
        if add.get("todo", True):
            open_tasks = [(i, t) for i, t in enumerate(self.app.store["todos"]) if not t["done"]][:10]
            if not open_tasks:
                tm.add_command(label=T("no_tasks"), state="disabled")
            for i, t in open_tasks:
                tm.add_command(label="☐  " + t["text"][:40], command=lambda i=i: self.app.toggle_todo(i))
            am.add_cascade(label=T("m_tasks"), menu=tm)
        if add.get("weather", True):
            am.add_command(label=T("m_weather"), command=lambda: self.app.tell_weather(self))
        if add.get("prayer", True):
            am.add_command(label=T("m_prayer"), command=lambda: self.app.tell_prayer(self))

    def build_outfit_menu(self):
        self.outfit_menu.delete(0, "end")
        outfits = (self.cfg or {}).get("outfits", {})
        if not outfits:
            self.outfit_menu.add_command(label=T("no_outfits"), state="disabled")
        for name in outfits:
            self.outfit_menu.add_command(label=name, command=lambda n=name: self.app.wear_outfit(self.name, n))

    def build_mood_menu(self):
        self.mood_menu.delete(0, "end")
        sl = speech(self.app.store)
        mark = lambda n: ("● " if self.app.manual == n else "    ")
        self.mood_menu.add_command(label=mark(None) + T("auto"), command=lambda: self.app.set_manual(None))
        self.mood_menu.add_separator()
        for m in self.app.store["moods"]:
            self.mood_menu.add_command(label=mark(m["name"]) + mood_title(m, sl),
                                       command=lambda n=m["name"]: self.app.set_manual(n))

    def destroy(self):
        self.stopped = True
        self.close_chat()
        try:
            self.win.destroy()
        except tk.TclError:
            pass

    def move(self):
        self.win.geometry(f"{self.win_w}x{self.win_h}+{int(self.x)}+{int(self.y)}")

    def allowed(self, pose):
        acts = (self.cfg or {}).get("actions", {})
        if pose in ACTION_KEYS and pose != "walk" and not acts.get(pose, True):
            return "walk" if acts.get("walk", True) else "stand"
        return pose

    def available(self, now):
        cfg = self.cfg or {}
        return (not self.stopped and self.meet is None and not self.dragging and not self.falling
                and self.action is None and self.question is None and cfg.get("social", True)
                and now >= self.meet_cooldown and self.app.phase != "focus" and not self.perch
                and self.hug is None and not self.app.game and not self.hidden
                and self.app.mood.get("pose") in ("walk", "stand"))

    # ----- talking -----
    def say(self, text, seconds=4, kind="say"):
        if text:
            self.bubble_text = text
            self.bubble_until = time.time() + seconds
            self.bubble_kind = kind

    def ask_question(self):
        st = self.app.store
        pool = st.get("questions", {}).get(pick_lang(st.get("questions_lang", "speech"), st), [])
        if pool:
            self.question = random.choice(pool)
            self.question_until = time.time() + 30

    def answer(self, yes):
        self.answer_choice(0 if yes else 1)

    def answer_choice(self, i):
        q = self.question
        self.question = None
        if not q:
            return
        if isinstance(q, dict):
            try:
                q["cb"](i)
            except Exception:
                log_error()
            return
        self.say(q[1] if i == 0 else q[2], 5, kind="good" if i == 0 else "say")
        if i == 0:
            self.wave_until = time.time() + 1.5

    def ask_choices(self, text, choices, cb, seconds=300):
        self.question = {"text": text, "choices": choices, "cb": cb}
        self.question_until = time.time() + seconds
        self.wave_until = time.time() + 2

    def celebrate(self, text=None):
        cols = [PAL[k] for k in ("mauve", "pink", "peach", "yellow", "green", "sky", "red")]
        self.confetti = (time.time(), [(random.uniform(-1.3, 1.3), random.uniform(-2.8, -1.2), random.choice(cols),
                                        random.uniform(0, 6)) for _ in range(28)])
        self.do_action("dance", 3)
        if text:
            self.say(text, 5, kind="good")
        play_sound(self.app.store, "done")

    def make_dizzy(self):
        if self.dizzy_until > time.time() or self.last_pose == "sleep":
            return
        self.dizzy_until = time.time() + 3.5
        self.say(say_line("dizzy", self.app.store), 3)
        play_sound(self.app.store, "miss")

    def on_double(self, e):
        if self.click_job:
            self.win.after_cancel(self.click_job)
            self.click_job = None
        self.app.last_touch = time.time()
        if not self.app.store["addons"].get("shake", True) or self.last_pose == "sleep":
            return
        if self.meet:
            self.app.end_meet(self.meet, quiet=True)
        self.do_action("jump", 1.6)
        self.say(say_line("dbl", self.app.store), 1.8)

    def _single_click(self):
        self.click_job = None
        if time.time() < getattr(self, "ring_until", 0):
            self.ring_until = 0
            return
        self.open_chat()

    def on_files(self, paths):
        try:
            self._on_files(paths)
        except Exception:
            log_error()
            self.say("📄 ...", 3, kind="info")

    def _on_files(self, paths):
        store = self.app.store
        if not store["addons"].get("files", True) or not paths:
            return
        if len(paths) == 1 and file_kind(paths[0]) == "pdf":
            self.app.start_study(self, paths[0])
            return
        if len(paths) == 1 and file_kind(paths[0]) == "image" and store.get("ai_key"):
            self.app.solve_image(self, paths[0])
            return
        if len(paths) > 1:
            text = say_line("file_many", store, n=len(paths))
        else:
            p = paths[0]
            kind = file_kind(p)
            name = os.path.basename(p.rstrip("\\/")) or p
            short = name if len(name) <= 30 else name[:27] + "…"
            text = say_line("file_" + kind, store, name=short)
            if "{name}" not in str(SAY.get("file_" + kind, {})):
                text += "\n📄 " + short
        self.do_action("jump", 1.2)
        self.say(text, 7, kind="info")
        play_sound(store, "pop")

    def do_action(self, pose, seconds):
        if pose == "focus":
            self.app.start_focus()
            return
        if self.meet:
            self.app.end_meet(self.meet, quiet=True)
        if pose != "jump":
            pose = self.allowed(pose)
        self.action = pose
        self.action_until = time.time() + seconds
        if pose == "jump":
            play_sound(self.app.store, "jump")
        if pose != "sleep":
            self.awake_until = max(self.awake_until, self.action_until)

    # ----- mouse -----
    def on_press(self, e):
        self.app.last_touch = time.time()
        if self.app.game and self.app.game["pet"] is self:
            return
        self.dragging = True
        self.moved = False
        self.press_xy = (e.x_root, e.y_root)
        self.win_start = (self.x, self.y)

    def on_drag(self, e):
        dx = e.x_root - self.press_xy[0]
        dy = e.y_root - self.press_xy[1]
        if not self.dragging:
            return
        if abs(dx) > 4 or abs(dy) > 4:
            if not self.moved and self.meet:
                self.app.end_meet(self.meet, quiet=True)
            if not self.moved and self.perch:
                self.leave_perch(fall=False, quiet=True)
            self.hug = None
            self.moved = True
        if self.moved:
            self.falling = self.chute = False
            lo, hi = self.all_bounds()
            self.x = min(max(self.win_start[0] + dx, lo), hi)
            self.y = max(-self.sprite_top, min(self.win_start[1] + dy, self.ground_y))
            self.target_x = self.x
            self.move()

    def on_release(self, e):
        if not self.dragging:
            return
        self.dragging = False
        if self.moved:
            self.settle_monitor()
            if self.y < self.ground_y - 1:
                self.falling = True
                self.chute = self.ground_y - self.y > PARACHUTE_HEIGHT
                self.vy = 0.0
                if self.chute:
                    play_sound(self.app.store, "pop")
            else:
                self.y = self.ground_y
                self.move()
                self.app.check_drop(self)
            return
        if self.reminder:
            self.reminder = None
            self.wave_until = time.time() + 1.2
            return
        if self.question:
            for rect, i in self.btns:
                if rect[0] <= e.x <= rect[2] and rect[1] <= e.y <= rect[3]:
                    self.answer_choice(i)
                    return
        if e.y < self.sprite_top - 4:
            return
        now = time.time()
        if self.last_pose == "sleep":                # sleeping: first click tells you, second wakes it up
            if now - self.sleep_click < 6:
                self.sleep_click = 0.0
                self.action = None
                self.awake_until = now + 40
                self.wave_until = now + 1.8
                self.say(say_line("wake", self.app.store), 3)
            else:
                self.sleep_click = now
                self.say(say_line("sleeping", self.app.store), 4)
            return
        self.wave_until = now + 1.2
        if self.click_job:
            self.win.after_cancel(self.click_job)
        self.click_job = self.win.after(250, self._single_click)

    def on_right_click(self, e):
        self.app.last_touch = time.time()
        self.build_menu()
        self.build_mood_menu()
        self.build_outfit_menu()
        self.build_addon_menu()
        self.menu.tk_popup(e.x_root, e.y_root)

    # ----- chat -----
    CHAT_W, CHAT_H = 350, 260

    def open_chat(self):
        """A small chat window next to the character: your messages, its replies and what it does."""
        if self.chat_box is not None:
            self.close_chat()
            return
        app = self.app
        sl = speech(app.store)
        ar = sl == "ar"
        start, end = ("right", "left") if ar else ("left", "right")
        box = tk.Toplevel(self.win)
        self.chat_box = box
        borderless(box)
        box.attributes("-topmost", True)
        box.config(bg=ACCENT)
        inner = tk.Frame(box, bg=CARD)
        inner.pack(fill="both", expand=True, padx=2, pady=2)
        head = tk.Frame(inner, bg=ACCENT)
        head.pack(fill="x")
        img = app.sprites.get(app.dress(self.cfg or {}), "stand", 0, CALM_FACE, 0, False, False, 1, None)
        box._img = img
        tk.Label(head, image=img, bg=ACCENT).pack(side=start, padx=(8, 4), pady=4)
        tk.Label(head, text=tr_in("chat_with", sl, name=self.name), bg=ACCENT, fg=ON_ACCENT,
                 font=("Segoe UI Semibold", 11)).pack(side=start)
        close = tk.Label(head, text="✕", bg=ACCENT, fg=ON_ACCENT, font=(UI_FONT, 12, "bold"), cursor="hand2",
                         padx=10)
        close.pack(side=end)
        close.bind("<Button-1>", lambda e: self.close_chat())
        foot = tk.Frame(inner, bg=CARD)
        foot.pack(side="bottom", fill="x", padx=8, pady=(4, 6))
        tk.Label(foot, text=tr_in("chat_tip", sl), bg=CARD, fg=MUTED, font=(UI_FONT, 8)).pack(side=end)
        row = tk.Frame(inner, bg=CARD)
        row.pack(side="bottom", fill="x", padx=8, pady=(4, 0))
        send_btn = tk.Label(row, text="➤" if not ar else "◀", bg=ACCENT, fg=ON_ACCENT, font=(SYMBOL_FONT, 13),
                            padx=10, pady=4, cursor="hand2")
        send_btn.pack(side=end, padx=(6, 0) if not ar else (0, 6))
        entry = tk.Entry(row, justify="right" if ar else "left", font=(AR_FONT, 12), bg=INPUT, fg=TEXT,
                         insertbackground=TEXT, relief="flat", highlightthickness=2, highlightbackground=BORDER,
                         highlightcolor=ACCENT, selectbackground=ACCENT, selectforeground=ON_ACCENT)
        entry.pack(side=start, fill="x", expand=True, ipady=5)
        hint = tk.Label(row, text=tr_in("chat_ph", sl), bg=INPUT, fg=MUTED, font=(AR_FONT, 10))
        hint.place(in_=entry, relx=1.0 if ar else 0.0, rely=0.5, x=-8 if ar else 8, anchor="e" if ar else "w")
        hint.bind("<Button-1>", lambda e: entry.focus_set())
        log = tk.Text(inner, bg=CARD, fg=TEXT, relief="flat", bd=0, wrap="word", font=(AR_FONT, 11), padx=10,
                      pady=8, highlightthickness=0, cursor="arrow", height=6)
        log.pack(fill="both", expand=True)
        me_side, pet_side = ("left", "right") if ar else ("right", "left")
        log.tag_configure("who_me", justify=me_side, foreground=MUTED, font=(UI_FONT, 8), spacing1=6)
        log.tag_configure("who_pet", justify=pet_side, foreground=MUTED, font=(UI_FONT, 8), spacing1=6)
        log.tag_configure("me", justify=me_side, background=ACCENT_SOFT, foreground=TEXT, spacing3=2,
                          lmargin1=40 if me_side == "right" else 0, lmargin2=40 if me_side == "right" else 0,
                          rmargin=0 if me_side == "right" else 40)
        log.tag_configure("pet", justify=pet_side, background=TILE, foreground=TEXT, spacing3=2,
                          lmargin1=40 if pet_side == "right" else 0, lmargin2=40 if pet_side == "right" else 0,
                          rmargin=0 if pet_side == "right" else 40)
        log.tag_configure("act", justify=pet_side, foreground=ACCENT, font=(UI_FONT, 9, "italic"))
        self.chat_widgets = {"log": log, "entry": entry, "hint": hint, "lang": sl}
        for who, text in self.chat_log[-20:]:
            self.chat_add(who, text, scroll=False)
        log.see("end")
        log.config(state="disabled")
        self.chat_seen = time.time()
        self.place_chat(force=True)

        def typed(_=None):
            self.chat_seen = time.time()
            if entry.get():
                hint.place_forget()
            else:
                hint.place(in_=entry, relx=1.0 if ar else 0.0, rely=0.5, x=-8 if ar else 8,
                           anchor="e" if ar else "w")

        def send(_=None):
            text = entry.get().strip()
            entry.delete(0, "end")
            typed()
            if not text:
                return
            self.handle_message(text)

        entry.bind("<KeyRelease>", typed)
        entry.bind("<Return>", send)
        entry.bind("<Escape>", lambda e: self.close_chat())
        send_btn.bind("<Button-1>", send)
        box.after(30, lambda: focus_window(entry))
        box.after(200, lambda: focus_window(entry))

    def handle_message(self, text, on_reply=None):
        """Answers a message from you (chat box, studio talk bar...). on_reply(text) gets each reply."""
        app = self.app
        store = app.store
        # answer in the language you wrote in (Arabic letters -> Arabic, Latin letters -> English)
        sl = "ar" if has_ar(text) else ("en" if re.search(r"[A-Za-z]{2}", text) else speech(store))
        stats_today(store)["chats"] += 1
        self.chat_log.append(("me", text))
        self.chat_add("me", text)
        self.say("...", 0.8)
        out = app.brain.reply(self, text, sl)

        def show(reply, actions=(), choices=None, on_choice=None):
            if self.stopped or not reply:
                return
            if choices:
                self.ask_choices(reply, choices, on_choice or (lambda i: None), seconds=60)
            else:
                self.say(reply, max(6, min(16, len(reply) / 9)))
            self.chat_log.append(("pet", reply))
            self.chat_add("pet", reply)
            for a in list(actions)[:1]:
                self.do_action(a, {"sleep": 25, "dance": 6, "wave": 2, "jump": 1.6}.get(a, 8))
                self.chat_add("act", ACTION_EMO.get(a, "✨") + " " + lab("action", a)
                              if a in LABELS["action"] else ACTION_EMO.get(a, "✨"))
            if on_reply:
                try:
                    on_reply(reply)
                except Exception:
                    log_error()

        def run_later(fn):
            box = {}

            def work():
                try:
                    box["r"] = fn()
                except Exception:
                    log_error()
                    box["r"] = None

            def wait():
                if "r" not in box:
                    self.win.after(300, wait)
                    return
                if box["r"]:
                    show(box["r"])
            threading.Thread(target=work, daemon=True).start()
            self.win.after(300, wait)

        if out:
            acts = [out["action"]] if out.get("action") else []
            self.win.after(450, lambda: show(out["text"], acts, out.get("choices"), out.get("on_choice")))
            if out.get("do"):
                self.win.after(900, out["do"])
            if out.get("later"):
                run_later(out["later"])
            return
        raw, score = chat_reply_scored(store["chat"], text, sl)
        if store.get("ai_key") and score < 0.8:             # the AI answers what the built-in bank doesn't know
            self.win.after(200, lambda: self.say("💭 ...", 6))
            hist = [(w, t) for w, t in self.chat_log[-10:] if w in ("me", "pet")]
            run_later(lambda: ai_reply(store, hist, app.persona(self, sl)) or render_reply(
                raw, self.name, mood_title(app.mood, sl), user_word(store))[0])
            return
        reply, actions = render_reply(raw, self.name, mood_title(app.mood, sl), user_word(store))
        self.win.after(500, lambda: show(reply, actions))

    def chat_add(self, who, text, scroll=True):
        w = getattr(self, "chat_widgets", None)
        if not w or self.chat_box is None:
            return
        log = w["log"]
        log.config(state="normal")
        if who == "act":
            log.insert("end", text + "\n", "act")
        else:
            label = tr_in("you_word", w["lang"]) if who == "me" else self.name
            log.insert("end", label + "\n", "who_" + ("me" if who == "me" else "pet"))
            log.insert("end", " " + text + " \n", who)
        log.config(state="disabled")
        if scroll:
            log.see("end")

    def place_chat(self, force=False):
        box = self.chat_box
        if box is None:
            return
        W, H = self.CHAT_W, self.CHAT_H
        left, top, right, _bottom = self.screen()
        sx = self.x + self.win_w / 2
        half = SPR_W * self.scale / 2
        if sx + half + 16 + W <= right:
            x, self.chat_side = sx + half + 16, 1
        else:
            x, self.chat_side = max(left, sx - half - 16 - W), -1
        y = max(top, self.y + self.win_h - H)
        geo = f"{W}x{H}+{int(x)}+{int(y)}"
        if force or geo != self.chat_geo:
            try:
                box.geometry(geo)
            except tk.TclError:
                pass
            self.chat_geo = geo

    def close_chat(self):
        box = self.chat_box
        self.chat_box = None
        self.chat_geo = None
        self.chat_widgets = None
        if box is not None:
            try:
                box.destroy()
            except tk.TclError:
                pass

    # ----- behaviour -----
    def crowded(self, x, gap=None):
        """True if another character (or a meeting table) is already at x on this screen."""
        gap = gap if gap is not None else 40 * self.scale
        for p in self.app.pets.values():
            if p is self or p.hidden or p.mon != self.mon:
                continue
            if self.meet and p in (self.meet["a"], self.meet["b"]):
                continue
            px = p.meet_x if p.meet else (p.target_x if p.mode == "walk" else p.x)
            need = gap * (1.6 if p.meet else 1.0)
            if abs(px - x) < need:
                return True
        return False

    def pick_target(self):
        for _ in range(12):
            tx = random.uniform(self.min_x, self.max_x)
            if abs(tx - self.x) > 160 and not self.crowded(tx):
                return tx
        return random.uniform(self.min_x, self.max_x)

    def patrol(self, speed):
        """A walk action really walks: the pet moves along the screen and turns back at the edges."""
        nx = self.x + 1.4 * max(speed, 0.5) * self.scale / 4 * self.dir
        if nx <= self.min_x or nx >= self.max_x:
            self.dir = -self.dir
            nx = min(max(nx, self.min_x), self.max_x)
        self.x = nx
        self.move()

    def walk_to(self, tx, speed):
        step = 1.4 * max(speed, 0.5) * self.scale / 4
        if abs(tx - self.x) <= step:
            self.x = tx
            self.move()
            return True
        self.dir = 1 if tx > self.x else -1
        self.x += step * self.dir
        self.move()
        return False

    def wander(self, now, base, speed):
        if self.mode == "walk":
            if self.walk_to(self.target_x, speed):
                self.mode = "idle"
                self.mode_until = now + random.uniform(1.0, 3.0) * (2 if base == "stand" else 1)
                self.look = 0
                return "stand"
            return "walk"
        if self.mode != "idle":
            self.mode = "idle"
            self.mode_until = now + random.uniform(1, 2.5)
        if now >= self.mode_until:
            self.mode = "walk"
            self.target_x = self.pick_target()
        return "stand"

    def sit_cycle(self, now, speed):
        if self.mode == "walk":
            pose = self.wander(now, "walk", speed)
            if self.mode == "walk":
                return pose
        if self.mode != "sit":
            if self.crowded(self.x):                     # someone is already sitting here: find a free spot
                self.mode = "walk"
                self.target_x = self.pick_target()
                return "walk"
            self.mode = "sit"
            self.mode_until = now + random.uniform(45, 90)
        if now >= self.mode_until:
            self.mode = "walk"
            self.target_x = self.pick_target()
            return "walk"
        return "sit"

    def meet_pose(self, speed):
        m = self.meet
        partner = m["b"] if m["a"] is self else m["a"]
        self.face_dir = 1 if partner.x > self.x else -1
        if m["phase"] == "approach":
            if self.walk_to(self.meet_x, max(speed, 1.2)):
                self.arrived = True
                return "stand"
            return "walk"
        if m["phase"] == "greet":
            return self.allowed("wave")
        return self.allowed("chill")

    def loop(self):
        if self.stopped:
            return
        try:
            self.step()
        except Exception:
            log_error()
        if not self.stopped:
            self.win.after(TICK_MS, self.loop)

    def step(self):
        cfg = self.cfg
        if cfg is None:
            self.app.remove_pet(self.name)
            return
        app = self.app
        store = app.store
        now = time.time()
        self.t += TICK_MS / 1000.0
        if self.hidden:
            return
        mood = app.mood
        speed = float(mood.get("speed", 1.0) or 1.0) * float(cfg.get("speed", 1.0) or 1.0)
        if app.lowbat:
            speed *= 0.55
        if self.chat_box is not None:
            self.place_chat()
            if now - self.chat_seen > 150:
                self.close_chat()
        if app.phase == "focus":
            base_name = "sit"
        elif app.phase == "break":
            base_name = "walk"
        else:
            base_name = mood.get("pose", "walk")
        if base_name == "sleep" and now < self.awake_until:
            base_name = "walk"
        base = self.allowed(base_name)
        wander_on = store.get("wander", True) and cfg["actions"].get("walk", True)
        game = app.game if app.game and app.game["pet"] is self else None

        if self.dragging and self.moved:
            pose = "held"
        elif self.climb is not None:
            self.y = max(self.climb, self.y - 7 * self.scale / 4)
            self.move()
            pose = "jump"
            if self.y <= self.climb:
                self.y = self.climb
                self.climb = None
                self.move()
                self.say(say_line("perch", store), 3)
        elif self.falling:
            if self.chute:
                self.vy = 1.3 * self.scale / 4
                self.x = min(max(self.x + math.sin(self.t * 2.2) * 0.8, self.min_x), self.max_x)
            else:
                self.vy += 1.6 * self.scale / 4
            self.y = min(self.ground_y, self.y + self.vy)
            self.move()
            pose = "chute" if self.chute else "held"
            if self.y >= self.ground_y:
                self.falling = False
                play_sound(store, "land")
                if self.chute:
                    self.say(say_line("landing", store), 2.5)
                    self.wave_until = now + 1.5
                else:
                    self.say(say_line("oof", store), 1.5)
                self.chute = False
                app.check_drop(self)
        elif now < self.dizzy_until:
            pose = "stand"
        elif app.shooter_game(self):
            pose = "stand"
            self.look = 1 if app.pointer[0] > self.x + self.win_w / 2 else -1
        elif self.chat_box is not None and not (self.action and now < self.action_until) and not game:
            pose = "stand"
        elif game:
            pose = self.game_step(now, game)
        elif self.hug:
            h = self.hug
            partner = h["partner"]
            if now >= h["until"] or partner.stopped:
                self.hug = None
                self.mode, self.mode_until = "idle", now + 1.5
                pose = "stand"
            else:
                self.face_dir = 1 if partner.x > self.x else -1
                pose = "hug" if h["kind"] == "hug" else "dance"
        elif self.meet:
            pose = self.meet_pose(speed)
        elif self.action and now < self.action_until:
            pose = self.action
            if pose == "walk":
                self.patrol(speed)
        elif self.perch:
            if now >= self.perch_until:
                self.leave_perch(quiet=True)
                pose = "held"
            else:
                pose = "perch"
        else:
            if self.action:
                self.action = None
                self.mode, self.mode_until = "idle", now + 1
            pose = None
            studying = getattr(app, "study", None) and app.study.get("pet") is self
            desk = studying or (app.typing_fast and store["addons"].get("typing", True)
                                and cfg["actions"].get("sit", True) and base in ("walk", "stand", "chill", "sit"))
            if desk:                                   # typing: sit at the desk, don't move
                self.mode, self.mode_until = "idle", now + 2
                self.follow_until = 0
                pose = "sit"
            if pose is None and base in ("walk", "stand") and wander_on and store.get("follow_mouse", True):
                pose = self.follow_step(now)
            if pose is None:
                if base in ("walk", "stand"):
                    pose = self.wander(now, base, speed) if wander_on else "stand"
                elif base == "sit":
                    pose = "sit" if (app.phase == "focus" or not wander_on) else self.sit_cycle(now, speed)
                else:
                    pose = base
            if (app.typing_fast and store["addons"].get("typing", True) and pose in ("walk", "stand", "chill")
                    and cfg["actions"].get("sit", True)):
                pose = "sit"
        if (now < self.wave_until and pose in ("stand", "walk") and not self.dragging
                and cfg["actions"].get("wave", True)):
            pose = "wave"
        self.last_pose = pose

        if self.question and now >= self.question_until:
            self.question = None
        every = float(store.get("lines_every", 4) or 0) * 60 / max(0.2, float(cfg.get("chatty", 1.0) or 0.2))
        if not hasattr(self, "next_line"):
            self.next_line = now + random.uniform(20, 60)
        if (every > 0 and now >= self.next_line and pose != "sleep" and app.phase != "focus" and self.meet is None
                and now >= self.bubble_until and self.question is None and not self.falling and not game):
            self.next_line = now + every * random.uniform(0.75, 1.25)
            sl = pick_lang(store.get("lines_lang", "speech"), store)
            extra = []
            if app.season and random.random() < 0.3:
                extra = SAY.get(app.season, {}).get(sl, [])
            self.say(pick(extra or (by_lang(store["lines"], sl) + by_lang(mood.get("lines"), sl))))

        if now >= self.next_blink:
            self.blink_until = now + 0.13
            self.next_blink = now + random.uniform(2.5, 5)
        if now >= self.next_look:
            self.look = random.choice([0, 0, -1, 1])
            self.next_look = now + random.uniform(2, 5)

        if pose == "walk":
            direction = self.dir
        elif self.chat_box is not None and pose == "stand":
            direction = self.chat_side
        elif self.meet or self.hug:
            direction = self.face_dir
        elif pose in ("sit", "held", "chute", "perch", "catch", "jump"):
            direction = 0
        else:
            direction = self.look
        hp = (bool(mood.get("headphones")) and pose not in ("sleep", "sit") and app.phase != "focus"
              and self.action is None and not game)
        notes = hp or (pose == "dance" and app.music_on)
        frame = frame_for(pose, self.t * (2 if pose == "sit" and app.typing_fast else 1), speed)
        self.draw(now, pose, frame, app.face_for(self, mood, now), direction, hp, notes)

    def follow_step(self, now):
        """Walks after the mouse pointer for a few seconds when it moves near the character."""
        app = self.app
        px, py = app.pointer
        cx = self.x + self.win_w / 2
        if now < self.follow_until:
            if now - app.pointer_moved > 2.5:
                self.follow_until = 0
                return None
            tx = min(max(px - self.win_w / 2, self.min_x), self.max_x)
            if abs(tx - self.x) < 6 * self.scale:
                self.dir = 1 if px > cx else -1
                return "stand"
            self.walk_to(tx, 1.8)
            return "walk"
        near = (abs(px - cx) < 70 * self.scale and self.y + self.sprite_top - 60 * self.scale < py
                < self.y + self.win_h + 20)
        if near and now >= self.follow_cool and now - app.pointer_moved < 0.6 and self.mode != "sit":
            self.follow_until = now + 5
            self.follow_cool = now + 35
            if random.random() < 0.35:
                self.say(say_line("follow", app.store), 2)
            return "stand"
        return None

    def game_step(self, now, g):
        px, _py = self.app.pointer
        tx = min(max(px - self.win_w / 2, self.min_x), self.max_x)
        arrived = self.walk_to(tx, 4.2)
        mouth = self.y + self.sprite_top
        for cup in g["cups"]:
            if abs(cup["x"] - (self.x + self.win_w / 2)) < 30 * self.scale and mouth - 140 < cup["y"] < mouth + 20:
                return "catch"
        return "stand" if arrived else "walk"

    # ----- drawing -----
    def draw(self, now, pose, frame, face, direction, headphones, notes):
        c = self.canvas
        cfg = self.cfg
        app = self.app
        # skip the redraw when the picture would be exactly the same (most frames while standing or sitting)
        animated = (notes or self.confetti or self.hug or now < self.dizzy_until or app.raining() or app.season
                    or app.timers or now < getattr(self, "ring_until", 0) or getattr(app, "chicken", None)
                    or (app.night_on and pose == "walk")
                    or pose in ("chute", "sleep", "held") or app.game or app.bugs or app.focus_end
                    or getattr(self, "props_anim", False))
        bub = None
        if self.reminder or self.question or now < self.bubble_until:
            age = now - self.bubble_t0
            typing_ = app.store.get("bubble_type", True) and age < len(str(self.bubble_text or "")) / 42 + 0.4
            bub = (self.bubble_key, self.hover_btn, int(age * 40) if (age < 0.3 or typing_) else -1,
                   int((self.bubble_until - now) * 4) if app.store.get("bubble_timer", True) else 0)
        sig = (pose, frame, tuple(sorted(face.items())), direction, now < self.blink_until,
               now < self.bubble_until and int(self.t * 8) % 2 == 0, bub, app.night_on and int(self.t * 3),
               self.meet and self.meet.get("phase"), cfg.get("show_name") if cfg else None, self.x if self.meet else 0,
               getattr(self, "props_key", None))
        if not animated and sig == getattr(self, "_last_sig", None):
            return
        self._last_sig = sig
        c.delete("all")
        talking = now < self.bubble_until and pose != "sleep"
        img = app.sprites.get(app.dress(cfg), pose, frame, face, direction, now < self.blink_until,
                              talking and int(self.t * 8) % 2 == 0, self.scale, TRANSPARENT, headphones)
        cx = self.win_w // 2 + (int(math.sin(self.t * 16) * 3) if now < self.dizzy_until else 0)
        u = self.scale
        outdoor = pose in ("walk", "stand", "wave", "dance", "catch") and not self.perch
        m = self.meet
        if m and m["phase"] == "chill" and m["a"] is self:      # the table between the two chairs
            partner = m["b"]
            mid = (self.x + partner.x) / 2 - self.x + cx
            c.create_image(mid, self.win_h, image=app.sprites.table(self.scale, TRANSPARENT), anchor="s")
        if app.season and pose not in ("held", "chute", "jump") and not self.perch:
            draw_season_props(c, app.season, cx, self.win_h, img.width(), self.scale, self.t, behind=True)
        lamp = app.store.get("lantern", "hold")
        if app.night_on and lamp == "stand" and pose not in ("held", "chute", "jump") and not self.perch:
            if pose != "walk" or getattr(self, "lamp_x", None) is None:
                self.lamp_x = self.x + cx - img.width() / 2 - 6 * u         # put down where it stopped
            lx = self.lamp_x - self.x
            if -20 < lx < self.win_w + 20:
                draw_lamp(c, lx, self.win_h, u, self.t)
        c.create_image(cx, self.win_h, image=img, anchor="s")
        self.sprite_top = self.win_h - img.height()
        if (app.night_on and lamp == "hold" and pose not in ("held", "chute", "jump", "sleep", "sit", "hug", "chill")
                and not self.perch and not app.shooter_game(self)):
            side_ = -1 if direction < 0 else 1
            swing = math.sin(self.t * (7 if pose == "walk" else 2)) * (2.2 if pose == "walk" else 0.8) * u / 4
            draw_hand_lamp(c, cx + side_ * (img.width() / 2 - 2 * u) + swing, self.sprite_top + 22 * u, u * 0.72,
                           self.t)
        if app.season:
            draw_season_props(c, app.season, cx, self.win_h, img.width(), self.scale, self.t, behind=False,
                              snow=self.snow, top=max(0, self.sprite_top - 60))
        y = self.sprite_top - 4
        if app.raining() and outdoor:
            uw = 30 * u
            utop = self.sprite_top + 2 * u - uw * 0.31
            draw_rain(c, self.rain, cx, max(0, self.sprite_top - 70), self.win_h - 4, img.width() * 0.9, self.t)
            draw_umbrella(c, cx + 3 * u, utop, uw, self.t)
            y = min(y, utop - 4)
        if now < self.dizzy_until:
            draw_dizzy(c, cx, self.sprite_top + 2 * u, self.t, u)
        icon = app.status_icon(self, pose, now)
        if icon:
            draw_badge_icon(c, cx + img.width() / 2 - u, self.sprite_top + 3 * u, icon, u)
        if self.confetti:
            t0, bits = self.confetti
            if now - t0 > 2.6:
                self.confetti = None
            else:
                draw_confetti(c, bits, t0, now, cx, self.sprite_top)
        if pose == "chute":
            draw_parachute(c, cx, self.sprite_top + 6 * self.scale, 26 * self.scale, self.t)
            y = self.sprite_top - 18 * self.scale
        if pose == "sleep":
            zx = cx - img.width() // 2 + 8 * self.scale
            k = int(self.t * 2) % 3
            c.create_text(zx, y - 2, text="z Z z"[: 1 + 2 * k], anchor="sw",
                          font=(FONT, 9 + self.scale, "bold"), fill="#2b2b55")
            y -= 22
        if self.hug and self.hug["kind"] == "hug" and self.hug.get("lead"):
            partner = self.hug["partner"]
            hx = (self.x + partner.x) / 2 - self.x + cx
            for k in range(3):
                ph = (self.t * 0.8 + k / 3) % 1.0
                draw_heart(c, hx + math.sin((self.t + k) * 3) * 10, y - ph * 50, 3 + self.scale // 2)
        if notes and pose != "sleep":
            for k, (sym, col, side) in enumerate((("♪", "#e05d6f", -1), ("♫", "#5b5bd6", 1))):
                ph = (self.t * 0.7 + k * 0.5) % 1.0
                nx = cx + side * (SPR_W * self.scale // 2 + 4) + math.sin((self.t + k) * 4) * 6
                ny = self.win_h - img.height() * 0.55 - ph * 46
                c.create_text(nx, ny, text=sym, font=(SYMBOL_FONT, 10 + self.scale * 2, "bold"), fill=col)
        if cfg.get("show_name"):
            t = c.create_text(cx, y - 4, text=self.name, anchor="s", font=(AR_FONT, 9, "bold"), fill="#ffffff")
            x1, y1, x2, y2 = c.bbox(t)
            c.create_rectangle(x1 - 6, y1 - 2, x2 + 6, y2 + 2, fill="#2c3246", outline="")
            c.tag_raise(t)
            y = y1 - 6
        g = app.game
        bg_ = app.bugs
        tm = app.pet_timer(self) if app.timers else None
        ringing = now < getattr(self, "ring_until", 0)
        shooter = app.shooter_game(self)
        if shooter:
            px_, py_ = app.pointer
            hand_x = cx + (5 * u if px_ >= self.x + cx else -5 * u)
            hand_y = self.sprite_top + 21 * u
            aim = getattr(self, "aim", None)
            tx, ty = (aim["x"], aim["y"]) if aim and now < aim["until"] else (px_, py_)
            pulled = max(0.0, (aim["until"] - now) / 0.35) if aim and now < aim["until"] else 0.0
            draw_slingshot(c, hand_x, hand_y, u, tx - (self.x + hand_x), ty - (self.y + hand_y), pulled)
        if ringing:
            draw_bell(c, cx + img.width() / 2 + 2 * u, self.sprite_top + 9 * u, u, self.t)
        elif tm:
            draw_stopwatch(c, cx + img.width() / 2 + 1 * u, self.sprite_top + 13 * u, u,
                           1 - (tm["end"] - now) / max(1, tm["end"] - tm.get("start", now - 1)), self.t)
        if g and g["pet"] is self:
            left = max(0, int(g["end"] - now))
            y = self.badge(cx, y, f"COFFEE {g['score']}   {left:02d}s", "#f7d9a8", "#5a3410")
        elif bg_ and bg_["pet"] is self:
            left = max(0, int(bg_["end"] - now))
            y = self.badge(cx, y, f"BUGS {bg_['score']}   {left:02d}s", "#c9f2c0", "#14532d")
        elif tm and not ringing:
            left = max(0, int(tm["end"] - now))
            hh, mm = divmod(left, 3600)
            y = self.badge(cx, y, (f"⏱ {hh}:{mm // 60:02d}:{mm % 60:02d}" if hh else f"⏱ {mm // 60:02d}:{mm % 60:02d}"),
                           "#cfe3ff", "#1e3a8a")
        elif app.focus_end:
            left = max(0, int(app.focus_end - now))
            if app.phase == "break":
                y = self.badge(cx, y, f"BREAK {left // 60:02d}:{left % 60:02d}", "#bdeccb", "#14532d")
            else:
                rnd = f"  {app.round}/{app.store.get('rounds', 4)}" if app.store.get("rounds", 4) > 1 else ""
                y = self.badge(cx, y, f"FOCUS {left // 60:02d}:{left % 60:02d}{rnd}")
        self.btns = []
        if m:                                       # in a meeting: bubbles lean away from the partner (no overlap)
            partner = m["b"] if m["a"] is self else m["a"]
            cx += (-1 if partner.x > self.x else 1) * 55
        if self.reminder:
            self.bubble(cx, y, self.reminder, kind="remind")
        elif self.question:
            q = self.question
            if isinstance(q, dict):
                self.bubble(cx, y, q["text"], choices=q["choices"], kind="ask")
            else:
                labels_ = ("أيوه", "لأ") if has_ar(q[0]) else ("Yes", "No")
                self.bubble(cx, y, q[0], choices=labels_, kind="ask")
        elif now < self.bubble_until:
            self.bubble(cx, y, self.bubble_text, kind=self.bubble_kind)
        else:
            self.bubble_key = None

    def badge(self, cx, y_bottom, text, fill="#f0b47a", ink="#3a2410"):
        c = self.canvas
        t = c.create_text(cx, y_bottom - 6, text=text, anchor="s", font=(FONT, 9, "bold"), fill=ink)
        x1, y1, x2, y2 = c.bbox(t)
        c.create_rectangle(x1 - 6, y1 - 3, x2 + 10, y2 + 5, fill=shade(fill, 0.55), outline="")
        c.create_rectangle(x1 - 8, y1 - 5, x2 + 8, y2 + 3, fill=fill, outline=ink, width=2)
        c.tag_raise(t)
        return y1 - 8

    def bubble(self, cx, y_bottom, text, choices=None, kind="say"):
        """The speech bubble, in the style chosen on the Appearance page."""
        st = self.app.store
        now = time.time()
        key = (text, kind, tuple(choices or ()))
        if key != self.bubble_key:
            self.bubble_key = key
            self.bubble_t0 = now
            self.hover_btn = None
        age = now - self.bubble_t0
        reveal = None
        if st.get("bubble_type", True):
            n = int(age * 42) + 1
            reveal = None if n >= len(text) else n
        pop = min(1.0, age / 0.18)
        pop = 1 - (1 - pop) ** 3
        progress = None
        if st.get("bubble_timer", True) and kind not in ("ask", "remind") and not choices:
            total = max(0.5, self.bubble_until - self.bubble_t0)
            progress = (self.bubble_until - now) / total
        if kind == "remind":
            name, ncol = tr_in("reminder_word", speech(st)), PAL["peach"]
        elif st.get("bubble_name", True) or len(self.app.pets) > 1:
            name, ncol = self.name, (self.cfg or {}).get("top", ACCENT)
        else:
            name, ncol = "", None
        self.btns = draw_bubble(self.canvas, cx, y_bottom, text, choices, kind, st.get("bubble_style", "modern"),
                                st.get("bubble_size", "normal"), name, ncol, reveal, pop, progress,
                                self.hover_btn, canvas_w=self.win_w)

    def on_motion(self, e):
        hot = None
        for rect, i in self.btns:
            if rect[0] <= e.x <= rect[2] and rect[1] <= e.y <= rect[3]:
                hot = i
                break
        if hot != self.hover_btn:
            self.hover_btn = hot
            self.canvas.config(cursor="hand2" if hot is not None else "")


# ---------------------------------------------------------------------------
# Studio look and small widgets
# ---------------------------------------------------------------------------
# Colours follow the Catppuccin palette (https://github.com/catppuccin/catppuccin):
# Latte is the light theme; Frappe, Macchiato and Mocha are the dark themes (from lightest to darkest).
CATPPUCCIN = {
    # v22 "Night navy": very dark blue surfaces and calmer, mid-tone accents (white text on them), easy on the eyes
    "navy": {"rosewater": "#d99a8f", "flamingo": "#d77a7a", "pink": "#c2569a", "mauve": "#7a62d0",
             "red": "#d9536a", "maroon": "#c9606e", "peach": "#d9824a", "yellow": "#d6a53a", "green": "#3f9d6b",
             "teal": "#2a9a90", "sky": "#3aa0cf", "sapphire": "#2f8fc0", "blue": "#3b6fd6", "lavender": "#6f7fe0",
             "text": "#e2e8f0", "subtext1": "#c3cddd", "subtext0": "#8b9ab0", "overlay2": "#7a879c",
             "overlay1": "#677489", "overlay0": "#556075", "surface2": "#3a4660", "surface1": "#2c3750",
             "surface0": "#1f2a40", "base": "#0f1729", "mantle": "#0b1220", "crust": "#070c17"},
    "frappe": {"rosewater": "#f2d5cf", "flamingo": "#eebebe", "pink": "#f4b8e4", "mauve": "#ca9ee6",
               "red": "#e78284", "maroon": "#ea999c", "peach": "#ef9f76", "yellow": "#e5c890", "green": "#a6d189",
               "teal": "#81c8be", "sky": "#99d1db", "sapphire": "#85c1dc", "blue": "#8caaee", "lavender": "#babbf1",
               "text": "#c6d0f5", "subtext1": "#b5bfe2", "subtext0": "#a5adce", "overlay2": "#949cbb",
               "overlay1": "#838ba7", "overlay0": "#737994", "surface2": "#626880", "surface1": "#51576d",
               "surface0": "#414559", "base": "#303446", "mantle": "#292c3c", "crust": "#232634"},
    "macchiato": {"rosewater": "#f4dbd6", "flamingo": "#f0c6c6", "pink": "#f5bde6", "mauve": "#c6a0f6",
                  "red": "#ed8796", "maroon": "#ee99a0", "peach": "#f5a97f", "yellow": "#eed49f",
                  "green": "#a6da95", "teal": "#8bd5ca", "sky": "#91d7e3", "sapphire": "#7dc4e4",
                  "blue": "#8aadf4", "lavender": "#b7bdf8", "text": "#cad3f5", "subtext1": "#b8c0e0",
                  "subtext0": "#a5adcb", "overlay2": "#939ab7", "overlay1": "#8087a2", "overlay0": "#6e738d",
                  "surface2": "#5b6078", "surface1": "#494d64", "surface0": "#363a4f", "base": "#24273a",
                  "mantle": "#1e2030", "crust": "#181926"},
    "latte": {"rosewater": "#dc8a78", "flamingo": "#dd7878", "pink": "#ea76cb", "mauve": "#8839ef",
              "red": "#d20f39", "maroon": "#e64553", "peach": "#fe640b", "yellow": "#df8e1d", "green": "#40a02b",
              "teal": "#179299", "sky": "#04a5e5", "sapphire": "#209fb5", "blue": "#1e66f5", "lavender": "#7287fd",
              "text": "#4c4f69", "subtext1": "#5c5f77", "subtext0": "#6c6f85", "overlay2": "#7c7f93",
              "overlay1": "#8c8fa1", "overlay0": "#9ca0b0", "surface2": "#acb0be", "surface1": "#bcc0cc",
              "surface0": "#ccd0da", "base": "#eff1f5", "mantle": "#e6e9ef", "crust": "#dce0e8"},
    "mocha": {"rosewater": "#f5e0dc", "flamingo": "#f2cdcd", "pink": "#f5c2e7", "mauve": "#cba6f7",
              "red": "#f38ba8", "maroon": "#eba0ac", "peach": "#fab387", "yellow": "#f9e2af", "green": "#a6e3a1",
              "teal": "#94e2d5", "sky": "#89dceb", "sapphire": "#74c7ec", "blue": "#89b4fa", "lavender": "#b4befe",
              "text": "#cdd6f4", "subtext1": "#bac2de", "subtext0": "#a6adc8", "overlay2": "#9399b2",
              "overlay1": "#7f849c", "overlay0": "#6c7086", "surface2": "#585b70", "surface1": "#45475a",
              "surface0": "#313244", "base": "#1e1e2e", "mantle": "#181825", "crust": "#11111b"},
}


def _hexmix(a, b, t):
    ca = [int(a[i:i + 2], 16) for i in (1, 3, 5)]
    cb = [int(b[i:i + 2], 16) for i in (1, 3, 5)]
    return "#%02x%02x%02x" % tuple(int(x + (y - x) * t) for x, y in zip(ca, cb))


def ink_on(color):
    r, g, b = (int(color[i:i + 2], 16) for i in (1, 3, 5))
    return "#11111b" if (0.299 * r + 0.587 * g + 0.114 * b) > 150 else "#ffffff"


FLAVOR_NAMES = {"latte": "Latte", "navy": "Night navy", "frappe": "Frappé", "macchiato": "Macchiato", "mocha": "Mocha"}


def theme_colors(name, flavor="mocha", accent="mauve"):
    """Studio colours. name is "light" (Latte) or "dark" (flavor = frappe, macchiato or mocha)."""
    if name == "dark":
        flavor = flavor if flavor in ("navy", "frappe", "macchiato", "mocha") else "navy"
        p = CATPPUCCIN[flavor]
        a = p.get(accent, p["mauve"])
        return dict(
            BG=p["base"], CARD=p["mantle"], BORDER=p["surface0"], TEXT=p["text"], MUTED=p["subtext0"],
            ACCENT=a, ACCENT_H=_hexmix(a, "#ffffff", 0.2), ACCENT_SOFT=_hexmix(p["mantle"], a, 0.18),
            ON_ACCENT=ink_on(a) if flavor == "navy" else p["crust"], SIDEBAR=p["crust"], SIDEBAR_TXT=p["subtext1"],
            SIDEBAR_ACT=p["surface0"],
            SIDEBAR_TITLE=p["text"], SIDEBAR_SUB=p["overlay1"], GOOD=p["green"], BAD=p["red"], WARN=p["yellow"],
            ROW=p["base"], ROW_SEL=_hexmix(p["base"], a, 0.2), TILE=p["base"], TILE_H=p["surface0"],
            SEG_BG=p["surface0"], INPUT=p["base"], SWITCH_OFF=p["surface2"], BTN=p["surface0"],
            BTN_H=p["surface1"], BTN_P=p["surface2"], DANGER_BG=_hexmix(p["mantle"], p["red"], 0.2),
            DANGER_FG=p["red"], CHIP=p["surface0"], CHIP_H=p["surface1"], TIP_BG=p["surface0"], TIP_FG=p["text"],
            BUBBLE=p["base"], BUBBLE_TXT=p["text"], BUBBLE_SHADOW=p["crust"], PAL=p)
    p = CATPPUCCIN["latte"]
    a = p.get(accent, p["mauve"])
    return dict(
        BG=p["base"], CARD="#ffffff", BORDER=p["crust"], TEXT=p["text"], MUTED=p["subtext0"],
        ACCENT=a, ACCENT_H=_hexmix(a, "#000000", 0.15), ACCENT_SOFT=_hexmix("#ffffff", a, 0.1),
        ON_ACCENT=ink_on(a), SIDEBAR=p["mantle"], SIDEBAR_TXT=p["subtext1"], SIDEBAR_ACT=p["crust"],
        SIDEBAR_TITLE=p["text"], SIDEBAR_SUB=p["overlay1"], GOOD=p["green"], BAD=p["red"], WARN=p["yellow"],
        ROW=_hexmix(p["base"], "#ffffff", 0.5), ROW_SEL=_hexmix("#ffffff", a, 0.1), TILE=p["base"],
        TILE_H=p["mantle"], SEG_BG=p["mantle"], INPUT="#ffffff", SWITCH_OFF=p["surface1"], BTN=p["mantle"],
        BTN_H=p["crust"], BTN_P=p["surface0"], DANGER_BG=_hexmix("#ffffff", p["red"], 0.1), DANGER_FG=p["red"],
        CHIP=p["mantle"], CHIP_H=p["crust"], TIP_BG=p["text"], TIP_FG=p["base"],
        BUBBLE="#ffffff", BUBBLE_TXT=p["text"], BUBBLE_SHADOW=p["surface1"], PAL=p)


def clay_colors(c, name):
    """Turns a flat theme into the soft, pastel Clay look (no hairlines, tinted surfaces)."""
    c = dict(c)
    p, a = c["PAL"], c["ACCENT"]
    mix = _hexmix
    if name == "dark":
        card = mix(p["base"], p["surface0"], 0.7)
        c.update(BG=mix(p["base"], a, 0.05), CARD=card, BORDER=mix(card, a, 0.15), TILE=mix(card, a, 0.08),
                 TILE_H=mix(card, a, 0.16), SIDEBAR=p["mantle"], SIDEBAR_ACT=p["surface0"],
                 RAIL=mix(p["mantle"], p["surface0"], 0.6), SEG_BG=mix(card, a, 0.1), BTN=mix(card, a, 0.14),
                 BTN_H=mix(card, a, 0.22), BTN_P=mix(card, a, 0.3), INPUT=mix(p["base"], card, 0.5),
                 ROW=mix(card, a, 0.05), ROW_SEL=mix(card, a, 0.2), CHIP=mix(card, a, 0.14),
                 CHIP_H=mix(card, a, 0.22), ACCENT_SOFT=mix(card, a, 0.2))
    else:
        bg = mix(p["base"], a, 0.07)
        side = mix(bg, "#ffffff", 0.45)
        c.update(BG=bg, CARD="#ffffff", BORDER=mix("#ffffff", a, 0.12), TILE=mix("#ffffff", a, 0.06),
                 TILE_H=mix("#ffffff", a, 0.12), SIDEBAR=side, SIDEBAR_ACT=mix(side, "#000000", 0.06),
                 RAIL=mix(side, "#000000", 0.045), SEG_BG=mix("#ffffff", a, 0.1), BTN=mix("#ffffff", a, 0.12),
                 BTN_H=mix("#ffffff", a, 0.2), BTN_P=mix("#ffffff", a, 0.28), INPUT=mix("#ffffff", a, 0.05),
                 ROW=mix("#ffffff", a, 0.04), ROW_SEL=mix("#ffffff", a, 0.14), CHIP=mix("#ffffff", a, 0.12),
                 CHIP_H=mix("#ffffff", a, 0.2), ACCENT_SOFT=mix("#ffffff", a, 0.14))
    return c


def glass_colors(c, name):
    """Frosted glass: cool tinted background, milky see-through cards with a bright rim, flat (no 3D edge)."""
    c = clay_colors(c, name)
    p, a = c["PAL"], c["ACCENT"]
    mix = _hexmix
    if name == "dark":
        bg = mix(p["crust"], a, 0.14)
        card = mix(bg, "#ffffff", 0.07)
        c.update(BG=bg, CARD=card, BORDER=mix(card, "#ffffff", 0.18), TILE=mix(card, "#ffffff", 0.05),
                 TILE_H=mix(card, "#ffffff", 0.1), SIDEBAR=mix(bg, "#ffffff", 0.04), RAIL=mix(bg, "#ffffff", 0.08),
                 SIDEBAR_ACT=mix(bg, "#ffffff", 0.12), BTN=mix(card, "#ffffff", 0.1), BTN_H=mix(card, "#ffffff", 0.16),
                 BTN_P=mix(card, "#ffffff", 0.22), INPUT=mix(card, "#ffffff", 0.05), SEG_BG=mix(card, "#ffffff", 0.08),
                 ROW=mix(card, "#ffffff", 0.04), ROW_SEL=mix(card, a, 0.22), CHIP=mix(card, "#ffffff", 0.1),
                 CHIP_H=mix(card, "#ffffff", 0.16), ACCENT_SOFT=mix(card, a, 0.22))
    else:
        bg = mix(mix(p["sky"], p["lavender"], 0.5), "#ffffff", 0.62)
        card = mix(bg, "#ffffff", 0.62)
        c.update(BG=bg, CARD=card, BORDER="#ffffff", TILE=mix(card, a, 0.05), TILE_H=mix(card, a, 0.1),
                 SIDEBAR=mix(bg, "#ffffff", 0.35), RAIL=mix(bg, "#ffffff", 0.55), SIDEBAR_ACT=mix(bg, "#ffffff", 0.75),
                 BTN=mix(card, a, 0.1), BTN_H=mix(card, a, 0.17), BTN_P=mix(card, a, 0.24), INPUT=mix(card, "#ffffff", 0.5),
                 SEG_BG=mix(bg, "#ffffff", 0.45), ROW=mix(card, "#ffffff", 0.3), ROW_SEL=mix(card, a, 0.14),
                 CHIP=mix(card, a, 0.1), CHIP_H=mix(card, a, 0.17), ACCENT_SOFT=mix(card, a, 0.14))
    return c


def look_colors(name, flavor, accent):
    c = theme_colors(name, flavor, accent)
    c.setdefault("RAIL", c["SIDEBAR_ACT"])
    st = LOOK.get("style", "clay")
    if st == "glass":
        return glass_colors(c, name)
    return clay_colors(c, name) if st == "clay" else c


def deep(color):
    """The darker bottom edge that makes Clay shapes look puffy (a soft rim in the Glass look)."""
    if UI_STYLE == "glass":
        return _hexmix(color, "#000000", 0.05 if THEME == "light" else 0.18)
    return _hexmix(color, "#000000", 0.13 if THEME == "light" else 0.32)


LOOK = {"dark_flavor": "navy", "accent": "blue", "style": "clay"}
UI_STYLE = "clay"
FLAVOR = "latte"
THEME = "light"


def apply_theme(name):
    """Sets the studio colours (module globals) for "light" or "dark" (dark uses the chosen flavour)."""
    global FLAVOR, THEME, BG, CARD, BORDER, TEXT, MUTED, ACCENT, ACCENT_H, ACCENT_SOFT, ON_ACCENT, SIDEBAR, SIDEBAR_TXT
    global SIDEBAR_ACT, SIDEBAR_TITLE, SIDEBAR_SUB, GOOD, BAD, WARN, ROW, ROW_SEL, TILE, TILE_H, SEG_BG, INPUT
    global SWITCH_OFF, BTN, BTN_H, BTN_P, DANGER_BG, DANGER_FG, CHIP, CHIP_H, TIP_BG, TIP_FG, BUBBLE, BUBBLE_TXT
    global BUBBLE_SHADOW, PAL, RAIL, UI_STYLE
    THEME = "dark" if name == "dark" else "light"
    FLAVOR = LOOK["dark_flavor"] if THEME == "dark" else "latte"
    UI_STYLE = LOOK.get("style", "clay")
    c = look_colors(THEME, LOOK["dark_flavor"], LOOK["accent"])
    RAIL = c["RAIL"]
    BG = c["BG"]
    CARD = c["CARD"]
    BORDER = c["BORDER"]
    TEXT = c["TEXT"]
    MUTED = c["MUTED"]
    ACCENT = c["ACCENT"]
    ACCENT_H = c["ACCENT_H"]
    ACCENT_SOFT = c["ACCENT_SOFT"]
    ON_ACCENT = c["ON_ACCENT"]
    SIDEBAR = c["SIDEBAR"]
    SIDEBAR_TXT = c["SIDEBAR_TXT"]
    SIDEBAR_ACT = c["SIDEBAR_ACT"]
    SIDEBAR_TITLE = c["SIDEBAR_TITLE"]
    SIDEBAR_SUB = c["SIDEBAR_SUB"]
    GOOD = c["GOOD"]
    BAD = c["BAD"]
    WARN = c["WARN"]
    ROW = c["ROW"]
    ROW_SEL = c["ROW_SEL"]
    TILE = c["TILE"]
    TILE_H = c["TILE_H"]
    SEG_BG = c["SEG_BG"]
    INPUT = c["INPUT"]
    SWITCH_OFF = c["SWITCH_OFF"]
    BTN = c["BTN"]
    BTN_H = c["BTN_H"]
    BTN_P = c["BTN_P"]
    DANGER_BG = c["DANGER_BG"]
    DANGER_FG = c["DANGER_FG"]
    CHIP = c["CHIP"]
    CHIP_H = c["CHIP_H"]
    TIP_BG = c["TIP_BG"]
    TIP_FG = c["TIP_FG"]
    BUBBLE = c["BUBBLE"]
    BUBBLE_TXT = c["BUBBLE_TXT"]
    BUBBLE_SHADOW = c["BUBBLE_SHADOW"]
    PAL = c["PAL"]


def apply_store_look(store):
    """Applies the theme, dark flavour and accent colour saved in the settings."""
    LOOK["dark_flavor"] = store.get("dark_flavor", "navy")
    LOOK["accent"] = store.get("accent", "mauve")
    LOOK["style"] = store.get("ui_style", "clay")
    apply_theme(store.get("theme", "light"))


apply_theme("light")
SIDE_RAIL, SIDE_OPEN = 84, 236
PAGE_TINT = {"home": "mauve", "chars": "pink", "moods": "peach", "chat": "blue", "rem": "yellow", "day": "teal", "cal": "sapphire",
             "addons": "green", "games": "red", "settings": "overlay2"}
AR_DAYS = ("الاتنين", "التلات", "الأربع", "الخميس", "الجمعة", "السبت", "الحد")
AR_MONTHS = ("يناير", "فبراير", "مارس", "أبريل", "مايو", "يونيو", "يوليو", "أغسطس", "سبتمبر", "أكتوبر",
             "نوفمبر", "ديسمبر")
TRIG_PAL = {"manual": "mauve", "back": "green", "window": "blue", "time": "lavender", "music": "pink",
            "work": "peach", "idle": "overlay1", "default": "sapphire"}


def trig_color(t):
    return PAL.get(TRIG_PAL.get(t, "mauve"), ACCENT)


def pal(name):
    return PAL.get(name, ACCENT)
UI_FONT = (UI_FONT, 10)
SMALL_FONT = (UI_FONT, 9)
BOLD_FONT = ("Segoe UI Semibold", 11)
TITLE_FONT = ("Segoe UI Semibold", 16)


ICON_WORDS = [("chef", "👨‍🍳"), ("hard_hat", "⛑"), ("police", "👮"), ("uniform", "👮"), ("pilot", "✈"),
              ("nurse", "🩺"), ("scrubs", "🩺"), ("stetho", "🩺"), ("grad", "🎓"), ("fire", "🚒"),
              ("overall", "👷"), ("apron", "🧑‍🍳"), ("track", "🏃"), ("lanyard", "🪪"), ("medal", "🏅"),
              ("camera", "📷"), ("whistle", "📣"), ("kid", "🧒"), ("adult", "🧑"), ("sunglass", "🕶"), ("jersey", "⚽"), ("vest", "🦺"), ("polo", "👕"), ("bow", "🎀"),
              ("glass", "👓"), ("sun", "🕶"), ("cap", "🧢"), ("hat", "🎩"), ("beanie", "🧶"), ("crown", "👑"),
              ("head", "🎧"), ("hood", "🧥"), ("hijab", "🧕"), ("niqab", "🧕"), ("abaya", "🥻"), ("dress", "👗"),
              ("skirt", "👗"), ("jean", "👖"), ("pant", "👖"), ("short", "🩳"), ("shirt", "👔"), ("tee", "👕"),
              ("t_", "👕"), ("sweat", "🧥"), ("jacket", "🧥"), ("suit", "🤵"), ("galab", "👘"), ("pajama", "🛌"),
              ("beard", "🧔"), ("must", "👨"), ("goatee", "🧔"), ("stubble", "🧔"), ("bun", "👱"), ("pony", "👱‍♀️"),
              ("long", "👩"), ("curl", "👨‍🦱"), ("buzz", "👨‍🦲"), ("bald", "👨‍🦲"), ("spik", "🦔"), ("braid", "👧"),
              ("bob", "👩"), ("side", "💇"), ("short", "💇"), ("scarf", "🧣"), ("watch", "⌚"), ("bag", "🎒"),
              ("mask", "😷"), ("none", "✖"), ("male", "👦"), ("female", "👧"), ("smile", "🙂"), ("flat", "😐"),
              ("frown", "🙁"), ("open", "👀"), ("closed", "😌"), ("happy", "😊"), ("sad", "😟"), ("angry", "😠"),
              ("walk", "🚶"), ("stand", "🧍"), ("sit", "💻"), ("chill", "🪑"), ("dance", "💃"), ("sleep", "😴"),
              ("wave", "👋"), ("jump", "🦘")]
FIELD_ICON = {"neck": "🏅", "age": "🧒", "hair_style": "💇", "facial_hair": "🧔", "top_style": "👕", "bottom_style": "👖", "accessory": "✨",
              "glasses": "👓", "headwear": "🧢", "pose": "🎬", "mouth": "🙂", "brows": "🤨", "eyes": "👀",
              "trigger": "⚡", "outfit": "👔", "shoes": "👟"}


def icon_map(field, values):
    """An emoji for every option of a field (by name), used by the dropdowns."""
    out = {}
    for v in values:
        vv = str(v).lower()
        if field == "trigger":
            out[v] = TRIG_ICON.get(v, "⚡")
            continue
        for word, ic in ICON_WORDS:
            if word in vv:
                out[v] = ic
                break
        else:
            out[v] = FIELD_ICON.get(field, "•")
    return out


class Choice(tk.Frame):
    """A rounded dropdown that shows translated names (with optional icons) but stores the internal value.
    Clicking it opens a styled list under it; the text is centred. Same API as the old combobox:
    set_value / get_value / set_options / get / set, and it fires <<ComboboxSelected>>."""

    ROW_H = 34

    def __init__(self, parent, values, labels_map=None, command=None, width=18, icons=None):
        self.pbg = bg_of(parent)
        super().__init__(parent, bg=self.pbg)
        self.vals = list(values)
        self.labs = [(labels_map or {}).get(v, v) for v in self.vals]
        self.icons = icons or {}
        self.command = command
        self.cur = ""
        self.hot = False
        self.pop = None
        self.cv = tk.Canvas(self, width=max(130, int(width * 8.5)), height=38, bg=self.pbg, highlightthickness=0,
                            cursor="hand2", takefocus=1)
        self.cv.pack(fill="x", expand=True)
        self.cv.bind("<Configure>", lambda e: self.paint())
        self.cv.bind("<Button-1>", lambda e: self.open())
        self.cv.bind("<Enter>", lambda e: self._hover(True))
        self.cv.bind("<Leave>", lambda e: self._hover(False))
        self.cv.bind("<space>", lambda e: self.open())
        self.cv.bind("<Return>", lambda e: self.open())
        self.cv.bind("<Up>", lambda e: self._step(-1))
        self.cv.bind("<Down>", lambda e: self._step(1))

    # --- old combobox API ---
    def state(self, *a):
        return ()

    def get(self):
        return self.cur

    def set(self, label):
        self.cur = str(label)
        self.paint()

    def set_value(self, v):
        self.set(self.labs[self.vals.index(v)] if v in self.vals else str(v))

    def get_value(self):
        return self.vals[self.labs.index(self.cur)] if self.cur in self.labs else self.cur

    def set_options(self, values, labels_map=None, icons=None):
        cur = self.get_value()
        self.vals = list(values)
        self.labs = [(labels_map or {}).get(v, v) for v in self.vals]
        if icons is not None:
            self.icons = icons
        self.set_value(cur)

    # --- drawing ---
    def _hover(self, on):
        self.hot = on
        self.paint()

    def _icon_of(self, label):
        if label in self.labs:
            return self.icons.get(self.vals[self.labs.index(label)], "")
        return ""

    def paint(self):
        c = self.cv
        c.delete("all")
        w, h = max(int(c.winfo_width()), 60), int(c.winfo_height())
        fill = _hexmix(INPUT, ACCENT, 0.08) if (self.hot or self.pop) else INPUT
        edge = ACCENT if self.pop else (_hexmix(BORDER, ACCENT, 0.4) if self.hot else BORDER)
        if UI_STYLE in ("clay", "glass"):
            round_rect(c, 1, 4, w - 1, h - 1, 14, fill=deep(fill), outline="")
            round_rect(c, 1, 1, w - 1, h - 4, 14, fill=fill, outline=edge if self.pop else "", width=2)
            mid = (h - 4) / 2 + 1
        else:
            round_rect(c, 1, 1, w - 1, h - 1, 10, fill=fill, outline=edge, width=1)
            mid = h / 2
        rtl = LANG == "ar"
        chev_x = 16 if rtl else w - 16
        c.create_text(chev_x, mid, text="▾" if not self.pop else "▴", font=(SYMBOL_FONT, 11), fill=MUTED)
        ic = self._icon_of(self.cur)
        label = rlm(self.cur) if rtl else self.cur
        if ic:
            ix = w - 20 if rtl else 20
            c.create_text(ix, mid, text=ic, font=(EMOJI_FONT, 11))
        c.create_text(w / 2, mid, text=label, font=UI_FONT, fill=TEXT, width=w - 76)

    def _step(self, d):
        if not self.vals:
            return
        i = self.labs.index(self.cur) if self.cur in self.labs else 0
        self._pick(max(0, min(len(self.vals) - 1, i + d)))

    def _pick(self, i):
        self.set(self.labs[i])
        self.close()
        self.event_generate("<<ComboboxSelected>>")
        if self.command:
            self.command(self.vals[i])

    # --- the list ---
    def open(self):
        if self.pop is not None:
            self.close()
            return
        if not self.vals:
            return
        top = tk.Toplevel(self)
        self.pop = top
        borderless(top)
        top.attributes("-topmost", True)
        top.config(bg=BORDER)
        w = max(self.cv.winfo_width(), 160)
        n = len(self.vals)
        vis = min(n, 8)
        H = vis * self.ROW_H + 8
        x, y = self.cv.winfo_rootx(), self.cv.winfo_rooty() + self.cv.winfo_height() + 2
        if y + H > self.winfo_screenheight() - 50:
            y = self.cv.winfo_rooty() - H - 2
        top.geometry(f"{w}x{H}+{x}+{y}")
        body = tk.Frame(top, bg=CARD)
        body.pack(fill="both", expand=True, padx=1, pady=1)
        lc = tk.Canvas(body, bg=CARD, highlightthickness=0, height=H - 2)
        lc.pack(side="left" if LANG != "ar" else "right", fill="both", expand=True)
        rtl = LANG == "ar"
        sel = self.labs.index(self.cur) if self.cur in self.labs else -1
        state = {"hot": sel}

        def draw():
            lc.delete("all")
            for i, lab_ in enumerate(self.labs):
                y0 = 4 + i * self.ROW_H
                if i == state["hot"] or i == sel:
                    round_rect(lc, 5, y0 + 1, w - 7, y0 + self.ROW_H - 1, 10,
                               fill=ACCENT if i == sel else _hexmix(CARD, ACCENT, 0.14), outline="")
                ink = ON_ACCENT if i == sel else TEXT
                ic = self.icons.get(self.vals[i], "")
                if ic:
                    lc.create_text(w - 24 if rtl else 22, y0 + self.ROW_H / 2, text=ic, font=(EMOJI_FONT, 11))
                lc.create_text(w / 2, y0 + self.ROW_H / 2, text=rlm(lab_) if rtl else lab_, font=UI_FONT, fill=ink)
                if i == sel:
                    lc.create_text(18 if rtl else w - 22, y0 + self.ROW_H / 2, text="✓", fill=ink,
                                   font=(SYMBOL_FONT, 10, "bold"))
            lc.configure(scrollregion=(0, 0, w, 8 + n * self.ROW_H))

        def row_at(ev):
            yy = lc.canvasy(ev.y)
            i = int((yy - 4) // self.ROW_H)
            return i if 0 <= i < n else None

        def motion(ev):
            i = row_at(ev)
            if i != state["hot"]:
                state["hot"] = i
                draw()

        def click(ev):
            i = row_at(ev)
            if i is not None:
                self._pick(i)

        def wheel(ev):
            lc.yview_scroll(int(-ev.delta / 120) or (-1 if ev.delta > 0 else 1), "units")

        lc.configure(yscrollincrement=self.ROW_H)
        draw()
        if sel > vis - 1:
            lc.yview_moveto((sel - vis + 2) / n)
        lc.bind("<Motion>", motion)
        lc.bind("<Button-1>", click)
        lc.bind("<MouseWheel>", wheel)
        lc.bind("<Button-4>", lambda e: lc.yview_scroll(-1, "units"))
        lc.bind("<Button-5>", lambda e: lc.yview_scroll(1, "units"))
        top.bind("<Escape>", lambda e: self.close())
        top.bind("<FocusOut>", lambda e: self.after(120, self._maybe_close))
        self._root_bind = self.winfo_toplevel().bind("<Button-1>", lambda e: self._outside(e), add="+")
        top.after(20, lambda: (top.focus_force() if self.pop else None))
        self.paint()

    def _outside(self, e):
        if self.pop is None:
            return
        if e.widget is self.cv:
            return
        self.close()

    def _maybe_close(self):
        try:
            if self.pop is not None and self.pop.focus_get() is None:
                self.close()
        except (tk.TclError, KeyError):
            self.close()

    def close(self):
        p, self.pop = self.pop, None
        if p is not None:
            try:
                p.destroy()
            except tk.TclError:
                pass
            try:
                self.winfo_toplevel().unbind("<Button-1>", self._root_bind)
            except (tk.TclError, AttributeError):
                pass
        try:
            self.paint()
        except tk.TclError:
            pass


def bg_of(widget):
    """Background colour of a tk or ttk widget (so canvases blend into whatever they sit on)."""
    try:
        return widget.cget("background")
    except tk.TclError:
        pass
    try:
        style = widget.cget("style") or widget.winfo_class()
        return ttk.Style().lookup(style, "background") or BG
    except tk.TclError:
        return BG


def clay_shape(c, x1, y1, x2, y2, r, fill, depth=5, band=None, tags=()):
    """A puffy rounded shape: a darker bottom edge under the main body, plus a soft top highlight.
    In the Glass look: a flat frosted panel with a thin bright rim and a soft shadow."""
    if UI_STYLE == "glass":
        d = min(depth, 3)
        if d > 0:
            round_rect(c, x1 + 1, y1 + d, x2 - 1, y2, r, fill=_hexmix(BG, "#000000", 0.06 if THEME == "light" else 0.25),
                       outline="", tags=tags)
        round_rect(c, x1, y1, x2, y2 - d, r, fill=fill, outline=_hexmix(fill, "#ffffff", 0.75 if THEME == "light"
                                                                           else 0.22), width=1, tags=tags)
        if r >= 8 and x2 - x1 > 2 * r + 4:
            c.create_line(x1 + r, y1 + 1.5, x2 - r, y1 + 1.5, fill=_hexmix(fill, "#ffffff", 0.85), width=1,
                          tags=tags)
        return
    if depth > 0:
        round_rect(c, x1, y1 + depth, x2, y2, r, fill=band or deep(fill), outline="", tags=tags)
    round_rect(c, x1, y1, x2, y2 - depth, r, fill=fill, outline="", tags=tags)
    if r >= 8 and x2 - x1 > 2 * r + 4:
        c.create_line(x1 + r, y1 + 2, x2 - r, y1 + 2, fill=_hexmix(fill, "#ffffff", 0.45), width=2,
                      capstyle="round", tags=tags)


def mask_corners(c, w, h, r, color):
    """Paints the four corners of a canvas so it looks rounded."""
    for cx, cy, sx, sy in ((r, r, -1, -1), (w - r, r, 1, -1), (r, h - r, -1, 1), (w - r, h - r, 1, 1)):
        pts = [cx + sx * r, cy + sy * r]
        for k in range(9):
            ang = math.radians(90 * k / 8)
            pts += [cx + sx * r * math.cos(ang), cy + sy * r * math.sin(ang)]
        c.create_polygon(pts, fill=color, outline="")


class ClayBox(tk.Frame):
    """A rounded, puffy container. Put widgets in .body."""

    def __init__(self, parent, fill=None, radius=18, depth=5, pad=14, band=None):
        super().__init__(parent, bg=bg_of(parent))
        self.fill, self.radius, self.depth, self.band = fill or CARD, radius, depth, band
        self.cv = tk.Canvas(self, bg=bg_of(parent), highlightthickness=0, bd=0)
        self.cv.place(x=0, y=0, relwidth=1, relheight=1)
        px, py = (pad, pad) if isinstance(pad, int) else pad
        self.body = tk.Frame(self, bg=self.fill)
        self.body.pack(fill="both", expand=True, padx=px, pady=(py, py + depth))
        self.tk.call("lower", self.cv._w)
        self.bind("<Configure>", self.redraw)

    def redraw(self, e=None):
        w, h = self.winfo_width(), self.winfo_height()
        self.cv.delete("all")
        if w > 4 and h > 4:
            clay_shape(self.cv, 0, 0, w, h, self.radius, self.fill, self.depth, self.band)


class Pill(tk.Canvas):
    """A small rounded label (or button when command is given)."""

    def __init__(self, parent, text="", fill=None, fg=None, font=None, command=None, height=28, padx=12, depth=3):
        super().__init__(parent, height=height + depth, width=10, bg=bg_of(parent), highlightthickness=0,
                         cursor="hand2" if command else "")
        self.fill, self.fg, self.font = fill or BTN, fg or TEXT, font or SMALL_FONT
        self.h, self.padx, self.depth, self.command, self.text = height, padx, depth, command, ""
        self.hover = False
        if command:
            self.bind("<Button-1>", lambda e: self.command())
            self.bind("<Enter>", lambda e: self._hov(True))
            self.bind("<Leave>", lambda e: self._hov(False))
        self.set_text(text)

    def _hov(self, on):
        self.hover = on
        self.set_text(self.text)

    def set_text(self, text, fill=None, fg=None):
        self.text = text
        if fill:
            self.fill = fill
        if fg:
            self.fg = fg
        self.delete("all")
        if not text:
            self.config(width=1)
            return
        tw = tkfont.Font(font=self.font).measure(text)
        w = tw + 2 * self.padx
        self.config(width=w)
        f = _hexmix(self.fill, ACCENT, 0.12) if self.hover else self.fill
        clay_shape(self, 0, 0, w, self.h + self.depth, self.h / 2, f, self.depth)
        self.create_text(w / 2, self.h / 2, text=text, fill=self.fg, font=self.font)


def make_clay_img(w, h, r, fill, band, depth, edge_bg, ring=None):
    """A rounded image for ttk buttons and fields (anti-aliased edges, see-through corners)."""
    img = tk.PhotoImage(width=w, height=h)

    def inside(x, y, x1, y1, x2, y2, rr):
        dx = max(x1 + rr - x, 0, x - (x2 - rr))
        dy = max(y1 + rr - y, 0, y - (y2 - rr))
        return dx * dx + dy * dy <= rr * rr and x1 <= x <= x2 and y1 <= y <= y2

    def rgb(c):
        return [int(c[i:i + 2], 16) for i in (1, 3, 5)]

    cf, cb, ce = rgb(fill), rgb(band), rgb(edge_bg)
    cr = rgb(ring) if ring else None
    rows, clear = [], []
    sub = (0.125, 0.375, 0.625, 0.875)
    for y in range(h):
        row = []
        for x in range(w):
            acc = [0.0, 0.0, 0.0]
            hit = 0
            for sy in sub:
                for sx in sub:
                    px, py = x + sx, y + sy
                    if cr and inside(px, py, 0, 0, w, h - depth, r) and not inside(px, py, 2, 2, w - 2, h - depth - 2,
                                                                                   max(1, r - 2)):
                        col = cr
                    elif inside(px, py, 0, 0, w, h - depth, r):
                        col = cf
                    elif depth and inside(px, py, 0, depth, w, h, r):
                        col = cb
                    else:
                        continue
                    hit += 1
                    acc = [a_ + c_ for a_, c_ in zip(acc, col)]
            if hit == 0:
                row.append("#000000")
                clear.append((x, y))
                continue
            k = hit / 16
            col = [a_ / hit * k + e_ * (1 - k) for a_, e_ in zip(acc, ce)]
            row.append("#%02x%02x%02x" % tuple(int(v) for v in col))
        rows.append("{" + " ".join(row) + "}")
    img.put(" ".join(rows))
    for x, y in clear:
        img.transparency_set(x, y, True)
    return img


def draw_icon(c, key, cx, cy, s, color, w=2, bg=None):
    """Simple outline icons drawn on a canvas (s = half size)."""
    kw = dict(fill=color, width=w, capstyle="round", joinstyle="round")
    if key == "home":
        c.create_line(cx - s, cy - 0.05 * s, cx, cy - s, cx + s, cy - 0.05 * s, **kw)
        c.create_line(cx - 0.72 * s, cy - 0.35 * s, cx - 0.72 * s, cy + 0.9 * s, cx + 0.72 * s, cy + 0.9 * s,
                      cx + 0.72 * s, cy - 0.35 * s, **kw)
        c.create_line(cx - 0.25 * s, cy + 0.9 * s, cx - 0.25 * s, cy + 0.3 * s, cx + 0.25 * s, cy + 0.3 * s,
                      cx + 0.25 * s, cy + 0.9 * s, **kw)
    elif key == "chars":
        c.create_oval(cx - s, cy - s, cx + s, cy + s, outline=color, width=w)
        for dx in (-0.35, 0.35):
            c.create_oval(cx + dx * s - 1.6, cy - 0.28 * s - 1.6, cx + dx * s + 1.6, cy - 0.28 * s + 1.6, fill=color,
                          outline=color)
        c.create_arc(cx - 0.55 * s, cy - 0.5 * s, cx + 0.55 * s, cy + 0.55 * s, start=200, extent=140, style="arc",
                     outline=color, width=w)
    elif key == "moods":
        c.create_oval(cx - s, cy - s, cx + s, cy + s, outline=color, width=w)
        c.create_arc(cx - s, cy - s, cx + s, cy + s, start=90, extent=180, style="pieslice", fill=color, outline=color)
    elif key == "chat":
        round_rect(c, cx - s, cy - 0.85 * s, cx + s, cy + 0.5 * s, 0.4 * s, outline=color, width=w,
                   fill=bg or "")
        c.create_line(cx - 0.45 * s, cy + 0.5 * s, cx - 0.6 * s, cy + s, cx + 0.05 * s, cy + 0.5 * s, **kw)
        for dx in (-0.45, 0, 0.45):
            c.create_oval(cx + dx * s - 1.4, cy - 0.18 * s - 1.4, cx + dx * s + 1.4, cy - 0.18 * s + 1.4, fill=color,
                          outline=color)
    elif key == "rem":
        c.create_oval(cx - 0.8 * s, cy - 0.65 * s, cx + 0.8 * s, cy + 0.95 * s, outline=color, width=w)
        c.create_line(cx, cy + 0.15 * s, cx, cy - 0.3 * s, **kw)
        c.create_line(cx, cy + 0.15 * s, cx + 0.32 * s, cy + 0.15 * s, **kw)
        c.create_line(cx - s, cy - 0.55 * s, cx - 0.6 * s, cy - 0.95 * s, **kw)
        c.create_line(cx + s, cy - 0.55 * s, cx + 0.6 * s, cy - 0.95 * s, **kw)
    elif key == "addons":
        p = [(-0.8, 0.8), (-0.8, -0.45), (-0.8, -0.45), (-0.38, -0.45), (-0.5, -0.95), (0.12, -0.95), (0.0, -0.45),
             (0.5, -0.45), (0.5, -0.45), (0.5, -0.05), (0.98, -0.15), (0.98, 0.45), (0.5, 0.33), (0.5, 0.8),
             (0.5, 0.8), (-0.8, 0.8), (-0.8, 0.8)]
        c.create_line(*[v for x, y in p for v in (cx + x * s, cy + y * s)], smooth=True, **kw)
    elif key == "games":
        c.create_line(*[v for x, y in ((-0.95, 0.1), (-0.85, -0.45), (-0.45, -0.55), (0.45, -0.55), (0.85, -0.45),
                                          (0.95, 0.1), (0.8, 0.6), (0.45, 0.55), (0.25, 0.2), (-0.25, 0.2),
                                          (-0.45, 0.55), (-0.8, 0.6), (-0.95, 0.1))
                        for v in (cx + x * s, cy + y * s)], smooth=True, **kw)
        c.create_line(cx - 0.6 * s, cy - 0.15 * s, cx - 0.3 * s, cy - 0.15 * s, **kw)
        c.create_line(cx - 0.45 * s, cy - 0.3 * s, cx - 0.45 * s, cy, **kw)
        c.create_oval(cx + 0.35 * s - 2, cy - 0.25 * s - 2, cx + 0.35 * s + 2, cy - 0.25 * s + 2, fill=color,
                      outline=color)
        c.create_oval(cx + 0.55 * s - 2, cy - 0.05 * s - 2, cx + 0.55 * s + 2, cy - 0.05 * s + 2, fill=color,
                      outline=color)
    elif key == "look":
        c.create_oval(cx - s, cy - 0.85 * s, cx + s, cy + 0.85 * s, outline=color, width=w)
        c.create_oval(cx + 0.18 * s, cy + 0.15 * s, cx + 0.55 * s, cy + 0.52 * s, outline=color, width=w,
                      fill=bg or "")
        for dx, dy in ((-0.5, -0.1), (-0.15, -0.5), (0.35, -0.42)):
            c.create_oval(cx + dx * s - 2, cy + dy * s - 2, cx + dx * s + 2, cy + dy * s + 2, fill=color,
                          outline=color)
    elif key == "settings":
        for k in range(8):
            ang = math.radians(k * 45 + 22.5)
            c.create_line(cx + math.cos(ang) * 0.62 * s, cy + math.sin(ang) * 0.62 * s, cx + math.cos(ang) * 0.98 * s,
                          cy + math.sin(ang) * 0.98 * s, fill=color, width=w + 2, capstyle="round")
        c.create_oval(cx - 0.68 * s, cy - 0.68 * s, cx + 0.68 * s, cy + 0.68 * s, outline=color, width=w,
                      fill=bg or "")
        c.create_oval(cx - 0.25 * s, cy - 0.25 * s, cx + 0.25 * s, cy + 0.25 * s, outline=color, width=w)
    elif key == "paw":
        c.create_oval(cx - 0.48 * s, cy - 0.02 * s, cx + 0.48 * s, cy + 0.8 * s, fill=color, outline=color)
        for dx, dy in ((-0.78, -0.22), (-0.3, -0.7), (0.3, -0.7), (0.78, -0.22)):
            c.create_oval(cx + (dx - 0.22) * s, cy + (dy - 0.24) * s, cx + (dx + 0.22) * s, cy + (dy + 0.24) * s,
                          fill=color, outline=color)
    elif key == "day":                              # calendar with a check mark
        round_rect(c, cx - 0.85 * s, cy - 0.7 * s, cx + 0.85 * s, cy + 0.85 * s, 0.25 * s, fill=bg or "",
                   outline=color, width=w)
        c.create_line(cx - 0.85 * s, cy - 0.25 * s, cx + 0.85 * s, cy - 0.25 * s, fill=color, width=w)
        for dx in (-0.45, 0.45):
            c.create_line(cx + dx * s, cy - 0.95 * s, cx + dx * s, cy - 0.5 * s, fill=color, width=w,
                          capstyle="round")
        c.create_line(cx - 0.4 * s, cy + 0.3 * s, cx - 0.1 * s, cy + 0.58 * s, cx + 0.45 * s, cy + 0.02 * s,
                      fill=color, width=w, capstyle="round", joinstyle="round")
    elif key == "cal":                              # calendar page with a grid of days
        round_rect(c, cx - 0.85 * s, cy - 0.7 * s, cx + 0.85 * s, cy + 0.85 * s, 0.25 * s, fill=bg or "",
                   outline=color, width=w)
        c.create_line(cx - 0.85 * s, cy - 0.25 * s, cx + 0.85 * s, cy - 0.25 * s, fill=color, width=w)
        for dx in (-0.45, 0.45):
            c.create_line(cx + dx * s, cy - 0.95 * s, cx + dx * s, cy - 0.5 * s, fill=color, width=w,
                          capstyle="round")
        for gx in (-0.42, 0, 0.42):
            for gy in (0.12, 0.5):
                c.create_oval(cx + gx * s - 1.4, cy + gy * s - 1.4, cx + gx * s + 1.4, cy + gy * s + 1.4,
                              fill=color, outline=color)
    elif key == "menu":
        for dy in (-0.55, 0, 0.55):
            c.create_line(cx - 0.75 * s, cy + dy * s, cx + 0.75 * s, cy + dy * s, fill=color, width=w + 1,
                          capstyle="round")
    elif key == "play":
        c.create_polygon(cx - 0.4 * s, cy - 0.6 * s, cx + 0.6 * s, cy, cx - 0.4 * s, cy + 0.6 * s, fill=color,
                         outline=color, width=w, joinstyle="round")
    elif key == "stop":
        round_rect(c, cx - 0.5 * s, cy - 0.5 * s, cx + 0.5 * s, cy + 0.5 * s, 0.2 * s, fill=color, outline="")
    elif key in ("left", "right"):
        d = -1 if key == "left" else 1
        c.create_line(cx - 0.3 * d * s, cy - 0.55 * s, cx + 0.3 * d * s, cy, cx - 0.3 * d * s, cy + 0.55 * s, **kw)


class Switch(tk.Canvas):
    def __init__(self, parent, value=False, command=None, bg=None):
        super().__init__(parent, width=44, height=26, bg=bg or bg_of(parent), highlightthickness=0,
                         cursor="hand2")
        self.value = bool(value)
        self.command = command
        self.bind("<Button-1>", self.toggle)
        self.draw()

    def draw(self):
        self.delete("all")
        if UI_STYLE in ("clay", "glass"):
            col = ACCENT if self.value else SEG_BG
            round_rect(self, 2, 3, 42, 25, 11, fill=deep(col), outline="")
            round_rect(self, 2, 2, 42, 22, 10, fill=col, outline="")
            kx = 31 if self.value else 13
            self.create_oval(kx - 9, 4, kx + 9, 22, fill=deep("#ffffff"), outline="")
            self.create_oval(kx - 9, 3, kx + 9, 20, fill="#ffffff", outline="")
            return
        col = ACCENT if self.value else SWITCH_OFF
        self.create_oval(2, 2, 22, 22, fill=col, outline=col)
        self.create_oval(20, 2, 40, 22, fill=col, outline=col)
        self.create_rectangle(12, 2, 30, 22, fill=col, outline=col)
        kx = 30 if self.value else 12
        self.create_oval(kx - 8, 4, kx + 8, 20, fill=ON_ACCENT if self.value else "#ffffff", outline="")

    def toggle(self, e=None):
        self.value = not self.value
        self.draw()
        if self.command:
            self.command(self.value)
        return "break"


def Segmented(parent, options, value, command, small=False):
    """Segmented picker: the Clay version is a rounded pill, the Classic one a row of labels."""
    cls = ClaySegmented if UI_STYLE in ("clay", "glass") else FlatSegmented
    return cls(parent, options, value, command, small)


class ClaySegmented(tk.Canvas):
    def __init__(self, parent, options, value, command, small=False):
        self.font = SMALL_FONT if small else UI_FONT
        self.h = 30 if small else 36
        f = tkfont.Font(font=self.font)
        pad = 14 if small else 18
        self.opts = list(options)
        if LANG == "ar":
            self.opts.reverse()
        self.widths = [f.measure(t) + 2 * pad for _v, t in self.opts]
        super().__init__(parent, width=sum(self.widths) + 8, height=self.h + 4, bg=bg_of(parent),
                         highlightthickness=0, cursor="hand2")
        self.value, self.command = value, command
        self.bind("<Button-1>", self.click)
        self.paint()

    def paint(self):
        self.delete("all")
        w = sum(self.widths) + 8
        round_rect(self, 0, 0, w, self.h + 4, (self.h + 4) / 2, fill=SEG_BG, outline="")
        x = 4
        for (v, t), sw in zip(self.opts, self.widths):
            if v == self.value:
                clay_shape(self, x, 3, x + sw, self.h + 1, (self.h - 2) / 2, ACCENT, 3)
            self.create_text(x + sw / 2, self.h / 2 + 1, text=t, font=self.font,
                             fill=ON_ACCENT if v == self.value else TEXT)
            x += sw

    def click(self, e):
        x = 4
        for (v, _t), sw in zip(self.opts, self.widths):
            if x <= e.x < x + sw:
                self.select(v)
                return
            x += sw

    def select(self, v):
        self.value = v
        self.paint()
        if self.command:
            self.command(v)


class FlatSegmented(tk.Frame):
    def __init__(self, parent, options, value, command, small=False):
        super().__init__(parent, bg=SEG_BG, padx=2, pady=2)
        self.btns = {}
        self.value = value
        self.command = command
        side = "right" if LANG == "ar" else "left"
        for v, text in options:
            b = tk.Label(self, text=text, padx=9 if small else 13, pady=3 if small else 5, cursor="hand2",
                         font=SMALL_FONT if small else UI_FONT)
            b.pack(side=side, padx=1)
            b.bind("<Button-1>", lambda e, v=v: self.select(v))
            self.btns[v] = b
        self.paint()

    def paint(self):
        for v, b in self.btns.items():
            on = v == self.value
            b.config(bg=ACCENT if on else SEG_BG, fg=ON_ACCENT if on else TEXT)

    def select(self, v):
        self.value = v
        self.paint()
        if self.command:
            self.command(v)


class Tooltip:
    def __init__(self, widget, text):
        self.widget, self.text, self.tw = widget, text, None
        widget.bind("<Enter>", self.show, add="+")
        widget.bind("<Leave>", self.hide, add="+")

    def show(self, e=None):
        if self.tw:
            return
        self.tw = tk.Toplevel(self.widget)
        borderless(self.tw)
        self.tw.attributes("-topmost", True)
        tk.Label(self.tw, text=self.text, bg=TIP_BG, fg=TIP_FG, font=SMALL_FONT, padx=10, pady=6,
                 wraplength=280, justify="right" if LANG == "ar" else "left").pack()
        x, y = self.widget.winfo_rootx(), self.widget.winfo_rooty() + self.widget.winfo_height() + 4
        self.tw.geometry(f"+{x}+{y}")

    def hide(self, e=None):
        if self.tw:
            self.tw.destroy()
            self.tw = None


class Tooltip_canvas:
    """Tooltip for one tagged item on a canvas."""

    def __init__(self, canvas, tag, text):
        self.cv, self.text, self.tw = canvas, text, None
        canvas.tag_bind(tag, "<Enter>", self.show, add="+")
        canvas.tag_bind(tag, "<Leave>", self.hide, add="+")

    def show(self, e=None):
        if self.tw:
            return
        self.tw = tk.Toplevel(self.cv)
        borderless(self.tw)
        self.tw.attributes("-topmost", True)
        tk.Label(self.tw, text=self.text, bg=TIP_BG, fg=TIP_FG, font=SMALL_FONT, padx=10, pady=6).pack()
        self.tw.geometry(f"+{self.cv.winfo_pointerx() + 12}+{self.cv.winfo_pointery() + 14}")

    def hide(self, e=None):
        if self.tw:
            self.tw.destroy()
            self.tw = None


class CardList(tk.Frame):
    """A scrolling list of rows with a picture or icon, a title, a subtitle and an optional switch."""

    def __init__(self, parent, on_select, height=300):
        super().__init__(parent, bg=CARD)
        self.on_select = on_select
        self.canvas = tk.Canvas(self, bg=CARD, highlightthickness=0, height=height)
        self.sb = ttk.Scrollbar(self, orient="vertical", command=self.canvas.yview)
        self.canvas.configure(yscrollcommand=self.sb.set)
        self.inner = tk.Frame(self.canvas, bg=CARD)
        self.win = self.canvas.create_window(0, 0, window=self.inner, anchor="nw")
        self.inner.bind("<Configure>", lambda e: self.canvas.configure(scrollregion=self.canvas.bbox("all")))
        self.canvas.bind("<Configure>", lambda e: self.canvas.itemconfig(self.win, width=e.width))
        rtl = LANG == "ar"
        self.sb.pack(side="left" if rtl else "right", fill="y")
        self.canvas.pack(side="right" if rtl else "left", fill="both", expand=True)
        self.keep = []

    def scroll(self, e):
        self.canvas.yview_scroll(int(-e.delta / 120) or (-1 if e.delta > 0 else 1), "units")

    def set_items(self, items, selected):
        for w in self.inner.winfo_children():
            w.destroy()
        self.keep = []
        rtl = LANG == "ar"
        start, end, anchor = ("right", "left", "e") if rtl else ("left", "right", "w")
        for it in items:
            sel = it["key"] == selected
            bg = ROW_SEL if sel else ROW
            row = tk.Frame(self.inner, bg=bg, cursor="hand2", highlightthickness=1,
                           highlightbackground=ACCENT if sel else BORDER)
            row.pack(fill="x", pady=3, padx=2)
            tk.Frame(row, bg=ACCENT if sel else bg, width=4).pack(side=start, fill="y")
            if it.get("image") is not None:
                self.keep.append(it["image"])
                tk.Label(row, image=it["image"], bg=bg).pack(side=start, padx=6, pady=4)
            elif it.get("icon"):
                cv = tk.Canvas(row, width=34, height=34, bg=bg, highlightthickness=0)
                cv.create_oval(2, 2, 32, 32, fill=it.get("icon_bg", ACCENT), outline="")
                cv.create_text(17, 17, text=it["icon"], fill=ON_ACCENT, font=(SYMBOL_FONT, 13, "bold"))
                cv.pack(side=start, padx=8, pady=6)
            if it.get("switch") is not None:
                value, cb = it["switch"]
                sw = Switch(row, value, cb, bg=bg)
                sw.pack(side=end, padx=8)
                if it.get("switch_tip"):
                    Tooltip(sw, it["switch_tip"])
            texts = tk.Frame(row, bg=bg, width=10)
            texts.pack(side=start, fill="x", expand=True, padx=4, pady=4)
            labels_ = [tk.Label(texts, text=it["title"], bg=bg, fg=TEXT, font=("Segoe UI Semibold", 10),
                                anchor=anchor, width=1, justify="right" if rtl else "left")]
            labels_[0].pack(fill="x")
            if it.get("subtitle"):
                labels_.append(tk.Label(texts, text=it["subtitle"], bg=bg, fg=MUTED, font=SMALL_FONT, anchor=anchor,
                                        width=1, justify="right" if rtl else "left"))
                labels_[-1].pack(fill="x")
            texts.bind("<Configure>", lambda e, ls=labels_: [l_.config(wraplength=max(60, e.width - 4)) for l_ in ls])
            self._bind(row, it["key"])

    def _bind(self, w, key):
        if isinstance(w, Switch):
            return
        w.bind("<Button-1>", lambda e: self.on_select(key))
        for ch in w.winfo_children():
            self._bind(ch, key)


SUN = {"rise": 6 * 60, "set": 18 * 60}          # minutes after midnight, updated from your city's prayer times
SKY = {  # (top, bottom) colours for each part of the day
    "night": ("#0f1630", "#2a3560"), "dawn": ("#3b4a7a", "#f6a37a"), "day": ("#7cc7ea", "#d3f0f2"),
    "dusk": ("#41386e", "#f08a6b"),
}


def sky_now(when=None):
    """(phase, sky top, sky bottom, sun_or_moon_progress 0..1, is_night) for the real local time."""
    lt = time.localtime(when or time.time())
    m = lt.tm_hour * 60 + lt.tm_min + lt.tm_sec / 60
    rise, sset = SUN["rise"], SUN["set"]
    if rise - 50 <= m < rise + 30:
        k = (m - (rise - 50)) / 80
        a, b = SKY["night"], SKY["dawn"] if k < 0.5 else SKY["day"]
        kk = k * 2 if k < 0.5 else (k - 0.5) * 2
        if k >= 0.5:
            a = SKY["dawn"]
        top, bot = mix(a[0], b[0], kk), mix(a[1], b[1], kk)
        return "dawn", top, bot, max(0.0, (m - rise) / max(1, sset - rise)), False
    if rise + 30 <= m < sset - 40:
        return "day", SKY["day"][0], SKY["day"][1], (m - rise) / max(1, sset - rise), False
    if sset - 40 <= m < sset + 40:
        k = (m - (sset - 40)) / 80
        a, b = (SKY["day"], SKY["dusk"]) if k < 0.5 else (SKY["dusk"], SKY["night"])
        kk = k * 2 if k < 0.5 else (k - 0.5) * 2
        top, bot = mix(a[0], b[0], kk), mix(a[1], b[1], kk)
        return "dusk", top, bot, min(1.0, (m - rise) / max(1, sset - rise)), k > 0.6
    night_len = 1440 - (sset - rise)
    since = (m - sset) % 1440
    return "night", SKY["night"][0], SKY["night"][1], since / max(1, night_len), True


def draw_desktop(c, w, h, t, taskbar=True):
    """Draws a small desktop whose sky follows the real time: sunrise, day, sunset and a starry night.
    Returns the ground y."""
    c.delete("all")
    phase, top, bottom, prog, night = sky_now()
    for i in range(10):
        c.create_rectangle(0, i * h / 10, w, (i + 1) * h / 10 + 1, fill=mix(top, bottom, i / 9), outline="")
    arc = lambda p: (40 + (w - 80) * (1 - p), h * 0.62 - math.sin(p * math.pi) * h * 0.5)
    if night or phase == "dusk":
        n_star = 34 if night else 12
        for k in range(n_star):
            sx = (k * 97.3) % w
            sy = (k * 37.1) % (h * 0.55)
            r = 1 + (k % 3 == 0)
            tw = 0.5 + 0.5 * math.sin(t * 2 + k)
            c.create_oval(sx - r, sy - r, sx + r, sy + r, fill=mix("#6c7086", "#fff7e0", tw), outline="")
    if night:
        mx, my = arc(min(0.98, max(0.02, prog)))
        c.create_oval(mx - 26, my - 26, mx + 26, my + 26, fill=mix(top, "#fff4c2", 0.18), outline="")
        c.create_oval(mx - 18, my - 18, mx + 18, my + 18, fill="#fbefc4", outline="")
        c.create_oval(mx - 8, my - 22, mx + 24, my + 12, fill=mix(top, bottom, 0.2), outline="")
    else:
        sx, sy = arc(min(1.0, max(0.0, prog)))
        glow = "#ffd88a" if phase == "day" else "#ffb36b"
        c.create_oval(sx - 34, sy - 34, sx + 34, sy + 34, fill=mix(bottom, glow, 0.35), outline="")
        c.create_oval(sx - 24, sy - 24, sx + 24, sy + 24, fill=glow, outline="")
        c.create_oval(sx - 16, sy - 16, sx + 16, sy + 16, fill="#ffe9a8" if phase == "day" else "#ffcf8a",
                      outline="")
    cloud = {"night": "#3a4470", "dusk": "#f2b8a8", "dawn": "#f7c9b8"}.get(phase, "#ffffff")
    for k, (x0, cy, sz) in enumerate(((40, 42, 1.0), (240, 30, 0.75), (470, 58, 1.15), (690, 36, 0.9))):
        x = (x0 + t * 10 * (0.6 + 0.2 * k)) % (w + 180) - 90
        for dx, dy, r in ((0, 0, 16), (18, -8, 20), (38, 0, 16), (18, 4, 18)):
            r *= sz
            c.create_oval(x + dx * sz - r, cy + dy * sz - r, x + dx * sz + r, cy + dy * sz + r,
                          fill=cloud, outline="")
    ground = h - (26 if taskbar else 18)
    h1, h2 = ("#24413f", "#1c3633") if night else (("#8fbf9a", "#6fa886") if phase in ("dawn", "dusk")
                                                    else ("#a8dcb0", "#86c895"))
    c.create_polygon(0, ground, 0, ground - 40, w * 0.25, ground - 70, w * 0.5, ground - 30, w * 0.75,
                     ground - 64, w, ground - 36, w, ground, fill=h1, outline="")
    c.create_polygon(0, ground, 0, ground - 22, w * 0.3, ground - 36, w * 0.62, ground - 18, w, ground - 30,
                     w, ground, fill=h2, outline="")
    if taskbar:
        c.create_rectangle(0, ground, w, h, fill="#11111b" if night else "#1f2433", outline="")
        cols = ["#5b8be0", "#f2b134", "#22c55e", "#e05d6f", "#8a5cd6", "#f2f2f2"]
        x = w / 2 - len(cols) * 13
        for k, col in enumerate(cols):
            c.create_rectangle(x + k * 26, ground + 6, x + k * 26 + 16, ground + 22, fill=col, outline="")
    else:
        c.create_rectangle(0, ground, w, h, fill="#5f8f8c", outline="")
    return ground




class ScrollFrame(tk.Frame):
    """A column whose content scrolls up and down (mouse wheel or the thin bar) when it is taller than the
    space it has. Put widgets in .inner."""

    def __init__(self, parent, bg=None, width=None, height=None):
        bg = bg or bg_of(parent)
        super().__init__(parent, bg=bg)
        if width or height:
            if width:
                self.config(width=width)
            if height:
                self.config(height=height)
            self.pack_propagate(False)
        self.canvas = tk.Canvas(self, bg=bg, highlightthickness=0, bd=0)
        self.sb = ttk.Scrollbar(self, orient="vertical", command=self.canvas.yview)
        self.inner = tk.Frame(self.canvas, bg=bg)
        self.win = self.canvas.create_window(0, 0, window=self.inner, anchor="nw")
        self.canvas.configure(yscrollcommand=self._set)
        self.inner.bind("<Configure>", lambda e: self.canvas.configure(scrollregion=(0, 0, e.width, e.height)))
        self.canvas.bind("<Configure>", lambda e: self.canvas.itemconfig(self.win, width=e.width))
        rtl = LANG == "ar"
        self.sb.pack(side="left" if rtl else "right", fill="y")
        self.canvas.pack(side="right" if rtl else "left", fill="both", expand=True)

    def _set(self, a, b):
        self.sb.set(a, b)

    def scroll(self, e):
        if float(self.canvas.yview()[0]) <= 0 and float(self.canvas.yview()[1]) >= 1:
            return
        self.canvas.yview_scroll(int(-e.delta / 120) or (-1 if e.delta > 0 else 1), "units")


class Tile(tk.Frame):
    """A big clickable button with a round icon and a label (Home page quick actions)."""

    def __new__(cls, *a, **k):
        if UI_STYLE in ("clay", "glass") and cls is Tile:
            return ClayTile(*a, **k)
        return super().__new__(cls)

    def __init__(self, parent, icon, text, command, color=None, width=104):
        super().__init__(parent, bg=TILE, cursor="hand2", highlightthickness=1, highlightbackground=BORDER,
                         width=width, height=78)
        self.pack_propagate(False)
        self.command = command
        self.cv = tk.Canvas(self, width=36, height=36, bg=TILE, highlightthickness=0, cursor="hand2")
        color = color or ACCENT
        self.cv.create_oval(2, 2, 34, 34, fill=color, outline="")
        self.cv.create_text(18, 18, text=icon, fill=ink_on(color), font=(SYMBOL_FONT, 14, "bold"))
        self.cv.pack(pady=(8, 2))
        self.lbl = tk.Label(self, text=text, bg=TILE, fg=TEXT, font=SMALL_FONT, cursor="hand2", wraplength=width - 8)
        self.lbl.pack()
        for w in (self, self.cv, self.lbl):
            w.bind("<Button-1>", lambda e: self.command())
            w.bind("<Enter>", lambda e: self.paint(TILE_H))
            w.bind("<Leave>", lambda e: self.paint(TILE))

    def paint(self, bg):
        for w in (self, self.cv, self.lbl):
            w.config(bg=bg)


class ClayTile(tk.Canvas):
    """Puffy pastel quick-action button: white icon bubble, label, raises on hover and sinks on click."""

    def __init__(self, parent, icon, text, command, color=None, width=104):
        super().__init__(parent, width=width, height=78, bg=bg_of(parent), highlightthickness=0, cursor="hand2")
        self.icon, self.text, self.command, self.color, self.w = icon, text, command, color or ACCENT, width
        self.state_ = "idle"
        self.bind("<Enter>", lambda e: self.paint("hover"))
        self.bind("<Leave>", lambda e: self.paint("idle"))
        self.bind("<ButtonPress-1>", lambda e: self.paint("down"))
        self.bind("<ButtonRelease-1>", self.release)
        self.paint("idle")

    def release(self, e):
        self.paint("hover")
        if 0 <= e.x <= self.w and 0 <= e.y <= 78:
            self.command()

    def paint(self, state):
        self.state_ = state
        self.delete("all")
        lift = {"idle": 0, "hover": -2, "down": 3}[state]
        fill = _hexmix(CARD, self.color, 0.3 if state != "hover" else 0.4)
        band = _hexmix(CARD, self.color, 0.62)
        top = 4 + lift
        depth = 6 - max(0, lift)
        round_rect(self, 2, top + depth, self.w - 2, 76, 18, fill=band, outline="")
        round_rect(self, 2, top, self.w - 2, 76 - depth, 18, fill=fill, outline="")
        cy = top + 20
        self.create_oval(self.w / 2 - 15, cy - 14, self.w / 2 + 15, cy + 16, fill=deep("#ffffff"), outline="")
        self.create_oval(self.w / 2 - 15, cy - 15, self.w / 2 + 15, cy + 14, fill="#ffffff", outline="")
        self.create_text(self.w / 2, cy, text=self.icon, fill=self.color, font=(SYMBOL_FONT, 13, "bold"))
        self.create_text(self.w / 2, top + 49, text=self.text, fill=ink_on(fill) if THEME == "light" else TEXT,
                         font=SMALL_FONT, width=self.w - 10, justify="center")


class GameCard(tk.Canvas):
    """A big puffy game card: icon bubble, title, description, best score and a Play pill."""
    W, H = 260, 268

    def __init__(self, parent, icon, title, desc, color, command, key):
        super().__init__(parent, width=self.W, height=self.H, bg=bg_of(parent), highlightthickness=0, cursor="hand2")
        self.icon, self.title, self.desc, self.color, self.command, self.key = icon, title, desc, color, command, key
        self.best = ""
        self.new = False
        self.state_ = "idle"
        self.bind("<Enter>", lambda e: self.paint("hover"))
        self.bind("<Leave>", lambda e: self.paint("idle"))
        self.bind("<ButtonPress-1>", lambda e: self.paint("down"))
        self.bind("<ButtonRelease-1>", self.release)
        self.paint("idle")

    def set_best(self, text):
        self.best = text
        self.paint(self.state_)

    def release(self, e):
        self.paint("hover")
        if 0 <= e.x <= self.W and 0 <= e.y <= self.H:
            self.command()

    def paint(self, state):
        self.state_ = state
        self.delete("all")
        W, H = self.W, self.H
        lift = {"idle": 0, "hover": -3, "down": 3}[state]
        top = 6 + lift
        depth = 7 - max(0, lift)
        fill = _hexmix(CARD, self.color, 0.16 if state != "hover" else 0.24)
        if UI_STYLE == "glass":
            fill = _hexmix(BG, "#ffffff", 0.35 if THEME == "light" else 0.08)
        round_rect(self, 3, top + depth, W - 3, H - 3, 26, fill=_hexmix(CARD, self.color, 0.45), outline="")
        round_rect(self, 3, top, W - 3, H - 3 - depth, 26, fill=fill,
                   outline=_hexmix(fill, "#ffffff", 0.5) if UI_STYLE == "glass" else "")
        self.create_line(30, top + 3, W - 30, top + 3, fill=_hexmix(fill, "#ffffff", 0.6), width=2, capstyle="round")
        cy = top + 52
        self.create_oval(W / 2 - 36, cy - 33, W / 2 + 36, cy + 39, fill=_hexmix(self.color, "#000000", 0.12),
                         outline="")
        self.create_oval(W / 2 - 36, cy - 36, W / 2 + 36, cy + 36, fill=self.color, outline="")
        self.create_text(W / 2, cy, text=self.icon, font=(EMOJI_FONT, 28))
        if getattr(self, "new", False):
            nx = 34 if LANG == "ar" else W - 34
            round_rect(self, nx - 24, top + 12, nx + 24, top + 32, 10, fill=pal("red"), outline="")
            self.create_text(nx, top + 22, text=T("new_tag"), fill="#ffffff", font=("Segoe UI Semibold", 9))
        rtl = LANG == "ar"
        self.create_text(W / 2, top + 112, text=rlm(self.title) if rtl else self.title, fill=TEXT,
                         font=("Segoe UI Semibold", 13))
        self.create_text(W / 2, top + 134, anchor="n", text=rlm(self.desc) if rtl else self.desc, fill=MUTED,
                         font=SMALL_FONT, width=W - 40, justify="center")
        if self.best:
            self.create_text(W / 2, top + 194, anchor="n", text=rlm(self.best) if rtl else self.best, fill=self.color
                             if THEME == "dark" else _hexmix(self.color, "#000000", 0.35), font=("Segoe UI Semibold", 9))
        bw = 108
        by = H - depth - 40
        round_rect(self, W / 2 - bw / 2, by + 3, W / 2 + bw / 2, by + 31, 14, fill=deep(ACCENT), outline="")
        round_rect(self, W / 2 - bw / 2, by, W / 2 + bw / 2, by + 28, 14, fill=ACCENT, outline="")
        self.create_text(W / 2, by + 14, text=("▶  " + T("play")) if not rtl else (rlm(T("play")) + "  ◀"),
                         fill=ON_ACCENT, font=("Segoe UI Semibold", 10))


class StatTile(tk.Frame):
    """A small status card: coloured icon, a label and a live value."""

    def __init__(self, parent, icon, label, color, rtl):
        if UI_STYLE in ("clay", "glass"):
            super().__init__(parent, bg=bg_of(parent))
            box = ClayBox(self, TILE, radius=16, depth=4, pad=(10, 8))
            box.pack(fill="both", expand=True)
            host = box.body
        else:
            super().__init__(parent, bg=TILE, padx=10, pady=8)
            host = self
        side = "right" if rtl else "left"
        cv = tk.Canvas(host, width=34, height=34, bg=TILE, highlightthickness=0)
        cv.create_oval(2, 2, 32, 32, fill=color, outline="")
        cv.create_text(17, 17, text=icon, fill=ON_ACCENT, font=(SYMBOL_FONT, 13, "bold"))
        cv.pack(side=side)
        box = tk.Frame(host, bg=TILE)
        box.pack(side=side, padx=8, fill="x", expand=True)
        anchor = "e" if rtl else "w"
        lab_ = tk.Label(box, text=label, bg=TILE, fg=MUTED, font=SMALL_FONT, anchor=anchor, justify=side,
                        wraplength=118, width=1)
        lab_.pack(fill="x")
        self.value = tk.Label(box, text="", bg=TILE, fg=TEXT, font=("Segoe UI Semibold", 13), anchor=anchor, width=1)
        self.value.pack(fill="x")
        box.bind("<Configure>", lambda e: lab_.config(wraplength=max(60, e.width - 2)))

    def set(self, text):
        self.value.config(text=text)


class TodoList(CardList):
    """Scrolling to-do list: a check box, the task and a delete button on each row."""

    def set_todos(self, todos, on_toggle, on_delete):
        for w in self.inner.winfo_children():
            w.destroy()
        rtl = LANG == "ar"
        start, end, anchor = ("right", "left", "e") if rtl else ("left", "right", "w")
        if not todos:
            tk.Label(self.inner, text=T("todo_empty"), bg=CARD, fg=MUTED, font=UI_FONT).pack(pady=20)
            return
        for i, t in enumerate(todos):
            done = t["done"]
            row = tk.Frame(self.inner, bg=ROW, highlightthickness=1, highlightbackground=BORDER)
            row.pack(fill="x", pady=3, padx=2)
            cb = tk.Canvas(row, width=26, height=26, bg=ROW, highlightthickness=0, cursor="hand2")
            round_rect(cb, 3, 3, 23, 23, 6, fill=GOOD if done else INPUT, outline=GOOD if done else ACCENT, width=2)
            if done:
                cb.create_line(8, 13, 12, 18, 19, 8, fill=ON_ACCENT if THEME == "dark" else "#ffffff", width=3)
            cb.pack(side=start, padx=8, pady=6)
            cb.bind("<Button-1>", lambda e, i=i: on_toggle(i))
            x = tk.Label(row, text="✕", bg=ROW, fg=MUTED, font=(UI_FONT, 10), cursor="hand2", padx=8)
            x.pack(side=end)
            x.bind("<Button-1>", lambda e, i=i: on_delete(i))
            x.bind("<Enter>", lambda e, w=x: w.config(fg=BAD))
            x.bind("<Leave>", lambda e, w=x: w.config(fg=MUTED))
            lbl = tk.Label(row, text=t["text"], bg=ROW, fg=MUTED if done else TEXT, anchor=anchor,
                           justify="right" if has_ar(t["text"]) else "left", wraplength=230, cursor="hand2",
                           font=(AR_FONT, 10, "overstrike") if done else (AR_FONT, 10))
            lbl.pack(side=start, fill="x", expand=True, pady=6)
            lbl.bind("<Button-1>", lambda e, i=i: on_toggle(i))


class XOGame:
    """Tic-tac-toe against one of your characters. You are X, the character is O."""
    LINES = [(0, 1, 2), (3, 4, 5), (6, 7, 8), (0, 3, 6), (1, 4, 7), (2, 5, 8), (0, 4, 8), (2, 4, 6)]
    CELL = 104

    def __init__(self, app, pet_name):
        self.app = app
        self.name = pet_name
        top = self.top = tk.Toplevel(app.root)
        top.title(T("xo_title", name=pet_name))
        top.configure(bg=BG)
        top.resizable(False, False)
        side = "right" if LANG == "ar" else "left"
        other = "left" if LANG == "ar" else "right"
        head = tk.Frame(top, bg=CARD, highlightthickness=1, highlightbackground=BORDER)
        head.pack(fill="x", padx=14, pady=(14, 8))
        cfg = app.store["characters"].get(pet_name) or {}
        self.img = app.sprites.get(app.dress(cfg), "wave", 1, CALM_FACE, 0, False, False, 2, None)
        tk.Label(head, image=self.img, bg=CARD).pack(side=side, padx=10, pady=8)
        box = tk.Frame(head, bg=CARD)
        box.pack(side=side, fill="x", expand=True)
        tk.Label(box, text=T("xo_title", name=pet_name), bg=CARD, fg=TEXT, font=BOLD_FONT).pack(anchor="e" if LANG == "ar" else "w")
        self.score_lbl = tk.Label(box, text="", bg=CARD, fg=MUTED, font=SMALL_FONT)
        self.score_lbl.pack(anchor="e" if LANG == "ar" else "w")
        self.cv = tk.Canvas(top, width=self.CELL * 3, height=self.CELL * 3, bg=CARD, highlightthickness=1,
                            highlightbackground=BORDER, cursor="hand2")
        self.cv.pack(padx=14)
        self.cv.bind("<Button-1>", self.click)
        self.status = tk.Label(top, text="", bg=BG, fg=TEXT, font=("Segoe UI Semibold", 11))
        self.status.pack(pady=(8, 4))
        bar = tk.Frame(top, bg=BG)
        bar.pack(fill="x", padx=14, pady=(0, 14))
        ttk.Button(bar, text=T("xo_new"), style="Accent.TButton", command=self.new_game).pack(side=side)
        Segmented(bar, [(v, T(v)) for v in ("easy", "normal", "hard")], app.store.get("xo_level", "normal"),
                  self.set_level, small=True).pack(side=other)
        self.new_game()

    def set_level(self, v):
        self.app.store["xo_level"] = v
        self.app.save(quiet=True)

    def new_game(self):
        self.board = [""] * 9
        self.over = False
        self.win_line = None
        self.status.config(text=T("xo_turn_you"))
        self.draw()

    def draw(self):
        c, n = self.cv, self.CELL
        c.delete("all")
        for k in (1, 2):
            c.create_line(k * n, 12, k * n, 3 * n - 12, fill=BORDER, width=4, capstyle="round")
            c.create_line(12, k * n, 3 * n - 12, k * n, fill=BORDER, width=4, capstyle="round")
        for i, v in enumerate(self.board):
            x, y = (i % 3) * n, (i // 3) * n
            m = 26
            if v == "X":
                c.create_line(x + m, y + m, x + n - m, y + n - m, fill=ACCENT, width=10, capstyle="round")
                c.create_line(x + n - m, y + m, x + m, y + n - m, fill=ACCENT, width=10, capstyle="round")
            elif v == "O":
                c.create_oval(x + m, y + m, x + n - m, y + n - m, outline=PAL["peach"], width=10)
        if self.win_line:
            a, _, b = self.win_line
            ax, ay = (a % 3) * n + n / 2, (a // 3) * n + n / 2
            bx, by = (b % 3) * n + n / 2, (b // 3) * n + n / 2
            c.create_line(ax, ay, bx, by, fill=PAL["green"], width=8, capstyle="round")
        sc = self.app.store["xo_score"]
        self.score_lbl.config(text=f"{T('xo_you')}: {sc['me']}    {T('xo_pet', name=self.name)}: {sc['pet']}    "
                                   f"{T('xo_draws')}: {sc['draw']}")

    def winner(self, b):
        for line in self.LINES:
            x, y, z = line
            if b[x] and b[x] == b[y] == b[z]:
                return b[x], line
        if all(b):
            return "draw", None
        return None, None

    def click(self, e):
        if self.over:
            return
        i = (e.y // self.CELL) * 3 + (e.x // self.CELL)
        if not 0 <= i < 9 or self.board[i]:
            return
        self.board[i] = "X"
        play_sound(self.app.store, "pop")
        self.draw()
        if not self.check():
            self.over = True          # wait for the character
            self.status.config(text=T("xo_turn_pet", name=self.name))
            self.top.after(550, self.pet_move)

    def minimax(self, b, me):
        w, _ = self.winner(b)
        if w == "O":
            return 1, None
        if w == "X":
            return -1, None
        if w == "draw":
            return 0, None
        best = (-2, None) if me else (2, None)
        for i in range(9):
            if not b[i]:
                b[i] = "O" if me else "X"
                sc, _ = self.minimax(b, not me)
                b[i] = ""
                if (me and sc > best[0]) or (not me and sc < best[0]):
                    best = (sc, i)
        return best

    def pet_move(self):
        if not self.top.winfo_exists():
            return
        free = [i for i in range(9) if not self.board[i]]
        if not free:
            return
        smart = {"easy": 0.25, "normal": 0.65, "hard": 1.0}.get(self.app.store.get("xo_level", "normal"), 0.65)
        if random.random() < smart:
            _, i = self.minimax(list(self.board), True)
            i = free[0] if i is None else i
        else:
            i = random.choice(free)
        self.board[i] = "O"
        self.over = False
        play_sound(self.app.store, "jump")
        self.draw()
        if not self.check():
            self.status.config(text=T("xo_turn_you"))

    def check(self):
        w, line = self.winner(self.board)
        if not w:
            return False
        self.over = True
        self.win_line = line
        sc = self.app.store["xo_score"]
        pet = self.app.pets.get(self.name)
        if w == "X":
            sc["me"] += 1
            self.status.config(text=T("xo_win_you"))
            if pet:
                pet.say(say_line("xo_you_win", self.app.store), 4, kind="good")
                pet.wave_until = time.time() + 2
        elif w == "O":
            sc["pet"] += 1
            self.status.config(text=T("xo_win_pet", name=self.name))
            if pet:
                pet.celebrate(say_line("xo_pet_win", self.app.store))
        else:
            sc["draw"] += 1
            self.status.config(text=T("xo_tie"))
            if pet:
                pet.say(say_line("xo_draw", self.app.store), 4)
        self.app.save(quiet=True)
        self.draw()
        return True


# ---------------------------------------------------------------------------
# The studio window
# ---------------------------------------------------------------------------
class App:
    def __init__(self):
        self.store = load_store()
        set_lang(self.store.get("lang", "ar"))
        self.manual = None
        self.music_on = False
        self.window_title = ""
        self.pets = {}
        self.meetings = []
        self.focus_end = None
        self.phase = None             # "focus" or "break" while a Pomodoro runs
        self.round = 0
        self.game = None
        self.season = None
        self.mons = []
        self.pointer = (0, 0)
        self.pointer_moved = 0.0
        self.fs_hidden = False
        self.last_fg = 0
        self.rem_last = {}
        self.tray = None
        self.next_climb = time.time() + random.uniform(120, 300)
        self.last_fast = time.time()
        now = time.time()
        self.last_touch = now
        self.was_away = False
        self.back_until = 0.0
        self.next_meet_check = now + 6
        self.next_question = now + self.question_gap()
        self.next_greet = now + self.greet_gap()
        self.ctx = {"music": False, "idle": 0.0, "window": "", "back": False, "hour": time.localtime().tm_hour}
        self.mood = pick_mood(self.store["moods"], None, self.ctx)
        self.selected_char = self.store["active"]
        self.selected_mood = None
        self.sprites = SpriteCache()
        self.tick = 0
        self.preview_pose = "auto"
        self.pv_x, self.pv_dir = 300, 1
        self.sims = {}
        self.detail_tab = "look"
        self.chat_lang = speech(self.store)
        self.qa_index = None
        self.sugg_job = None
        self.toast_job = None
        self.page = "home"
        self.shell = None
        self.speech_segs = []
        # v10 add-ons
        apply_store_look(self.store)
        self.closing = False
        self.app_start = now
        self.manual_until = 0.0
        self.weather = None
        self.weather_result = None
        self.weather_next = now + 3
        self.geo_result = None
        self.bat_low = False
        self.bat_last = (None, None)
        self.bat_next_say = 0.0
        self.charge_until = 0.0
        self.net_bad = False
        self.net_fails = 0
        self.offline_since = 0.0
        self.was_offline = False
        self.typing_real = False
        self.typing_said = 0.0
        self.night_real = False
        self.prayer_cache = (None, {})
        self.prayer_done = set()
        self.power_last = {}
        self.demo = {}
        self.lowbat = self.typing_fast = self.night_on = self.offline = False
        self.bugs = None
        self.xo = None
        self.ptr_hist = collections.deque()
        self.dizzy_cool = 0.0
        self.keys = KeyCounter()
        self.keys.start()
        self.brain = Brain(self)
        self.timers = [t_ for t_ in self.store.get("timers", []) if isinstance(t_, dict) and t_.get("end", 0) > now - 60]

        try:
            make_backup()
        except Exception:
            log_error()
        prepare_sounds()
        self.season = season_now(self.store)
        for r in self.store["reminders"]:
            r["_start"] = now
        self.root = tk.Tk()
        self.root.report_callback_exception = self.on_tk_error
        self.mons = monitors(self.root)
        self.root.title(APP_NAME)
        self.root.geometry("1280x800")
        self.root.minsize(1200, 740)
        self.root.configure(bg=BG)
        self.apply_ui_scale()
        self.setup_style()
        self.root.bind_all("<MouseWheel>", self.on_wheel)
        self.build_ui()
        self.root.protocol("WM_DELETE_WINDOW", self.quit_app)
        self.root.after(500, self.slow_tick)
        self.root.after(250, self.fast_tick)
        self.root.after(100, self.animate)
        self.root.after(400, self.track_pointer)
        threading.Thread(target=self.net_loop, daemon=True).start()
        self.power = start_power_watch(lambda kind: self.root.after(0, lambda: self.on_power(kind)))
        if self.store.get("start_on_open", True):
            self.start_pets()
            if self.store.get("welcome_done"):
                self.root.after(500, self.root.iconify)
        if not self.store.get("welcome_done"):
            self.root.after(700, self.show_welcome)
        self.update_status()
        start_hotkey(lambda: self.root.after(0, self.toggle_pets))
        self.start_tray()
        if LOAD_NOTE:
            self.root.after(800, lambda: self.toast(T("loaded_backup"), BAD))

    def on_tk_error(self, *args):
        try:
            with open(LOG_PATH, "a", encoding="utf-8") as f:
                f.write(time.strftime("%Y-%m-%d %H:%M:%S") + "\n" + "".join(traceback.format_exception(*args)) + "\n")
        except OSError:
            pass
        try:
            self.toast(T("error_logged"), BAD)
        except Exception:
            pass

    def on_wheel(self, e):
        w = e.widget
        while isinstance(w, tk.Misc):
            if isinstance(w, (CardList, ScrollFrame)):
                w.scroll(e)
                return
            w = w.master

    # ----- look -----
    def setup_style(self):
        st = ttk.Style(self.root)
        try:
            st.theme_use("clam")
        except tk.TclError:
            pass
        self.root.configure(bg=BG)
        st.configure(".", font=UI_FONT, background=BG, foreground=TEXT, bordercolor=BORDER, lightcolor=BORDER,
                     darkcolor=BORDER, troughcolor=BG, fieldbackground=INPUT, insertcolor=TEXT,
                     selectbackground=ACCENT, selectforeground=ON_ACCENT)
        st.configure("TFrame", background=BG)
        st.configure("Card.TFrame", background=CARD)
        st.configure("TLabel", background=BG, foreground=TEXT)
        st.configure("Card.TLabel", background=CARD, foreground=TEXT)
        st.configure("CardBold.TLabel", background=CARD, foreground=TEXT, font=("Segoe UI Semibold", 10))
        st.configure("Muted.TLabel", background=CARD, foreground=MUTED, font=SMALL_FONT)
        st.configure("PageMuted.TLabel", background=BG, foreground=MUTED)
        st.configure("CardTitle.TLabel", background=CARD, foreground=TEXT, font=BOLD_FONT)
        st.configure("Big.TLabel", background=CARD, foreground=TEXT, font=("Segoe UI Semibold", 20))
        st.configure("Title.TLabel", background=BG, foreground=TEXT, font=TITLE_FONT)
        st.configure("TButton", padding=(12, 6), relief="flat", borderwidth=0, background=BTN,
                     foreground=TEXT, focuscolor=BTN)
        st.map("TButton", background=[("active", BTN_H), ("pressed", BTN_P)], foreground=[("disabled", MUTED)])
        st.configure("Accent.TButton", background=ACCENT, foreground=ON_ACCENT, focuscolor=ACCENT)
        st.map("Accent.TButton", background=[("active", ACCENT_H), ("pressed", ACCENT_H)])
        st.configure("Danger.TButton", background=DANGER_BG, foreground=DANGER_FG, focuscolor=DANGER_BG)
        st.map("Danger.TButton", background=[("active", _hexmix(DANGER_BG, DANGER_FG, 0.15))])
        st.configure("Chip.TButton", padding=(6, 3), background=CHIP, foreground=TEXT, font=SMALL_FONT,
                     focuscolor=CHIP)
        st.configure("ChipOn.TButton", padding=(6, 3), background=ACCENT, foreground=ON_ACCENT,
                     font=SMALL_FONT, focuscolor=ACCENT)
        st.map("Chip.TButton", background=[("active", CHIP_H)])
        st.map("ChipOn.TButton", background=[("active", ACCENT_H)])
        st.configure("TCombobox", padding=5, fieldbackground=INPUT, background=INPUT, foreground=TEXT,
                     arrowsize=14, arrowcolor=TEXT, bordercolor=BORDER, lightcolor=BORDER, darkcolor=BORDER)
        st.map("TCombobox", fieldbackground=[("readonly", INPUT)], selectbackground=[("readonly", INPUT)],
               selectforeground=[("readonly", TEXT)], foreground=[("readonly", TEXT)],
               bordercolor=[("focus", ACCENT)], background=[("active", INPUT)])
        st.configure("TEntry", padding=5, fieldbackground=INPUT, foreground=TEXT, insertcolor=TEXT,
                     bordercolor=BORDER, lightcolor=BORDER, darkcolor=BORDER)
        st.map("TEntry", bordercolor=[("focus", ACCENT)])
        st.configure("Card.TCheckbutton", background=CARD, foreground=TEXT, indicatorbackground=INPUT,
                     indicatorforeground=ACCENT)
        st.map("Card.TCheckbutton", background=[("active", CARD)])
        st.configure("Card.Horizontal.TScale", background=CARD, troughcolor=SEG_BG)
        st.configure("TSpinbox", padding=4, arrowsize=12, fieldbackground=INPUT, foreground=TEXT,
                     background=BTN, arrowcolor=TEXT, insertcolor=TEXT)
        st.configure("Vertical.TScrollbar", background=BTN, troughcolor=CARD, bordercolor=CARD,
                     arrowcolor=MUTED, lightcolor=BTN, darkcolor=BTN)
        st.map("Vertical.TScrollbar", background=[("active", BTN_H)])
        self.root.option_add("*TCombobox*Listbox.font", UI_FONT)
        self.root.option_add("*TCombobox*Listbox.background", INPUT)
        self.root.option_add("*TCombobox*Listbox.foreground", TEXT)
        self.root.option_add("*TCombobox*Listbox.selectBackground", ACCENT)
        self.root.option_add("*TCombobox*Listbox.selectForeground", ON_ACCENT)
        self.root.option_add("*Menu.background", CARD)
        self.root.option_add("*Menu.foreground", TEXT)
        self.root.option_add("*Menu.activeBackground", ACCENT)
        self.root.option_add("*Menu.activeForeground", ON_ACCENT)
        self.root.option_add("*Menu.font", UI_FONT)
        if UI_STYLE in ("clay", "glass"):
            self.clay_style(st)

    def clay_style(self, st):
        """Rounded, puffy ttk buttons and fields (image elements, 9-slice scaled)."""
        self.style_gen = getattr(self, "style_gen", 0) + 1
        self.clay_imgs = []
        g = self.style_gen

        def el(name, fill, hover, press, edge, r=14, depth=4, ring=None, focus=None):
            n = f"clay{g}{name}"
            if UI_STYLE == "glass":
                depth, ring = 1, ring or _hexmix(fill, "#ffffff", 0.7 if THEME == "light" else 0.2)
            mk = lambda f_, d_=depth, rg=ring if UI_STYLE == "glass" else None: make_clay_img(
                44, 40, r, f_, deep(f_), d_, edge, rg)
            imgs = [mk(fill, rg=ring), mk(hover), mk(press, 2)]
            if focus:
                imgs.append(mk(fill, rg=focus))
            self.clay_imgs += imgs
            states = [("pressed", imgs[2]), ("active", imgs[1])] if not focus else [("focus", imgs[3])]
            st.element_create(n, "image", imgs[0], *states, border=(14, 9, 14, 11), sticky="nsew")
            return n

        for style, fill, hov, prs, fg in (("TButton", BTN, BTN_H, BTN_P, TEXT),
                                          ("Accent.TButton", ACCENT, ACCENT_H, ACCENT_H, ON_ACCENT),
                                          ("Danger.TButton", DANGER_BG, _hexmix(DANGER_BG, DANGER_FG, 0.15),
                                           _hexmix(DANGER_BG, DANGER_FG, 0.25), DANGER_FG),
                                          ("Chip.TButton", CHIP, CHIP_H, CHIP_H, TEXT),
                                          ("ChipOn.TButton", ACCENT, ACCENT_H, ACCENT_H, ON_ACCENT)):
            n = el(style.replace(".", ""), fill, hov, prs, CARD, r=12 if "Chip" in style else 14)
            st.layout(style, [(n, {"sticky": "nsew", "children": [
                ("Button.padding", {"sticky": "nsew", "children": [("Button.label", {"sticky": "nsew"})]})]})])
            st.configure(style, padding=(4, 0, 4, 1) if "Chip" in style else (8, 2, 8, 3), foreground=fg,
                         font=("Segoe UI Semibold", 9 if "Chip" in style else 10))
            st.map(style, foreground=[("disabled", MUTED)], background=[])
        fld = el("Field", INPUT, INPUT, INPUT, CARD, r=12, depth=0, focus=ACCENT)
        st.layout("TEntry", [(fld, {"sticky": "nsew", "children": [
            ("Entry.padding", {"sticky": "nsew", "children": [("Entry.textarea", {"sticky": "nsew"})]})]})])
        st.configure("TEntry", padding=(6, 3))
        st.layout("TCombobox", [(fld, {"sticky": "nsew", "children": [
            ("Combobox.downarrow", {"side": "right", "sticky": "ns"}),
            ("Combobox.padding", {"expand": "1", "sticky": "nsew", "children": [
                ("Combobox.textarea", {"sticky": "nsew"})]})]})])
        st.configure("TCombobox", padding=(6, 3), background=INPUT, bordercolor=INPUT, lightcolor=INPUT,
                     darkcolor=INPUT, arrowcolor=ACCENT)
        st.map("TCombobox", background=[("active", INPUT)], bordercolor=[], lightcolor=[], darkcolor=[])

    @property
    def rtl(self):
        return LANG == "ar"

    @property
    def S(self):        # start side for pack
        return "right" if self.rtl else "left"

    @property
    def O(self):        # other side
        return "left" if self.rtl else "right"

    @property
    def E(self):        # anchor at the start edge
        return "e" if self.rtl else "w"

    @property
    def J(self):
        return "right" if self.rtl else "left"

    def card(self, parent, title=None, subtitle=None, wrap=260):
        if UI_STYLE in ("clay", "glass"):
            outer = ClayBox(parent, CARD, radius=22, depth=5, pad=(4, 2))
            host = outer.body
        else:
            outer = tk.Frame(parent, bg=CARD, highlightbackground=BORDER, highlightcolor=BORDER, highlightthickness=1)
            host = outer
        if title:
            ttk.Label(host, text=title, style="CardTitle.TLabel").pack(anchor=self.E, padx=16, pady=(12, 0))
        if subtitle:
            ttk.Label(host, text=subtitle, style="Muted.TLabel", wraplength=wrap, justify=self.J).pack(
                anchor=self.E, padx=16)
        body = ttk.Frame(host, style="Card.TFrame", padding=(14, 6, 14, 10) if UI_STYLE in ("clay", "glass") else (16, 8, 16, 14))
        body.pack(fill="both", expand=True)
        return outer, body

    def form_row(self, parent, row, label, widget):
        lc, wc = (1, 0) if self.rtl else (0, 1)
        ttk.Label(parent, text=label, style="Card.TLabel").grid(row=row, column=lc, sticky=self.E,
                                                                padx=(10, 0) if self.rtl else (0, 10), pady=4)
        widget.grid(row=row, column=wc, sticky="ew", pady=4)
        parent.columnconfigure(wc, weight=1)

    def switch_row(self, parent, text, value, cmd):
        r = ttk.Frame(parent, style="Card.TFrame")
        r.pack(anchor=self.E, pady=4, fill="x")
        Switch(r, value, cmd).pack(side=self.S)
        ttk.Label(r, text=text, style="Card.TLabel").pack(side=self.S, padx=8)
        return r

    def text_box(self, parent, height, lang=None):
        t = tk.Text(parent, height=height, font=UI_FONT, relief="flat", bd=0, padx=8, pady=6, wrap="word",
                    highlightthickness=1, highlightbackground=BORDER, highlightcolor=ACCENT, bg=INPUT, fg=TEXT,
                    insertbackground=TEXT, selectbackground=ACCENT, selectforeground=ON_ACCENT,
                    undo=True)
        just = ("right" if lang == "ar" else "left") if lang else self.J
        t.tag_configure("dir", justify=just)
        retag = lambda e=None: t.tag_add("dir", "1.0", "end")
        t.bind("<KeyRelease>", retag, add="+")
        t.retag = retag
        return t

    def set_text(self, widget, text):
        widget.delete("1.0", "end")
        widget.insert("1.0", text)
        widget.retag()

    def toast(self, text, color=None):
        if not getattr(self, "toast_lbl", None) or not self.toast_lbl.winfo_exists():
            return
        color = color or GOOD
        mark = "✓" if color == GOOD else ("!" if color == BAD else "•")
        msg = f"{text}  {mark}" if self.rtl else f"{mark}  {text}"
        if isinstance(self.toast_lbl, Pill):
            self.toast_lbl.set_text(msg, _hexmix(CARD, color, 0.22), color if THEME == "dark" else deep(color))
            clear = lambda: self.toast_lbl.winfo_exists() and self.toast_lbl.set_text("")
        else:
            self.toast_lbl.config(text=msg, fg=color, bg=_hexmix(BG, color, 0.18))
            clear = lambda: self.toast_lbl.winfo_exists() and self.toast_lbl.config(text="", bg=BG)
        if self.toast_job:
            self.root.after_cancel(self.toast_job)
        self.toast_job = self.root.after(2800, clear)

    def speech_switch(self, parent, small=False):
        seg = Segmented(parent, [("ar", "عربي"), ("en", "English")], speech(self.store), self.set_speech_lang,
                        small=small)
        self.speech_segs.append(seg)
        return seg

    # ----- app-wide -----
    def save(self, quiet=False):
        try:
            save_store(self.store)
            if not quiet:
                self.toast(T("saved"))
        except OSError as e:
            self.toast(T("cant_save", e=e), BAD)

    def question_gap(self):
        minutes = float(self.store.get("question_every", 20) or 0)
        return minutes * 60 * random.uniform(0.7, 1.3) if minutes > 0 else float("inf")

    def greet_gap(self):
        minutes = float(self.store.get("greet_every", 8) or 0)
        return minutes * 60 * random.uniform(0.7, 1.3) if minutes > 0 else float("inf")

    def set_manual(self, name, until=0.0):
        self.manual = name
        self.manual_until = until
        for p in self.pets.values():
            p.build_mood_menu()
        if getattr(self, "force_box", None) and self.force_box.winfo_exists():
            self.force_box.set_value(name or "")

    def set_speech_lang(self, v):
        self.commit_qa(quiet=True)
        self.store["speech_lang"] = v
        self.save()
        if self.chat_lang != v:
            self.chat_lang = v
            self.qa_index = None
            if getattr(self, "chat_tabs", None) and self.chat_tabs.winfo_exists():
                self.chat_tabs.value = v
                self.chat_tabs.paint()
                self.build_chat_body()
        self.speech_segs = [s for s in self.speech_segs if s.winfo_exists()]
        for s in self.speech_segs:
            s.value = v
            s.paint()
        self.refresh_moods()
        self.load_mood_form()
        for p in self.pets.values():
            p.build_mood_menu()
            p.question = None
        if self.pets:
            random.choice(list(self.pets.values())).say(say_line("hello", self.store), 3)

    def open_studio(self):
        self.root.deiconify()
        self.root.lift()

    def start_pets(self):
        chars = self.store["characters"]
        if not chars:
            self.toast(T("no_chars_yet"), BAD)
            self.update_status()
            return
        if self.selected_char not in chars:
            self.selected_char = next(iter(chars))
        if not any(c.get("on_desktop") for c in chars.values()):
            chars[self.selected_char]["on_desktop"] = True
            self.save(quiet=True)
        for name, cfg in chars.items():
            if cfg.get("on_desktop") and name not in self.pets:
                self.pets[name] = PetWindow(self, name, slot=len(self.pets))
        self.update_status()

    def stop_pets(self):
        for m in list(self.meetings):
            self.end_meet(m, quiet=True)
        for p in list(self.pets.values()):
            p.destroy()
        self.pets.clear()
        self.update_status()

    def remove_pet(self, name):
        p = self.pets.pop(name, None)
        if p:
            for m in list(self.meetings):
                if p in (m["a"], m["b"]):
                    self.end_meet(m, quiet=True)
            p.destroy()
        self.update_status()

    def toggle_pets(self):
        self.stop_pets() if self.pets else self.start_pets()
        self.refresh_chars()

    def restart_pets(self):
        if self.pets:
            self.stop_pets()
            self.start_pets()

    def set_on_desktop(self, name, value):
        cfg = self.store["characters"].get(name)
        if cfg is None:
            return
        cfg["on_desktop"] = bool(value)
        self.save(quiet=True)
        if value and name not in self.pets:
            self.pets[name] = PetWindow(self, name, slot=len(self.pets))
        elif not value:
            self.remove_pet(name)
        self.update_status()
        self.refresh_chars()

    def quit_app(self):
        self.closing = True
        self.keys.running = False
        if self.game:
            self.end_game()
        if self.bugs:
            self.end_bugs(quiet=True)
        self.stop_pets()
        if self.tray is not None:
            try:
                self.tray.stop()
            except Exception:
                pass
        self.root.destroy()

    def update_status(self):
        if not getattr(self, "status_lbl", None) or not self.status_lbl.winfo_exists():
            return
        n = len(self.pets)
        self.status_dot.itemconfig("dot", fill=GOOD if n else SIDEBAR_SUB)
        if self.compact:
            self.status_lbl.config(text=str(n))
        else:
            self.status_lbl.config(text=T("status_on", n=n) if n else T("status_off"))
        self.paint_power()

    def start_focus(self, round_no=1):
        self.phase = "focus"
        self.round = round_no
        self.focus_end = time.time() + int(self.store.get("focus_min", 25)) * 60
        self.focus_started = time.time()
        for m in list(self.meetings):
            self.end_meet(m, quiet=True)
        for p in self.pets.values():
            if p.perch:
                p.leave_perch(quiet=True)
        if self.pets:
            random.choice(list(self.pets.values())).say(say_line("focus", self.store), 4)

    def stop_focus(self):
        if self.focus_end:
            if self.phase == "focus":
                self.log_focus()
            self.focus_end = None
            self.phase = None
            for p in self.pets.values():
                p.say(say_line("break", self.store), 3)

    def log_focus(self, full=False):
        day = stats_today(self.store)
        mins = (time.time() - getattr(self, "focus_started", time.time())) / 60
        day["focus_min"] = round(day.get("focus_min", 0) + mins, 1)
        if full:
            day["focus"] += 1
        self.save(quiet=True)

    def focus_tick(self, now):
        if self.focus_end and self.phase == "focus" and self.store.get("pomo_cheer", True) and self.pets:
            left = self.focus_end - now
            total = int(self.store.get("focus_min", 25)) * 60
            marks = getattr(self, "pomo_marks", None)
            if marks is None or marks[0] != self.focus_end:
                marks = self.pomo_marks = [self.focus_end, set()]
            ar = speech(self.store) == "ar"
            for key, when, ar_t, en_t in (
                    ("half", total / 2, "عدّينا النص! كمّل كده 💪", "Halfway there! Keep going 💪"),
                    ("five", 300, "فاضل 5 دقايق بس، شد حيلك 🔥", "Only 5 minutes left, push! 🔥")):
                if key not in marks[1] and total > 400 and left <= when and left > when - 30:
                    marks[1].add(key)
                    p = self.pick_pet()
                    if p:
                        p.say(ar_t if ar else en_t, 5, kind="good")
                        p.do_action("wave", 2)
        if not self.focus_end or now < self.focus_end:
            return
        pets = list(self.pets.values())
        if self.phase == "focus":
            self.log_focus(full=True)
            if self.round < int(self.store.get("rounds", 4)):
                self.phase = "break"
                bm = int(self.store.get("break_min", 5))
                self.focus_end = now + bm * 60
                for p in pets:
                    p.say(say_line("break_start", self.store, m=bm), 6)
                    p.wave_until = now + 2
                    p.do_action("dance", 5)
                play_sound(self.store, "chime")
            else:
                self.focus_end = None
                self.phase = None
                for p in pets:
                    p.say(say_line("pomo_done", self.store), 7)
                    p.do_action("dance", 6)
                play_sound(self.store, "done")
        else:
            self.start_focus(self.round + 1)
            for p in pets:
                p.say(say_line("break_done", self.store), 4)
            play_sound(self.store, "chime")

    # ----- v7: drops, perching, game, reminders, outfits -----
    def check_drop(self, pet):
        """A character dropped next to another one: they hug or play."""
        now = time.time()
        if pet.meet or pet.hug or pet.perch:
            return
        for o in self.pets.values():
            if o is pet or o.mon != pet.mon or o.dragging or o.falling or o.perch or o.climb is not None:
                continue
            if abs(o.x - pet.x) < 40 * pet.scale and abs(o.y - pet.y) < 8:
                if o.meet:
                    self.end_meet(o.meet, quiet=True)
                kind = random.choice(["hug", "hug", "play"])
                side = 1 if pet.x >= o.x else -1
                pet.x = min(max(o.x + side * 17 * pet.scale, pet.min_x), pet.max_x)
                pet.move()
                until = now + (3.5 if kind == "hug" else 5)
                pet.hug = {"partner": o, "until": until, "kind": kind, "lead": True}
                o.hug = {"partner": pet, "until": until, "kind": kind, "lead": False}
                pet.action = o.action = None
                pet.say(say_line(kind, self.store), 3)
                self.root.after(1200, lambda: o.say(say_line(kind, self.store), 2.5))
                play_sound(self.store, "hello")
                return

    def perch_target(self):
        hwnd = self.last_fg
        if not window_ok(hwnd):
            return None, None
        rect = window_rect(hwnd)
        if not rect:
            return None, None
        return hwnd, rect

    def perch_now(self, pet, quiet=False):
        hwnd, rect = self.perch_target()
        ok = False
        if hwnd:
            l, t, r, b = rect
            mon = self.mons[monitor_index(self.mons, (l + r) / 2, t + 10)] if self.mons else None
            room = (SPR_H - 6) * pet.scale + 10
            ok = (r - l > SPR_W * pet.scale * 2 and mon is not None and t - room > mon[1]
                  and t < mon[3] - 40 * pet.scale)
        if not ok:
            if not quiet:
                pet.say(T("no_window"), 3)
            return False
        if pet.meet:
            self.end_meet(pet.meet, quiet=True)
        pet.start_perch(hwnd, rect)
        return True

    def start_game(self, pet=None, secs=None):
        if self.game or self.bugs or getattr(self, "chicken", None):
            return
        pet = pet or (random.choice(list(self.pets.values())) if self.pets else None)
        if pet is None:
            self.toast(T("no_pets"), BAD)
            return
        if pet.perch:
            pet.leave_perch(fall=False, quiet=True)
        if pet.meet:
            self.end_meet(pet.meet, quiet=True)
        pet.hug = None
        pet.action = None
        now = time.time()
        dur = float(secs or self.game_secs("coffee"))
        self.game = {"pet": pet, "cups": [], "score": 0, "end": now + dur, "dur": dur, "next": now + 1.2}
        pet.say(say_line("catch_start", self.store), 3)
        self.root.after(33, self.game_tick)

    def game_tick(self):
        g = self.game
        if not g:
            return
        try:
            now = time.time()
            pet = g["pet"]
            if pet.stopped or now >= g["end"]:
                self.end_game()
                return
            left, top, right, _bottom = pet.screen()
            sc = pet.scale
            elapsed = min(float(GAME_SECONDS), g.get("dur", GAME_SECONDS) - (g["end"] - now))
            self.game_hud("coffee", g)
            if now >= g["next"]:
                w = 12 * sc
                win = tk.Toplevel(self.root)
                borderless(win)
                win.attributes("-topmost", True)
                win.config(bg=TRANSBG)
                make_transparent(win)
                cv = tk.Canvas(win, width=w, height=13 * sc, bg=TRANSBG, highlightthickness=0)
                cv.pack()
                cv.create_image(0, 0, image=self.sprites.cup(sc, TRANSPARENT), anchor="nw")
                x = random.uniform(left + 40, right - 40 - w)
                g["cups"].append({"win": win, "x": x + w / 2, "y": float(top), "w": w,
                                  "v": (2.2 + elapsed * 0.09) * sc / 4})
                g["next"] = now + max(0.45, 1.3 - elapsed * 0.03)
            mouth = pet.y + pet.sprite_top + 6 * sc
            center = pet.x + pet.win_w / 2
            for cup in list(g["cups"]):
                cup["y"] += cup["v"]
                bottom = cup["y"] + 13 * sc
                caught = abs(cup["x"] - center) < 13 * sc and mouth - 6 * sc <= bottom <= mouth + 10 * sc
                if caught or bottom > pet.y + pet.win_h:
                    cup["win"].destroy()
                    g["cups"].remove(cup)
                    if caught:
                        g["score"] += 1
                        play_sound(self.store, "catch")
                        if random.random() < 0.35:
                            pet.say(say_line("catch_one", self.store), 1)
                    else:
                        play_sound(self.store, "miss")
                    continue
                cup["win"].geometry(f"+{int(cup['x'] - cup['w'] / 2)}+{int(cup['y'])}")
        except Exception:
            log_error()
        self.root.after(33, self.game_tick)

    def end_game(self):
        g = self.game
        if not g:
            return
        self.game = None
        self.hide_hud()
        for cup in g["cups"]:
            try:
                cup["win"].destroy()
            except tk.TclError:
                pass
        day = stats_today(self.store)
        day["best"] = max(int(day.get("best", 0)), g["score"])
        best = best_score(self.store)
        self.save(quiet=True)
        g["pet"].say(say_line("catch_end", self.store, n=g["score"], best=best), 6)
        g["pet"].do_action("dance", 3)
        play_sound(self.store, "done")

    def fire_reminder(self, r):
        if not self.pets:
            return
        pet = random.choice(list(self.pets.values()))
        pet.reminder = "⏰ " + r["text"]
        pet.wave_until = time.time() + 3
        play_sound(self.store, "chime")

    def check_reminders(self, now):
        for i, r in enumerate(self.store.get("reminders", [])):
            key = id(r)
            if reminder_due(r, now, self.rem_last.get(key)):
                self.rem_last[key] = now
                self.fire_reminder(r)
                if r["type"] == "once":
                    r["on"] = False
                    self.save(quiet=True)
                    self.refresh_reminders()

    def wear_outfit(self, name, outfit):
        cfg = self.store["characters"].get(name)
        look = (cfg or {}).get("outfits", {}).get(outfit)
        if not look:
            return
        cfg.update({k: v for k, v in look.items() if k in LOOK_KEYS})
        self.save(quiet=True)
        self.refresh_chars()
        p = self.pets.get(name)
        if p:
            p.do_action("jump", 1.2)

    def set_fullscreen_hidden(self, hide):
        if hide == self.fs_hidden:
            return
        self.fs_hidden = hide
        for p in self.pets.values():
            p.hidden = hide
            try:
                if hide:
                    p.close_chat()
                    p.win.withdraw()
                else:
                    p.win.deiconify()
                    p.win.attributes("-topmost", True)
            except tk.TclError:
                pass

    def start_tray(self):
        if pystray is None or Image is None or sys.platform != "win32":
            return
        try:
            from PIL import ImageDraw
            icon_img = Image.new("RGBA", (64, 64), (0, 0, 0, 0))
            d = ImageDraw.Draw(icon_img)
            d.rounded_rectangle((4, 4, 60, 60), 14, fill=(91, 91, 214, 255))
            d.rectangle((20, 18, 44, 40), fill=(224, 172, 126, 255))
            d.rectangle((18, 12, 46, 22), fill=(43, 29, 20, 255))
            d.rectangle((25, 27, 28, 30), fill=(20, 20, 30, 255))
            d.rectangle((36, 27, 39, 30), fill=(20, 20, 30, 255))
            d.rectangle((18, 42, 46, 56), fill=(45, 45, 52, 255))
            later = lambda fn: (lambda icon, item: self.root.after(0, fn))
            menu = pystray.Menu(pystray.MenuItem(T("tray_show"), later(self.open_studio), default=True),
                                pystray.MenuItem(T("tray_toggle"), later(self.toggle_pets)),
                                pystray.MenuItem(T("m_focus_n", m=self.store.get("focus_min", 25)),
                                                 later(self.start_focus)),
                                pystray.MenuItem(T("m_quit"), later(self.quit_app)))
            self.tray = pystray.Icon("pixel_pal", icon_img, APP_NAME, menu)
            self.tray.run_detached()
        except Exception:
            self.tray = None
            log_error()

    def all_do(self, action, seconds):
        for p in self.pets.values():
            p.do_action(action, seconds)

    def ask_now(self):
        if not self.pets:
            self.toast(T("no_pets"), BAD)
            return
        random.choice(list(self.pets.values())).ask_question()

    def perch_any(self):
        if not self.pets:
            self.toast(T("no_pets"), BAD)
            return
        free = [p for p in self.pets.values() if not p.perch] or list(self.pets.values())
        if not self.perch_now(random.choice(free), quiet=True):
            self.toast(T("no_window"), BAD)

    def say_hi(self):
        if not self.pets:
            self.toast(T("no_pets"), BAD)
            return
        for p in self.pets.values():
            p.wave_until = time.time() + 2
        random.choice(list(self.pets.values())).introduce()

    # ----- v10 add-ons -----
    def addon(self, key):
        return bool(self.store["addons"].get(key, True))

    def demo_on(self, key):
        return time.time() < self.demo.get(key, 0)

    def pick_pet(self, pet=None):
        if pet is not None and not pet.stopped:
            return pet
        cands = [p for p in self.pets.values() if not p.hidden and p.question is None and p.reminder is None]
        cands = cands or [p for p in self.pets.values() if not p.hidden]
        return random.choice(cands) if cands else None

    def alert(self, kind, bubble="say", pet=None, seconds=5, **kw):
        p = self.pick_pet(pet)
        if p is not None:
            p.say(say_line(kind, self.store, **kw), seconds, kind=bubble)
        return p

    def has_city(self):
        c = self.store.get("city") or {}
        return c.get("lat") is not None and c.get("lon") is not None

    def city_name(self):
        c = self.store.get("city") or {}
        return (c.get("name") if speech(self.store) == "ar" else c.get("name_en")) or c.get("name") or ""

    def is_cold(self):
        if self.demo_on("weather"):
            return True
        w = self.weather
        return bool(self.addon("weather") and w and w["temp"] <= self.store.get("cold_c", 16))

    def raining(self):
        if self.demo_on("weather"):
            return True
        w = self.weather
        return bool(self.addon("weather") and w and w.get("rain") and time.time() - w["at"] < 2 * 3600)

    def dress(self, cfg):
        """The clothes a character wears right now: pajamas at night, jacket and scarf when it's cold."""
        over = None
        if self.night_on:
            female = cfg.get("gender") == "female"
            col = "#f5b8d0" if female else "#8fb8e8"
            over = {"top_style": "pajama", "bottom_style": "pajama", "top": col, "bottom": col,
                    "shoes": "#f5e0dc", "scarf": ""}
            if cfg.get("hair_style") not in HIJABS and cfg.get("accessory") in ("none", "cap"):
                over.update(accessory="nightcap", accessory_color=shade(col, 0.7))
        elif self.is_cold():
            over = {"scarf": "#d20f39"}
            if cfg.get("top_style") in ("hoodie", "shirt"):
                over["top_style"] = "jacket"
        if not over:
            return cfg
        d = dict(cfg)
        d.update(over)
        return d

    def face_for(self, pet, mood, now):
        if now < pet.dizzy_until:
            return {"mouth": "frown", "brows": "sad", "blush": False, "eyes": "closed"}
        if self.lowbat:
            return {"mouth": "flat", "brows": "sad", "blush": False, "eyes": "open"}
        if self.offline and now - self.offline_since < 45:
            return {"mouth": "frown", "brows": "sad", "blush": False, "eyes": "open"}
        return face_of(mood)

    def status_icon(self, pet, pose, now):
        if self.lowbat:
            return "battery"
        if now < self.charge_until:
            return "charge"
        if self.offline:
            return "offline"
        if self.typing_fast and pose == "sit" and self.addon("typing"):
            return "typing"
        return None

    def net_loop(self):
        while not self.closing:
            if self.addon("net"):
                ok = internet_ok()
                self.net_fails = 0 if ok else self.net_fails + 1
                self.net_bad = self.net_fails >= 2
            else:
                self.net_bad = False
            for _ in range(NET_EVERY * 2):
                if self.closing:
                    return
                time.sleep(0.5)

    def refresh_weather(self, force=False):
        if not self.has_city() or (not force and not self.addon("weather")):
            return
        city = dict(self.store["city"])
        self.weather_next = time.time() + WEATHER_EVERY

        def work():
            try:
                self.weather_result = fetch_weather(city["lat"], city["lon"])
            except Exception:
                self.weather_result = "error"
        threading.Thread(target=work, daemon=True).start()

    def on_weather(self, w):
        was_cold, was_rain = self.is_cold(), self.raining()
        self.weather = w
        if self.pets and self.addon("weather"):
            if self.raining() and not was_rain:
                self.alert("rain", "info")
            elif self.is_cold() and not was_cold:
                self.alert("cold", "info")
            elif w["temp"] >= 35 and random.random() < 0.5:
                self.alert("hot", "info")

    def weather_text(self):
        if not self.addon("weather"):
            return T("weather_off")
        if not self.has_city():
            return T("no_city")
        w = self.weather
        if not w:
            return T("weather_na")
        return f"{w['temp']:.0f}°  {T('w_' + w['kind'])}"

    def prayers_today(self):
        if not self.has_city():
            return {}
        key = time.strftime("%Y-%m-%d")
        if self.prayer_cache[0] != key:
            c = self.store["city"]
            try:
                self.prayer_cache = (key, prayer_times(float(c["lat"]), float(c["lon"])))
            except Exception:
                log_error()
                self.prayer_cache = (key, {})
        return self.prayer_cache[1]

    def update_sun(self):
        times = self.prayers_today()
        if times.get("sunrise") is not None and times.get("maghrib") is not None:
            SUN["rise"], SUN["set"] = times["sunrise"], times["maghrib"]

    def next_prayer(self):
        times = self.prayers_today()
        if not times:
            return None
        lt = time.localtime()
        mins = lt.tm_hour * 60 + lt.tm_min
        for p in PRAYERS:
            if times.get(p, -1) > mins:
                return p, times[p]
        return "fajr", times.get("fajr", 0)

    def prayer_text(self, lang=None):
        if not self.addon("prayer"):
            return "—"
        if not self.has_city():
            return T("no_city")
        nxt = self.next_prayer()
        if not nxt:
            return "—"
        return T("p_" + nxt[0]) + "  " + fmt_minutes(nxt[1])

    def tell_weather(self, pet=None):
        w = self.weather
        if not w or not self.has_city():
            self.alert("weather_none", "info", pet)
            if self.has_city():
                self.refresh_weather(force=True)
            return
        sl = speech(self.store)
        self.alert("weather_now", "info", pet, 6, temp=f"{w['temp']:.0f}", desc=tr_in("w_" + w["kind"], sl),
                   city=self.city_name())

    def tell_prayer(self, pet=None):
        nxt = self.next_prayer()
        if not nxt:
            self.alert("weather_none", "info", pet)
            return
        sl = speech(self.store)
        h, mi = divmod(nxt[1], 60)
        tm = f"{h % 12 or 12}:{mi:02d} " + (("ص" if h < 12 else "م") if sl == "ar" else ("AM" if h < 12 else "PM"))
        self.alert("prayer_next", "info", pet, 6, p=tr_in("p_" + nxt[0], sl), time=tm)

    def addons_tick(self, now):
        """Every two seconds: battery, night, weather, prayer times and the morning question."""
        store = self.store
        lt = time.localtime(now)
        # weather
        if self.weather_result is not None:
            res, self.weather_result = self.weather_result, None
            if res != "error":
                self.on_weather(res)
            else:
                self.weather_next = now + 300
        if now >= self.weather_next:
            self.refresh_weather()
        # night (pajamas and a lamp)
        a, b = store.get("night_from", 22), store.get("night_to", 6)
        night = self.addon("night") and ((a <= lt.tm_hour or lt.tm_hour < b) if a > b else (a <= lt.tm_hour < b))
        if night != self.night_real:
            self.night_real = night
            if self.pets and now - self.app_start > 5:
                self.alert("night" if night else "day", "info")
        # battery
        if self.addon("battery"):
            pct, plugged = battery_status()
            if pct is not None:
                low = pct <= 20 and not plugged
                if low and (not self.bat_low or now >= self.bat_next_say):
                    self.alert("battery_low", "alert", n=pct)
                    self.bat_next_say = now + 600
                self.bat_low = low
                if plugged and self.bat_last[1] is False:
                    self.charge_until = now + 6
                    for p in self.pets.values():
                        p.do_action("jump", 1.4)
                    self.alert("battery_charge", "good")
                self.bat_last = (pct, plugged)
        else:
            self.bat_low = False
        # internet
        if self.net_bad != self.was_offline:
            self.was_offline = self.net_bad
            if self.net_bad:
                self.offline_since = now
                self.alert("net_off", "alert")
            elif self.pets:
                p = self.alert("net_on", "good")
                if p:
                    p.do_action("jump", 1.4)
        # prayer times
        if self.addon("prayer") and self.has_city() and self.pets:
            times = self.prayers_today()
            mins = lt.tm_hour * 60 + lt.tm_min
            for p in PRAYERS:
                key = (time.strftime("%Y-%m-%d", lt), p)
                if p in times and times[p] <= mins < times[p] + 3 and key not in self.prayer_done:
                    self.prayer_done.add(key)
                    pet = self.pick_pet()
                    if pet:
                        pet.reminder = "🕌 " + say_line("prayer", store, p=tr_in("p_" + p, speech(store)))
                        pet.wave_until = now + 3
                        play_sound(store, "chime")
        # morning question
        today = time.strftime("%Y-%m-%d", lt)
        if (self.addon("morning") and store.get("last_morning") != today and lt.tm_hour >= 5 and self.pets
                and now - self.app_start > 15 and self.ctx.get("idle", 0) < 60 and self.phase != "focus"
                and not self.game and not self.bugs):
            store["last_morning"] = today
            self.save(quiet=True)
            self.ask_morning()

    def fast_addons(self, now):
        """Four times a second: typing speed and the current state of every add-on (including demos)."""
        if self.addon("typing") and self.keys.running:
            r = self.keys.rate()
            if r >= FAST_TYPING:
                self.typing_last = now
                if not self.typing_real:
                    self.typing_real = True
                    if now - self.typing_said > 180 and self.pets:
                        self.typing_said = now
                        self.alert("typing", "info", seconds=3)
            elif self.typing_real and r < 0.6 and now - getattr(self, "typing_last", 0) > 10:
                self.typing_real = False          # stays at the desk for 10 s after you stop
        else:
            self.typing_real = False
        self.lowbat = self.bat_low or self.demo_on("battery")
        self.typing_fast = self.typing_real or self.demo_on("typing")
        self.night_on = self.night_real or self.demo_on("night")
        self.offline = self.net_bad or self.demo_on("net")

    def on_power(self, kind):
        if not self.addon("lid") or not self.pets:
            return
        now = time.time()
        group = "bye" if kind in ("lid_close", "suspend", "lock") else "hi"
        if now - self.power_last.get(group, 0) < 20:
            return
        self.power_last[group] = now
        if group == "bye":
            for p in self.pets.values():
                p.wave_until = now + 4
            self.alert("lid_close", "info", seconds=6)
        else:
            for p in self.pets.values():
                p.do_action("jump", 1.4)
            self.alert("lid_open", "good", seconds=5)

    def ask_morning(self, pet=None):
        p = self.pick_pet(pet)
        if p is None:
            return
        sl = speech(self.store)
        labels_ = ["😄 مبسوط", "🙂 عادي", "😴 تعبان", "😔 زعلان"] if sl == "ar" else \
            ["😄 Great", "🙂 Okay", "😴 Tired", "😔 Sad"]

        def chosen(i):
            self.log_mood([0, 2, 3, 4][i], quiet=True)
            mood = ["happy", "calm", "tired", "sad"][i]
            if any(m["name"] == mood for m in self.store["moods"]):
                self.set_manual(mood, time.time() + 2 * 3600 if mood != "calm" else 0)
            p.say(say_line(["m_happy", "m_ok", "m_tired", "m_sad"][i], self.store), 6,
                  kind="good" if i < 2 else "info")
            if i == 0:
                p.do_action("dance", 3)
        p.ask_choices(say_line("morning_q", self.store), labels_, chosen)
        play_sound(self.store, "hello")

    def track_pointer(self):
        """Watches the mouse: shaking it hard next to a character makes it dizzy."""
        try:
            now = time.time()
            px, py = self.root.winfo_pointerxy()
            h = self.ptr_hist
            h.append((now, px, py))
            while h and now - h[0][0] > 1.1:
                h.popleft()
            if self.addon("shake") and now >= self.dizzy_cool and len(h) > 6:
                rev, seg, sign = 0, 0, 0
                pts = list(h)
                for (_t0, x0, _y0), (_t1, x1, _y1) in zip(pts, pts[1:]):
                    dx = x1 - x0
                    if dx == 0:
                        continue
                    sg = 1 if dx > 0 else -1
                    if sg == sign:
                        seg += abs(dx)
                    else:
                        if sign and seg >= 25:
                            rev += 1
                        sign, seg = sg, abs(dx)
                if rev >= 4:
                    for p in self.pets.values():
                        if p.hidden:
                            continue
                        sx = p.x + p.win_w / 2
                        half = SPR_W * p.scale / 2
                        if abs(px - sx) < half + 70 and p.y + p.sprite_top - 60 < py < p.y + p.win_h + 30:
                            p.make_dizzy()
                            self.dizzy_cool = now + 6
                            h.clear()
                            break
        except Exception:
            log_error()
        if not self.closing:
            self.root.after(40, self.track_pointer)

    def try_addon(self, key):
        """Clicking an add-on on the Add-ons page shows it right away."""
        if not self.pets:
            self.start_pets()
        now = time.time()
        p = self.pick_pet()
        if key == "weather":
            self.demo["weather"] = now + 12
            self.alert("rain", "info")
        elif key == "prayer":
            if self.has_city():
                self.tell_prayer()
            else:
                self.toast(T("no_city"), BAD)
        elif key == "todo":
            if getattr(self, "todo_entry", None) and self.todo_entry.winfo_exists():
                self.todo_entry.focus_set()
        elif key == "typing":
            self.demo["typing"] = now + 6
            self.alert("typing", "info", seconds=3)
        elif key == "lid":
            self.power_last = {}
            self.on_power("lid_close")
            self.root.after(3000, lambda: self.on_power("lid_open"))
        elif key == "battery":
            self.demo["battery"] = now + 7
            self.alert("battery_low", "alert", n=15)
            self.root.after(7200, lambda: (setattr(self, "charge_until", time.time() + 5),
                                           self.alert("battery_charge", "good")))
        elif key == "net":
            self.demo["net"] = now + 6
            self.offline_since = now
            self.alert("net_off", "alert")
            self.root.after(6200, lambda: self.alert("net_on", "good"))
        elif key == "night":
            self.demo["night"] = now + 12
            self.alert("night", "info")
        elif key == "shake" and p:
            p.make_dizzy()
        elif key == "files" and p:
            p.on_files([os.path.join(HERE, "Embedded_Lecture_5.pdf")])
        elif key == "morning":
            self.ask_morning()
        elif key == "games":
            self.open_xo()
        elif key == "student":
            self.student_window()

    # ----- to-do list -----
    def add_todo(self, text):
        text = (text or "").strip()
        if not text:
            return
        self.store["todos"].insert(0, {"text": text, "done": False, "at": time.time(), "done_at": 0.0})
        self.save(quiet=True)
        self.refresh_todos()
        if self.pets:
            self.alert("todo_add", "say", task=text[:30])

    def toggle_todo(self, i):
        todos = self.store["todos"]
        if not 0 <= i < len(todos):
            return
        t = todos[i]
        t["done"] = not t["done"]
        t["done_at"] = time.time() if t["done"] else 0.0
        if t["done"]:
            day = stats_today(self.store)
            day["tasks"] = day.get("tasks", 0) + 1
            p = self.pick_pet()
            if p:
                left = sum(1 for x in todos if not x["done"])
                p.celebrate(say_line("todo_all" if left == 0 else "todo_done", self.store, task=t["text"][:30]))
        self.save(quiet=True)
        self.refresh_todos()

    def delete_todo(self, i):
        if 0 <= i < len(self.store["todos"]):
            del self.store["todos"][i]
            self.save(quiet=True)
            self.refresh_todos()

    def clear_done(self):
        self.store["todos"] = [t for t in self.store["todos"] if not t["done"]]
        self.save(quiet=True)
        self.refresh_todos()

    def refresh_todos(self):
        if getattr(self, "todo_list", None) and self.todo_list.winfo_exists():
            self.todo_list.set_todos(self.store["todos"], self.toggle_todo, self.delete_todo)
            left = sum(1 for t in self.store["todos"] if not t["done"])
            self.todo_count.config(text=T("todo_left", n=left, d=len(self.store["todos"]) - left))

    # ----- games: tic-tac-toe and squash the bug -----
    def game_pet_name(self, pet=None):
        if pet is not None:
            return pet.name
        if self.pets:
            return next(iter(self.pets))
        return self.store["active"]

    def open_xo(self, pet=None):
        name = self.game_pet_name(pet)
        if self.xo is not None and self.xo.top.winfo_exists():
            self.xo.top.deiconify()
            self.xo.top.lift()
            return
        self.xo = XOGame(self, name)
        p = self.pets.get(name)
        if p:
            p.say(say_line("xo_start", self.store), 3)

    def start_bugs(self, pet=None, secs=None):
        if self.bugs or self.game or getattr(self, "chicken", None):
            return
        pet = pet or (random.choice(list(self.pets.values())) if self.pets else None)
        if pet is None:
            self.start_pets()
            pet = next(iter(self.pets.values()), None)
            if pet is None:
                return
        if pet.perch:
            pet.leave_perch(fall=False, quiet=True)
        if pet.meet:
            self.end_meet(pet.meet, quiet=True)
        now = time.time()
        dur = float(secs or self.game_secs("bugs"))
        self.bugs = {"pet": pet, "items": [], "score": 0, "end": now + dur, "dur": dur, "next": now + 0.6, "tick": 0}
        pet.say(say_line("bug_start", self.store), 3, kind="info")
        self.root.after(40, self.bug_tick)

    def bug_tick(self):
        g = self.bugs
        if not g:
            return
        try:
            now = time.time()
            pet = g["pet"]
            if pet.stopped or now >= g["end"]:
                self.end_bugs()
                return
            g["tick"] += 1
            left, top, right, bottom = pet.screen()
            sc = max(3, pet.scale)
            elapsed = min(float(BUG_SECONDS), g.get("dur", BUG_SECONDS) - (g["end"] - now))
            self.game_hud("bugs", g)
            alive = [b for b in g["items"] if not b.get("dead")]
            if now >= g["next"] and len(alive) < 9:
                w, h = 14 * sc, 15 * sc
                win = tk.Toplevel(self.root)
                borderless(win)
                win.attributes("-topmost", True)
                win.config(bg=TRANSBG)
                make_transparent(win)
                cv = tk.Canvas(win, width=w, height=h, bg=TRANSBG, highlightthickness=0, cursor="crosshair")
                cv.pack()
                item = cv.create_image(0, 0, image=self.sprites.bug(sc, 0, TRANSPARENT), anchor="nw")
                ang = random.uniform(0, math.tau)
                sp = (1.6 + elapsed * 0.08) * sc / 4
                b = {"win": win, "cv": cv, "item": item, "x": random.uniform(left + 40, right - 40 - w),
                     "y": random.uniform(top + 60, bottom - 60 - h), "vx": math.cos(ang) * sp,
                     "vy": math.sin(ang) * sp, "w": w, "h": h, "sc": sc}
                cv.bind("<Button-1>", lambda e, b=b: self.squash(b))
                g["items"].append(b)
                g["next"] = now + max(0.35, 0.9 - elapsed * 0.02)
            for b in list(g["items"]):
                if b.get("dead"):
                    if now - b["dead"] > 0.5:
                        b["win"].destroy()
                        g["items"].remove(b)
                    continue
                if random.random() < 0.03:
                    ang = math.atan2(b["vy"], b["vx"]) + random.uniform(-1.2, 1.2)
                    spd = math.hypot(b["vx"], b["vy"])
                    b["vx"], b["vy"] = math.cos(ang) * spd, math.sin(ang) * spd
                b["x"] += b["vx"]
                b["y"] += b["vy"]
                if not left < b["x"] < right - b["w"]:
                    b["vx"] = -b["vx"]
                    b["x"] = min(max(b["x"], left + 1), right - b["w"] - 1)
                if not top < b["y"] < bottom - b["h"]:
                    b["vy"] = -b["vy"]
                    b["y"] = min(max(b["y"], top + 1), bottom - b["h"] - 1)
                if g["tick"] % 5 == 0:
                    b["cv"].itemconfig(b["item"], image=self.sprites.bug(b["sc"], (g["tick"] // 5) % 2, TRANSPARENT))
                b["win"].geometry(f"+{int(b['x'])}+{int(b['y'])}")
        except Exception:
            log_error()
        self.root.after(40, self.bug_tick)

    def shooter_game(self, pet):
        """The shooting game this character plays (bugs or chickens), or None."""
        for g in (self.bugs, getattr(self, "chicken", None)):
            if g and g.get("pet") is pet:
                return g
        return None

    def shoot_at(self, pet, tx, ty, on_hit):
        """The character fires a pebble from its slingshot at screen point (tx, ty); on_hit() when it lands."""
        u = pet.scale
        sx = pet.x + pet.win_w / 2 + (5 * u if tx >= pet.x + pet.win_w / 2 else -5 * u)
        sy = pet.y + pet.sprite_top + 21 * u
        pet.aim = {"x": tx, "y": ty, "until": time.time() + 0.35}
        win = tk.Toplevel(self.root)
        borderless(win)
        win.attributes("-topmost", True)
        win.config(bg=TRANSBG)
        make_transparent(win)
        r = max(4, u + 2)
        cv = tk.Canvas(win, width=2 * r + 2, height=2 * r + 2, bg=TRANSBG, highlightthickness=0)
        cv.pack()
        cv.create_oval(1, 1, 2 * r + 1, 2 * r + 1, fill="#7f849c", outline=OUTLINE, width=2)
        cv.create_oval(r - 1, 3, r + 2, 6, fill="#cdd6f4", outline="")
        dist = math.hypot(tx - sx, ty - sy)
        dur = max(0.12, min(0.4, dist / 2600))
        t0 = time.time()
        play_sound(self.store, "pop")

        def fly():
            k = (time.time() - t0) / dur
            if k >= 1:
                try:
                    win.destroy()
                except tk.TclError:
                    pass
                on_hit()
                return
            x = sx + (tx - sx) * k
            y = sy + (ty - sy) * k - math.sin(k * math.pi) * min(80, dist * 0.12)
            try:
                win.geometry(f"+{int(x - r)}+{int(y - r)}")
            except tk.TclError:
                return
            self.root.after(15, fly)
        fly()

    def squash(self, b):
        g = self.bugs
        if not g or b.get("dead"):
            return
        if not b.get("shot"):                            # v13: the character shoots it with the slingshot
            b["shot"] = True
            b["vx"] *= 0.3
            b["vy"] *= 0.3
            self.shoot_at(g["pet"], b["x"] + b["w"] / 2, b["y"] + b["h"] / 2, lambda: self.squash(b))
            return
        b["dead"] = time.time()
        b["cv"].itemconfig(b["item"], image=self.sprites.splat(b["sc"], TRANSPARENT))
        g["score"] += 1
        play_sound(self.store, "catch")
        pet = g["pet"]
        pet.wave_until = time.time() + 0.8
        if random.random() < 0.3:
            pet.say(say_line("bug_hit", self.store), 1)

    # ----- chicken shooter -----
    def start_chicken(self, pet=None, secs=None):
        if getattr(self, "chicken", None) or self.bugs or self.game:
            return
        pet = pet or (random.choice(list(self.pets.values())) if self.pets else None)
        if pet is None:
            self.start_pets()
            pet = next(iter(self.pets.values()), None)
            if pet is None:
                return
        if pet.perch:
            pet.leave_perch(fall=False, quiet=True)
        if pet.meet:
            self.end_meet(pet.meet, quiet=True)
        now = time.time()
        dur = float(secs or self.game_secs("chicken"))
        self.chicken = {"pet": pet, "items": [], "score": 0, "end": now + dur, "dur": dur, "next": now + 0.8,
                        "tick": 0, "missed": 0}
        pet.say(tr_in("chicken_start", speech(self.store)), 3, kind="info")
        self.root.after(30, self.chicken_tick)

    def chicken_tick(self):
        g = getattr(self, "chicken", None)
        if not g:
            return
        try:
            now = time.time()
            pet = g["pet"]
            if pet.stopped or now >= g["end"]:
                self.end_chicken()
                return
            g["tick"] += 1
            left, top, right, bottom = pet.screen()
            sc = max(3, pet.scale)
            elapsed = min(float(CHICKEN_SECONDS), g.get("dur", CHICKEN_SECONDS) - (g["end"] - now))
            self.game_hud("chicken", g)
            alive = [b for b in g["items"] if not b.get("dead")]
            if now >= g["next"] and len(alive) < 7:
                w, h = 18 * sc, 16 * sc
                from_left = random.random() < 0.5
                gold = random.random() < 0.12
                win = tk.Toplevel(self.root)
                borderless(win)
                win.attributes("-topmost", True)
                win.config(bg=TRANSBG)
                make_transparent(win)
                cv = tk.Canvas(win, width=w, height=h, bg=TRANSBG, highlightthickness=0, cursor="crosshair")
                cv.pack()
                item = cv.create_image(0, 0, image=self.sprites.chicken(sc, 0, not from_left, False, gold, TRANSPARENT),
                                       anchor="nw")
                sp = (2.2 + elapsed * 0.06 + random.uniform(0, 1.4)) * sc / 4 * (1.3 if gold else 1)
                b = {"win": win, "cv": cv, "item": item, "x": left - w if from_left else right,
                     "y": random.uniform(top + 40, top + (bottom - top) * 0.6), "vx": sp if from_left else -sp,
                     "vy": 0.0, "w": w, "h": h, "sc": sc, "gold": gold, "left": not from_left,
                     "phase": random.uniform(0, 6)}
                cv.bind("<Button-1>", lambda e, b=b: self.hit_chicken(b))
                g["items"].append(b)
                g["next"] = now + max(0.45, 1.1 - elapsed * 0.02)
            for b in list(g["items"]):
                if b.get("dead"):
                    b["vy"] += 0.9 * b["sc"] / 4
                    b["y"] += b["vy"]
                    b["x"] += b["vx"] * 0.3
                    if b["y"] > bottom:
                        b["win"].destroy()
                        g["items"].remove(b)
                        continue
                elif b.get("shot"):
                    pass
                else:
                    b["x"] += b["vx"]
                    b["y"] += math.sin(now * 3 + b["phase"]) * 0.8
                    if b["x"] < left - b["w"] - 5 or b["x"] > right + 5:
                        b["win"].destroy()
                        g["items"].remove(b)
                        g["missed"] += 1
                        continue
                    if g["tick"] % 4 == 0:
                        b["cv"].itemconfig(b["item"], image=self.sprites.chicken(
                            b["sc"], (g["tick"] // 4) % 2, b["left"], False, b["gold"], TRANSPARENT))
                b["win"].geometry(f"+{int(b['x'])}+{int(b['y'])}")
        except Exception:
            log_error()
        self.root.after(30, self.chicken_tick)

    def hit_chicken(self, b):
        g = getattr(self, "chicken", None)
        if not g or b.get("dead") or b.get("shot"):
            return
        b["shot"] = True

        def land():
            if b.get("dead"):
                return
            b["dead"] = time.time()
            b["vy"] = -4 * b["sc"] / 4
            b["cv"].itemconfig(b["item"], image=self.sprites.chicken(b["sc"], 0, b["left"], True, b["gold"],
                                                                     TRANSPARENT))
            g["score"] += 3 if b["gold"] else 1
            play_sound(self.store, "catch")
            pet = g["pet"]
            pet.wave_until = time.time() + 0.6
            if random.random() < 0.25:
                pet.say(random.choice(["بوووم! 🐔", "جاااامد!", "فرخة كمان!", "هدف!"] if speech(self.store) == "ar"
                                      else ["Boom! 🐔", "Nice shot!", "Got one!", "Bullseye!"]), 1)
        self.shoot_at(g["pet"], b["x"] + b["w"] / 2, b["y"] + b["h"] / 2, land)

    def end_chicken(self, quiet=False):
        g = getattr(self, "chicken", None)
        if not g:
            return
        self.chicken = None
        self.hide_hud()
        for b in g["items"]:
            try:
                b["win"].destroy()
            except tk.TclError:
                pass
        best = int(self.store.get("chicken_best", 0) or 0)
        if g["score"] > best:
            self.store["chicken_best"] = g["score"]
            self.save(quiet=True)
        if not quiet and not g["pet"].stopped:
            sl = speech(self.store)
            new = g["score"] > best
            g["pet"].say(tr_in("chicken_end", sl, n=g["score"]) + ("\n" + tr_in("new_best", sl) if new else ""), 6,
                         kind="good")
            if new:
                g["pet"].celebrate()
        self.refresh_games()

    # ----- memory cards -----
    def open_memory(self, pet=None):
        old = getattr(self, "memory_win", None)
        if old is not None:
            try:
                old.lift()
                return
            except tk.TclError:
                pass
        top = tk.Toplevel(self.root)
        self.memory_win = top
        top.title(T("g_memory"))
        top.configure(bg=BG)
        top.resizable(False, False)
        icons = ["🐶", "🐱", "🦊", "🐼", "🐸", "🐵", "🦁", "🐧"]
        cards = icons * 2
        random.shuffle(cards)
        st = {"open": [], "done": set(), "moves": 0, "busy": False}
        S, gap = 78, 10
        head = tk.Label(top, text="", bg=BG, fg=TEXT, font=("Segoe UI Semibold", 12))
        head.pack(pady=(12, 4))
        cv = tk.Canvas(top, width=4 * S + 5 * gap, height=4 * S + 5 * gap, bg=BG, highlightthickness=0)
        cv.pack(padx=14, pady=(0, 14))

        def draw():
            cv.delete("all")
            for i, ic in enumerate(cards):
                r, c_ = divmod(i, 4)
                x0, y0 = gap + c_ * (S + gap), gap + r * (S + gap)
                up = i in st["open"] or i in st["done"]
                fill = CARD if up else ACCENT
                round_rect(cv, x0, y0 + 4, x0 + S, y0 + S + 4, 16, fill=deep(fill), outline="")
                round_rect(cv, x0, y0, x0 + S, y0 + S, 16, fill=fill, outline=GOOD if i in st["done"] else "")
                if up:
                    cv.create_text(x0 + S / 2, y0 + S / 2, text=ic, font=(EMOJI_FONT, 26))
                else:
                    cv.create_text(x0 + S / 2, y0 + S / 2, text="?", fill=ON_ACCENT, font=("Segoe UI Black", 22))
            head.config(text=T("mem_moves", n=st["moves"]))

        def click(e):
            if st["busy"]:
                return
            c_ = int((e.x - gap) // (S + gap))
            r = int((e.y - gap) // (S + gap))
            if not (0 <= c_ < 4 and 0 <= r < 4):
                return
            i = r * 4 + c_
            if i in st["open"] or i in st["done"]:
                return
            st["open"].append(i)
            play_sound(self.store, "pop")
            if len(st["open"]) == 2:
                st["moves"] += 1
                a, b = st["open"]
                if cards[a] == cards[b]:
                    st["done"] |= {a, b}
                    st["open"] = []
                    play_sound(self.store, "catch")
                    if len(st["done"]) == 16:
                        best = int(self.store.get("memory_best", 0) or 0)
                        if not best or st["moves"] < best:
                            self.store["memory_best"] = st["moves"]
                            self.save(quiet=True)
                        pet_ = pet or next(iter(self.pets.values()), None)
                        if pet_:
                            pet_.say(tr_in("mem_win", speech(self.store), n=st["moves"]), 6, kind="good")
                            pet_.celebrate()
                        self.toast(T("mem_win", n=st["moves"]))
                        self.refresh_games()
                else:
                    st["busy"] = True

                    def hide():
                        st["open"] = []
                        st["busy"] = False
                        draw()
                    top.after(700, hide)
            draw()
        cv.bind("<Button-1>", click)
        draw()

    # ----- quiz -----
    def start_quiz(self, pet=None, cat="mix", count=None):
        pet = pet or (self.pets.get(self.selected_char) or next(iter(self.pets.values()), None))
        if pet is None:
            self.start_pets()
            pet = next(iter(self.pets.values()), None)
            if pet is None:
                return
        sl = speech(self.store)
        ar = sl == "ar"
        cat = cat or "mix"
        try:
            n = int(count or self.store.get("quiz_count", 5) or 5)
        except (TypeError, ValueError):
            n = 5
        pool = quiz_pool(cat, sl)
        qs = random.sample(pool, min(max(3, n), len(pool)))
        st = {"i": 0, "score": 0, "skip": 0, "done": False}
        clabel = quiz_cat_label(cat, ar)
        fl = self.store.setdefault("flags", {})
        played = set(fl.get("quiz_cats", []))
        played.add(cat)
        fl["quiz_cats"] = sorted(played)
        self.quiz_run = st

        def finish(stopped=False):
            if st["done"]:
                return
            st["done"] = True
            self.quiz_run = None
            best = int(self.store.get("quiz_best", 0) or 0)
            if st["score"] > best:
                self.store["quiz_best"] = st["score"]
            if not stopped and st["score"] == len(qs) and len(qs) >= 5:
                fl["quiz_perfect"] = 1
            self.save(quiet=True)
            if stopped:
                pet.say(tr_in("quiz_stopped", sl, n=st["score"]), 5, kind="info")
            else:
                txt = tr_in("quiz_end", sl, n=st["score"], t=len(qs))
                if st["skip"]:
                    txt += "  (" + tr_in("quiz_skips", sl, s=st["skip"]) + ")"
                pet.say(txt, 7, kind="good")
                if st["score"] >= len(qs) - 1:
                    pet.celebrate()
            self.refresh_games()
            self.check_badges()

        def ask():
            if st["done"]:
                return
            if st["i"] >= len(qs):
                finish()
                return
            q, choices, right = qs[st["i"]]
            order = list(range(len(choices)))
            random.shuffle(order)

            def answer(k):
                if st["done"]:
                    return
                if k == len(choices):
                    st["skip"] += 1
                    st["i"] += 1
                    pet.say(tr_in("quiz_skipped", sl), 1.4, kind="info")
                    self.root.after(1500, ask)
                    return
                if k > len(choices):
                    finish(stopped=True)
                    return
                ok = order[k] == right
                st["score"] += 1 if ok else 0
                st["i"] += 1
                pet.say((tr_in("quiz_ok", sl) if ok else tr_in("quiz_no", sl, a=choices[right])), 2.6,
                        kind="good" if ok else "say")
                if ok:
                    pet.wave_until = time.time() + 1
                self.root.after(2800, ask)
            head = tr_in("quiz_head", sl, i=st["i"] + 1, t=len(qs), c=clabel)
            labels_ = [choices[j] for j in order] + [tr_in("quiz_skip", sl), tr_in("quiz_stop", sl)]
            pet.ask_choices(head + "\n" + q, labels_, answer, seconds=120)
        pet.say(tr_in("quiz_start", sl, n=len(qs), c=clabel), 2.5, kind="info")
        self.root.after(2600, ask)

    def end_bugs(self, quiet=False):
        g = self.bugs
        if not g:
            return
        self.bugs = None
        self.hide_hud()
        for b in g["items"]:
            try:
                b["win"].destroy()
            except tk.TclError:
                pass
        day = stats_today(self.store)
        day["bug_best"] = max(int(day.get("bug_best", 0)), g["score"])
        best = max([int(d.get("bug_best", 0)) for d in self.store.get("stats", {}).values()] + [0])
        self.save(quiet=True)
        if not quiet:
            g["pet"].say(say_line("bug_end", self.store, n=g["score"], best=best), 6, kind="good")
            g["pet"].do_action("dance", 3)
            play_sound(self.store, "done")

    # ----- detection, meetings, questions -----
    def slow_tick(self):
        """Checks music and the active window every few seconds (cheap calls)."""
        now = time.time()
        try:
            self.window_title = foreground_title()
            fg = foreground_hwnd()
            if fg and window_class(fg) not in SHELL_CLASSES:
                self.last_fg = fg
            self.music_on = self.detect_music(now)
            self.mons = monitors(self.root) or self.mons
            fs = bool(self.store.get("hide_fullscreen", True)) and fullscreen_app()
            self.fs_count = (getattr(self, "fs_count", 0) + 1) if fs else 0
            self.set_fullscreen_hidden(self.fs_count >= 2)      # only after ~4 s, never for a quick snip
            for p in self.pets.values():
                p.check_perch()
                p.update_bounds()
                if not p.hidden:
                    p.win.attributes("-topmost", True)
                    p.win.lift()
            if int(now) % 60 < SLOW_TICK:
                self.season = season_now(self.store, now)
                self.update_sun()
            self.check_reminders(now)
            self.addons_tick(now)
            self.day_tick(now)
            self.student_tick(now)
            self.cal_tick(now)
            st = getattr(self, "study", None)
            if st and now >= st["next"] and not st["pet"].question:
                self.study_hint()
        except Exception:
            self.music_on = False
            log_error()
        self.root.after(SLOW_TICK * 1000, self.slow_tick)

    def detect_music(self, now):
        """True while sound is really coming out (peak level), held a few seconds over short pauses.
        The audio check runs in a background thread so a slow sound driver can never freeze the window."""
        if AudioUtilities is None or self.store.get("music_detect") == "off":
            return False
        if not getattr(self, "_music_busy", False):
            self._music_busy = True
            threading.Thread(target=self._music_probe, daemon=True).start()
        return time.time() - getattr(self, "music_seen", 0) < MUSIC_HOLD

    def _music_probe(self):
        try:
            try:
                import comtypes
                comtypes.CoInitialize()
            except Exception:
                pass
            loud = False
            for s in AudioUtilities.GetAllSessions():
                try:
                    if s.Process is None or s.Process.name().lower() in ("audiodg.exe", "pythonw.exe", "python.exe"):
                        continue
                    if IAudioMeterInformation is not None:
                        meter = s._ctl.QueryInterface(IAudioMeterInformation)
                        if meter.GetPeakValue() > MUSIC_PEAK:
                            loud = True
                            break
                    elif s.State == 1:
                        loud = True
                        break
                except Exception:
                    continue
            if loud:
                self.music_seen = time.time()
        except Exception:
            log_error()
        finally:
            self._music_busy = False

    def away_seconds(self):
        mins = [m["trigger"].get("minutes", 5) for m in self.store["moods"] if m["trigger"].get("type") == "idle"]
        try:
            return max(30.0, min(float(x) for x in mins) * 60) if mins else 300.0
        except (TypeError, ValueError):
            return 300.0

    def back_seconds(self):
        for m in self.store["moods"]:
            if m["trigger"].get("type") == "back":
                try:
                    return float(m["trigger"].get("seconds", 10))
                except (TypeError, ValueError):
                    return 10.0
        return 10.0

    def fast_tick(self):
        try:
            now = time.time()
            px, py = self.root.winfo_pointerxy()
            if (px, py) != self.pointer:
                self.pointer = (px, py)
                self.pointer_moved = now
            idle = now - self.last_touch
            if sys.platform == "win32":
                idle = min(idle, seconds_since_input())
            if idle >= self.away_seconds():
                self.was_away = True
            elif self.was_away:
                self.was_away = False
                self.back_until = now + self.back_seconds()
            self.ctx = {"music": self.music_on, "idle": idle, "window": self.window_title,
                        "back": now < self.back_until, "hour": time.localtime().tm_hour}
            mood = pick_mood(self.store["moods"], self.manual, self.ctx)
            changed = mood["name"] != self.mood.get("name")
            self.mood = mood
            if changed:
                speakers = [p for p in self.pets.values() if p.meet is None]
                line = pick(by_lang(mood.get("lines"), speech(self.store)))
                if speakers and line:
                    random.choice(speakers).say(line, 5)
                if mood["trigger"]["type"] == "back":
                    for p in self.pets.values():
                        p.wave_until = now + 2
                for p in self.pets.values():
                    p.mode_until = 0
            self.focus_tick(now)
            self.check_timers(now)
            if now - self.last_fast > 90:
                self.on_power("resume")
            if self.manual_until and now > self.manual_until:
                self.set_manual(None)
            self.fast_addons(now)
            gap = min(5.0, now - self.last_fast)
            self.last_fast = now
            if idle < ACTIVE_WINDOW:
                day = stats_today(self.store)
                day["active"] = day.get("active", 0) + gap
                if now >= getattr(self, "next_stat_save", 0):
                    self.next_stat_save = now + 120
                    self.save(quiet=True)
            if (now >= self.next_climb and self.store.get("climb", True) and self.phase != "focus"
                    and not self.game):
                self.next_climb = now + random.uniform(180, 420)
                cands = [p for p in self.pets.values() if p.available(now) and p.action is None]
                if cands:
                    self.perch_now(random.choice(cands), quiet=True)
            self.social_tick(now)
            busy = self.phase == "focus" or self.mood.get("pose") == "sleep" or self.game
            if now >= self.next_question:
                cands = [p for p in self.pets.values() if p.meet is None and p.question is None]
                if cands and not busy:
                    random.choice(cands).ask_question()
                self.next_question = now + self.question_gap()
            if now >= self.next_greet:
                cands = [p for p in self.pets.values() if p.meet is None and p.question is None]
                if cands and not busy and idle < 120:
                    p = random.choice(cands)
                    p.wave_until = now + 2
                    p.say(say_line("checkin", self.store), 4)
                self.next_greet = now + self.greet_gap()
        except Exception:
            log_error()
        self.root.after(250, self.fast_tick)

    # ----- timers and alarms (set from the chat) -----
    def add_timer(self, pet, seconds, reason="", kind="timer"):
        t_ = {"end": time.time() + float(seconds), "start": time.time(), "reason": reason, "kind": kind,
              "pet": pet.name if pet else ""}
        self.timers.append(t_)
        self.store["timers"] = self.timers
        self.save(quiet=True)
        return t_

    def add_alarm(self, pet, when, reason=""):
        return self.add_timer(pet, when - time.time(), reason, kind="alarm")

    def cancel_timers(self):
        n = len(self.timers)
        self.timers = []
        self.store["timers"] = []
        for p in self.pets.values():
            p.ring_until = 0
        self.save(quiet=True)
        return n

    def timer_list(self):
        return sorted(self.timers, key=lambda t_: t_["end"])

    def pet_timer(self, pet):
        """The running timer held by this character (shown as a stopwatch over its head)."""
        mine = [t_ for t_ in self.timers if t_.get("kind") == "timer" and t_.get("pet") in (pet.name, "")]
        return min(mine, key=lambda t_: t_["end"]) if mine else None

    def check_timers(self, now):
        due = [t_ for t_ in self.timers if t_["end"] <= now]
        if not due:
            return
        for t_ in due:
            self.timers.remove(t_)
            pet = self.pets.get(t_.get("pet")) or next(iter(self.pets.values()), None)
            sl = speech(self.store)
            ar = sl == "ar"
            reason = t_.get("reason", "")
            kind = reason_kind(reason)
            if t_.get("kind") == "alarm":
                text = ("⏰ الميعاد جه!" if ar else "⏰ It's time!")
                if reason:
                    text += (f" عشان {reason}" if ar else f" ({reason})")
            else:
                text = ("🔔 التايمر خلص!" if ar else "🔔 Time's up!")
                if reason:
                    text += (f" ({reason})" if ar else f" ({reason})")
            talk = REASON_TALK.get(kind, {}).get(sl)
            if talk:
                text += "\n" + random.choice(talk)
            if pet is not None:
                pet.ring_until = now + 9
                pet.reminder = text
                pet.wave_until = now + 2
            else:
                self.toast(text)
            for k in range(4):
                self.root.after(k * 1100, lambda: play_sound(self.store, "chime"))
        self.store["timers"] = self.timers
        self.save(quiet=True)

    def persona(self, pet, lang):
        """The system prompt for the optional AI: the character's personality."""
        name = pet.name if pet else APP_NAME
        user = user_word(self.store) or ("صاحبي" if lang == "ar" else "friend")
        mood = mood_title(self.mood, lang)
        lt = time.localtime()
        if lang == "ar":
            return (f"انت {name}، كاركتر بيكسل لطيف عايش على سطح المكتب بتاع {user} في برنامج Pixel Pal "
                    f"(من تصميم أحمد حلاوة). اتكلم باللهجة المصرية، بردود قصيرة (سطرين أو تلاتة)، ودودة ومضحكة شوية، "
                    f"ومن غير ماركداون. مودك دلوقتي: {mood}. الساعة {clock_str(lt)}، {date_str(lt)}. "
                    f"لو حد سألك سؤال علمي أو حسابي جاوب صح وباختصار.")
        return (f"You are {name}, a cute pixel character living on {user}'s desktop in Pixel Pal (designed by "
                f"Ahmed Hallawa). Reply in short, friendly, slightly funny English (2-3 lines), no markdown. "
                f"Your mood: {mood}. It's {clock_str(lt, False)}, {date_str(lt, False)}. Answer facts and maths "
                f"correctly and briefly.")

    def play_game(self, key, pet=None, secs=None, ask=True, cat=None, count=None):
        """Starts a game by name (from the chat, the Games page or the menu). Timed games ask for their
        length first and the quiz asks for a topic, unless the chat already gave them."""
        if key in TIMED_GAMES and secs is None and ask:
            self.ask_game_time(key, pet)
            return
        if key == "quiz" and cat is None and ask:
            self.ask_quiz(pet)
            return
        fl = self.store.setdefault("flags", {})
        fl["games"] = int(fl.get("games", 0)) + 1
        if key in TIMED_GAMES:
            fn = {"coffee": self.start_game, "bugs": self.start_bugs, "chicken": self.start_chicken,
                  "type": self.start_type, "tf": self.start_tf}[key]
            if pet is None and not self.pets:
                self.start_pets()
            fn(pet, secs or self.game_secs(key))
            return
        if key == "quiz":
            self.start_quiz(pet, cat or "mix", count)
            return
        fn = {"xo": self.open_xo, "bugs": self.start_bugs, "coffee": self.start_game,
              "chicken": getattr(self, "start_chicken", None), "memory": getattr(self, "open_memory", None),
              "quiz": getattr(self, "start_quiz", None), "rps": self.start_rps, "guess": self.open_guess,
              "simon": self.open_simon, "snake": self.open_snake}.get(key)
        if fn is None:
            self.toast(T("soon"))
            return
        try:
            fn(pet)
        except TypeError:
            fn()

    # ----- v21: new games -----
    def game_pet(self, pet=None):
        pet = pet or (self.pets.get(self.selected_char) or next(iter(self.pets.values()), None))
        if pet is None:
            self.start_pets()
            pet = next(iter(self.pets.values()), None)
        return pet

    def game_window(self, attr, title, W, H):
        """A small game window in the studio colours (one per game)."""
        old = getattr(self, attr, None)
        try:
            old.destroy()
        except Exception:
            pass
        top = tk.Toplevel(self.root)
        setattr(self, attr, top)
        top.title(title)
        top.configure(bg=BG)
        top.resizable(False, False)
        self.root.update_idletasks()
        x = self.root.winfo_rootx() + (self.root.winfo_width() - W) // 2
        y = self.root.winfo_rooty() + max(40, (self.root.winfo_height() - H) // 3)
        top.geometry(f"{W}x{H}+{max(0, x)}+{max(0, y)}")
        top.attributes("-topmost", True)
        return top

    def keep_best(self, key, value, lower_is_better=False):
        """Saves a best score; True when it is a new record."""
        old = int(self.store.get(key, 0) or 0)
        new = (value < old or not old) if lower_is_better else value > old
        if new and value > 0:
            self.store[key] = int(value)
            self.save(quiet=True)
        self.refresh_games()
        return new and value > 0

    # rock, paper, scissors (in the character's bubble)
    def start_rps(self, pet=None):
        pet = self.game_pet(pet)
        if pet is None:
            return
        sl = speech(self.store)
        ar = sl == "ar"
        moves = [("✊", "حجر", "Rock"), ("✋", "ورقة", "Paper"), ("✌", "مقص", "Scissors")]
        st = {"round": 1, "me": 0, "pet": 0, "last": ""}
        rounds = 5

        def ask():
            if st["round"] > rounds or st["me"] > rounds // 2 or st["pet"] > rounds // 2:
                return finish()
            head = (f"جولة {st['round']} من {rounds}  ·  انت {st['me']} - أنا {st['pet']}" if ar else
                    f"Round {st['round']} of {rounds}  ·  You {st['me']} - Me {st['pet']}")
            q = "حجر ولا ورقة ولا مقص؟" if ar else "Rock, paper or scissors?"
            text = (st["last"] or q) + "\n" + head
            labels_ = [f"{m[0]} {m[1] if ar else m[2]}" for m in moves] + [tr_in("quiz_stop", sl)]
            pet.ask_choices(text, labels_, answer, seconds=90)

        def answer(i):
            if i >= 3:
                return finish(stopped=True)
            j = random.randrange(3)
            mine = f"{moves[j][0]} {moves[j][1] if ar else moves[j][2]}"
            if i == j:
                res = "تعادل 🤝" if ar else "Draw 🤝"
            elif (i - j) % 3 == 1:
                st["me"] += 1
                res = "كسبت الجولة! 🎉" if ar else "You win the round! 🎉"
                play_sound(self.store, "catch")
            else:
                st["pet"] += 1
                res = "أنا كسبت 😎" if ar else "I win 😎"
                play_sound(self.store, "miss")
            st["last"] = (f"أنا اخترت {mine}… {res}" if ar else f"I picked {mine}… {res}")
            st["round"] += 1
            self.root.after(250, ask)

        def finish(stopped=False):
            pet.question = None
            if st["me"] > st["pet"]:
                msg = (f"مبروك! كسبتني {st['me']} - {st['pet']} 🏆" if ar else f"You beat me {st['me']} - {st['pet']} 🏆")
                pet.celebrate()
                fl = self.store.setdefault("flags", {})
                fl["rps_wins"] = int(fl.get("rps_wins", 0)) + 1
            elif st["me"] < st["pet"]:
                msg = (f"أنا كسبت {st['pet']} - {st['me']} 😎 نعيد؟" if ar else f"I won {st['pet']} - {st['me']} 😎 Again?")
            else:
                msg = (f"تعادل {st['me']} - {st['pet']} 🤝" if ar else f"A draw, {st['me']} - {st['pet']} 🤝")
            if stopped:
                msg = (f"تمام، وقفنا. النتيجة: انت {st['me']} - أنا {st['pet']}" if ar
                       else f"OK, stopped. You {st['me']} - me {st['pet']}")
            pet.say(msg, 6, kind="good")
            self.keep_best("rps_best", st["me"])
        pet.say("يلا! أول واحد يكسب 3 جولات ✊✋✌" if ar else "Let's go! First to 3 rounds ✊✋✌", 2.4, kind="info")
        self.root.after(2500, ask)

    # true or false against the clock (timed, in the bubble)
    def start_tf(self, pet=None, secs=None):
        if getattr(self, "tf", None) or self.game or self.bugs or getattr(self, "chicken", None):
            return
        pet = self.game_pet(pet)
        if pet is None:
            return
        sl = speech(self.store)
        ar = sl == "ar"
        dur = float(secs or self.game_secs("tf"))
        pool = TF_FACTS[:]
        random.shuffle(pool)
        g = {"pet": pet, "score": 0, "wrong": 0, "end": time.time() + dur, "dur": dur, "i": 0, "last": ""}
        self.tf = g

        def ask():
            if self.tf is not g:
                return
            if g["i"] >= len(pool):
                random.shuffle(pool)
                g["i"] = 0
            fact = pool[g["i"]]
            text = (g["last"] + "\n" if g["last"] else "") + (fact[0] if ar else fact[1])
            labels_ = (["✔ صح", "✘ غلط"] if ar else ["✔ True", "✘ False"]) + [tr_in("quiz_stop", sl)]
            pet.ask_choices(text, labels_, answer, seconds=dur + 5)

        def answer(i):
            if self.tf is not g:
                return
            if i >= 2:
                return self.end_tf()
            fact = pool[g["i"]]
            ok = (i == 0) == fact[2]
            if ok:
                g["score"] += 1
                g["last"] = "✔ صح!" if ar else "✔ Right!"
                play_sound(self.store, "catch")
            else:
                g["wrong"] += 1
                g["last"] = ("✘ لأ، دي " + ("صح" if fact[2] else "غلط")) if ar else \
                    ("✘ No, that's " + ("true" if fact[2] else "false"))
                play_sound(self.store, "miss")
            g["i"] += 1
            ask()
        g["ask"] = ask

        def tick():
            if self.tf is not g:
                return
            if time.time() >= g["end"]:
                return self.end_tf()
            self.game_hud("tf", g)
            self.root.after(250, tick)
        pet.say("صح ولا غلط؟ جاوب على أكتر عدد قبل الوقت ما يخلص ⏱" if ar else
                "True or false? Answer as many as you can before time runs out ⏱", 2.2, kind="info")

        def begin():
            g["end"] = time.time() + dur
            ask()
            tick()
        self.root.after(2300, begin)

    def end_tf(self):
        g = getattr(self, "tf", None)
        if not g:
            return
        self.tf = None
        self.hide_hud()
        pet = g["pet"]
        pet.question = None
        ar = speech(self.store) == "ar"
        new = self.keep_best("tf_best", g["score"])
        msg = (f"خلص الوقت! {g['score']} صح و{g['wrong']} غلط 🎯" if ar
               else f"Time's up! {g['score']} right, {g['wrong']} wrong 🎯")
        if new:
            msg += "\n" + tr_in("new_best", "ar" if ar else "en")
            pet.celebrate()
        pet.say(msg, 6, kind="good")

    # typing race (timed, in a small window)
    def start_type(self, pet=None, secs=None):
        if getattr(self, "typing_g", None):
            return
        pet = self.game_pet(pet)
        if pet is None:
            return
        sl = speech(self.store)
        ar = sl == "ar"
        dur = float(secs or self.game_secs("type"))
        words = TYPE_WORDS["ar" if ar else "en"][:]
        random.shuffle(words)
        top = self.game_window("type_win", T("g_type"), 520, 330)
        g = {"pet": pet, "score": 0, "end": time.time() + dur, "dur": dur, "i": 0, "top": top}
        self.typing_g = g
        tk.Label(top, text=T("type_hint"), bg=BG, fg=MUTED, font=SMALL_FONT, wraplength=460).pack(pady=(14, 6))
        word = tk.Label(top, text="", bg=CARD, fg=TEXT, font=(AR_FONT if ar else UI_FONT, 30, "bold"), padx=30,
                        pady=14)
        word.pack(pady=6)
        e = tk.Entry(top, justify="center", font=(AR_FONT, 18), bg=INPUT, fg=TEXT, insertbackground=TEXT,
                     relief="flat", highlightthickness=2, highlightbackground=BORDER, highlightcolor=ACCENT, width=18)
        e.pack(pady=8, ipady=4)
        info = tk.Label(top, text="", bg=BG, fg=ACCENT, font=("Segoe UI Semibold", 13))
        info.pack(pady=(6, 0))

        def show():
            if g["i"] >= len(words):
                random.shuffle(words)
                g["i"] = 0
            word.config(text=words[g["i"]])
            info.config(text=(rlm(f"⭐ {g['score']} كلمة") if ar else f"⭐ {g['score']} words"))

        def check(ev=None):
            if self.typing_g is not g:
                return
            typed = e.get().strip()
            if not typed:
                return
            if normalize_ar(typed) == normalize_ar(words[g["i"]]):
                g["score"] += 1
                g["i"] += 1
                e.delete(0, "end")
                play_sound(self.store, "pop")
                if g["score"] % 5 == 0:
                    pet.say(random.choice(["إيدك سريعة! ⚡", "كمّل كده 🔥", "إيه السرعة دي 😮"] if ar else
                                          ["Fast fingers! ⚡", "Keep going 🔥", "So fast 😮"]), 1.5)
                show()
            elif ev is not None and ev.keysym in ("Return", "space"):
                e.config(highlightbackground=BAD)
                top.after(300, lambda: e.winfo_exists() and e.config(highlightbackground=BORDER))
                e.delete(0, "end")
        e.bind("<KeyRelease>", check)
        top.protocol("WM_DELETE_WINDOW", self.end_type)

        def tick():
            if self.typing_g is not g:
                return
            if time.time() >= g["end"]:
                return self.end_type()
            self.game_hud("type", g)
            top.after(250, tick)
        show()
        e.focus_force()
        tick()

    def end_type(self):
        g = getattr(self, "typing_g", None)
        if not g:
            return
        self.typing_g = None
        self.hide_hud()
        try:
            g["top"].destroy()
        except tk.TclError:
            pass
        ar = speech(self.store) == "ar"
        new = self.keep_best("type_best", g["score"])
        msg = (f"كتبت {g['score']} كلمة صح ⌨" if ar else f"You typed {g['score']} words ⌨")
        if new:
            msg += "\n" + tr_in("new_best", "ar" if ar else "en")
            g["pet"].celebrate()
        g["pet"].say(msg, 6, kind="good")

    # guess the number (window + the character says higher / lower)
    def open_guess(self, pet=None):
        pet = self.game_pet(pet)
        ar = speech(self.store) == "ar"
        top = self.game_window("guess_win", T("g_guess"), 440, 420)
        st = {"n": random.randint(1, 100), "tries": 0, "done": False}
        tk.Label(top, text=T("guess_hint"), bg=BG, fg=TEXT, font=("Segoe UI Semibold", 13), wraplength=400).pack(
            pady=(16, 8))
        row = tk.Frame(top, bg=BG)
        row.pack(pady=4)
        e = tk.Entry(row, justify="center", font=("Segoe UI Semibold", 20), width=6, bg=INPUT, fg=TEXT,
                     insertbackground=TEXT, relief="flat", highlightthickness=2, highlightbackground=BORDER,
                     highlightcolor=ACCENT)
        e.pack(side="left", padx=6, ipady=4)
        hint = tk.Label(top, text="", bg=BG, fg=ACCENT, font=("Segoe UI Semibold", 16))
        hint.pack(pady=(10, 2))
        tries = tk.Label(top, text="", bg=BG, fg=MUTED, font=SMALL_FONT)
        tries.pack()
        hist = tk.Label(top, text="", bg=BG, fg=MUTED, font=(UI_FONT, 11), wraplength=380)
        hist.pack(pady=(8, 0))
        seen = []

        def guess(ev=None):
            if st["done"]:
                return
            try:
                v = int(e.get().strip().translate(AR_DIGITS))
            except ValueError:
                return
            e.delete(0, "end")
            if not 1 <= v <= 100:
                hint.config(text=("من 1 لـ 100 بس 🙂" if ar else "Only 1 to 100 🙂"))
                return
            st["tries"] += 1
            seen.append(v)
            tries.config(text=(rlm(f"المحاولات: {st['tries']}") if ar else f"Tries: {st['tries']}"))
            hist.config(text="  ".join(str(x) for x in seen[-12:]))
            if v == st["n"]:
                st["done"] = True
                hint.config(text=(rlm(f"🎉 صح! الرقم {v}") if ar else f"🎉 Yes! It's {v}"), fg=GOOD)
                new = self.keep_best("guess_best", st["tries"], lower_is_better=True)
                if pet:
                    pet.say((f"جبته في {st['tries']} محاولة! 🎉" if ar else f"Got it in {st['tries']} tries! 🎉") +
                            ("\n" + tr_in("new_best", "ar" if ar else "en") if new else ""), 6, kind="good")
                    pet.celebrate()
                return
            up = v < st["n"]
            far = abs(v - st["n"]) > 25
            txt = ((("أكبر ⬆" if up else "أصغر ⬇") + (" (بعيد شوية)" if far else " (قرّبت!)")) if ar else
                   (("Higher ⬆" if up else "Lower ⬇") + (" (far)" if far else " (close!)")))
            hint.config(text=rlm(txt) if ar else txt, fg=ACCENT)
            if pet:
                pet.say(txt, 2)
            play_sound(self.store, "pop")

        def again():
            st.update(n=random.randint(1, 100), tries=0, done=False)
            seen.clear()
            hint.config(text="", fg=ACCENT)
            tries.config(text="")
            hist.config(text="")
            e.focus_force()
        ttk.Button(row, text=T("guess_btn"), style="Accent.TButton", command=guess).pack(side="left", padx=6)
        ttk.Button(top, text=T("new_round"), command=again).pack(side="bottom", pady=14)
        e.bind("<Return>", guess)
        e.focus_force()
        if pet:
            pet.say("فكرت في رقم من 1 لـ 100… خمّن! 🤔" if ar else "I'm thinking of a number from 1 to 100… guess! 🤔",
                    4, kind="info")

    # Simon (remember the colour order)
    def open_simon(self, pet=None):
        pet = self.game_pet(pet)
        ar = speech(self.store) == "ar"
        top = self.game_window("simon_win", T("g_simon"), 420, 500)
        cols = [pal("green"), pal("red"), pal("yellow"), pal("blue")]
        st = {"seq": [], "pos": 0, "busy": True, "lit": None, "over": False}
        head = tk.Label(top, text=T("simon_hint"), bg=BG, fg=TEXT, font=("Segoe UI Semibold", 12), wraplength=380)
        head.pack(pady=(14, 6))
        S = 160
        cv = tk.Canvas(top, width=2 * S + 30, height=2 * S + 30, bg=BG, highlightthickness=0)
        cv.pack()

        def draw():
            cv.delete("all")
            for k in range(4):
                r_, c_ = divmod(k, 2)
                x0, y0 = 10 + c_ * (S + 10), 10 + r_ * (S + 10)
                on = st["lit"] == k
                fill = _hexmix(cols[k], "#ffffff", 0.45) if on else _hexmix(cols[k], BG, 0.25)
                round_rect(cv, x0, y0 + 5, x0 + S, y0 + S + 5, 26, fill=deep(cols[k]), outline="")
                round_rect(cv, x0, y0, x0 + S, y0 + S, 26, fill=fill, outline="#ffffff" if on else "", width=3)
            lv = len(st["seq"])
            cv.create_oval(S + 15 - 34, S + 15 - 34, S + 15 + 34, S + 15 + 34, fill=CARD, outline="")
            cv.create_text(S + 15, S + 15, text=str(max(0, lv)), font=("Segoe UI Black", 20), fill=TEXT)

        def flash(k, after=None):
            st["lit"] = k
            draw()
            play_sound(self.store, "pop")
            top.after(380, lambda: (st.update(lit=None), draw(), after and top.after(160, after)))

        def play_seq(i=0):
            if not top.winfo_exists():
                return
            if i >= len(st["seq"]):
                st.update(busy=False, pos=0)
                head.config(text=T("simon_go"))
                return
            flash(st["seq"][i], lambda: play_seq(i + 1))

        def next_level():
            st["seq"].append(random.randrange(4))
            st["busy"] = True
            head.config(text=(rlm(f"المستوى {len(st['seq'])}… ركّز 👀") if ar else f"Level {len(st['seq'])}… watch 👀"))
            top.after(600, play_seq)

        def click(e):
            if st["busy"] or st["over"]:
                return
            c_ = int((e.x - 10) // (S + 10))
            r_ = int((e.y - 10) // (S + 10))
            if not (0 <= c_ < 2 and 0 <= r_ < 2):
                return
            k = r_ * 2 + c_
            flash(k)
            if k != st["seq"][st["pos"]]:
                st["over"] = True
                lv = len(st["seq"]) - 1
                new = self.keep_best("simon_best", lv)
                head.config(text=(rlm(f"غلط! وصلت للمستوى {lv} 💥") if ar else f"Oops! You reached level {lv} 💥"))
                play_sound(self.store, "miss")
                if pet:
                    pet.say((f"وصلت للمستوى {lv}!" if ar else f"Level {lv}!") +
                            ("\n" + tr_in("new_best", "ar" if ar else "en") if new else ""), 5, kind="good")
                return
            st["pos"] += 1
            if st["pos"] >= len(st["seq"]):
                st["busy"] = True
                top.after(500, next_level)

        def start():
            st.update(seq=[], pos=0, busy=True, lit=None, over=False)
            next_level()
        cv.bind("<Button-1>", click)
        ttk.Button(top, text=T("new_round"), style="Accent.TButton", command=start).pack(pady=12)
        draw()
        top.after(500, start)

    # snake (small window, arrow keys)
    def open_snake(self, pet=None):
        pet = self.game_pet(pet)
        ar = speech(self.store) == "ar"
        C, NX, NY = 22, 22, 16
        top = self.game_window("snake_win", T("g_snake"), NX * C + 30, NY * C + 110)
        head = tk.Label(top, text=T("snake_hint"), bg=BG, fg=TEXT, font=("Segoe UI Semibold", 11))
        head.pack(pady=(10, 4))
        cv = tk.Canvas(top, width=NX * C, height=NY * C, bg=_hexmix(CARD, TEXT, 0.05), highlightthickness=0)
        cv.pack()
        st = {}

        def reset():
            st.update(body=[(5, 8), (4, 8), (3, 8)], d=(1, 0), nd=(1, 0), food=None, score=0, alive=True,
                      run=False, speed=140)
            place()
            draw()
            head.config(text=T("snake_hint"))

        def place():
            free = [(x, y) for x in range(NX) for y in range(NY) if (x, y) not in st["body"]]
            st["food"] = random.choice(free)

        def draw():
            cv.delete("all")
            fx, fy = st["food"]
            cv.create_oval(fx * C + 3, fy * C + 3, fx * C + C - 3, fy * C + C - 3, fill=pal("red"), outline="")
            for i, (x, y) in enumerate(st["body"]):
                col = ACCENT if i == 0 else _hexmix(ACCENT, CARD, min(0.6, 0.1 + i * 0.02))
                round_rect(cv, x * C + 1, y * C + 1, x * C + C - 1, y * C + C - 1, 6, fill=col, outline="")
            cv.create_text(NX * C - 8, 10, text=f"⭐ {st['score']}", anchor="ne", font=("Segoe UI Semibold", 11),
                           fill=TEXT)

        def step():
            if not top.winfo_exists() or not st["alive"] or not st["run"]:
                return
            st["d"] = st["nd"]
            hx, hy = st["body"][0]
            nx, ny = hx + st["d"][0], hy + st["d"][1]
            if not (0 <= nx < NX and 0 <= ny < NY) or (nx, ny) in st["body"][:-1]:
                st["alive"] = False
                new = self.keep_best("snake_best", st["score"])
                head.config(text=(rlm(f"خبطت! السكور {st['score']} · مسافة = من الأول") if ar else
                                  f"Crash! Score {st['score']} · Space = again"))
                play_sound(self.store, "miss")
                if pet:
                    pet.say((f"الثعبان جاب {st['score']} ☕" if ar else f"The snake got {st['score']} ☕") +
                            ("\n" + tr_in("new_best", "ar" if ar else "en") if new else ""), 5, kind="good")
                draw()
                return
            st["body"].insert(0, (nx, ny))
            if (nx, ny) == st["food"]:
                st["score"] += 1
                st["speed"] = max(60, st["speed"] - 4)
                play_sound(self.store, "catch")
                place()
            else:
                st["body"].pop()
            draw()
            top.after(st["speed"], step)

        def key(e):
            k = e.keysym.lower()
            dirs = {"up": (0, -1), "w": (0, -1), "down": (0, 1), "s": (0, 1), "left": (-1, 0), "a": (-1, 0),
                    "right": (1, 0), "d": (1, 0)}
            if k == "space":
                if not st["alive"]:
                    reset()
                st["run"] = not st["run"] if st["alive"] else st["run"]
                if st["run"]:
                    head.config(text=T("snake_on"))
                    step()
                return
            if k in dirs:
                nd = dirs[k]
                if (nd[0] + st["d"][0], nd[1] + st["d"][1]) != (0, 0):
                    st["nd"] = nd
                if not st["run"] and st["alive"]:
                    st["run"] = True
                    head.config(text=T("snake_on"))
                    step()
        top.bind("<Key>", key)
        reset()
        top.focus_force()

    # ----- v20: game length, quiz topic, countdown bar -----
    def game_secs(self, key):
        try:
            v = int(self.store.get("game_secs", {}).get(key, GAME_DEFAULT_SECS.get(key, 30)))
        except (TypeError, ValueError, AttributeError):
            v = GAME_DEFAULT_SECS.get(key, 30)
        return max(10, min(1800, v))

    def set_game_secs(self, key, secs):
        gs = self.store.get("game_secs")
        if not isinstance(gs, dict):
            gs = self.store["game_secs"] = {}
        gs[key] = int(max(10, min(1800, secs)))
        self.save(quiet=True)

    def small_dialog(self, attr, title, W, H):
        old = getattr(self, attr, None)
        try:
            old.destroy()
        except Exception:
            pass
        w = tk.Toplevel(self.root)
        setattr(self, attr, w)
        w.title(title)
        w.configure(bg=CARD)
        w.resizable(False, False)
        w.transient(self.root)
        self.root.update_idletasks()
        x = self.root.winfo_rootx() + (self.root.winfo_width() - W) // 2
        y = self.root.winfo_rooty() + max(60, (self.root.winfo_height() - H) // 3)
        w.geometry(f"{W}x{H}+{max(0, x)}+{max(0, y)}")
        body = tk.Frame(w, bg=CARD, padx=24, pady=18)
        body.pack(fill="both", expand=True)
        return w, body

    def ask_game_time(self, key, pet=None):
        """A small window before a timed game: minutes and seconds, quick choices, then Start."""
        ar = self.rtl
        g = [x for x in GAME_LIST if x[0] == key][0]
        w, body = self.small_dialog("time_win", T("gt_title"), 560, 330)
        name = g[2] if ar else g[3]
        tk.Label(body, text=rlm(f"{name}  {g[1]}") if ar else f"{g[1]}  {name}", bg=CARD, fg=TEXT,
                 font=("Segoe UI Semibold", 16)).pack(anchor=self.E)
        tk.Label(body, text=T("gt_sub"), bg=CARD, fg=MUTED, font=SMALL_FONT, wraplength=500,
                 justify=self.J).pack(anchor=self.E, pady=(2, 14))
        cur = self.game_secs(key)
        row = tk.Frame(body, bg=CARD)
        row.pack(anchor="center")
        mv, sv = tk.StringVar(value=str(cur // 60)), tk.StringVar(value=str(cur % 60))
        for var, hi, step, lab_ in ((mv, 30, 1, T("gt_min")), (sv, 59, 5, T("gt_sec"))):
            fr = tk.Frame(row, bg=CARD)
            fr.pack(side=self.S, padx=14)
            ttk.Spinbox(fr, from_=0, to=hi, increment=step, textvariable=var, width=4, justify="center",
                        font=("Segoe UI Semibold", 18), wrap=True).pack()
            tk.Label(fr, text=lab_, bg=CARD, fg=MUTED, font=SMALL_FONT).pack(pady=(2, 0))

        def preset(v):
            v = int(v)
            mv.set(str(v // 60))
            sv.set(str(v % 60))
        opts = [(str(s_), a_ if ar else e_) for s_, a_, e_ in GAME_DURATIONS]
        if ar:
            opts = opts[::-1]
        Segmented(body, opts, str(cur) if any(o[0] == str(cur) for o in opts) else "", preset,
                  small=True).pack(anchor="center", pady=(14, 0))

        def go(e=None):
            try:
                secs = int(float(mv.get() or 0)) * 60 + int(float(sv.get() or 0))
            except ValueError:
                self.toast(T("need_number"), BAD)
                return
            secs = max(10, min(1800, secs))
            self.set_game_secs(key, secs)
            try:
                w.destroy()
            except tk.TclError:
                pass
            self.refresh_games()
            self.play_game(key, pet, secs=secs)
        btns = tk.Frame(body, bg=CARD)
        btns.pack(fill="x", side="bottom")
        ttk.Button(btns, text=("▶  " + T("gt_go")) if not ar else (T("gt_go") + "  ◀"), style="Accent.TButton",
                   command=go).pack(side=self.S, fill="x", expand=True)
        ttk.Button(btns, text=T("gt_cancel"), command=w.destroy).pack(side=self.S, padx=(8, 0) if not ar else (0, 8))
        w.bind("<Return>", go)
        w.bind("<Escape>", lambda e: w.destroy())

    def ask_quiz(self, pet=None):
        """A small window before the quiz: pick a topic (or mixed) and how many questions."""
        ar = self.rtl
        w, body = self.small_dialog("quiz_win", T("qz_title"), 560, 380)
        tk.Label(body, text=rlm(T("qz_title") + "  ❓") if ar else "❓  " + T("qz_title"), bg=CARD, fg=TEXT,
                 font=("Segoe UI Semibold", 16)).pack(anchor=self.E)
        tk.Label(body, text=T("qz_sub"), bg=CARD, fg=MUTED, font=SMALL_FONT, wraplength=480,
                 justify=self.J).pack(anchor=self.E, pady=(2, 12))
        grid = tk.Frame(body, bg=CARD)
        grid.pack(fill="x")
        sel = {"cat": self.store.get("quiz_cat", "mix")}
        cells = {}

        def paint():
            for k, lbl in cells.items():
                on = k == sel["cat"]
                lbl.config(bg=ACCENT if on else _hexmix(CARD, TEXT, 0.06), fg=ON_ACCENT if on else TEXT)
        cats = quiz_cats_all()
        cols = 3
        for i, (k, icon, a_, e_) in enumerate(cats):
            r_, c_ = divmod(i, cols)
            lbl = tk.Label(grid, text=(f"{a_}  {icon}" if ar else f"{icon}  {e_}"), font=("Segoe UI Semibold", 10),
                           padx=8, pady=7, cursor="hand2")
            lbl.grid(row=r_, column=(cols - 1 - c_) if ar else c_, sticky="ew", padx=3, pady=3)
            lbl.bind("<Button-1>", lambda e, k=k: (sel.update(cat=k), paint()))
            cells[k] = lbl
        for c_ in range(cols):
            grid.columnconfigure(c_, weight=1, uniform="q")
        paint()
        crow = tk.Frame(body, bg=CARD)
        crow.pack(fill="x", pady=(14, 0))
        cnt = Segmented(crow, [(str(n), str(n)) for n in (5, 10, 15)], str(self.store.get("quiz_count", 5)),
                        lambda v: None, small=True)
        cnt.pack(side=self.O)
        tk.Label(crow, text=T("qz_count"), bg=CARD, fg=TEXT, font=UI_FONT).pack(side=self.S)

        def go(e=None):
            self.store["quiz_cat"] = sel["cat"]
            try:
                self.store["quiz_count"] = int(cnt.value)
            except (TypeError, ValueError):
                self.store["quiz_count"] = 5
            self.save(quiet=True)
            try:
                w.destroy()
            except tk.TclError:
                pass
            self.play_game("quiz", pet, cat=sel["cat"], count=self.store["quiz_count"], ask=False)
        btns = tk.Frame(body, bg=CARD)
        btns.pack(fill="x", side="bottom")
        ttk.Button(btns, text=T("qz_go"), style="Accent.TButton", command=go).pack(side=self.S, fill="x", expand=True)
        ttk.Button(btns, text=T("gt_cancel"), command=w.destroy).pack(side=self.S, padx=(8, 0) if not ar else (0, 8))
        w.bind("<Return>", go)
        w.bind("<Escape>", lambda e: w.destroy())

    def game_hud(self, kind, g):
        """A small bar at the top of the screen during a timed game: time left and score. Click it to stop."""
        try:
            left_s = max(0.0, g["end"] - time.time())
            ar = speech(self.store) == "ar"
            gi = [x for x in GAME_LIST if x[0] == kind][0]
            name = gi[2] if ar else gi[3]
            stop = tr_in("gt_stop", "ar" if ar else "en")
            if ar:
                text = rlm(f"{gi[1]} {name}   ⏱ {fmt_mmss(math.ceil(left_s))}   ⭐ {g['score']}   ✕ {stop}")
            else:
                text = f"{gi[1]} {name}   ⏱ {fmt_mmss(math.ceil(left_s))}   ⭐ {g['score']}   ✕ {stop}"
            warn = left_s <= 10
            hud = getattr(self, "hud", None)
            if hud is None or not hud.winfo_exists():
                hud = tk.Toplevel(self.root)
                borderless(hud)
                hud.attributes("-topmost", True)
                lbl = tk.Label(hud, text="", font=("Segoe UI Semibold", 13), padx=18, pady=7, cursor="hand2")
                lbl.pack()
                lbl.bind("<Button-1>", lambda e: self.stop_timed_game())
                self.hud, self.hud_lbl, self.hud_state = hud, lbl, None
            state = (text, warn)
            if state != self.hud_state:
                self.hud_state = state
                bg = PAL.get("red", BAD) if warn else ACCENT
                self.hud.config(bg=bg)
                self.hud_lbl.config(text=text, bg=bg, fg=ON_ACCENT)
                self.hud.update_idletasks()
                l_, t_, r_, _b = g["pet"].screen()
                wd = self.hud.winfo_reqwidth()
                self.hud.geometry(f"+{int((l_ + r_ - wd) / 2)}+{int(t_ + 12)}")
        except Exception:
            log_error()

    def hide_hud(self):
        hud = getattr(self, "hud", None)
        self.hud = None
        if hud is not None:
            try:
                hud.destroy()
            except tk.TclError:
                pass

    def stop_timed_game(self):
        if self.game:
            self.end_game()
        elif self.bugs:
            self.end_bugs()
        elif getattr(self, "chicken", None):
            self.end_chicken()
        elif getattr(self, "tf", None):
            self.end_tf()
        elif getattr(self, "typing_g", None):
            self.end_type()
        self.hide_hud()

    def talk_to_pet(self, text, on_reply=None):
        """The studio talk bar: send a message to the selected (or any) character."""
        text = text.strip()
        if not text:
            return
        if not self.pets:
            self.start_pets()
        pet = self.pets.get(self.selected_char) or next(iter(self.pets.values()), None)
        if pet is None:
            self.toast(T("no_chars_yet"), BAD)
            return
        pet.handle_message(text, on_reply)

    # ----- studying with a PDF -----
    def start_study(self, pet, path):
        self.store.setdefault("flags", {})["study"] = 1
        sl = speech(self.store)
        ar = sl == "ar"
        pet.do_action("jump", 1.0)
        pet.say("ثانية أقرا الملف… 📄" if ar else "One sec, reading the file… 📄", 5, kind="info")
        box = {}

        def work():
            try:
                box["s"] = study_from_pdf(path)
            except Exception:
                log_error()
                box["s"] = None

        def wait():
            if "s" not in box:
                self.root.after(300, wait)
                return
            st = box["s"]
            if not st or pet.stopped:
                pet.say("مقدرتش أقرا الملف ده 😕" if ar else "I couldn't read that file 😕", 4)
                return
            st["pet"] = pet
            st["start"] = time.time()
            st["next"] = time.time() + 60 * float(self.store.get("study_every", 5) or 5)
            st["i"] = 0
            self.study = st
            subj = (st["subject"][0] if ar else st["subject"][1]) if st["subject"] else None
            if ar:
                msg = (f"آه ده انت بتذاكر {subj} 📚" if subj else f"بتذاكر «{st['name']}» 📚")
                msg += f"\nالملف فيه {st['pages']} صفحة." if st["pages"] else ""
                if st["heads"]:
                    msg += f"\nنبدأ بـ «{st['heads'][0]}»؟ أنا قاعد معاك وهديك هنتات كل شوية."
                elif not st["has_text"]:
                    msg += "\nمقدرتش أقرا النص (محتاج pypdf)، بس هقعد أذاكر معاك برضو."
                msg += "\nقولي «تايمر 25 دقيقة» لو عايز نركز سوا."
            else:
                msg = (f"Oh, you're studying {subj} 📚" if subj else f"Studying \"{st['name']}\" 📚")
                if st["heads"]:
                    msg += f"\nShall we start with \"{st['heads'][0]}\"? I'll sit with you and give hints."
                msg += "\nSay \"timer 25 minutes\" to focus together."
            pet.say(msg, 12, kind="info")
            pet.chat_log.append(("pet", msg))
        threading.Thread(target=work, daemon=True).start()
        self.root.after(300, wait)

    def study_hint(self, force=False):
        st = getattr(self, "study", None)
        if not st:
            return None
        pet = st["pet"]
        if pet.stopped:
            self.study = None
            return None
        ar = speech(self.store) == "ar"
        st["i"] += 1
        opts = []
        if st["heads"]:
            h = st["heads"][st["i"] % len(st["heads"])]
            opts.append((f"ركز على «{h}» 🎯" if ar else f"Focus on \"{h}\" 🎯"))
            opts.append((f"جرب تشرح «{h}» لنفسك بصوت عالي، كأنك بتشرحه لحد 🗣" if ar
                         else f"Explain \"{h}\" out loud as if teaching someone 🗣"))
        if st["keys"]:
            k = st["keys"][st["i"] % len(st["keys"])]
            opts.append((f"نقطة مهمة من الملف:\n{k}" if ar else f"Key point from the file:\n{k}"))
        opts += (["اكتب ملخص في 3 سطور للي ذاكرته دلوقتي ✍️", "حل مسألة أو مثال بإيدك، الحفظ لوحده مش كفاية",
                  "اشرب مية وافرد ضهرك، وكمّل 💧", "خلّي الموبايل بعيد شوية، إحنا ماشيين حلو"] if ar else
                 ["Write a 3-line summary of what you just studied ✍️", "Solve one example by hand",
                  "Water break, then keep going 💧"])
        text = random.choice(opts)
        pet.say(text, 10, kind="info")
        st["next"] = time.time() + 60 * float(self.store.get("study_every", 5) or 5)
        return text

    def stop_study(self):
        st = getattr(self, "study", None)
        self.study = None
        return st

    def solve_image(self, pet, path):
        ar = speech(self.store) == "ar"
        pet.say("ثانية أشوف المسألة… 🧮" if ar else "Let me look at that problem… 🧮", 6, kind="info")
        box = {}
        prompt = ("حل المسألة اللي في الصورة خطوة بخطوة باختصار، واكتب الناتج النهائي في الآخر بوضوح. "
                  "لو مفيش مسألة، اوصف الصورة في سطرين باللهجة المصرية." if ar else
                  "Solve the maths problem in this image step by step, briefly, and state the final answer clearly. "
                  "If there is no problem, describe the image in two lines.")

        def work():
            box["r"] = ai_image(self.store, path, prompt)

        def wait():
            if "r" not in box:
                self.root.after(400, wait)
                return
            r_ = box["r"] or ("مقدرتش أحلها، اتأكد من مفتاح الذكاء الاصطناعي في الإعدادات" if ar
                              else "I couldn't solve it. Check the AI key in Settings")
            if len(r_) > 500:
                r_ = r_[:500] + "…"
            pet.say(r_, 18, kind="info")
            pet.chat_log.append(("pet", r_))
        threading.Thread(target=work, daemon=True).start()
        self.root.after(400, wait)

    def social_tick(self, now):
        for m in list(self.meetings):
            a, b = m["a"], m["b"]
            if (a.stopped or b.stopped or self.phase == "focus" or self.mood.get("pose") == "sleep"
                    or (self.typing_fast and self.addon("typing") and not m.get("script_topic"))
                    or a.dragging or b.dragging or a.falling or b.falling):
                self.end_meet(m, quiet=True)
                continue
            if m["phase"] == "approach":
                if a.arrived and b.arrived:
                    m.update(phase="greet", until=now + 3.2, next=now + 1.5, turn=b)
                    a.say(say_line("greet", self.store), 2.6)
                elif now > m["until"]:
                    self.end_meet(m, quiet=True)
            elif m["phase"] == "greet":
                if m.get("turn") and now >= m["next"]:
                    m["turn"].say(say_line("greet", self.store), 2.4)
                    m["turn"] = None
                if now >= m["until"]:
                    n = len(m.get("script") or [])
                    m.update(phase="chill", until=now + (n * 5.2 + 4 if n else random.uniform(18, 30)), next=now + 1.2,
                             turn=a)
            elif m["phase"] == "chill":
                if now >= m["until"]:
                    random.choice([a, b]).say(say_line("bye", self.store), 2.5)
                    self.end_meet(m)
                elif now >= m["next"]:
                    script = m.get("script") or []
                    if script:
                        if m["line"] >= len(script):
                            m["until"] = now
                            continue
                        line = script[m["line"]]
                        m["line"] += 1
                        secs = max(3.6, min(9, len(line) / 11))
                        m["turn"].say(line, secs)
                        m["next"] = now + secs + 0.9
                        m["until"] = max(m["until"], m["next"] + 2)
                    else:
                        m["turn"].say(say_line("talk", self.store), 3.4)
                        m["next"] = now + random.uniform(3.8, 5.6)
                    m["turn"] = b if m["turn"] is a else a
        if len(self.pets) >= 2 and now >= self.next_meet_check and not self.typing_fast:
            self.next_meet_check = now + 2
            free = [p for p in self.pets.values() if p.available(now)]
            random.shuffle(free)
            for i, a in enumerate(free):
                for b in free[i + 1:]:
                    close = abs(a.x - b.x) < 70 * a.scale
                    if (close and random.random() < 0.3) or random.random() < 0.015:
                        self.start_meet(a, b, now)
                        return

    def start_meet(self, a, b, now=None):
        now = now or time.time()
        left, right = (a, b) if a.x <= b.x else (b, a)
        gap = 46 * a.scale
        mid = (a.x + b.x) / 2
        mid = min(max(mid, a.min_x + gap / 2), a.max_x - gap / 2)
        left.meet_x, right.meet_x = mid - gap / 2, mid + gap / 2
        sl = speech(self.store)
        script = list(random.choice(TALK_TOPICS[sl])) if TALK_TOPICS.get(sl) else []
        if getattr(self, "pending_topic", None):
            script, self.pending_topic = self.pending_topic, None
        m = {"a": left, "b": right, "phase": "approach", "until": now + 25, "next": now, "turn": None,
             "script": script, "line": 0, "script_topic": getattr(self, "topic_flag", False)}
        self.topic_flag = False
        for p in (left, right):
            p.meet, p.arrived, p.question, p.action = m, False, None, None
        self.meetings.append(m)

    def end_meet(self, m, quiet=False):
        now = time.time()
        for p in (m["a"], m["b"]):
            p.meet = None
            p.face_dir = 0
            p.meet_cooldown = now + random.uniform(60, 150)
            p.mode, p.mode_until = "idle", now + random.uniform(1, 3)
        if m in self.meetings:
            self.meetings.remove(m)

    def give_topic(self, topic, notify=None):
        """Two characters look a topic up online (Wikipedia, or the AI when a key is set) and discuss it."""
        topic = topic.strip(" ؟?!.")
        if len(self.pets) < 2:
            self.toast(T("need_two"), BAD)
            return False
        sl = speech(self.store)
        names = list(self.pets)
        box = {}

        def work():
            try:
                box["s"] = topic_script(self.store, topic, sl, names[0], names[1])
            except Exception:
                log_error()
                box["s"] = None

        def wait():
            if "s" not in box:
                self.root.after(300, wait)
                return
            script = box["s"]
            if not script:
                self.toast(T("topic_none"), BAD)
                if notify:
                    notify(False)
                return
            for m in list(self.meetings):
                self.end_meet(m, quiet=True)
            self.pending_topic = script
            self.topic_flag = True
            pets = list(self.pets.values())
            for p in pets:
                p.meet_cooldown = 0
            a, b = pets[0], pets[1]
            self.start_meet(a, b)
            if notify:
                notify(True)
        threading.Thread(target=work, daemon=True).start()
        self.root.after(300, wait)
        self.toast(T("topic_search"))
        return True

    def force_meet(self, first=None):
        pets = [p for p in self.pets.values() if p.meet is None]
        if first is not None and first in pets:
            others = [p for p in pets if p is not first]
            if not others:
                self.toast(T("need_two"), BAD)
                return
            self.start_meet(first, min(others, key=lambda o: abs(o.x - first.x)))
            return
        if len(pets) < 2:
            self.toast(T("need_two"), BAD)
            return
        a, b = random.sample(pets, 2)
        self.start_meet(a, b)

    # ----- layout -----
    def build_ui(self):
        if self.shell is not None:
            self.shell.destroy()
        self.speech_segs = []
        self.num_vars = {}
        self.root.configure(bg=BG)
        self.shell = tk.Frame(self.root, bg=BG)
        self.shell.pack(fill="both", expand=True)

        self.nav, self.pages = {}, {}
        pages = (("home", "⌂", "nav_home", "sub_home"), ("chars", "☺", "nav_chars", "sub_chars"),
                 ("moods", "◐", "nav_moods", "sub_moods"), ("chat", "✉", "nav_chat", "sub_chat"),
                 ("rem", "⏰", "nav_rem", "sub_rem"), ("day", "☀", "nav_day", "sub_day"),
                 ("cal", "📅", "nav_cal", "sub_cal"),
                 ("addons", "✚", "nav_addons", "sub_addons"),
                 ("games", "🎮", "nav_games", "sub_games"),
                 ("look", "✦", "nav_look", "sub_look"), ("settings", "⚙", "nav_settings", "sub_settings"))
        self.page_icons = {k: i for k, i, _t, _s in pages}
        self.nav_pages = pages
        self.side = tk.Frame(self.shell, bg=SIDEBAR, width=SIDE_OPEN if not self.compact else SIDE_RAIL)
        self.side.pack(side=self.S, fill="y")
        self.side.pack_propagate(False)
        self.build_sidebar()

        main = ttk.Frame(self.shell, padding=(22, 12, 22, 16))
        main.pack(side=self.S, fill="both", expand=True)
        head = ttk.Frame(main)
        head.pack(fill="x")
        self.page_badge = tk.Canvas(head, width=38, height=38, bg=BG, highlightthickness=0)
        self.page_badge.pack(side=self.S, padx=(10, 0) if self.rtl else (0, 10))
        self.page_title = ttk.Label(head, text="", style="Title.TLabel")
        self.page_title.pack(side=self.S)
        tools = tk.Frame(head, bg=BG)
        tools.pack(side=self.O)
        htext = ("?  " + T("help")) if not self.rtl else (T("help") + "  ?")
        if UI_STYLE in ("clay", "glass"):
            helpb = Pill(tools, htext, CARD, TEXT, SMALL_FONT, command=self.show_guide, height=30)
        else:
            helpb = tk.Label(tools, text=htext, bg=BTN, fg=TEXT, padx=12, pady=4, cursor="hand2", font=SMALL_FONT)
            helpb.bind("<Button-1>", lambda e: self.show_guide())
            helpb.bind("<Enter>", lambda e: helpb.config(bg=BTN_H))
            helpb.bind("<Leave>", lambda e: helpb.config(bg=BTN))
        theme_seg = Segmented(tools, [("light", "☀ " + T("light")), ("dark", "☾ " + T("dark"))], THEME,
                              self.set_theme, small=True)
        lang_seg = Segmented(tools, [("ar", "عربي"), ("en", "English")], LANG, self.set_language, small=True)
        for w in (helpb, theme_seg, lang_seg):
            w.pack(side=self.O, padx=(8, 0) if self.rtl else (0, 8))
        if UI_STYLE in ("clay", "glass"):
            self.toast_lbl = Pill(head, "", BG, GOOD, ("Segoe UI Semibold", 10), height=30)
        else:
            self.toast_lbl = tk.Label(head, text="", bg=BG, fg=GOOD, font=("Segoe UI Semibold", 10), padx=12, pady=4)
        self.toast_lbl.pack(side=self.O, padx=12)
        sub_row = tk.Frame(main, bg=BG)
        sub_row.pack(fill="x", pady=(2, 12))
        self.build_talk_bar(sub_row).pack(side=self.O)
        self.page_sub = ttk.Label(sub_row, text="", style="PageMuted.TLabel", anchor=self.E)
        self.page_sub.pack(side=self.S, fill="x", expand=True)
        holder = ttk.Frame(main)
        holder.pack(fill="both", expand=True)
        self.page_info = {k: (t, s_) for k, _i, t, s_ in pages}
        for key, builder in (("home", self.build_home_page), ("chars", self.build_char_page),
                             ("moods", self.build_mood_page), ("chat", self.build_chat_page),
                             ("rem", self.build_rem_page), ("day", self.build_day_page), ("cal", self.build_cal_page),
                             ("addons", self.build_addons_page),
                             ("games", self.build_games_page),
                             ("look", self.build_look_page), ("settings", self.build_settings_page)):
            frame = ttk.Frame(holder)
            builder(frame)
            self.pages[key] = frame
        self.show_page(self.page if self.page in self.pages else "home")
        self.refresh_chars()
        self.refresh_moods()
        self.update_status()

    def build_talk_bar(self, parent):
        """A chat box on every studio page: talk to your character from anywhere in the app."""
        bar = tk.Frame(parent, bg=BG)
        cv = tk.Canvas(bar, width=360, height=38, bg=BG, highlightthickness=0)
        cv.pack()
        rtl = self.rtl

        def paint(focus=False):
            cv.delete("bg")
            w = int(cv.cget("width"))
            if UI_STYLE in ("clay", "glass"):
                round_rect(cv, 1, 4, w - 1, 37, 17, fill=deep(CARD), outline="", tags="bg")
            round_rect(cv, 1, 1, w - 1, 34, 17, fill=CARD, outline=ACCENT if focus else BORDER,
                       width=2 if focus else 1, tags="bg")
            sx = w - 22 if rtl else 22
            cv.create_text(sx, 17, text="💬", font=(EMOJI_FONT, 11), tags="bg")
            bx = 20 if rtl else w - 20
            cv.create_oval(bx - 13, 4, bx + 13, 30, fill=ACCENT, outline="", tags=("bg", "send"))
            cv.create_text(bx, 17, text="◀" if rtl else "➤", fill=ON_ACCENT, font=(SYMBOL_FONT, 10),
                           tags=("bg", "send"))
            cv.tag_lower("bg")
        ent = tk.Entry(cv, relief="flat", bd=0, bg=CARD, fg=TEXT, insertbackground=TEXT, font=UI_FONT,
                       justify="right" if rtl else "left", highlightthickness=0)
        cv.create_window(180, 17, window=ent, width=270, height=26)
        hint = tk.Label(cv, text=T("talk_ph"), bg=CARD, fg=MUTED, font=SMALL_FONT)
        cv.create_window(180 + (125 if rtl else -125), 17, window=hint, anchor="e" if rtl else "w", tags="hint")
        paint()

        def typed(_=None):
            cv.itemconfigure("hint", state="hidden" if ent.get() else "normal")

        def reply_popup(text):
            try:
                old = getattr(self, "_talk_pop", None)
                if old is not None:
                    old.destroy()
            except tk.TclError:
                pass
            pop = tk.Toplevel(self.root)
            self._talk_pop = pop
            borderless(pop)
            pop.attributes("-topmost", True)
            pop.config(bg=ACCENT)
            inner = tk.Frame(pop, bg=CARD, padx=12, pady=8)
            inner.pack(padx=2, pady=2)
            name = self.selected_char if self.selected_char in self.pets else (next(iter(self.pets), "") or "")
            tk.Label(inner, text=name, bg=CARD, fg=ACCENT, font=("Segoe UI Semibold", 9),
                     anchor="e" if rtl else "w").pack(fill="x")
            tk.Label(inner, text=rlm(text) if rtl else text, bg=CARD, fg=TEXT, font=UI_FONT, wraplength=330,
                     justify="right" if rtl else "left", anchor="e" if rtl else "w").pack(fill="x")
            pop.update_idletasks()
            x = cv.winfo_rootx() + cv.winfo_width() - pop.winfo_width() if rtl else cv.winfo_rootx()
            pop.geometry(f"+{x}+{cv.winfo_rooty() + 42}")
            pop.bind("<Button-1>", lambda e: pop.destroy())
            pop.after(int(max(7, min(20, len(text) / 8)) * 1000), lambda: pop.winfo_exists() and pop.destroy())

        def send(_=None):
            text = ent.get().strip()
            if not text:
                return
            ent.delete(0, "end")
            typed()
            self.talk_to_pet(text, on_reply=reply_popup)
        ent.bind("<KeyRelease>", typed)
        ent.bind("<Return>", send)
        ent.bind("<FocusIn>", lambda e: paint(True))
        ent.bind("<FocusOut>", lambda e: paint(False))
        hint.bind("<Button-1>", lambda e: ent.focus_set())
        cv.tag_bind("send", "<Button-1>", send)
        cv.tag_bind("send", "<Enter>", lambda e: cv.config(cursor="hand2"))
        cv.tag_bind("send", "<Leave>", lambda e: cv.config(cursor=""))
        self.talk_entry = ent
        return bar

    # ----- sidebar -----
    def build_sidebar(self):
        """Slim rail of icons (closed) or icons + page names (open). Click the top button to switch."""
        side = self.side
        for w in side.winfo_children():
            w.destroy()
        opened = not self.compact
        self.mascot = tk.Canvas(side, width=200, height=84, bg=SIDEBAR, highlightthickness=0)   # drawn, not shown
        self.nav = {}
        head = tk.Canvas(side, height=52, width=SIDE_OPEN - 20 if opened else 52, bg=SIDEBAR, highlightthickness=0,
                         cursor="hand2")
        head.pack(pady=(16, 10), padx=10, anchor=self.E if opened else "center")
        if opened:
            hw = SIDE_OPEN - 20
            px = hw - 12 if self.rtl else 12
            head.create_text(px, 26, text=APP_NAME, anchor="e" if self.rtl else "w",
                             font=("Segoe UI Semibold", 15), fill=SIDEBAR_TITLE)
            draw_icon(head, "right" if self.rtl else "left", 16 if self.rtl else hw - 16, 26, 8, MUTED)
            Tooltip(head, T("side_close"))
        else:
            clay_shape(head, 2, 2, 50, 52, 16, ACCENT_SOFT, 4) if UI_STYLE in ("clay", "glass") else \
                round_rect(head, 2, 2, 50, 50, 14, fill=ACCENT_SOFT, outline="")
            draw_icon(head, "menu", 26, 25, 11, ACCENT)
            Tooltip(head, T("side_open"))
        head.bind("<Button-1>", lambda e: self.toggle_sidebar())

        if opened:
            holder = tk.Frame(side, bg=SIDEBAR)
            holder.pack(fill="x", padx=10)
        else:
            box = ClayBox(side, RAIL, radius=24, depth=0, pad=(4, 10)) if UI_STYLE in ("clay", "glass") else None
            if box is None:
                box = tk.Frame(side, bg=RAIL)
                holder = box
            else:
                holder = box.body
            box.pack(padx=12, pady=(4, 0))
        for key, _icon, tkey, _s in self.nav_pages:
            if key == "settings":
                continue
            self.nav[key] = self.nav_item(holder, key, tkey, opened)

        bottom = tk.Frame(side, bg=SIDEBAR)
        bottom.pack(side="bottom", fill="x", padx=10, pady=14)
        self.nav["settings"] = self.nav_item(bottom, "settings", "nav_settings", opened, bg=SIDEBAR)
        self.nav["settings"].pack_configure(pady=(8, 0))
        srow = tk.Frame(bottom, bg=SIDEBAR)
        srow.pack(fill="x", pady=(0, 6))
        self.status_dot = tk.Canvas(srow, width=14, height=14, bg=SIDEBAR, highlightthickness=0)
        self.status_dot.create_oval(3, 3, 12, 12, fill=GOOD, outline="", tags="dot")
        self.status_lbl = tk.Label(srow, text="", bg=SIDEBAR, fg=SIDEBAR_TITLE, font=SMALL_FONT)
        if opened:
            self.status_dot.pack(side=self.S, padx=(0, 4) if self.rtl else (4, 0))
            self.status_lbl.pack(side=self.S, padx=4)
        else:
            inner = tk.Frame(srow, bg=SIDEBAR)
            inner.pack()
            self.status_dot.pack(in_=inner, side="left")
            self.status_lbl.pack(in_=inner, side="left")
        self.toggle_btn = tk.Canvas(bottom, height=46, width=(SIDE_OPEN - 20) if opened else 52, bg=SIDEBAR,
                                    highlightthickness=0, cursor="hand2")
        self.toggle_btn.pack(anchor="center")
        self.toggle_btn.bind("<Button-1>", lambda e: self.toggle_pets())
        if not opened:
            Tooltip(self.toggle_btn, T("btn_start_all") + " / " + T("btn_stop_all"))
        self.side.pack_propagate(False)
        for k in self.nav:
            self.nav_paint(k)
        self.update_status()

    def nav_item(self, parent, key, tkey, opened, bg=None):
        bg = bg or (SIDEBAR if opened else (RAIL if UI_STYLE in ("clay", "glass") else RAIL))
        w = SIDE_OPEN - 20 if opened else 48
        cv = tk.Canvas(parent, width=w, height=44 if opened else 48, bg=bg, highlightthickness=0, cursor="hand2")
        cv.pack(pady=2, anchor="center")
        cv.key, cv.tkey, cv.opened, cv.base = key, tkey, opened, bg
        cv.bind("<Button-1>", lambda e, k=key: self.show_page(k))
        cv.bind("<Enter>", lambda e, k=key: self.nav_paint(k, hover=True))
        cv.bind("<Leave>", lambda e, k=key: self.nav_paint(k))
        if not opened:
            Tooltip(cv, T(tkey))
        return cv

    def nav_paint(self, key, hover=False):
        cv = self.nav.get(key)
        if cv is None:
            return
        try:
            cv.delete("all")
        except tk.TclError:
            return
        active = key == self.page
        w, h = int(cv.cget("width")), int(cv.cget("height"))
        col = ACCENT if active else (TEXT if hover else SIDEBAR_TXT)
        if cv.opened:
            if active or hover:
                round_rect(cv, 2, 3, w - 2, h - 3, 12, fill=SIDEBAR_ACT, outline="")
            if active:
                bx = w - 6 if self.rtl else 2
                round_rect(cv, bx, 7, bx + 4, h - 7, 2, fill=ACCENT, outline="")
            ix = w - 26 if self.rtl else 26
            draw_icon(cv, key, ix, h / 2, 9, col, 2, bg=SIDEBAR_ACT if (active or hover) else cv.base)
            cv.create_text(ix - 22 if self.rtl else ix + 22, h / 2, text=T(cv.tkey), anchor="e" if self.rtl else "w",
                           font=("Segoe UI Semibold", 11) if active else (UI_FONT, 11),
                           fill=SIDEBAR_TITLE if active else SIDEBAR_TXT)
        else:
            if active or hover:
                fill = CARD if active else _hexmix(cv.base, CARD, 0.5)
                if UI_STYLE in ("clay", "glass") and active:
                    clay_shape(cv, 3, 3, w - 3, h - 1, 14, fill, 3)
                else:
                    round_rect(cv, 3, 3, w - 3, h - 3, 14, fill=fill, outline="")
            draw_icon(cv, key, w / 2, h / 2 - (1 if active else 0), 11, col, 2,
                      bg=CARD if active else cv.base)

    def paint_power(self):
        cv = getattr(self, "toggle_btn", None)
        if cv is None:
            return
        try:
            cv.delete("all")
        except tk.TclError:
            return
        n = len(self.pets)
        w, h = int(cv.cget("width")), int(cv.cget("height"))
        fill = SIDEBAR_ACT if n else ACCENT
        ink = TEXT if n else ON_ACCENT
        if UI_STYLE in ("clay", "glass"):
            clay_shape(cv, 2, 2, w - 2, h - 2, 16, fill, 4)
        else:
            round_rect(cv, 2, 2, w - 2, h - 6, 12, fill=fill, outline="")
        cy = (h - 4) / 2
        if w > 80:
            label = T("btn_stop_all") if n else T("btn_start_all")
            ix = w - 22 if self.rtl else 22
            draw_icon(cv, "stop" if n else "play", ix, cy, 8, ink)
            cv.create_text(w / 2, cy, text=label, fill=ink, font=("Segoe UI Semibold", 10))
        else:
            draw_icon(cv, "stop" if n else "play", w / 2, cy, 9, ink)

    def toggle_sidebar(self):
        """Opens / closes the sidebar with a short slide."""
        opening = self.compact
        self.store["sidebar"] = "full" if opening else "compact"
        self.save(quiet=True)
        self.side.config(width=SIDE_OPEN if opening else SIDE_RAIL)
        self.build_sidebar()

    def show_page(self, key):
        if self.page == "chat" and key != "chat":
            self.commit_qa(quiet=True)
        self.page = key
        for k, f in self.pages.items():
            f.pack_forget()
        self.pages[key].pack(fill="both", expand=True)
        for k in self.nav:
            self.nav_paint(k)
        title, sub = self.page_info[key]
        self.page_title.config(text=T(title))
        self.page_sub.config(text=T(sub))
        col = pal(PAGE_TINT.get(key, "mauve")) if key != "look" else ACCENT
        b = self.page_badge
        b.delete("all")
        b.create_oval(2, 2, 36, 36, fill=_hexmix(BG, col, 0.25), outline="")
        b.create_oval(7, 7, 31, 31, fill=col, outline="")
        b.create_text(19, 19, text=self.page_icons.get(key, "•"), fill=ink_on(col), font=(SYMBOL_FONT, 11, "bold"))
        if key == "addons":
            self.update_addons_status()
        if key == "rem":
            self.root.after(60, self.update_stats)
        if key == "games":
            self.refresh_games()
        if key == "day":
            self.refresh_day()
        if key == "cal":
            self.cal_refresh()

    @property
    def compact(self):
        return self.store.get("sidebar") == "compact"

    def set_theme(self, name):
        if name == THEME:
            return
        self.store["theme"] = name
        self.relook()

    def relook(self):
        """Re-applies the colours / layout after a change on the Appearance page."""
        self.commit_qa(quiet=True)
        apply_store_look(self.store)
        self.apply_alpha()
        self.apply_ui_scale()
        self.save(quiet=True)
        self.setup_style()
        self.build_ui()
        for p in self.pets.values():
            p.close_chat()
            p.build_menu()

    def apply_ui_scale(self):
        if not hasattr(self, "base_scaling"):
            try:
                self.base_scaling = float(self.root.tk.call("tk", "scaling"))
            except (tk.TclError, ValueError):
                self.base_scaling = 1.333
        f = {"small": 0.9, "normal": 1.0, "large": 1.1}.get(self.store.get("ui_scale"), 1.0)
        try:
            self.root.tk.call("tk", "scaling", self.base_scaling * f)
        except tk.TclError:
            pass

    def set_flavor(self, flavor):
        if flavor == "latte":
            self.store["theme"] = "light"
        else:
            self.store["theme"] = "dark"
            self.store["dark_flavor"] = flavor
        self.relook()
        self.toast(T("look_saved"))

    def set_alpha(self, v):
        self.store["glass_alpha"] = v
        self.apply_alpha()
        self.save(quiet=True)

    def apply_alpha(self):
        """The Glass look makes the whole studio window a little see-through."""
        a = float(self.store.get("glass_alpha", "0.95")) if self.store.get("ui_style") == "glass" else 1.0
        try:
            self.root.attributes("-alpha", a)
        except tk.TclError:
            pass

    def set_art(self, v):
        self.store["art"] = v
        ART["hd"] = v == "hd"
        self.sprites.d.clear()
        self.save(quiet=True)
        for p in self.pets.values():
            p._last_sig = None
        self.toast(T("look_saved"))

    def try_night(self):
        """Shows the night lantern for a few seconds so you can compare the options."""
        self.demo["night"] = time.time() + 8
        for p in self.pets.values():
            p._last_sig = None
            p.lamp_x = None

    def set_look(self, key, value, rebuild=True):
        self.store[key] = value
        if rebuild:
            self.relook()
            self.toast(T("look_saved"))
        else:
            self.save(quiet=True)
            self.look_t0 = time.time()
            self.paint_bubble_tiles()

    def build_look_page(self, f):
        self.look_t0 = time.time()
        sf = ScrollFrame(f, bg=BG)
        sf.pack(fill="both", expand=True)
        f = sf.inner
        left, right = ttk.Frame(f), ttk.Frame(f)
        right.pack(side=self.O, fill="both", padx=(0, 14) if not self.rtl else (14, 0))
        left.pack(side=self.S, fill="both", expand=True)

        th, body = self.card(left, T("look_theme"), T("look_theme_hint"), wrap=460)
        th.pack(fill="x")
        grid = tk.Frame(body, bg=CARD)
        grid.pack(anchor=self.E)
        for i, fl in enumerate(("latte", "navy", "frappe", "macchiato", "mocha")):
            cell = tk.Frame(grid, bg=CARD)
            col = (1 - i % 2) if self.rtl else i % 2
            cell.grid(row=i // 2, column=col, padx=6, pady=4)
            cv = tk.Canvas(cell, width=224, height=100, bg=CARD, highlightthickness=0, cursor="hand2")
            cv.pack()
            self.draw_theme_card(cv, fl, fl == FLAVOR)
            cv.bind("<Button-1>", lambda e, fl=fl: self.set_flavor(fl))
            kind = T("light_word") if fl == "latte" else T("dark_word")
            fname = "كحلي ليلي" if (fl == "navy" and self.rtl) else FLAVOR_NAMES[fl]
            tk.Label(cell, text=f"{fname}  ·  {kind}", bg=CARD, fg=ACCENT if fl == FLAVOR else MUTED,
                     font=("Segoe UI Semibold", 9)).pack(pady=(2, 0))

        row = ttk.Frame(left)
        row.pack(fill="both", expand=True, pady=(12, 0))
        ac, body = self.card(row, T("look_accent"), T("look_accent_hint"), wrap=250)
        ac.pack(side=self.S, fill="both", expand=True)
        sw = tk.Canvas(body, width=4 * 52, height=2 * 52 + 4, bg=CARD, highlightthickness=0, cursor="hand2")
        sw.pack(anchor=self.E, pady=(6, 0))
        for i, a in enumerate(LOOK_CHOICES["accent"]):
            col = 3 - i % 4 if self.rtl else i % 4
            x, y = col * 52 + 26, (i // 4) * 52 + 26
            c = PAL[a]
            if a == LOOK["accent"]:
                sw.create_oval(x - 22, y - 22, x + 22, y + 22, outline=c, width=3)
            sw.create_oval(x - 16, y - 16, x + 16, y + 16, fill=c, outline="", tags=(a,))
            if a == LOOK["accent"]:
                sw.create_text(x, y, text="✓", fill=ink_on(c), font=(SYMBOL_FONT, 12, "bold"), tags=(a,))
            sw.tag_bind(a, "<Button-1>", lambda e, a=a: self.set_look("accent", a))
            Tooltip_canvas(sw, a, T("acc_" + a))
        ttk.Label(body, text=T("art_style"), style="CardBold.TLabel").pack(anchor=self.E, pady=(10, 2))
        Segmented(body, [("hd", T("art_hd")), ("pixel", T("art_pixel"))], self.store.get("art", "hd"),
                  self.set_art, small=True).pack(anchor=self.E)
        ttk.Label(body, text=T("lantern"), style="CardBold.TLabel").pack(anchor=self.E, pady=(10, 2))
        Segmented(body, [("hold", T("lan_hold")), ("stand", T("lan_stand")), ("off", T("lan_off"))],
                  self.store.get("lantern", "hold"), lambda v: (self.set_setting("lantern", v), self.try_night()),
                  small=True).pack(anchor=self.E)
        lay, body = self.card(row, T("look_layout"))
        lay.pack(side=self.S, fill="both", expand=True, padx=(0, 12) if self.rtl else (12, 0))
        for key, label, opts in (("ui_style", "ui_style", ("clay", "glass", "flat")),
                                 ("ui_scale", "ui_size", ("small", "normal", "large")),
                                 ("sidebar", "sidebar_mode", ("full", "compact"))):
            ttk.Label(body, text=T(label), style="CardBold.TLabel").pack(anchor=self.E, pady=(4, 2))
            names = {"small": "sz_small", "normal": "sz_normal", "large": "sz_large", "full": "sb_open",
                     "compact": "sb_closed", "clay": "st_clay", "flat": "st_flat", "glass": "st_glass"}
            Segmented(body, [(o, T(names[o])) for o in opts], self.store.get(key),
                      lambda v, k=key: self.set_look(k, v), small=True).pack(anchor=self.E, pady=(0, 6))
        self.switch_row(body, T("home_banner"), self.store.get("home_banner", True),
                        lambda v: self.set_look("home_banner", v))
        if self.store.get("ui_style") == "glass":
            ttk.Label(body, text=T("glass_alpha"), style="CardBold.TLabel").pack(anchor=self.E, pady=(8, 2))
            Segmented(body, [("1.0", "100%"), ("0.95", "95%"), ("0.9", "90%"), ("0.85", "85%")],
                      str(self.store.get("glass_alpha", "0.95")), lambda v: self.set_alpha(v), small=True).pack(
                anchor=self.E)


        bb, body = self.card(right, T("look_bubble"), T("look_bubble_hint"), wrap=420)
        bb.pack(fill="both", expand=True)
        tiles = tk.Frame(body, bg=CARD)
        tiles.pack(anchor=self.E)
        self.bubble_tiles = {}
        for i, st in enumerate(LOOK_CHOICES["bubble_style"]):
            cell = tk.Frame(tiles, bg=CARD)
            cell.grid(row=i // 2, column=(1 - i % 2) if self.rtl else i % 2, padx=5, pady=4)
            cv = tk.Canvas(cell, width=204, height=100, bg=TILE, highlightthickness=2, cursor="hand2")
            cv.pack()
            lbl = None
            cv.bind("<Button-1>", lambda e, st=st: self.set_look("bubble_style", st, rebuild=False))
            self.bubble_tiles[st] = (cv, lbl)
        ttk.Label(body, text=T("bubble_size"), style="CardBold.TLabel").pack(anchor=self.E, pady=(8, 2))
        Segmented(body, [(o, T("sz_" + o)) for o in ("small", "normal", "large")], self.store.get("bubble_size"),
                  lambda v: self.set_look("bubble_size", v, rebuild=False), small=True).pack(anchor=self.E)
        for key in ("bubble_type", "bubble_name", "bubble_timer"):
            self.switch_row(body, T(key), self.store.get(key, True),
                            lambda v, k=key: self.set_look(k, v, rebuild=False))
        ttk.Button(body, text=T("try_bubble"), style="Accent.TButton", command=self.try_bubble).pack(
            anchor=self.E, pady=(8, 0))
        self.paint_bubble_tiles()

    def draw_theme_card(self, cv, flavor, selected):
        """A tiny picture of the studio in one theme (sidebar, cards, a button and a speech bubble)."""
        name = "light" if flavor == "latte" else "dark"
        k = look_colors(name, flavor, LOOK["accent"])
        w, h = int(cv.cget("width")), int(cv.cget("height"))
        cv.delete("all")
        round_rect(cv, 3, 3, w - 3, h - 3, 12, fill=k["BG"], outline=ACCENT if selected else BORDER,
                   width=3 if selected else 1)
        sx1, sx2 = (w - 64, w - 6) if self.rtl else (6, 64)
        cv.create_rectangle(sx1, 6, sx2, h - 6, fill=k["SIDEBAR"], outline="")
        for j in range(4):
            y = 22 + j * 17
            if j == 1:
                cv.create_rectangle(sx1 + 4, y - 6, sx2 - 4, y + 6, fill=k["SIDEBAR_ACT"], outline="")
                bx = sx2 - 7 if self.rtl else sx1 + 4
                cv.create_rectangle(bx, y - 6, bx + 3, y + 6, fill=k["ACCENT"], outline="")
            cv.create_line(sx1 + 12, y, sx2 - 12, y, fill=k["SIDEBAR_TXT"], width=3, capstyle="round")
        mx1, mx2 = (12, w - 72) if self.rtl else (72, w - 12)
        cv.create_line(mx2 - 70 if self.rtl else mx1, 16, mx2 if self.rtl else mx1 + 70, 16, fill=k["TEXT"], width=5,
                       capstyle="round")
        mid = (mx1 + mx2) / 2
        for x1, x2 in ((mx1, mid - 4), (mid + 4, mx2)):
            round_rect(cv, x1, 28, x2, h - 12, 6, fill=k["CARD"], outline=k["BORDER"])
            cv.create_line(x1 + 8, 40, x2 - 20, 40, fill=k["MUTED"], width=3, capstyle="round")
            cv.create_line(x1 + 8, 50, x2 - 34, 50, fill=k["MUTED"], width=3, capstyle="round")
        bx1 = mx1 + 8
        round_rect(cv, bx1, 64, bx1 + 50, 80, 7, fill=k["ACCENT"], outline="")
        cv.create_oval(mid + 14, 62, mid + 30, 78, fill=k["PAL"]["green"], outline="")
        cv.create_oval(mid + 36, 62, mid + 52, 78, fill=k["PAL"]["peach"], outline="")
        round_rect(cv, mx2 - 46, 58, mx2 - 8, 76, 7, fill=k["BUBBLE"], outline=k["ACCENT"], width=2)
        if selected:
            cx_ = sx1 + 14 if self.rtl else w - 18
            cv.create_oval(cx_ - 9, 6, cx_ + 9, 24, fill=ACCENT, outline="")
            cv.create_text(cx_, 15, text="✓", fill=ON_ACCENT, font=(SYMBOL_FONT, 9, "bold"))

    def paint_bubble_tiles(self):
        tiles = getattr(self, "bubble_tiles", None)
        if not tiles:
            return
        st = self.store
        age = (time.time() - getattr(self, "look_t0", 0)) % 5.0
        text = T("bubble_sample")
        name = self.selected_char if st.get("bubble_name", True) else ""
        ncol = st["characters"].get(self.selected_char, {}).get("top", ACCENT)
        reveal = None
        if st.get("bubble_type", True):
            n = int(age * 42) + 1
            reveal = None if n >= len(text) else n
        pop = 1 - (1 - min(1.0, age / 0.18)) ** 3
        progress = (1 - age / 5.0) if st.get("bubble_timer", True) else None
        for style, (cv, lbl) in tiles.items():
            try:
                if not cv.winfo_exists():
                    return
            except tk.TclError:
                return
            on = style == st.get("bubble_style")
            cv.config(highlightbackground=ACCENT if on else BORDER, highlightcolor=ACCENT if on else BORDER)
            cv.delete("all")
            draw_bubble(cv, 150 if self.rtl else 54, 96, text, None, "say", style, st.get("bubble_size", "normal"),
                        name, ncol, reveal, pop, progress, max_w=150, canvas_w=204)
            lx = 8 if self.rtl else 196
            cv.create_text(lx, 92, text=("✓ " if on else "") + T("bs_" + style), anchor="sw" if self.rtl else "se",
                           font=("Segoe UI Semibold", 9), fill=ACCENT if on else MUTED)

    def try_bubble(self):
        if not self.pets:
            self.toast(T("no_pets"), BAD)
            return
        p = self.pets.get(self.selected_char) or next(iter(self.pets.values()), None)
        if p is None:
            return
        p.wave_until = time.time() + 1.5
        p.ask_choices(T("preview_q"), [T("pc_yes"), T("pc_no")],
                      lambda i: p.say(T("pc_yes_say") if i == 0 else T("pc_no_say"), 4, "good" if i == 0 else "info"),
                      seconds=40)

    # ----- greeting banner (Home) -----
    def build_banner(self, f):
        bg = ACCENT_SOFT
        if UI_STYLE in ("clay", "glass"):
            outer = ClayBox(f, bg, radius=22, depth=6, pad=(8, 4))
            outer.pack(fill="x", pady=(0, 12))
            ban = outer.body
        else:
            ban = tk.Frame(f, bg=bg, highlightthickness=1, highlightbackground=_hexmix(BG, ACCENT, 0.35))
            ban.pack(fill="x", pady=(0, 12))
        self.ban_icon = tk.Canvas(ban, width=52, height=52, bg=bg, highlightthickness=0)
        self.ban_icon.pack(side=self.S, padx=14, pady=10)
        box = tk.Frame(ban, bg=bg)
        box.pack(side=self.S, fill="x", expand=True)
        self.ban_title = tk.Label(box, text="", bg=bg, fg=TEXT, font=("Segoe UI Semibold", 15), anchor=self.E)
        self.ban_title.pack(fill="x")
        self.ban_sub = tk.Label(box, text="", bg=bg, fg=MUTED, font=UI_FONT, anchor=self.E)
        self.ban_sub.pack(fill="x")
        chips = tk.Frame(ban, bg=bg)
        chips.pack(side=self.O, padx=14)
        self.ban_chips = []
        for tint in ("sky", "teal", "green", "pink"):
            if UI_STYLE in ("clay", "glass"):
                lab_ = Pill(chips, "", _hexmix(CARD, pal(tint), 0.3), TEXT, SMALL_FONT, height=28)
            else:
                lab_ = tk.Label(chips, text="", bg=_hexmix(CARD, pal(tint), 0.22), fg=TEXT, font=SMALL_FONT, padx=10,
                                pady=4)
            lab_.pack(side=self.O, padx=3)
            self.ban_chips.append(lab_)
        self.update_banner()

    def update_banner(self):
        if not getattr(self, "ban_title", None):
            return
        try:
            if not self.ban_title.winfo_exists():
                return
        except tk.TclError:
            return
        lt = time.localtime()
        h = lt.tm_hour
        key = ("greet_morning" if 5 <= h < 12 else "greet_noon" if h < 17 else
               "greet_evening" if h < 22 else "greet_night") if h >= 5 else "greet_night"
        user = str(self.store.get("user_name") or "").strip()
        if user:
            title = f"{T(key)} يا {user}" if self.rtl else f"{T(key)}, {user}"
        else:
            title = T(key)
        if self.rtl:
            date = f"{AR_DAYS[lt.tm_wday]} {lt.tm_mday} {AR_MONTHS[lt.tm_mon - 1]} {lt.tm_year}"
        else:
            date = time.strftime("%A %d %B %Y", lt)
        self.ban_title.config(text=title)
        self.ban_sub.config(text=date + "   ·   " + mood_title(self.mood, speech(self.store)))
        day = not sky_now()[4]
        c = self.ban_icon
        c.delete("all")
        col = PAL["yellow"] if day else PAL["lavender"]
        c.create_oval(4, 4, 48, 48, fill=_hexmix(ACCENT_SOFT, col, 0.35), outline="")
        c.create_oval(11, 11, 41, 41, fill=col, outline="")
        c.create_text(26, 26, text="☀" if day else "☾", fill=ink_on(col), font=(SYMBOL_FONT, 15, "bold"))
        left = sum(1 for t in self.store.get("todos", []) if not t.get("done"))
        vals = ["☁ " + self.weather_text(), "☪ " + self.prayer_text(),
                "✓ " + (T("banner_tasks", n=left) if left else T("banner_no_tasks")),
                "☺ " + T("banner_pets", n=len(self.pets))]
        for lab_, v in zip(self.ban_chips, vals):
            if isinstance(lab_, Pill):
                if lab_.text != v:
                    lab_.set_text(v)
            else:
                lab_.config(text=v)

    def set_language(self, lang):
        if lang == LANG:
            return
        self.commit_qa(quiet=True)
        set_lang(lang)
        self.store["lang"] = lang
        self.save(quiet=True)
        self.build_ui()
        for p in self.pets.values():
            p.build_menu()

    # ----- home page -----
    def build_home_page(self, f):
        self.ban_title = None
        banner = self.store.get("home_banner", True)
        if banner:
            self.build_banner(f)
        sc, body = self.card(f, T("scene"))
        sc.pack(fill="x")
        self.scene = tk.Canvas(body, height=185 if banner else 220, bg=BG,
                               highlightthickness=0)
        self.scene.pack(fill="x")

        row = ttk.Frame(f)
        row.pack(fill="both", expand=True, pady=(12, 0))
        qa, body = self.card(row, T("quick"))
        qa.config(width=410)
        qa.pack_propagate(False)
        qa.pack(side=self.O, fill="y", padx=(0, 12) if not self.rtl else (12, 0))
        grid = tk.Frame(body, bg=CARD)
        grid.pack()
        tiles = (("◎", T("m_focus_n", m=self.store.get("focus_min", 25)), self.start_focus, pal("mauve")),
                 ("■", T("q_stop_focus"), self.stop_focus, pal("overlay1")),
                 ("?", T("q_ask"), self.ask_now, pal("peach")),
                 ("☕", T("q_meet"), self.force_meet, pal("rosewater")),
                 ("♫", T("q_party"), lambda: self.all_do("dance", 8), pal("pink")),
                 ("☺", T("q_hello"), self.say_hi, pal("green")),
                 ("◉", T("q_game"), lambda: self.play_game("coffee"), pal("yellow")),
                 ("▔", T("q_perch"), self.perch_any, pal("blue")),
                 ("☾", T("q_nap"), lambda: self.all_do("sleep", 25), pal("lavender")),
                 ("#", T("q_xo"), self.open_xo, pal("sapphire")),
                 ("✸", T("q_bug"), lambda: self.play_game("bugs"), pal("red")),
                 ("✓", T("q_tasks"), lambda: self.show_page("addons"), pal("teal")))
        for i, (icon, text, cmd, col) in enumerate(tiles):
            c = (3 - i % 4) if self.rtl else i % 4
            Tile(grid, icon, text, cmd, col, width=84 if UI_STYLE in ("clay", "glass") else 88).grid(row=i // 4, column=c,
                                                                                         padx=3, pady=3)
        r1 = ttk.Frame(body, style="Card.TFrame")
        r1.pack(fill="x", pady=(12, 0))
        ttk.Label(r1, text=T("speak"), style="CardBold.TLabel").pack(side=self.S)
        self.speech_switch(r1, small=True).pack(side=self.O)
        r2 = ttk.Frame(body, style="Card.TFrame")
        r2.pack(fill="x", pady=(10, 0))
        ttk.Label(r2, text=T("force_mood"), style="CardBold.TLabel").pack(side=self.S)
        self.force_box = Choice(r2, [""], {"": T("auto")}, command=lambda v: self.set_manual(v or None), width=16)
        self.force_box.pack(side=self.O)

        nw, body = self.card(row, T("now"))
        nw.pack(side=self.S, fill="both", expand=True)
        top = ttk.Frame(body, style="Card.TFrame")
        top.pack(fill="x")
        self.now_icon = tk.Canvas(top, width=64, height=64, bg=CARD, highlightthickness=0)
        self.now_icon.pack(side=self.S)
        tx = ttk.Frame(top, style="Card.TFrame")
        tx.pack(side=self.S, padx=12, fill="x", expand=True)
        self.now_name = ttk.Label(tx, text="", style="Big.TLabel")
        self.now_name.pack(anchor=self.E)
        self.now_why = ttk.Label(tx, text="", style="Muted.TLabel", wraplength=420, justify=self.J)
        self.now_why.pack(anchor=self.E)
        stats = tk.Frame(body, bg=CARD)
        stats.pack(fill="x", pady=(14, 0))
        self.now_stats = {}
        for i, (key, icon, col) in enumerate((("win_title", "▣", pal("blue")), ("idle_for", "◷", pal("peach")),
                                              ("music", "♪", pal("pink")), ("on_desktop_count", "☺", pal("green")),
                                              ("st_weather", "☁", pal("sky")), ("st_prayer", "☪", pal("teal")))):
            t = StatTile(stats, icon, T(key), col, self.rtl)
            t.grid(row=i // 2, column=(1 - i % 2) if self.rtl else i % 2, sticky="nsew", padx=3, pady=3)
            self.now_stats[key] = t
        stats.columnconfigure(0, weight=1, uniform="s")
        stats.columnconfigure(1, weight=1, uniform="s")
        self.now_focus = ttk.Label(body, text="", style="Muted.TLabel")
        self.now_focus.pack(anchor=self.E, pady=(8, 0))

    def update_now(self):
        m = self.mood
        t = m["trigger"]["type"]
        self.now_icon.delete("all")
        self.now_icon.create_oval(3, 3, 61, 61, fill=trig_color(t), outline="")
        self.now_icon.create_text(32, 32, text=TRIG_ICON.get(t, "?"), fill=ON_ACCENT,
                                  font=(SYMBOL_FONT, 22, "bold"))
        self.now_name.config(text=mood_title(m, speech(self.store)))
        if self.phase == "focus":
            why = T("why_focus")
        elif self.manual:
            why = T("why_manual")
        elif t == "window":
            why = T("why_window", kw=matched_keyword(m["trigger"], self.ctx) or "")
        else:
            why = detect_text(m)
        self.now_why.config(text=why + "\n" + action_text(m))
        title = self.ctx.get("window") or T("none")
        self.now_stats["win_title"].set((title[:17] + "…") if len(title) > 18 else title)
        self.now_stats["idle_for"].set(T("sec", n=int(self.ctx.get("idle", 0))))
        if AudioUtilities is None:
            mus = T("music_na")
        else:
            mus = T("music_on") if self.music_on else T("music_off")
        self.now_stats["music"].set(mus)
        self.now_stats["on_desktop_count"].set(str(len(self.pets)))
        self.now_stats["st_weather"].set(self.weather_text())
        self.now_stats["st_prayer"].set(self.prayer_text())
        if self.tick % 20 == 0:
            self.update_banner()
        left = max(0, int((self.focus_end - time.time()) // 60) + 1) if self.focus_end else 0
        if self.phase == "focus":
            txt = T("focus_left", m=left) + "  ·  " + T("round_of", a=self.round, b=self.store.get("rounds", 4))
        elif self.phase == "break":
            txt = T("break_left", m=left)
        else:
            txt = ""
        if self.fs_hidden:
            txt = (txt + "  ·  " if txt else "") + T("hidden_fs")
        self.now_focus.config(text=txt)

    def sim_step(self, name, cfg, w):
        s = self.sims.setdefault(name, {"x": random.uniform(80, max(81, w - 80)), "dir": random.choice([-1, 1]),
                                        "mode": "idle", "until": time.time() + random.uniform(0, 2), "target": 0})
        now = time.time()
        base = "sit" if self.phase == "focus" else self.mood.get("pose", "walk")
        acts = cfg.get("actions", {})
        if base in ACTION_KEYS and base != "walk" and not acts.get(base, True):
            base = "walk"
        s["x"] = min(max(s["x"], 60), w - 60)
        if base in ("walk", "stand") and acts.get("walk", True):
            if s["mode"] == "walk":
                step = 2.4 * float(cfg.get("speed", 1.0) or 1.0)
                if abs(s["target"] - s["x"]) <= step:
                    s["mode"], s["until"] = "idle", now + random.uniform(1, 3)
                else:
                    s["dir"] = 1 if s["target"] > s["x"] else -1
                    s["x"] += step * s["dir"]
                    return "walk", s
            elif now >= s["until"]:
                s["mode"], s["target"] = "walk", random.uniform(60, w - 60)
            return "stand", s
        return (base if base != "walk" else "stand"), s

    def draw_home(self, t):
        c = self.scene
        w = max(int(c.winfo_width()), 300)
        h = max(int(c.winfo_height()), 200)
        ground = draw_desktop(c, w, h, t)
        shown = [(n, cfg) for n, cfg in self.store["characters"].items() if cfg.get("on_desktop")]
        if not shown:
            c.create_text(w / 2, h / 2, text=T("no_pets"), font=BOLD_FONT, fill="#ffffff" if THEME == "dark" else "#1f2433")
        face = face_of(self.mood)
        hp = bool(self.mood.get("headphones"))
        for name, cfg in shown:
            pose, s = self.sim_step(name, cfg, w)
            direction = s["dir"] if pose == "walk" else 0
            img = self.sprites.get(cfg, pose, frame_for(pose, t, float(cfg.get("speed", 1) or 1)), face, direction,
                                   False, False, 3, None, hp and pose not in ("sleep", "sit"))
            c.create_image(s["x"], ground, image=img, anchor="s")
            c.create_text(s["x"], ground - img.height() - 8, text=name, font=("Segoe UI Semibold", 9),
                          fill="#ffffff" if THEME == "dark" else "#1f2433")
            if hp and pose != "sleep":
                ph = (t * 0.7) % 1.0
                c.create_text(s["x"] + 34, ground - img.height() * 0.6 - ph * 30, text="♪",
                              font=(SYMBOL_FONT, 14, "bold"), fill="#e05d6f")
        chip = mood_title(self.mood, speech(self.store))
        if self.season:
            chip += "   ·   " + lab("season", self.season)
        if self.game:
            chip += "   ·   ☕ " + str(self.game["score"])
        tid = c.create_text(14 if not self.rtl else w - 14, 14, text=f"{TRIG_ICON.get(self.mood['trigger']['type'], '')}  "
                            f"{chip}", anchor="nw" if not self.rtl else "ne", font=("Segoe UI Semibold", 11),
                            fill="#ffffff")
        x1, y1, x2, y2 = c.bbox(tid)
        c.create_rectangle(x1 - 10, y1 - 5, x2 + 10, y2 + 5, fill="#1f2433", outline="")
        c.tag_raise(tid)

    # ----- character page -----
    def cur_cfg(self):
        chars = self.store["characters"]
        if not chars:                       # no characters at all: a stand-in that is never saved
            if getattr(self, "_ghost", None) is None:
                self._ghost = new_character("male")
            return self._ghost
        if self.selected_char not in chars:
            self.selected_char = next(iter(chars))
        return chars[self.selected_char]

    def build_char_page(self, page):
        top_ = tk.Frame(page, bg=BG)
        top_.pack(fill="x", pady=(0, 10))
        self.char_view = getattr(self, "char_view", "mine")
        self.char_view_seg = Segmented(top_, [("mine", "🙂  " + T("my_chars")), ("gallery", "🖼  " + T("gallery_tab"))],
                                       self.char_view, self.set_char_view)
        self.char_view_seg.pack(side=self.S)
        self.char_mine = ttk.Frame(page)
        self.char_gallery = ttk.Frame(page)
        self.gallery_built = False
        self.build_char_mine(self.char_mine)
        self.set_char_view(self.char_view, init=True)

    def set_char_view(self, key, init=False):
        self.char_view = key
        if not init:
            try:
                self.char_view_seg.value = key
                self.char_view_seg.paint()
            except (tk.TclError, AttributeError):
                pass
        self.char_mine.pack_forget()
        self.char_gallery.pack_forget()
        if key == "gallery":
            if not self.gallery_built:
                self.build_gallery(self.char_gallery)
                self.gallery_built = True
            self.char_gallery.pack(fill="both", expand=True)
        else:
            self.char_mine.pack(fill="both", expand=True)

    def build_char_mine(self, f):
        lst, body = self.card(f, T("chars"), T("unlimited"))
        lst.config(width=290)
        lst.pack_propagate(False)
        lst.pack(side=self.S, fill="y", padx=(12, 0) if self.rtl else (0, 12))
        self.char_cards = CardList(body, self.select_char, height=240)
        self.char_cards.pack(fill="both", expand=True)
        newb = ttk.Button(body, text=T("new"), style="Accent.TButton")
        newb.pack(fill="x", pady=(10, 4))
        menu = tk.Menu(newb, tearoff=0)
        menu.add_command(label=T("new_male"), command=lambda: self.new_char("male"))
        menu.add_command(label=T("new_female"), command=lambda: self.new_char("female"))
        menu.add_separator()
        menu.add_command(label=T("new_photo"), command=self.char_from_photo)
        menu.add_command(label=T("gallery"), command=self.show_gallery)
        newb.config(command=lambda: menu.tk_popup(newb.winfo_rootx(), newb.winfo_rooty() + newb.winfo_height()))
        grid = ttk.Frame(body, style="Card.TFrame")
        grid.pack(fill="x")
        for i, (text, cmd, tip) in enumerate(((T("dup"), self.dup_char, T("dup_tip")),
                                              (T("rename"), self.rename_char, None),
                                              (T("from_photo"), self.char_from_photo, T("photo_tip")),
                                              (T("export"), self.export_char, None),
                                              (T("import"), self.import_item, None),
                                              (T("delete"), self.delete_char, None))):
            b = ttk.Button(grid, text=text, command=cmd, style="Danger.TButton" if i == 5 else "TButton")
            b.grid(row=i // 2, column=(1 - i % 2) if self.rtl else i % 2, sticky="ew", padx=2, pady=2)
            if tip:
                Tooltip(b, tip)
        grid.columnconfigure(0, weight=1)
        grid.columnconfigure(1, weight=1)

        main = ttk.Frame(f)
        main.pack(side=self.S, fill="both", expand=True)
        pv, body = self.card(main, T("preview"))
        pv.pack(fill="x")
        self.preview = tk.Canvas(body, height=210, bg=BG, highlightthickness=0)
        self.preview.pack(fill="x")
        chips = ttk.Frame(body, style="Card.TFrame")
        chips.pack(pady=(8, 0))
        self.chip_btns = {}
        for key in ("auto", "walk", "stand", "wave", "sit", "chill", "dance", "jump", "chute", "sleep"):
            b = ttk.Button(chips, text=lab("pose_short", key), style="Chip.TButton", width=-5,
                           command=lambda k=key: self.set_preview_pose(k))
            b.pack(side=self.S, padx=1)
            self.chip_btns[key] = b
        self.set_preview_pose(self.preview_pose)

        dt, body = self.card(main)
        dt.pack(fill="both", expand=True, pady=(12, 0))
        self.tabs = Segmented(body, [("look", T("tab_look")), ("colors", T("tab_colors")),
                                     ("behavior", T("tab_behavior"))], self.detail_tab, self.set_detail_tab)
        self.tabs.pack(anchor=self.E, pady=(0, 10))
        self.detail_body = ttk.Frame(body, style="Card.TFrame")
        self.detail_body.pack(fill="both", expand=True)

    def set_detail_tab(self, key):
        self.detail_tab = key
        self.build_details()

    def build_details(self):
        fr = self.detail_body
        for w in fr.winfo_children():
            w.destroy()
        if not self.store["characters"]:            # empty state: no characters yet
            box = ttk.Frame(fr, style="Card.TFrame")
            box.pack(expand=True, pady=30)
            ttk.Label(box, text="🙂", style="CardTitle.TLabel", font=(EMOJI_FONT, 30)).pack()
            ttk.Label(box, text=T("no_chars_title"), style="CardTitle.TLabel").pack(pady=(6, 2))
            ttk.Label(box, text=T("no_chars_hint"), style="Muted.TLabel", wraplength=420, justify="center").pack()
            row = ttk.Frame(box, style="Card.TFrame")
            row.pack(pady=12)
            ttk.Button(row, text=T("new_male"), style="Accent.TButton",
                       command=lambda: self.new_char("male")).pack(side=self.S, padx=4)
            ttk.Button(row, text=T("new_female"), style="Accent.TButton",
                       command=lambda: self.new_char("female")).pack(side=self.S, padx=4)
            ttk.Button(row, text=T("new_photo"), command=self.char_from_photo).pack(side=self.S, padx=4)
            return
        cfg = self.cur_cfg()
        if self.detail_tab == "look":
            row = ttk.Frame(fr, style="Card.TFrame")
            row.pack(fill="x")
            g = ttk.Frame(row, style="Card.TFrame")
            g.pack(side=self.S, anchor="n")
            female = cfg.get("gender") == "female"
            ga = ttk.Frame(g, style="Card.TFrame")
            Segmented(ga, [(v, lab("gender", v)) for v in GENDERS], cfg.get("gender", "male"),
                      self.set_gender, small=True).pack(side=self.S)
            Segmented(ga, [(v, lab("age", v)) for v in AGES], cfg.get("age", "adult"),
                      lambda v: self.set_part("age", v), small=True).pack(side=self.S, padx=(8, 0) if not self.rtl else (0, 8))
            self.form_row(g, 0, T("gender") + " · " + T("age"), ga)
            hairs = [h for h in HAIR_STYLES if (h not in ("buzz", "spiky") if female else h not in HIJABS)]
            fields = [("hair_style", "hair", hairs)]
            if not female:
                fields.append(("facial_hair", "beard", FACIAL_HAIR))
            tops = TOP_STYLES if female else [t for t in TOP_STYLES if t not in ("dress", "abaya")]
            bottoms = BOTTOM_STYLES if female else [b for b in BOTTOM_STYLES if b not in ("skirt", "long_skirt")]
            fields += [("top_style", "top", tops), ("bottom_style", "bottom", bottoms),
                       ("accessory", "accessory", ACCESSORIES), ("neck", "neck", NECKS)]
            for r, (key, tkey, values) in enumerate(fields, start=1):
                box = Choice(g, values, labels(key), command=lambda v, k=key: self.set_part(k, v), width=20,
                             icons=icon_map(key, values))
                box.set_value(cfg.get(key, DEFAULT_PARTS[key]))
                self.form_row(g, r, T(tkey), box)

            g2 = ttk.Frame(row, style="Card.TFrame")
            g2.pack(side=self.S, anchor="n", padx=(28, 0) if not self.rtl else (0, 28), fill="x", expand=True)
            ttk.Label(g2, text=T("char_name_lbl"), style="CardBold.TLabel").pack(anchor=self.E)
            nr = ttk.Frame(g2, style="Card.TFrame")
            nr.pack(anchor=self.E, fill="x", pady=(2, 8))
            name_e = ttk.Entry(nr, width=22, justify=self.J)
            name_e.insert(0, self.selected_char)
            ttk.Button(nr, text=T("save_name"), command=lambda: self.rename_char(name_e.get())).pack(side=self.O)
            name_e.pack(side=self.O, fill="x", expand=True, padx=6)
            name_e.bind("<Return>", lambda e: self.rename_char(name_e.get()))
            ttk.Label(g2, text=T("intro_lbl"), style="CardBold.TLabel").pack(anchor=self.E)
            ir = ttk.Frame(g2, style="Card.TFrame")
            ir.pack(anchor=self.E, fill="x", pady=(2, 0))
            intro_e = ttk.Entry(ir, width=22, justify="right" if speech(self.store) == "ar" else "left")
            intro_e.insert(0, cfg.get("intro", ""))
            ttk.Button(ir, text=T("test_intro"), command=lambda: self.save_intro(intro_e.get(), test=True)).pack(
                side=self.O)
            intro_e.pack(side=self.O, fill="x", expand=True, padx=6)
            intro_e.bind("<FocusOut>", lambda e: self.save_intro(intro_e.get()))
            intro_e.bind("<Return>", lambda e: self.save_intro(intro_e.get(), test=True))
            ttk.Label(g2, text=T("intro_hint"), style="Muted.TLabel", wraplength=300, justify=self.J).pack(
                anchor=self.E, pady=(0, 8))
            ttk.Label(g2, text=T("outfits"), style="CardBold.TLabel").pack(anchor=self.E)
            orow = ttk.Frame(g2, style="Card.TFrame")
            orow.pack(anchor=self.E, fill="x", pady=(2, 0))
            names = list(cfg.get("outfits", {}))
            self.outfit_box = Choice(orow, names or [""], {"": T("no_outfits")}, width=14)
            self.outfit_box.set_value(names[0] if names else "")
            ttk.Button(orow, text="✕", width=3, style="Danger.TButton", command=self.delete_outfit).pack(side=self.O)
            ttk.Button(orow, text=T("wear"), command=lambda: self.wear_outfit(
                self.selected_char, self.outfit_box.get_value())).pack(side=self.O, padx=4)
            self.outfit_box.pack(side=self.O, fill="x", expand=True)
            ttk.Button(g2, text=T("save_outfit"), command=self.save_outfit).pack(anchor=self.E, pady=(6, 0))
        elif self.detail_tab == "colors":
            ttk.Label(fr, text=T("colors_hint"), style="Muted.TLabel").pack(anchor=self.E)
            sw = ttk.Frame(fr, style="Card.TFrame")
            sw.pack(anchor=self.E, pady=(8, 0))
            for i, key in enumerate(COLOUR_KEYS):
                cell = ttk.Frame(sw, style="Card.TFrame")
                col = (3 - i % 4) if self.rtl else i % 4
                cell.grid(row=i // 4, column=col, padx=10, pady=6)
                cv = tk.Canvas(cell, width=50, height=50, bg=CARD, highlightthickness=0, cursor="hand2")
                cv.create_oval(4, 4, 46, 46, fill=cfg.get(key, DEFAULT_PARTS[key]), outline=BORDER, width=3)
                cv.pack()
                cv.bind("<Button-1>", lambda e, k=key: self.pick_colour(k))
                ttk.Label(cell, text=T("c_" + key), style="Muted.TLabel").pack()
            ttk.Button(fr, text=T("shuffle"), command=self.randomize_char).pack(anchor=self.E, pady=(10, 0))
        else:
            self.switch_row(fr, T("on_desktop"), cfg.get("on_desktop"),
                            lambda v: self.set_on_desktop(self.selected_char, v))
            ttk.Label(fr, text=T("actions"), style="Card.TLabel").pack(anchor=self.E, pady=(6, 0))
            ttk.Label(fr, text=T("actions_hint"), style="Muted.TLabel").pack(anchor=self.E)
            ag = ttk.Frame(fr, style="Card.TFrame")
            ag.pack(anchor=self.E, pady=4)
            for i, key in enumerate(ACTION_KEYS):
                var = tk.BooleanVar(value=cfg["actions"].get(key, True))
                cb = ttk.Checkbutton(ag, text=lab("action", key), variable=var, style="Card.TCheckbutton",
                                     command=lambda k=key, v=var: self.set_action(k, v.get()))
                cb.var = var
                cb.grid(row=i // 3, column=(2 - i % 3) if self.rtl else i % 3, sticky=self.E, padx=8, pady=2)
            sl = ttk.Frame(fr, style="Card.TFrame")
            sl.pack(anchor=self.E, pady=(6, 0))
            for r, (key, tkey, lo, hi) in enumerate((("speed", "walk_speed", 0.4, 2.2),
                                                      ("chatty", "chatty", 0.0, 3.0))):
                var = tk.DoubleVar(value=float(cfg.get(key, 1.0) or 0))
                frm = ttk.Frame(sl, style="Card.TFrame")
                val = ttk.Label(frm, text=f"{var.get():.1f}", style="Card.TLabel", width=4)
                sc = ttk.Scale(frm, from_=lo, to=hi, variable=var, length=200, style="Card.Horizontal.TScale",
                               command=lambda v, k=key, l=val: self.set_behavior(k, float(v), l))
                sc.bind("<ButtonRelease-1>", lambda e: self.save(quiet=True))
                if self.rtl:
                    val.pack(side="left")
                    sc.pack(side="left")
                else:
                    sc.pack(side="left")
                    val.pack(side="left")
                self.form_row(sl, r, T(tkey), frm)
            self.switch_row(fr, T("social"), cfg.get("social", True), lambda v: self.set_behavior("social", v))
            self.switch_row(fr, T("show_name"), cfg.get("show_name", False),
                            lambda v: self.set_behavior("show_name", v))

    def save_intro(self, text, test=False):
        cfg = self.cur_cfg()
        cfg["intro"] = text.strip()
        self.save(quiet=True)
        if test:
            p = self.pets.get(self.selected_char)
            if p:
                p.introduce()
            else:
                line = fill(cfg["intro"], name=self.selected_char, user=user_word(self.store)) if cfg["intro"] \
                    else say_line("intro", self.store, name=self.selected_char)
                self.toast(line)

    def save_outfit(self):
        cfg = self.cur_cfg()
        name = simpledialog.askstring(T("save_outfit"), T("outfit_name"), parent=self.root,
                                      initialvalue=f"{lab('top_style', cfg.get('top_style'))}")
        if not name or not name.strip():
            return
        cfg.setdefault("outfits", {})[name.strip()] = {k: cfg.get(k) for k in LOOK_KEYS if k != "gender"}
        self.save()
        self.build_details()

    def delete_outfit(self):
        cfg = self.cur_cfg()
        name = self.outfit_box.get_value() if getattr(self, "outfit_box", None) else ""
        if name and name in cfg.get("outfits", {}):
            del cfg["outfits"][name]
            self.save()
            self.build_details()

    def export_char(self):
        cfg = copy.deepcopy(self.cur_cfg())
        cfg.pop("on_desktop", None)
        path = filedialog.asksaveasfilename(parent=self.root, defaultextension=".json",
                                            initialfile=f"{self.selected_char}.character.json",
                                            filetypes=[("JSON", "*.json")])
        if not path:
            return
        try:
            with open(path, "w", encoding="utf-8") as fh:
                json.dump({"pixel_pal": "character", "version": STORE_VERSION, "name": self.selected_char,
                           "data": cfg}, fh, ensure_ascii=False, indent=2)
            self.toast(T("export_ok"))
        except OSError as e:
            self.toast(T("cant_save", e=e), BAD)

    def export_mood(self):
        i = self.selected_mood
        if i is None or i >= len(self.store["moods"]):
            return
        m = self.store["moods"][i]
        path = filedialog.asksaveasfilename(parent=self.root, defaultextension=".json",
                                            initialfile=f"{m['name']}.mood.json", filetypes=[("JSON", "*.json")])
        if not path:
            return
        try:
            with open(path, "w", encoding="utf-8") as fh:
                json.dump({"pixel_pal": "mood", "version": STORE_VERSION, "data": m}, fh, ensure_ascii=False, indent=2)
            self.toast(T("export_ok"))
        except OSError as e:
            self.toast(T("cant_save", e=e), BAD)

    def import_item(self):
        path = filedialog.askopenfilename(parent=self.root, filetypes=[("JSON", "*.json"), ("All files", "*.*")])
        if not path:
            return
        try:
            data = _read_json(path)
            kind = data.get("pixel_pal") or data.get("pet_studio")
            item = data.get("data")
            if kind == "character" and isinstance(item, dict):
                name = unique_name(str(data.get("name") or "Friend").strip() or "Friend", self.store["characters"])
                cfg = norm_character(item, name, None, STORE_VERSION, 2)
                cfg["on_desktop"] = False
                self.store["characters"][name] = cfg
                self.selected_char = name
                self.save(quiet=True)
                self.refresh_chars()
                self.toast(T("import_ok", n=name))
            elif kind == "mood" and isinstance(item, dict) and isinstance(item.get("trigger"), dict):
                moods = self.store["moods"]
                fixed = norm_moods([item], {}, STORE_VERSION)[0]
                fixed["name"] = unique_name(str(fixed.get("name", "mood")), {m["name"] for m in moods})
                at = next((i for i, m in enumerate(moods) if m["trigger"]["type"] == "default"), len(moods))
                moods.insert(at, fixed)
                self.selected_mood = at
                self.save(quiet=True)
                self.refresh_moods()
                self.load_mood_form()
                self.toast(T("import_ok", n=mood_title(fixed, speech(self.store))))
            else:
                raise ValueError("unknown file")
        except Exception:
            self.toast(T("bad_file"), BAD)

    def set_behavior(self, key, value, label=None):
        self.cur_cfg()[key] = value
        if label is not None:
            label.config(text=f"{value:.1f}")
        else:
            self.save(quiet=True)

    def set_action(self, key, value):
        self.cur_cfg()["actions"][key] = bool(value)
        self.save(quiet=True)

    def set_gender(self, gender):
        cfg = self.cur_cfg()
        cfg["gender"] = gender
        if gender == "female":
            cfg["facial_hair"] = "none"
            if cfg.get("hair_style") in ("short", "spiky", "buzz"):
                cfg["hair_style"] = "long"
        else:
            if cfg.get("hair_style") in ("long", "bun", "ponytail") + HIJABS:
                cfg["hair_style"] = "short"
            if cfg.get("top_style") in ("dress", "abaya"):
                cfg["top_style"] = "hoodie"
            if cfg.get("bottom_style") in ("skirt", "long_skirt"):
                cfg["bottom_style"] = "pants"
        self.save(quiet=True)
        self.refresh_chars()

    def set_preview_pose(self, key):
        self.preview_pose = key
        for k, b in self.chip_btns.items():
            b.configure(style="ChipOn.TButton" if k == key else "Chip.TButton")

    def select_char(self, name):
        self.selected_char = name
        self.refresh_chars()

    def refresh_chars(self):
        if not getattr(self, "char_cards", None) or not self.char_cards.winfo_exists():
            return
        self.cur_cfg()
        items = []
        for name, cfg in self.store["characters"].items():
            img = self.sprites.get(cfg, "stand", 0, CALM_FACE, 0, False, False, 2, None)
            sub = lab("gender", cfg.get("gender", "male")) + " · " + (
                T("desktop_now") if cfg.get("on_desktop") else T("hidden"))
            items.append({"key": name, "title": name, "subtitle": sub, "image": img,
                          "switch": (cfg.get("on_desktop", False), lambda v, n=name: self.set_on_desktop(n, v)),
                          "switch_tip": T("switch_tip")})
        self.char_cards.set_items(items, self.selected_char)
        self.build_details()

    def set_part(self, key, value):
        self.cur_cfg()[key] = value
        self.save(quiet=True)
        self.refresh_chars()

    def pick_colour(self, key):
        cur = self.cur_cfg().get(key, DEFAULT_PARTS[key])
        chosen = colorchooser.askcolor(color=cur, parent=self.root, title=T("pick_color"))[1]
        if chosen:
            if chosen.lower() == TRANSPARENT:
                chosen = "#020202"
            self.set_part(key, chosen)

    def randomize_char(self):
        cfg = self.cur_cfg()
        female = cfg.get("gender") == "female"
        cfg.update(hair_style=random.choice(["long", "bun", "curly", "ponytail", "hijab", "hijab_turban", "hijab_long"]
                                            if female else ["short", "curly", "spiky", "buzz", "ponytail"]),
                   top_style=random.choice(TOP_STYLES if female else ["hoodie", "shirt", "jacket", "suit", "labcoat"]),
                   bottom_style=random.choice(BOTTOM_STYLES if female else ["pants", "jeans", "shorts"]),
                   hijab_color=random.choice(HIJAB_COLORS),
                   skin=random.choice(SKINS), hair_color=random.choice(HAIRS), top=random.choice(TOPS),
                   bottom=random.choice(BOTTOMS),
                   facial_hair="none" if female else random.choice(["none", "none", "beard", "stubble", "mustache"]),
                   accessory=random.choice(["none", "none", "glasses", "cap", "headphones"]),
                   shoes=random.choice(["#f2f2f2", "#222222", "#8b5a2b"]))
        self.save(quiet=True)
        self.refresh_chars()

    def draw_preview(self, t):
        c = self.preview
        w = max(int(c.winfo_width()), 300)
        h = max(int(c.winfo_height()), 160)
        ground = draw_desktop(c, w, h, t)
        if not self.store["characters"]:
            c.create_text(w / 2, h / 2 - 10, text=T("no_chars_title"), font=(AR_FONT, 14, "bold"),
                          fill="#1f2433")
            return
        cycle = ["walk", "stand", "wave", "sit", "chill", "dance", "jump", "chute", "sleep"]
        pose = cycle[(self.tick // 28) % len(cycle)] if self.preview_pose == "auto" else self.preview_pose
        cfg = self.cur_cfg()
        if pose == "walk":
            self.pv_x += 3.5 * self.pv_dir
            if not 70 < self.pv_x < w - 70:
                self.pv_dir *= -1
                self.pv_x = min(max(self.pv_x, 71), w - 71)
        else:
            self.pv_x = w // 2
        direction = self.pv_dir if pose == "walk" else 0
        scale = 4 if pose != "sleep" else 3
        img = self.sprites.get(cfg, pose, frame_for(pose, t), CALM_FACE, direction, False, False, scale, None)
        if pose == "chute":
            bob = (math.sin(t * 1.5) + 1) * 14
            top_y = ground - img.height() - 20 - bob
            c.create_image(self.pv_x, top_y + img.height(), image=img, anchor="s")
            draw_parachute(c, self.pv_x, top_y + 6 * scale, 26 * scale, t)
        else:
            c.create_image(self.pv_x, ground, image=img, anchor="s")
        c.create_text(14 if not self.rtl else w - 14, 14, text=lab("pose_short", pose), anchor="nw" if not self.rtl
                      else "ne", font=("Segoe UI Semibold", 11), fill="#ffffff" if THEME == "dark" else "#1f2433")

    def show_gallery(self):
        """Opens the Characters page on the Gallery tab."""
        self.show_page("chars")
        self.set_char_view("gallery")

    def gallery_cfg(self, item):
        parts = item[5]
        cfg = new_character("female" if parts.get("gender") == "female" else "male")
        cfg.update(parts)
        return cfg

    def build_gallery(self, f):
        """Ready-made characters by group: browse, look at one big, add it or dress your character like it."""
        self.g_cat = getattr(self, "g_cat", "all")
        self.g_gender = getattr(self, "g_gender", "all")
        self.g_sel = getattr(self, "g_sel", 0)
        bar = tk.Frame(f, bg=BG)
        bar.pack(fill="x", pady=(0, 8))
        Segmented(bar, [(k, T("gc_" + k)) for k in GALLERY_CATS], self.g_cat,
                  lambda v: self.gallery_filter(cat=v)).pack(side=self.S)
        Segmented(bar, [(k, T("gg_" + k)) for k in ("all", "male", "female")], self.g_gender,
                  lambda v: self.gallery_filter(gender=v), small=True).pack(side=self.S, padx=12)
        self.g_count = ttk.Label(bar, text="", style="PageMuted.TLabel")
        self.g_count.pack(side=self.O)

        detail, dbody = self.card(f, T("g_parts"))
        detail.config(width=320)
        detail.pack_propagate(False)
        detail.pack(side=self.O, fill="y", padx=(0, 12) if self.rtl else (12, 0))
        self.g_detail = dbody

        holder, hbody = self.card(f)
        holder.pack(side=self.O, fill="both", expand=True)
        cv = tk.Canvas(hbody, bg=CARD, highlightthickness=0)
        sb = ttk.Scrollbar(hbody, orient="vertical", command=cv.yview)
        cv.configure(yscrollcommand=sb.set)
        sb.pack(side="left" if self.rtl else "right", fill="y")
        cv.pack(side="left", fill="both", expand=True)
        self.g_canvas = cv
        self.g_inner = tk.Frame(cv, bg=CARD)
        self.g_win = cv.create_window(0, 0, window=self.g_inner, anchor="nw")
        self.g_imgs = {}

        def on_conf(e=None):
            cv.itemconfigure(self.g_win, width=cv.winfo_width())
            cols = max(2, (cv.winfo_width() - 10) // 142)
            if cols != getattr(self, "g_cols", 0):
                self.g_cols = cols
                self.gallery_fill()
            cv.configure(scrollregion=cv.bbox("all"))
        cv.bind("<Configure>", on_conf)

        def wheel(e):
            if self.char_view == "gallery" and self.page == "chars":
                cv.yview_scroll(int(-e.delta / 120) or (-1 if e.delta > 0 else 1), "units")
        cv.bind_all("<MouseWheel>", wheel, add="+")
        self.g_cols = 5
        self.gallery_fill()
        self.gallery_show(self.g_sel)

    def gallery_items(self):
        out = []
        for i, item in enumerate(GALLERY):
            g_ = "female" if item[5].get("gender") == "female" else "male"
            if self.g_cat != "all" and item[2] != self.g_cat:
                continue
            if self.g_gender != "all" and g_ != self.g_gender:
                continue
            out.append(i)
        return out

    def gallery_filter(self, cat=None, gender=None):
        if cat is not None:
            self.g_cat = cat
        if gender is not None:
            self.g_gender = gender
        self.gallery_fill()
        items = self.gallery_items()
        if items and self.g_sel not in items:
            self.gallery_show(items[0])
        self.g_canvas.yview_moveto(0)

    def gallery_fill(self):
        inner = self.g_inner
        for w in inner.winfo_children():
            w.destroy()
        items = self.gallery_items()
        self.g_count.config(text=T("g_count", n=len(items)))
        self.g_cards = {}
        cols = self.g_cols
        for n, i in enumerate(items):
            item = GALLERY[i]
            if i not in self.g_imgs:
                self.g_imgs[i] = self.sprites.get(self.gallery_cfg(item), "stand", 0, CALM_FACE, 0, False, False, 3,
                                                  None)
            cv = tk.Canvas(inner, width=132, height=168, bg=CARD, highlightthickness=0, cursor="hand2")
            r_, c_ = divmod(n, cols)
            cv.grid(row=r_, column=(cols - 1 - c_) if self.rtl else c_, padx=5, pady=5)
            self.g_cards[i] = cv
            cv.bind("<Enter>", lambda e, i=i: self.gallery_paint(i, hot=True))
            cv.bind("<Leave>", lambda e, i=i: self.gallery_paint(i))
            cv.bind("<Button-1>", lambda e, i=i: self.gallery_show(i))
            cv.bind("<Double-Button-1>", lambda e, i=i: self.gallery_add(i))
            self.gallery_paint(i)
        inner.update_idletasks()
        self.g_canvas.configure(scrollregion=self.g_canvas.bbox("all"))

    def gallery_paint(self, i, hot=False):
        cv = self.g_cards.get(i)
        if cv is None:
            return
        item = GALLERY[i]
        sel = i == self.g_sel
        cv.delete("all")
        base = _hexmix(BG, CARD, 0.5)
        fill = _hexmix(base, ACCENT, 0.18 if sel else (0.1 if hot else 0.0))
        round_rect(cv, 3, 7, 129, 165, 16, fill=deep(fill), outline="")
        round_rect(cv, 3, 3, 129, 161, 16, fill=fill, outline=ACCENT if sel else "", width=2)
        cv.create_image(66, 120, image=self.g_imgs[i], anchor="s")
        name = item[0] if self.rtl else item[1]
        cv.create_text(66, 140, text=rlm(name) if self.rtl else name, fill=TEXT, font=("Segoe UI Semibold", 9),
                       width=124, justify="center")

    def gallery_show(self, i):
        old, self.g_sel = self.g_sel, i
        for k in (old, i):
            self.gallery_paint(k)
        fr = self.g_detail
        for w in fr.winfo_children():
            w.destroy()
        item = GALLERY[i]
        cfg = self.gallery_cfg(item)
        big = tk.Canvas(fr, width=280, height=200, bg=_hexmix(BG, CARD, 0.5), highlightthickness=0)
        big.pack(pady=(0, 8))
        img = self.sprites.get(cfg, "wave", 0, CALM_FACE, 0, False, False, 5, None)
        self._g_big = img
        big.create_image(140, 196, image=img, anchor="s")
        name = item[0] if self.rtl else item[1]
        ttk.Label(fr, text=name, style="CardTitle.TLabel").pack(anchor=self.E)
        ttk.Label(fr, text=item[3] if self.rtl else item[4], style="Muted.TLabel", wraplength=280,
                  justify=self.J).pack(anchor=self.E, pady=(0, 6))
        chips = []
        for key in ("top_style", "accessory", "neck", "hair_style"):
            v = cfg.get(key)
            if v and v != "none":
                chips.append(icon_map(key, [v])[v] + " " + lab(key, v))
        if cfg.get("age") == "kid":
            chips.insert(0, "🧒 " + lab("age", "kid"))
        ttk.Label(fr, text="   ·   ".join(chips), style="Muted.TLabel", wraplength=280, justify=self.J).pack(
            anchor=self.E, pady=(0, 10))
        ttk.Button(fr, text=T("g_add_new"), style="Accent.TButton", command=lambda: self.gallery_add(i)).pack(
            fill="x", pady=2)
        if self.store["characters"]:
            cur = self.selected_char if self.selected_char in self.store["characters"] else next(
                iter(self.store["characters"]))
            ttk.Button(fr, text=T("g_apply", n=cur), command=lambda: self.gallery_apply(i)).pack(fill="x", pady=2)
        ttk.Button(fr, text=T("g_random"), command=self.gallery_random).pack(fill="x", pady=2)
        ttk.Label(fr, text=T("g_pick_hint"), style="Muted.TLabel", wraplength=280, justify=self.J).pack(
            anchor=self.E, pady=(10, 0))

    def gallery_random(self):
        items = self.gallery_items() or list(range(len(GALLERY)))
        self.gallery_show(random.choice([i for i in items if i != self.g_sel] or items))

    def gallery_add(self, i):
        item = GALLERY[i]
        cfg = self.gallery_cfg(item)
        name = item[0] if self.rtl else item[1]
        nm = unique_name(name, self.store["characters"])
        first = not self.store["characters"]
        cfg["on_desktop"] = first
        self.store["characters"][nm] = copy.deepcopy(cfg)
        if first:
            self.store["active"] = nm
        self.selected_char = nm
        self.save()
        self.refresh_chars()
        self.build_details()
        self.toast(T("gallery_added", n=nm))
        self.store.setdefault("flags", {})["gallery"] = 1
        self.set_char_view("mine")

    def gallery_apply(self, i):
        """Keeps the character's name, intro and behaviour, and gives it the gallery look."""
        chars = self.store["characters"]
        if not chars:
            return self.gallery_add(i)
        cur = self.selected_char if self.selected_char in chars else next(iter(chars))
        look = self.gallery_cfg(GALLERY[i])
        cfg = chars[cur]
        for k in LOOK_KEYS:
            cfg[k] = look.get(k, DEFAULT_PARTS[k])
        self.store.setdefault("flags", {})["dressed"] = 1
        self.selected_char = cur
        self.save()
        self.refresh_chars()
        self.detail_tab = "look"
        self.build_details()
        self.toast(T("g_applied", n=cur))
        self.set_char_view("mine")

    def new_char(self, preset="male"):
        base = {"male": "Man", "female": "Woman"}[preset]
        name = unique_name(base, self.store["characters"])
        first = not self.store["characters"]
        self.store["characters"][name] = new_character(preset)
        self.store["characters"][name]["on_desktop"] = first
        if first:
            self.store["active"] = name
        self.selected_char = name
        self.save()
        self.refresh_chars()
        if first:
            self.build_details()

    def dup_char(self):
        name = unique_name(self.selected_char + " 2", self.store["characters"])
        self.store["characters"][name] = copy.deepcopy(self.cur_cfg())
        self.store["characters"][name]["on_desktop"] = False
        self.selected_char = name
        self.save()
        self.refresh_chars()

    def rename_char(self, name=None):
        old = self.selected_char
        if name is None:
            name = simpledialog.askstring(T("rename"), T("new_name"), initialvalue=old, parent=self.root)
        if not name or name.strip() == old:
            return
        name = unique_name(name.strip(), self.store["characters"])
        self.store["characters"] = {(name if k == old else k): v for k, v in self.store["characters"].items()}
        if self.store["active"] == old:
            self.store["active"] = name
        if old in self.pets:
            p = self.pets.pop(old)
            p.name = name
            self.pets[name] = p
        self.sims.pop(old, None)
        self.selected_char = name
        self.save()
        self.refresh_chars()
        if name in self.pets:
            self.pets[name].introduce()

    def delete_char(self):
        if not self.store["characters"]:
            return
        if not messagebox.askyesno(T("delete"), T("confirm_delete", n=self.selected_char), parent=self.root):
            return
        name = self.selected_char
        self.remove_pet(name)
        del self.store["characters"][name]
        self.sims.pop(name, None)
        if self.store["active"] == name:
            self.store["active"] = next(iter(self.store["characters"]), "")
        self.selected_char = self.store["active"]
        self.save()
        self.refresh_chars()
        self.build_details()

    def char_from_photo(self):
        path = filedialog.askopenfilename(
            title=T("photo_title"),
            filetypes=[("Images", "*.jpg *.jpeg *.png *.webp *.bmp"), ("All files", "*.*")])
        if not path:
            return
        parts, notes = None, []
        if self.store.get("ai_key"):
            self.toast(T("photo_ai"))
            self.root.update()
            parts, notes = avatar_from_ai(self.store, path)
        if parts is None:
            try:
                parts, notes = suggest_from_photo(path)
            except Exception as e:
                messagebox.showerror(T("from_photo"), str(e), parent=self.root)
                return
        name = simpledialog.askstring(T("from_photo"), T("char_name"), initialvalue="Me", parent=self.root)
        if not name:
            return
        name = unique_name(name.strip(), self.store["characters"])
        parts["on_desktop"] = False
        self.store["characters"][name] = parts
        self.selected_char = name
        self.save()
        self.refresh_chars()
        messagebox.showinfo(T("photo_tips"), "\n".join(notes), parent=self.root)

    # ----- mood page -----
    def build_mood_page(self, f):
        lst, body = self.card(f, T("moods"), T("order_hint"), wrap=290)
        lst.config(width=330)
        lst.pack_propagate(False)
        lst.pack(side=self.S, fill="y", padx=(12, 0) if self.rtl else (0, 12))
        self.mood_cards = CardList(body, self.select_mood, height=300)
        self.mood_cards.pack(fill="both", expand=True)
        ttk.Button(body, text=T("new_mood"), style="Accent.TButton", command=self.new_mood).pack(fill="x",
                                                                                                   pady=(10, 4))
        er = ttk.Frame(body, style="Card.TFrame")
        er.pack(fill="x")
        cells = [("▲  " + T("up"), lambda: self.move_mood(-1)), ("▼  " + T("down"), lambda: self.move_mood(1)),
                 (T("export"), self.export_mood), (T("import"), self.import_item)]
        for i, (txt, cmd) in enumerate(cells):
            col = (1 - i % 2) if self.rtl else i % 2
            ttk.Button(er, text=txt, command=cmd).grid(row=i // 2, column=col, sticky="ew", padx=2, pady=2)
        er.columnconfigure(0, weight=1, uniform="m")
        er.columnconfigure(1, weight=1, uniform="m")
        ttk.Button(body, text=T("del_mood"), style="Danger.TButton", command=self.delete_mood).pack(fill="x",
                                                                                                  pady=(4, 0))

        side = ttk.Frame(f)
        side.pack(side=self.O, fill="y", padx=(0, 12) if self.rtl else (12, 0))
        pv, body = self.card(side, T("mood_look"))
        pv.pack(fill="x")
        self.mood_preview = tk.Canvas(body, width=290, height=180, bg=BG, highlightthickness=0)
        self.mood_preview.pack(fill="x")
        hw, body = self.card(side, T("how"))
        hw.pack(fill="both", expand=True, pady=(12, 0))
        ttk.Label(body, text=T("detect"), style="CardBold.TLabel").pack(anchor=self.E)
        self.how_detect = ttk.Label(body, text="", style="Muted.TLabel", wraplength=280, justify=self.J)
        self.how_detect.pack(anchor=self.E, pady=(0, 8))
        ttk.Label(body, text=T("does"), style="CardBold.TLabel").pack(anchor=self.E)
        self.how_does = ttk.Label(body, text="", style="Muted.TLabel", wraplength=280, justify=self.J)
        self.how_does.pack(anchor=self.E, pady=(0, 8))
        tr = ttk.Frame(body, style="Card.TFrame")
        tr.pack(fill="x", side="bottom")
        ttk.Button(tr, text=T("try_now"), style="Accent.TButton", command=self.try_mood).pack(
            side=self.S, fill="x", expand=True, padx=(0, 4) if not self.rtl else (4, 0))
        ttk.Button(tr, text=T("back_auto"), command=lambda: (self.set_manual(None), self.toast(T("auto_back")))
                   ).pack(side=self.S, fill="x", expand=True)
        ttk.Button(body, text=T("all_types"), command=self.show_help).pack(fill="x", side="bottom", pady=(0, 6))

        form, body = self.card(f, T("mood_settings"))
        form.pack(side=self.S, fill="both", expand=True)
        self.m = {}
        self.m["name_ar"] = ttk.Entry(body, width=26, justify="right")
        body.columnconfigure(0 if self.rtl else 1, weight=1)
        self.form_row(body, 0, T("name_ar"), self.m["name_ar"])
        self.m["name_en"] = ttk.Entry(body, width=26, justify="left")
        self.form_row(body, 1, T("name_en"), self.m["name_en"])
        self.m["pose"] = Choice(body, POSES, labels("pose"), width=24, icons=icon_map("pose", POSES))
        self.form_row(body, 2, T("f_pose"), self.m["pose"])
        for r, (key, vals) in enumerate((("mouth", MOUTHS), ("brows", BROWS), ("eyes", EYES)), start=3):
            self.m[key] = Choice(body, vals, labels(key), width=24, icons=icon_map(key, vals))
            self.form_row(body, r, T("f_" + key), self.m[key])
        self.m["trigger"] = Choice(body, TRIGGERS, labels("trigger"), width=24, icons=icon_map("trigger", TRIGGERS))
        self.form_row(body, 6, T("f_trigger"), self.m["trigger"])
        for key in ("pose", "trigger"):
            self.m[key].bind("<<ComboboxSelected>>", lambda e: self.update_how(), add="+")
        self.m["trigger"].bind("<<ComboboxSelected>>", lambda e: self.on_trigger_change(), add="+")
        self.param_lbl = ttk.Label(body, text="", style="Card.TLabel")
        self.m["param"] = ttk.Entry(body, width=26, justify=self.J)
        lc, wc = (1, 0) if self.rtl else (0, 1)
        self.param_lbl.grid(row=7, column=lc, sticky=self.E, padx=10, pady=4)
        self.m["param"].grid(row=7, column=wc, sticky="ew", pady=4)
        self.m["param"].bind("<KeyRelease>", lambda e: self.update_how())
        self.speed_var = tk.DoubleVar(value=1.0)
        sp = ttk.Frame(body, style="Card.TFrame")
        self.speed_lbl = ttk.Label(sp, text="1.0", style="Card.TLabel", width=4)
        scale = ttk.Scale(sp, from_=0.3, to=2.0, variable=self.speed_var, length=170, style="Card.Horizontal.TScale",
                          command=lambda v: self.speed_lbl.config(text=f"{float(v):.1f}"))
        if self.rtl:
            self.speed_lbl.pack(side="left")
            scale.pack(side="left")
        else:
            scale.pack(side="left")
            self.speed_lbl.pack(side="left")
        self.form_row(body, 8, T("f_speed"), sp)
        self.m["headphones"] = tk.BooleanVar(value=False)
        self.m["blush"] = tk.BooleanVar(value=False)
        chk = ttk.Frame(body, style="Card.TFrame")
        chk.grid(row=9, column=0, columnspan=2, sticky=self.E, pady=2)
        ttk.Checkbutton(chk, text=T("headphones"), variable=self.m["headphones"], style="Card.TCheckbutton",
                        command=self.update_how).pack(side=self.S, padx=4)
        ttk.Checkbutton(chk, text=T("blush"), variable=self.m["blush"], style="Card.TCheckbutton").pack(
            side=self.S, padx=4)
        for r, key, lang in ((10, "lines_ar", "ar"), (12, "lines_en", "en")):
            ttk.Label(body, text=T(key), style="Card.TLabel").grid(row=r, column=0, columnspan=2, sticky=self.E,
                                                                   pady=(6, 2))
            self.m[key] = self.text_box(body, 3, lang)
            self.m[key].config(width=30)
            self.m[key].grid(row=r + 1, column=0, columnspan=2, sticky="ew")
        ttk.Button(body, text=T("save_mood"), style="Accent.TButton", command=self.save_mood).grid(
            row=14, column=0, columnspan=2, sticky=self.E, pady=(8, 0))
        body.columnconfigure(0 if self.rtl else 1, weight=1)
        if self.selected_mood is None and self.store["moods"]:
            self.selected_mood = 0
        self.load_mood_form()

    def info_window(self, title, blocks, size=(700, 680)):
        """A scrolling window of tidy cards. blocks: ("h1", text) | ("h", text) | ("p", text)
        | ("card", icon, colour, title, body, example) | ("list", [lines]) | ("copyright",)."""
        top = tk.Toplevel(self.root)
        top.title(title)
        top.configure(bg=BG)
        top.geometry(f"{size[0]}x{size[1]}")
        top.minsize(520, 420)
        rtl = self.rtl
        just, anchor = ("right", "e") if rtl else ("left", "w")
        start, end = ("right", "left") if rtl else ("left", "right")
        cv = tk.Canvas(top, bg=BG, highlightthickness=0)
        sb = ttk.Scrollbar(top, orient="vertical", command=cv.yview)
        cv.configure(yscrollcommand=sb.set)
        sb.pack(side=end, fill="y")
        cv.pack(side=start, fill="both", expand=True)
        inner = tk.Frame(cv, bg=BG)
        win = cv.create_window(0, 0, window=inner, anchor="nw")
        inner.bind("<Configure>", lambda e: cv.configure(scrollregion=cv.bbox("all")))
        wraps = []

        def on_size(e):
            cv.itemconfig(win, width=e.width)
            for lbl, extra in wraps:
                lbl.config(wraplength=max(200, e.width - extra))
        cv.bind("<Configure>", on_size)
        top.bind("<MouseWheel>", lambda e: cv.yview_scroll(int(-e.delta / 120) or (-1 if e.delta > 0 else 1),
                                                           "units"))
        R = rlm if rtl else (lambda x: x)

        def label(parent, text, font, fg=TEXT, bg=CARD, extra=120, pady=0):
            lb = tk.Label(parent, text=R(text), font=font, fg=fg, bg=bg, justify=just, anchor=anchor)
            lb.pack(fill="x", pady=pady)
            wraps.append((lb, extra))
            return lb

        def card(parent, fill=CARD):
            if UI_STYLE in ("clay", "glass"):
                box = ClayBox(parent, fill, radius=18, depth=4, pad=(16, 12))
                box.pack(fill="x", padx=18, pady=6)
                return box.body
            fr = tk.Frame(parent, bg=fill, highlightthickness=1, highlightbackground=BORDER, padx=16, pady=12)
            fr.pack(fill="x", padx=18, pady=6)
            return fr

        for b in blocks:
            kind = b[0]
            if kind == "h1":
                hd = tk.Frame(inner, bg=BG)
                hd.pack(fill="x", padx=22, pady=(18, 4))
                label(hd, b[1], ("Segoe UI Semibold", 18), fg=ACCENT, bg=BG)
            elif kind == "h":
                hd = tk.Frame(inner, bg=BG)
                hd.pack(fill="x", padx=22, pady=(14, 2))
                label(hd, b[1], ("Segoe UI Semibold", 13), bg=BG)
            elif kind == "p":
                hd = tk.Frame(inner, bg=BG)
                hd.pack(fill="x", padx=22, pady=(2, 4))
                label(hd, b[1], UI_FONT, fg=MUTED, bg=BG, extra=60)
            elif kind == "card":
                _, icon, color, ttl, body, example = b
                host = card(inner)
                row = tk.Frame(host, bg=host["bg"])
                row.pack(fill="x")
                ic = tk.Canvas(row, width=42, height=42, bg=host["bg"], highlightthickness=0)
                ic.create_oval(2, 2, 40, 40, fill=color, outline="")
                ic.create_text(21, 21, text=icon, fill=ink_on(color), font=(SYMBOL_FONT, 15, "bold"))
                ic.pack(side=start, anchor="n", padx=(0, 12) if not rtl else (12, 0))
                txt = tk.Frame(row, bg=host["bg"])
                txt.pack(side=start, fill="x", expand=True)
                label(txt, ttl, ("Segoe UI Semibold", 12), bg=host["bg"], extra=150)
                if body:
                    label(txt, body, UI_FONT, fg=TEXT, bg=host["bg"], extra=150, pady=(2, 0))
                if example:
                    ex = tk.Frame(txt, bg=_hexmix(host["bg"], color, 0.18), padx=10, pady=6)
                    ex.pack(fill="x", pady=(6, 0))
                    label(ex, example, SMALL_FONT, fg=TEXT, bg=ex["bg"], extra=180)
            elif kind == "list":
                host = card(inner)
                for line in b[1]:
                    rw = tk.Frame(host, bg=host["bg"])
                    rw.pack(fill="x", pady=3)
                    tk.Label(rw, text="●", fg=ACCENT, bg=host["bg"], font=(UI_FONT, 8)).pack(side=start, anchor="n",
                                                                                              pady=4, padx=(0, 8)
                                                                                              if not rtl else (8, 0))
                    tx = tk.Frame(rw, bg=host["bg"])
                    tx.pack(side=start, fill="x", expand=True)
                    label(tx, line, UI_FONT, bg=host["bg"], extra=110)
            elif kind == "copyright":
                host = card(inner, _hexmix(CARD, ACCENT, 0.10))
                row = tk.Frame(host, bg=host["bg"])
                row.pack(fill="x")
                ic = tk.Canvas(row, width=46, height=46, bg=host["bg"], highlightthickness=0)
                ic.create_oval(2, 2, 44, 44, fill=ACCENT, outline="")
                ic.create_text(23, 23, text="©", fill=ON_ACCENT, font=(UI_FONT, 20, "bold"))
                ic.pack(side=start, anchor="n", padx=(0, 12) if not rtl else (12, 0))
                txt = tk.Frame(row, bg=host["bg"])
                txt.pack(side=start, fill="x", expand=True)
                label(txt, T("copy_title"), ("Segoe UI Semibold", 13), bg=host["bg"], extra=150)
                label(txt, T("copy_body"), UI_FONT, bg=host["bg"], extra=150, pady=(4, 0))
                label(txt, T("copy_line", y=time.localtime().tm_year),
                      ("Segoe UI Semibold", 10), fg=ACCENT, bg=host["bg"], extra=150, pady=(6, 0))
        tk.Frame(inner, bg=BG, height=18).pack()
        return top

    def show_help(self):
        """Mood types explained: one card per trigger and per action, with an example."""
        lang = "ar" if self.rtl else "en"
        blocks = [("h1", T("help_title")), ("p", MOOD_HELP[lang]["intro"]), ("h", T("help_triggers"))]
        cols = ["mauve", "green", "blue", "lavender", "pink", "peach", "teal", "yellow"]
        for i, t in enumerate(TRIGGERS):
            d, ex = MOOD_HELP[lang]["trig"][t]
            blocks.append(("card", TRIG_ICON[t], pal(cols[i % len(cols)]), lab("trigger", t), d, ex))
        blocks.append(("h", T("help_poses")))
        blocks.append(("list", [f"{lab('pose_short', p)}: {T('a_' + p)}" for p in POSES + ["jump"]]))
        blocks.append(("h", MOOD_HELP[lang]["tokens_h"]))
        blocks.append(("p", MOOD_HELP[lang]["tokens"]))
        self.info_window(T("help_title"), blocks)

    def show_help_old(self):
        top = tk.Toplevel(self.root)
        top.title(T("help_title"))
        top.configure(bg=CARD)
        top.geometry("620x640")
        txt = tk.Text(top, wrap="word", font=UI_FONT, bg=CARD, relief="flat", padx=18, pady=14)
        txt.pack(fill="both", expand=True)
        txt.tag_configure("h", font=("Segoe UI Semibold", 13), spacing1=10, spacing3=4)
        txt.tag_configure("b", font=("Segoe UI Semibold", 10))
        txt.tag_configure("all", justify=self.J)
        txt.insert("end", T("help_tip") + "\n", "")
        txt.insert("end", T("help_triggers") + "\n", "h")
        sample = {"window": {"type": "window", "keywords": "VLC, Claude"}, "idle": {"type": "idle", "minutes": 5},
                  "back": {"type": "back", "seconds": 10}, "time": {"type": "time", "hours": "1-5"}}
        for t in TRIGGERS:
            tr = sample.get(t, {"type": t})
            txt.insert("end", f"{TRIG_ICON[t]}  {lab('trigger', t)}\n", "b")
            txt.insert("end", detect_text({"trigger": tr}) + "\n\n")
        txt.insert("end", T("help_poses") + "\n", "h")
        for p in POSES + ["jump"]:
            txt.insert("end", f"{lab('pose_short', p)}: ", "b")
            txt.insert("end", T("a_" + p) + "\n")
        txt.insert("end", "\n" + T("tokens_tip"))
        txt.tag_add("all", "1.0", "end")
        txt.config(state="disabled")

    def mood_items(self):
        sl = speech(self.store)
        items = []
        for i, m in enumerate(self.store["moods"]):
            t = m["trigger"]["type"]
            title = mood_title(m, sl) + ("   ●" if m["name"] == self.mood.get("name") else "")
            sub = lab("trigger_short", t)
            if t == "window":
                sub += ": " + ", ".join(split_alts(m["trigger"].get("keywords", ""), ","))[:26]
            elif t == "time":
                sub += ": " + str(m["trigger"].get("hours", ""))
            if m.get("headphones"):
                sub += "  ♫"
            items.append({"key": i, "title": title, "subtitle": sub, "icon": TRIG_ICON.get(t, "?"),
                          "icon_bg": trig_color(t)})
        return items

    def refresh_moods(self):
        if getattr(self, "mood_cards", None) and self.mood_cards.winfo_exists():
            self.mood_cards.set_items(self.mood_items(), self.selected_mood)
        if getattr(self, "force_box", None) and self.force_box.winfo_exists():
            sl = speech(self.store)
            names = [""] + [m["name"] for m in self.store["moods"]]
            lm = {"": T("auto")}
            lm.update({m["name"]: mood_title(m, sl) for m in self.store["moods"]})
            self.force_box.set_options(names, lm)
            self.force_box.set_value(self.manual or "")

    def select_mood(self, i):
        self.selected_mood = i
        self.load_mood_form()
        self.refresh_moods()

    def load_mood_form(self):
        if not getattr(self, "m", None) or self.selected_mood is None or self.selected_mood >= len(self.store["moods"]):
            return
        if not self.m["name_ar"].winfo_exists():
            return
        mood = self.store["moods"][self.selected_mood]
        title = mood.get("title") or {}
        for key, lang in (("name_ar", "ar"), ("name_en", "en")):
            self.m[key].delete(0, "end")
            self.m[key].insert(0, title.get(lang, mood["name"]))
        for key in ("pose", "mouth", "brows", "eyes"):
            self.m[key].set_value(mood.get(key, ""))
        tr = mood["trigger"]
        t = tr["type"]
        self.m["trigger"].set_value(t)
        self.m["param"].state(["!disabled"])
        self.m["param"].delete(0, "end")
        self.m["param"].insert(0, {"window": str(tr.get("keywords", "")), "idle": fmt_num(tr.get("minutes", 5)),
                                   "back": fmt_num(tr.get("seconds", 10)), "time": str(tr.get("hours", ""))}.get(t, ""))
        self.on_trigger_change(clear=False)
        sp = float(mood.get("speed", 1.0) or 1.0)
        self.speed_var.set(sp)
        self.speed_lbl.config(text=f"{sp:.1f}")
        self.m["headphones"].set(bool(mood.get("headphones")))
        self.m["blush"].set(bool(mood.get("blush")))
        for key, lang in (("lines_ar", "ar"), ("lines_en", "en")):
            self.set_text(self.m[key], "\n".join(by_lang(mood.get("lines"), lang)))
        self.update_how()

    def on_trigger_change(self, clear=True):
        t = self.m["trigger"].get_value()
        text = {"window": T("p_window"), "idle": T("p_idle"), "back": T("p_back"), "time": T("p_time")}.get(t, "")
        self.param_lbl.config(text=text)
        self.m["param"].state(["!disabled"])
        if clear:
            self.m["param"].delete(0, "end")
            self.m["param"].insert(0, {"idle": "5", "window": "VLC,Netflix,YouTube", "back": "10",
                                       "time": "23-5"}.get(t, ""))
        if not text:
            self.m["param"].state(["disabled"])
        self.update_how()

    def form_trigger(self):
        t = self.m["trigger"].get_value() or "manual"
        p = self.m["param"].get().strip()
        tr = {"type": t}
        if t == "window":
            tr["keywords"] = p
        elif t == "idle":
            tr["minutes"] = p or "5"
        elif t == "back":
            tr["seconds"] = p or "10"
        elif t == "time":
            tr["hours"] = p or "23-5"
        return tr

    def update_how(self):
        try:
            mood = {"trigger": self.form_trigger(), "pose": self.m["pose"].get_value() or "walk",
                    "headphones": bool(self.m["headphones"].get())}
            self.how_detect.config(text=detect_text(mood))
            self.how_does.config(text=action_text(mood))
        except Exception:
            log_error()

    def new_mood(self):
        self.selected_mood = None
        self.refresh_moods()
        for key, val in (("name_ar", "مود جديد"), ("name_en", "New mood")):
            self.m[key].delete(0, "end")
            self.m[key].insert(0, val)
        for key, val in (("pose", "walk"), ("mouth", "smile"), ("brows", "none"), ("eyes", "open"),
                         ("trigger", "manual")):
            self.m[key].set_value(val)
        self.on_trigger_change()
        self.speed_var.set(1.0)
        self.speed_lbl.config(text="1.0")
        self.m["headphones"].set(False)
        self.m["blush"].set(False)
        for key in ("lines_ar", "lines_en"):
            self.set_text(self.m[key], "")

    def build_mood_from_form(self):
        name_ar = self.m["name_ar"].get().strip()
        name_en = self.m["name_en"].get().strip()
        if not name_ar and not name_en:
            self.toast(T("mood_name_needed"), BAD)
            return None
        tr = self.form_trigger()
        try:
            if tr["type"] == "idle":
                tr["minutes"] = float(tr["minutes"])
            elif tr["type"] == "back":
                tr["seconds"] = float(tr["seconds"])
        except ValueError:
            self.toast(T("need_number"), BAD)
            return None
        if tr["type"] == "time" and not parse_hours(tr["hours"]):
            self.toast(T("hours_fmt"), BAD)
            return None
        lines = {lang: [l.strip() for l in self.m[f"lines_{lang}"].get("1.0", "end").splitlines() if l.strip()]
                 for lang in LANGS}
        return {"name": None, "title": {"ar": name_ar or name_en, "en": name_en or name_ar},
                "pose": self.m["pose"].get_value() or "walk",
                "mouth": self.m["mouth"].get_value() or "flat", "brows": self.m["brows"].get_value() or "none",
                "eyes": self.m["eyes"].get_value() or "open", "blush": bool(self.m["blush"].get()),
                "headphones": bool(self.m["headphones"].get()),
                "speed": round(float(self.speed_var.get()), 1), "trigger": tr, "lines": lines}

    def save_mood(self):
        mood = self.build_mood_from_form()
        if mood is None:
            return None
        moods = self.store["moods"]
        if self.selected_mood is not None and self.selected_mood < len(moods):
            mood["name"] = moods[self.selected_mood]["name"]
            moods[self.selected_mood] = mood
        else:
            base = re.sub(r"\s+", " ", mood["title"]["en"]).strip().lower() or "mood"
            mood["name"] = unique_name(base, {m["name"] for m in moods})
            at = next((i for i, m in enumerate(moods) if m["trigger"]["type"] == "default"), len(moods))
            moods.insert(at, mood)
            self.selected_mood = at
        self.save()
        self.refresh_moods()
        for p in self.pets.values():
            p.build_mood_menu()
        return mood

    def try_mood(self):
        mood = self.save_mood()
        if mood is None:
            return
        if not self.pets:
            self.start_pets()
        self.set_manual(mood["name"])
        self.toast(T("mood_running", n=mood_title(mood, speech(self.store))))

    def move_mood(self, delta):
        i = self.selected_mood
        moods = self.store["moods"]
        if i is None or not 0 <= i + delta < len(moods):
            return
        moods[i], moods[i + delta] = moods[i + delta], moods[i]
        self.selected_mood = i + delta
        self.save(quiet=True)
        self.refresh_moods()

    def delete_mood(self):
        i = self.selected_mood
        if i is None or i >= len(self.store["moods"]):
            return
        if len(self.store["moods"]) <= 1:
            self.toast(T("keep_one_mood"), BAD)
            return
        m = self.store["moods"][i]
        if not messagebox.askyesno(T("delete"), T("confirm_delete", n=mood_title(m)), parent=self.root):
            return
        del self.store["moods"][i]
        if self.manual == m["name"]:
            self.manual = None
        self.selected_mood = min(i, len(self.store["moods"]) - 1)
        self.save()
        self.load_mood_form()
        self.refresh_moods()
        for p in self.pets.values():
            p.build_mood_menu()

    def draw_mood_preview(self, t):
        c = self.mood_preview
        w = max(int(c.winfo_width()), 240)
        h = max(int(c.winfo_height()), 160)
        ground = draw_desktop(c, w, h, t)
        face = {"mouth": self.m["mouth"].get_value() or "flat", "brows": self.m["brows"].get_value() or "none",
                "blush": bool(self.m["blush"].get()), "eyes": self.m["eyes"].get_value() or "open"}
        pose = self.m["pose"].get_value() or "walk"
        if pose not in POSES:
            pose = "stand"
        hp = bool(self.m["headphones"].get())
        shown = [cfg for cfg in self.store["characters"].values() if cfg.get("on_desktop")] or [self.cur_cfg()]
        shown = shown[:2 if pose == "sleep" else 3]
        scale = 2 if pose == "sleep" else 3
        for k, cfg in enumerate(shown):
            x = w * (k + 1) / (len(shown) + 1)
            img = self.sprites.get(cfg, pose, frame_for(pose, t + k * 0.3, float(self.speed_var.get())), face,
                                   1 if pose == "walk" else 0, False, False, scale, None,
                                   hp and pose not in ("sleep", "sit"))
            c.create_image(x, ground, image=img, anchor="s")
            if hp and pose != "sleep":
                ph = (t * 0.7 + k * 0.3) % 1.0
                c.create_text(x + 30, ground - img.height() * 0.6 - ph * 28, text="♪",
                              font=(SYMBOL_FONT, 13, "bold"), fill="#e05d6f")

    # ----- chat page -----
    def build_chat_page(self, f):
        bar = tk.Frame(f, bg=CARD, highlightbackground=BORDER, highlightthickness=1)
        bar.pack(fill="x", pady=(0, 12))
        inner = tk.Frame(bar, bg=CARD)
        inner.pack(fill="x", padx=16, pady=10)
        a = tk.Frame(inner, bg=CARD)
        a.pack(side=self.S)
        ttk.Label(a, text=T("speak"), style="CardBold.TLabel").pack(side=self.S, padx=(0, 8) if not self.rtl else (8, 0))
        self.speech_switch(a).pack(side=self.S)
        hint = ttk.Label(inner, text=" (?)", style="Muted.TLabel", cursor="hand2")
        hint.pack(side=self.S, padx=4)
        Tooltip(hint, T("speak_hint"))
        b = tk.Frame(inner, bg=CARD)
        b.pack(side=self.O)
        self.chat_tabs = Segmented(b, [("ar", T("ar_content")), ("en", T("en_content"))], self.chat_lang,
                                   self.set_chat_lang)
        self.chat_tabs.pack(side=self.O)
        ttk.Label(b, text=T("editing"), style="CardBold.TLabel").pack(side=self.O, padx=8)
        self.chat_body = ttk.Frame(f)
        self.chat_body.pack(fill="both", expand=True)
        self.build_chat_body()

    def set_chat_lang(self, lang):
        self.commit_qa(quiet=True)
        self.chat_lang = lang
        self.qa_index = None
        self.build_chat_body()

    def build_chat_body(self):
        for w in self.chat_body.winfo_children():
            w.destroy()
        lang = self.chat_lang
        f = self.chat_body
        lst, body = self.card(f, T("qa"), T("qa_hint"))
        lst.config(width=270)
        lst.pack_propagate(False)
        lst.pack(side=self.S, fill="y")
        self.qa_cards = CardList(body, self.select_qa, height=220)
        self.qa_cards.pack(fill="both", expand=True)
        ttk.Button(body, text=T("new_q"), style="Accent.TButton", command=self.new_qa).pack(fill="x", pady=(8, 0))
        test = ttk.Frame(body, style="Card.TFrame")
        test.pack(fill="x", pady=(10, 0))
        ttk.Button(test, text=T("try"), command=self.test_chat).pack(side=self.O)
        self.test_entry = ttk.Entry(test, justify="right" if lang == "ar" else "left")
        self.test_entry.pack(side=self.O, fill="x", expand=True, padx=(0, 6) if not self.rtl else (6, 0))
        self.test_entry.bind("<Return>", lambda e: self.test_chat())
        self.test_reply = ttk.Label(body, text=T("try_hint"), style="Muted.TLabel", wraplength=230, justify=self.J)
        self.test_reply.pack(anchor=self.E, pady=(6, 0))

        right = ttk.Frame(f)
        right.config(width=360)
        right.pack_propagate(False)
        right.pack(side=self.O, fill="y", padx=(12, 0) if not self.rtl else (0, 12))
        q, body = self.card(right, T("questions"), T("questions_hint"), wrap=320)
        q.pack(fill="both", expand=True)
        self.q_text = self.text_box(body, 5, lang)
        self.q_text.pack(fill="both", expand=True)
        self.set_text(self.q_text, "\n".join(" | ".join(x) for x in self.store["questions"].get(lang, [])))
        self.interval_row(body, "question_every", "every_q", "questions_lang")
        ttk.Button(body, text=T("suggest_more"), command=self.suggest_questions).pack(anchor=self.E, pady=(6, 0))
        w, body = self.card(right, T("lines"), T("lines_hint"), wrap=320)
        w.pack(fill="both", expand=True, pady=(12, 0))
        self.lines_text = self.text_box(body, 5, lang)
        self.lines_text.pack(fill="both", expand=True)
        self.set_text(self.lines_text, "\n".join(self.store["lines"].get(lang, [])))
        self.interval_row(body, "lines_every", "every_l", "lines_lang")
        ttk.Button(body, text=T("suggest_more"), command=self.suggest_lines).pack(anchor=self.E, pady=(6, 0))
        ttk.Button(right, text=T("save_all"), style="Accent.TButton", command=self.save_chat_side).pack(
            fill="x", pady=(10, 0))

        ed, body = self.card(f, None)
        ed.pack(side=self.S, fill="both", expand=True, padx=12)
        ttk.Label(body, text=T("q_ways"), style="CardBold.TLabel").pack(anchor=self.E)
        self.qa_q = self.text_box(body, 3, lang)
        self.qa_q.pack(fill="x", pady=(2, 8))
        self.qa_q.bind("<KeyRelease>", lambda e: self.schedule_suggestions(), add="+")
        ttk.Label(body, text=T("q_replies"), style="CardBold.TLabel").pack(anchor=self.E)
        self.qa_a = self.text_box(body, 4, lang)
        self.qa_a.pack(fill="x", pady=(2, 6))
        tok = ttk.Frame(body, style="Card.TFrame")
        tok.pack(fill="x", pady=(0, 6))
        ttk.Label(tok, text=T("insert") + ":", style="Muted.TLabel").pack(side=self.S, padx=(0, 4))
        for s in ("{name}", "{time}", "[dance]", "[wave]"):
            ttk.Button(tok, text=s, style="Chip.TButton", width=-4,
                       command=lambda s=s: self.insert_token(s if s.startswith("{") else s + " ")).pack(side=self.S,
                                                                                                    padx=1)
        info = ttk.Label(tok, text=" (?)", style="Muted.TLabel", cursor="hand2")
        info.pack(side=self.S)
        Tooltip(info, T("tokens_tip"))
        sh = ttk.Frame(body, style="Card.TFrame")
        sh.pack(fill="x", pady=(4, 2))
        ttk.Label(sh, text=T("suggested"), style="CardBold.TLabel").pack(side=self.S)
        ttk.Button(sh, text="↻ " + T("more_sugg"), style="Chip.TButton",
                   command=lambda: self.show_suggestions(shuffle=True)).pack(side=self.O)
        self.sugg_box = tk.Frame(body, bg=CARD)
        self.sugg_box.pack(fill="both", expand=True)
        btns = ttk.Frame(body, style="Card.TFrame")
        btns.pack(fill="x", pady=(8, 0))
        ttk.Button(btns, text=T("save_q"), style="Accent.TButton", command=self.commit_qa).pack(side=self.S)
        ttk.Button(btns, text=T("delete"), style="Danger.TButton", command=self.delete_qa).pack(side=self.O)
        items = self.store["chat"].get(lang, [])
        if self.qa_index is None and items:
            self.qa_index = 0
        self.refresh_qa()
        self.load_qa()

    def qa_items(self):
        out = []
        for i, it in enumerate(self.store["chat"].get(self.chat_lang, [])):
            q = it.get("q", [])
            out.append({"key": i, "title": (q[0] if q else "?")[:34], "icon": "?", "icon_bg": pal("blue"),
                        "subtitle": T("q_count", a=len(q), b=len(it.get("a", [])))})
        return out

    def refresh_qa(self):
        if getattr(self, "qa_cards", None) and self.qa_cards.winfo_exists():
            self.qa_cards.set_items(self.qa_items(), self.qa_index)

    def load_qa(self):
        items = self.store["chat"].get(self.chat_lang, [])
        it = items[self.qa_index] if self.qa_index is not None and self.qa_index < len(items) else {"q": [], "a": []}
        self.set_text(self.qa_q, "\n".join(it.get("q", [])))
        self.set_text(self.qa_a, "\n".join(it.get("a", [])))
        self.qa_loaded = (self.qa_q.get("1.0", "end"), self.qa_a.get("1.0", "end"))
        self.show_suggestions()

    def select_qa(self, i):
        self.commit_qa(quiet=True)
        self.qa_index = i
        self.refresh_qa()
        self.load_qa()

    def new_qa(self):
        self.commit_qa(quiet=True)
        self.qa_index = None
        self.refresh_qa()
        self.load_qa()
        self.qa_q.focus_set()

    def commit_qa(self, quiet=False):
        if not getattr(self, "qa_q", None) or not self.qa_q.winfo_exists():
            return
        raw = (self.qa_q.get("1.0", "end"), self.qa_a.get("1.0", "end"))
        if quiet and raw == getattr(self, "qa_loaded", None):
            return
        q = [l.strip() for l in raw[0].splitlines() if l.strip()]
        a = [l.strip() for l in raw[1].splitlines() if l.strip()]
        if not q or not a:
            if not quiet:
                self.toast(T("q_empty"), BAD)
            return
        items = self.store["chat"].setdefault(self.chat_lang, [])
        if self.qa_index is not None and self.qa_index < len(items):
            items[self.qa_index] = {"q": q, "a": a}
        else:
            items.insert(0, {"q": q, "a": a})
            self.qa_index = 0
        self.qa_loaded = raw
        self.save(quiet=quiet)
        self.refresh_qa()

    def delete_qa(self):
        items = self.store["chat"].get(self.chat_lang, [])
        if self.qa_index is None or self.qa_index >= len(items):
            self.load_qa()
            return
        q = items[self.qa_index].get("q", ["?"])
        if not messagebox.askyesno(T("delete"), T("confirm_delete", n=q[0] if q else "?"), parent=self.root):
            return
        del items[self.qa_index]
        self.qa_index = min(self.qa_index, len(items) - 1) if items else None
        self.save()
        self.refresh_qa()
        self.load_qa()

    def schedule_suggestions(self):
        if self.sugg_job:
            self.root.after_cancel(self.sugg_job)
        self.sugg_job = self.root.after(350, self.show_suggestions)

    def show_suggestions(self, shuffle=False):
        self.sugg_job = None
        if not getattr(self, "sugg_box", None) or not self.sugg_box.winfo_exists():
            return
        for w in self.sugg_box.winfo_children():
            w.destroy()
        lang = self.chat_lang
        have = [l.strip() for l in self.qa_a.get("1.0", "end").splitlines() if l.strip()]
        for s in suggest_replies(self.qa_q.get("1.0", "end"), lang, exclude=have, k=5, shuffle=shuffle):
            row = tk.Label(self.sugg_box, text=("+  " + s) if lang == "en" else (s + "  +"), bg=ACCENT_SOFT, fg=TEXT,
                           font=SMALL_FONT, anchor="e" if lang == "ar" else "w", padx=10, pady=4, cursor="hand2",
                           justify="right" if lang == "ar" else "left", wraplength=420)
            row.pack(fill="x", pady=2)
            row.bind("<Enter>", lambda e, w=row: w.config(bg=ROW_SEL))
            row.bind("<Leave>", lambda e, w=row: w.config(bg=ACCENT_SOFT))
            row.bind("<Button-1>", lambda e, s=s: self.add_suggestion(s))

    def add_suggestion(self, s):
        cur = self.qa_a.get("1.0", "end").rstrip("\n")
        self.set_text(self.qa_a, (cur + "\n" if cur.strip() else "") + s)
        self.show_suggestions()

    def insert_token(self, s):
        self.qa_a.insert("insert", s)
        self.qa_a.focus_set()

    def test_chat(self):
        msg = self.test_entry.get().strip()
        if not msg:
            return
        self.commit_qa(quiet=True)
        raw = chat_reply(self.store["chat"], msg, self.chat_lang)
        text, actions = render_reply(raw, self.selected_char, mood_title(self.mood, self.chat_lang))
        out = T("reply_is", r=text)
        if actions:
            out += T("action_is", a=", ".join(actions))
        self.test_reply.config(text=out)

    def suggest_questions(self):
        lang = self.chat_lang
        cur = parse_questions(self.q_text.get("1.0", "end"))
        have = {q[0] for q in cur}
        new = [q for q in QUESTION_BANK[lang] if q[0] not in have][:3]
        if not new:
            self.toast(T("nothing_new"), BAD)
            return
        self.set_text(self.q_text, "\n".join(" | ".join(q) for q in cur + new))

    def suggest_lines(self):
        lang = self.chat_lang
        cur = [l.strip() for l in self.lines_text.get("1.0", "end").splitlines() if l.strip()]
        new = [l for l in LINE_BANK[lang] if l not in cur][:5]
        if not new:
            self.toast(T("nothing_new"), BAD)
            return
        self.set_text(self.lines_text, "\n".join(cur + new))

    def save_chat_side(self):
        lang = self.chat_lang
        self.commit_qa(quiet=True)
        self.store["questions"][lang] = parse_questions(self.q_text.get("1.0", "end"))
        self.store["lines"][lang] = [l.strip() for l in self.lines_text.get("1.0", "end").splitlines() if l.strip()]
        self.save(quiet=True)
        self.toast(T("chat_saved", b=len(self.store["questions"][lang]), c=len(self.store["lines"][lang])))

    # ----- reminders and stats page -----
    def build_rem_page(self, f):
        lst, body = self.card(f, T("reminders"), T("rem_hint"), wrap=250)
        lst.config(width=290)
        lst.pack_propagate(False)
        lst.pack(side=self.S, fill="y", padx=(12, 0) if self.rtl else (0, 12))
        self.rem_cards = CardList(body, self.select_rem, height=300)
        self.rem_cards.pack(fill="both", expand=True)
        ttk.Button(body, text=T("new_rem"), style="Accent.TButton", command=self.new_rem).pack(fill="x", pady=(10, 0))

        st, sbody = self.card(f, T("stats"))
        st.config(width=420)
        st.pack_propagate(False)
        st.pack(side=self.O, fill="y", padx=(12, 0) if not self.rtl else (0, 12))
        grid = tk.Frame(sbody, bg=CARD)
        grid.pack(fill="x")
        self.stat_tiles = {}
        for i, (key, icon, col) in enumerate((("st_active", "⌨", pal("blue")), ("st_focus", "◎", pal("mauve")),
                                              ("st_focus_min", "◷", pal("green")), ("st_best", "☕", pal("peach")),
                                              ("st_chats", "✉", pal("pink")))):
            t = StatTile(grid, icon, T(key), col, self.rtl)
            t.grid(row=i // 2, column=(1 - i % 2) if self.rtl else i % 2, sticky="nsew", padx=3, pady=3)
            self.stat_tiles[key] = t
        grid.columnconfigure(0, weight=1, uniform="s")
        grid.columnconfigure(1, weight=1, uniform="s")
        ttk.Label(sbody, text=T("week"), style="CardBold.TLabel").pack(anchor=self.E, pady=(12, 4))
        self.week_cv = tk.Canvas(sbody, height=220, bg=CARD, highlightthickness=0)
        self.week_cv.pack(fill="both", expand=True)

        ed, body = self.card(f, None)
        ed.pack(side=self.S, fill="both", expand=True)
        self.r = {}
        ttk.Label(body, text=T("rem_text"), style="CardBold.TLabel").pack(anchor=self.E)
        self.r["text"] = ttk.Entry(body, justify=self.J)
        self.r["text"].pack(fill="x", pady=(2, 10))
        ttk.Label(body, text=T("rem_type"), style="CardBold.TLabel").pack(anchor=self.E)
        self.r["type"] = Segmented(body, [(v, lab("repeat", v)) for v in REPEATS], "daily", self.on_rem_type, small=True)
        self.r["type"].pack(anchor=self.E, pady=(2, 10))
        self.r_fields = ttk.Frame(body, style="Card.TFrame")
        self.r_fields.pack(fill="x")
        for r, (key, tkey) in enumerate((("time", "rem_time"), ("date", "rem_date"), ("every", "rem_every"))):
            lbl = ttk.Label(self.r_fields, text=T(tkey), style="Card.TLabel")
            ent = ttk.Entry(self.r_fields, width=14, justify="center")
            self.r[key] = ent
            self.r[key + "_lbl"] = lbl
            self.form_row_widgets(self.r_fields, r, lbl, ent)
        sw = ttk.Frame(body, style="Card.TFrame")
        sw.pack(fill="x", pady=(8, 0))
        self.r_on = Switch(sw, True)
        self.r_on.pack(side=self.S)
        ttk.Label(sw, text=T("rem_on"), style="Card.TLabel").pack(side=self.S, padx=8)
        ttk.Button(body, text=T("save_rem"), style="Accent.TButton", command=self.save_rem).pack(fill="x",
                                                                                                  pady=(14, 4))
        btns = ttk.Frame(body, style="Card.TFrame")
        btns.pack(fill="x")
        ttk.Button(btns, text=T("test_rem"), command=self.test_rem).pack(side=self.S, fill="x", expand=True)
        ttk.Button(btns, text=T("delete"), style="Danger.TButton", command=self.delete_rem).pack(
            side=self.S, fill="x", expand=True, padx=(6, 0) if not self.rtl else (0, 6))
        self.rem_index = 0 if self.store["reminders"] else None
        self.refresh_reminders()
        self.load_rem()

    def form_row_widgets(self, parent, row, label, widget):
        lc, wc = (1, 0) if self.rtl else (0, 1)
        label.grid(row=row, column=lc, sticky=self.E, padx=(10, 0) if self.rtl else (0, 10), pady=4)
        widget.grid(row=row, column=wc, sticky=self.E, pady=4)

    def rem_items(self):
        items = []
        for i, r in enumerate(self.store.get("reminders", [])):
            if r["type"] == "every":
                sub = T("rem_every") + f": {r['every']}"
            elif r["type"] == "once":
                sub = f"{r.get('date', '')} {r.get('time', '')}"
            else:
                sub = lab("repeat", "daily").split(" ")[0] + f" {r.get('time', '')}"
            items.append({"key": i, "title": (r["text"] or "...")[:34], "subtitle": sub,
                          "icon": "⏰", "icon_bg": pal("peach") if r.get("on") else pal("overlay0"),
                          "switch": (r.get("on", True), lambda v, i=i: self.toggle_rem(i, v))})
        return items

    def refresh_reminders(self):
        if getattr(self, "rem_cards", None) and self.rem_cards.winfo_exists():
            self.rem_cards.set_items(self.rem_items(), self.rem_index)

    def toggle_rem(self, i, value):
        rems = self.store["reminders"]
        if i < len(rems):
            rems[i]["on"] = bool(value)
            rems[i]["_start"] = time.time()
            self.save(quiet=True)
            self.refresh_reminders()

    def select_rem(self, i):
        self.rem_index = i
        self.refresh_reminders()
        self.load_rem()

    def on_rem_type(self, v):
        for key in ("time", "date", "every"):
            show = (key == "time" and v in ("daily", "once")) or (key == "date" and v == "once") or \
                   (key == "every" and v == "every")
            for w in (self.r[key], self.r[key + "_lbl"]):
                if show:
                    w.grid()
                else:
                    w.grid_remove()

    def load_rem(self):
        rems = self.store["reminders"]
        r = rems[self.rem_index] if self.rem_index is not None and self.rem_index < len(rems) else \
            {"text": "", "type": "daily", "time": "", "date": time.strftime("%Y-%m-%d"), "every": 60, "on": True}
        for key in ("text", "time", "date"):
            self.r[key].delete(0, "end")
            self.r[key].insert(0, r.get(key, ""))
        self.r["every"].delete(0, "end")
        self.r["every"].insert(0, str(r.get("every", 60)))
        self.r["type"].value = r["type"]
        self.r["type"].paint()
        self.on_rem_type(r["type"])
        self.r_on.value = bool(r.get("on", True))
        self.r_on.draw()

    def rem_from_form(self):
        text = self.r["text"].get().strip()
        if not text:
            self.toast(T("rem_empty"), BAD)
            return None
        kind = self.r["type"].value
        r = {"text": text, "type": kind, "time": self.r["time"].get().strip(), "date": self.r["date"].get().strip(),
             "every": self.r["every"].get().strip() or "60", "on": self.r_on.value}
        if kind in ("daily", "once") and not parse_clock(r["time"]):
            self.toast(T("rem_bad_time"), BAD)
            return None
        if kind == "once" and not parse_date(r["date"]):
            self.toast(T("rem_bad_date"), BAD)
            return None
        if kind == "every":
            try:
                float(r["every"])
            except ValueError:
                self.toast(T("need_number"), BAD)
                return None
        return norm_reminder(r)

    def new_rem(self):
        self.rem_index = None
        self.refresh_reminders()
        self.load_rem()
        self.r["text"].focus_set()

    def save_rem(self):
        r = self.rem_from_form()
        if r is None:
            return
        r["_start"] = time.time()
        rems = self.store["reminders"]
        if self.rem_index is not None and self.rem_index < len(rems):
            rems[self.rem_index] = r
        else:
            rems.append(r)
            self.rem_index = len(rems) - 1
        self.save(quiet=True)
        self.refresh_reminders()
        self.toast(T("rem_saved"))

    def test_rem(self):
        r = self.rem_from_form()
        if r is None:
            return
        if not self.pets:
            self.toast(T("no_pets"), BAD)
            return
        self.fire_reminder(r)

    def delete_rem(self):
        rems = self.store["reminders"]
        if self.rem_index is None or self.rem_index >= len(rems):
            self.load_rem()
            return
        if not messagebox.askyesno(T("delete"), T("confirm_delete", n=rems[self.rem_index]["text"][:30]),
                                   parent=self.root):
            return
        del rems[self.rem_index]
        self.rem_index = min(self.rem_index, len(rems) - 1) if rems else None
        self.save(quiet=True)
        self.refresh_reminders()
        self.load_rem()

    def fmt_hm(self, seconds):
        m = int(seconds // 60)
        return T("hm", h=m // 60, m=m % 60)

    def update_stats(self):
        if not getattr(self, "stat_tiles", None) or not self.week_cv.winfo_exists():
            return
        day = stats_today(self.store)
        self.stat_tiles["st_active"].set(self.fmt_hm(day.get("active", 0)))
        self.stat_tiles["st_focus"].set(str(int(day.get("focus", 0))))
        self.stat_tiles["st_focus_min"].set(str(int(day.get("focus_min", 0))))
        self.stat_tiles["st_best"].set(str(best_score(self.store)))
        self.stat_tiles["st_chats"].set(str(int(day.get("chats", 0))))
        c = self.week_cv
        c.delete("all")
        w = max(int(c.winfo_width()), 300)
        h = max(int(c.winfo_height()), 180)
        days = [time.time() - 86400 * k for k in range(6, -1, -1)]
        vals = [self.store["stats"].get(today_key(t), {}).get("active", 0) / 3600 for t in days]
        top = max(vals + [1.0])
        top = math.ceil(top)
        if self.rtl:
            days, vals = days[::-1], vals[::-1]
        left, right, y_top, y_base = 34, 10, 16, h - 30
        if self.rtl:
            left, right = 10, 34
        for k in range(top + 1):                         # light grid lines with hours
            yy = y_base - (y_base - y_top) * k / top
            c.create_line(left, yy, w - right, yy, fill=_hexmix(CARD, MUTED, 0.18), dash=(2, 4))
            c.create_text(w - right + 6 if self.rtl else left - 6, yy, text=f"{k}", font=SMALL_FONT, fill=MUTED,
                          anchor="w" if self.rtl else "e")
        bw = (w - left - right) / 7
        short = ["اتنين", "تلات", "أربع", "خميس", "جمعة", "سبت", "حد"] if self.rtl else \
            ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]
        for k, (t, v) in enumerate(zip(days, vals)):
            x0 = left + k * bw + bw * 0.22
            x1 = left + (k + 1) * bw - bw * 0.22
            bh = (y_base - y_top) * v / top
            today = today_key(t) == today_key()
            col = ACCENT if today else _hexmix(CARD, ACCENT, 0.4)
            if bh > 1:
                round_rect(c, x0, y_base - bh, x1, y_base, min(8, (x1 - x0) / 2), fill=col, outline="")
            if v > 0:
                c.create_text((x0 + x1) / 2, y_base - bh - 9, text=f"{v:.1f}", font=SMALL_FONT, fill=MUTED)
            c.create_text((x0 + x1) / 2, y_base + 13, text=short[time.localtime(t).tm_wday],
                          font=("Segoe UI Semibold", 9) if today else SMALL_FONT, fill=ACCENT if today else TEXT)
        c.create_line(left, y_base, w - right, y_base, fill=_hexmix(CARD, MUTED, 0.4))

    # ----- settings page -----
    def build_settings_page(self, f):
        sf = ScrollFrame(f, bg=BG)
        sf.pack(fill="both", expand=True)
        f = sf.inner
        cols = [ttk.Frame(f), ttk.Frame(f), ttk.Frame(f)]
        for i, col in enumerate(cols):
            col.pack(side=self.S, fill="both", expand=True,
                     padx=0 if i == 0 else ((0, 12) if self.rtl else (12, 0)))

        lg, body = self.card(cols[0], T("language"), T("lang_hint"))
        lg.pack(fill="x", pady=(0, 12))
        Segmented(body, [("ar", "عربي"), ("en", "English")], LANG, self.set_language).pack(anchor=self.E)
        Segmented(body, [("light", "☀ " + T("light")), ("dark", "☾ " + T("dark"))], THEME, self.set_theme).pack(
            anchor=self.E, pady=(8, 0))
        sp, body = self.card(cols[0], T("speak"), T("speak_hint"), wrap=280)
        sp.pack(fill="x", pady=(0, 12))
        self.speech_switch(body).pack(anchor=self.E)
        yo, body = self.card(cols[0], T("you"))
        yo.pack(fill="x", pady=(0, 12))
        ttk.Label(body, text=T("your_name"), style="Card.TLabel", wraplength=280, justify=self.J).pack(anchor=self.E)
        self.user_e = ttk.Entry(body, justify=self.J)
        self.user_e.insert(0, self.store.get("user_name", ""))
        self.user_e.pack(fill="x", pady=(4, 0))
        self.user_e.bind("<FocusOut>", lambda e: self.set_user_name())
        self.user_e.bind("<Return>", lambda e: self.set_user_name())
        ai, body = self.card(cols[0], T("ai_title"), T("ai_hint"), wrap=290)
        ai.pack(fill="x", pady=(0, 12))
        prow = ttk.Frame(body, style="Card.TFrame")
        prow.pack(fill="x")
        Segmented(prow, [("gemini", "Gemini"), ("claude", "Claude")], self.store.get("ai_provider", "gemini"),
                  lambda v: self.set_setting("ai_provider", v), small=True).pack(anchor=self.E)
        self.ai_e = ttk.Entry(body, justify="left", show="•")
        self.ai_e.insert(0, self.store.get("ai_key", ""))
        self.ai_e.pack(fill="x", pady=(6, 0))
        save_key = lambda e=None: (self.set_setting("ai_key", self.ai_e.get().strip()), self.toast(T("ai_saved")))
        self.ai_e.bind("<Return>", save_key)
        self.ai_e.bind("<FocusOut>", lambda e: self.store.__setitem__("ai_key", self.ai_e.get().strip()))
        ttk.Button(body, text=T("save"), command=save_key).pack(anchor=self.E, pady=(6, 0))
        run, body = self.card(cols[0], T("run"))
        run.pack(fill="x", pady=(0, 12))
        self.switch_row(body, T("open_start"), self.store.get("start_on_open", True),
                        lambda v: self.set_setting("start_on_open", v))
        r = self.switch_row(body, T("win_start"), startup_enabled() if sys.platform == "win32" else False,
                            self.set_win_startup)
        if sys.platform != "win32":
            for w in r.winfo_children():
                if isinstance(w, Switch):
                    w.unbind("<Button-1>")
        ttk.Label(body, text=T("hotkey"), style="Muted.TLabel", wraplength=280, justify=self.J).pack(
            anchor=self.E, pady=(4, 0))

        bh, body = self.card(cols[1], T("behave"))
        bh.pack(fill="x", pady=(0, 12))
        for key, tkey in (("wander", "wander"), ("hide_fullscreen", "hide_fs"), ("climb", "climb"),
                          ("follow_mouse", "follow_mouse"), ("all_screens", "all_screens"), ("sounds", "sounds")):
            row = self.switch_row(body, T(tkey), self.store.get(key, key != "all_screens"),
                                  lambda v, k=key: self.set_setting(k, v))
            for w in row.winfo_children():
                if isinstance(w, ttk.Label):
                    w.config(wraplength=250, justify=self.J)
        row = ttk.Frame(body, style="Card.TFrame")
        row.pack(anchor=self.E, pady=(8, 0))
        ttk.Label(row, text=T("size"), style="Card.TLabel").pack(side=self.S, padx=(0, 8) if not self.rtl else (8, 0))
        Segmented(row, [(v, lab("size", v)) for v in SIZES], str(self.store.get("size", 4)), self.set_size,
                  small=True).pack(side=self.S)
        po, body = self.card(cols[1], T("pomodoro"))
        po.pack(fill="x", pady=(0, 12))
        for key, tkey, hi in (("focus_min", "focus_min", 240), ("break_min", "break_min", 60), ("rounds", "rounds", 12)):
            self.num_row(body, key, tkey, hi)
        sn, body = self.card(cols[1], T("season"), T("season_hint"), wrap=280)
        sn.pack(fill="x", pady=(0, 12))
        self.season_box = Choice(body, SEASONS, labels("season"), command=self.set_season, width=14)
        self.season_box.set_value(self.store.get("season", "auto"))
        self.season_box.pack(anchor=self.E)

        qs, body = self.card(cols[2], T("q_music"))
        qs.pack(fill="x", pady=(0, 12))
        for key, tkey in (("question_every", "q_every"), ("greet_every", "greet_every")):
            self.num_row(body, key, tkey, 240, low=0)
        row = ttk.Frame(body, style="Card.TFrame")
        row.pack(anchor=self.E, pady=(10, 3))
        ttk.Label(row, text=T("music_detect"), style="Card.TLabel").pack(side=self.S)
        Segmented(row, [(v, lab("music", v)) for v in MUSIC_DETECT], self.store.get("music_detect", "auto"),
                  lambda v: self.set_setting("music_detect", v), small=True).pack(side=self.S, padx=8)
        bk, body = self.card(cols[2], T("backups"), T("backup_note"), wrap=280)
        bk.pack(fill="x", pady=(0, 12))
        brow = ttk.Frame(body, style="Card.TFrame")
        brow.pack(fill="x")
        ttk.Button(brow, text=T("backup_now"), command=self.backup_now).pack(side=self.S, fill="x", expand=True)
        ttk.Button(brow, text=T("restore"), command=self.restore_backup).pack(side=self.S, fill="x", expand=True,
                                                                              padx=(6, 0) if not self.rtl else (0, 6))
        mv, body = self.card(cols[2], T("move_title"), T("move_hint"), wrap=280)
        mv.pack(fill="x", pady=(0, 12))
        ttk.Button(body, text=T("move_export"), style="Accent.TButton", command=self.export_all).pack(fill="x")
        ttk.Button(body, text=T("move_import"), command=self.import_all).pack(fill="x", pady=(6, 0))
        ab, body = self.card(cols[1], T("about"))
        ab.pack(fill="x", pady=(0, 12))
        ttk.Label(body, text=APP_NAME, style="CardBold.TLabel").pack(anchor=self.E)
        ttk.Label(body, text=T("copy_title") + "\n" + T("copy_line", y=time.localtime().tm_year),
                  style="Muted.TLabel", wraplength=280, justify=self.J).pack(anchor=self.E, pady=(2, 6))
        ttk.Button(body, text=T("copy_h"), command=self.show_guide).pack(anchor=self.E)
        ex, body = self.card(cols[2], T("extras"))
        ex.pack(fill="x")
        for ok, tkey, cmd in ((AudioUtilities is not None, "e_music", "pip install pycaw"),
                              (Image is not None, "e_photo", "pip install pillow"),
                              (cv2 is not None, "e_face", "pip install opencv-python"),
                              (pystray is not None and Image is not None, "e_tray", "pip install pystray pillow"),
                              (has_module("pypdf"), "e_pdf", "pip install pypdf"),
                              (has_module("zoneinfo") and has_module("tzdata") or sys.platform != "win32", "e_tz",
                               "pip install tzdata"),
                              (has_module("sympy"), "e_math", "pip install sympy")):
            rr = ttk.Frame(body, style="Card.TFrame")
            rr.pack(anchor=self.E, pady=2)
            dot = tk.Canvas(rr, width=12, height=12, bg=CARD, highlightthickness=0)
            dot.create_oval(2, 2, 11, 11, fill=GOOD if ok else WARN, outline="")
            dot.pack(side=self.S, padx=(0, 6) if not self.rtl else (6, 0))
            ttk.Label(rr, text=T(tkey), style="Card.TLabel").pack(side=self.S)
            ttk.Label(rr, text=T("available") if ok else cmd, style="Muted.TLabel").pack(side=self.S, padx=8)
        self.missing_extras = [cmd for ok, _k, cmd in ((AudioUtilities is not None, "", "pycaw"),
                                                        (Image is not None, "", "pillow"),
                                                        (pystray is not None, "", "pystray"),
                                                        (has_module("pypdf"), "", "pypdf"),
                                                        (has_module("tzdata") or sys.platform != "win32", "", "tzdata"),
                                                        (has_module("sympy"), "", "sympy")) if not ok]
        if self.missing_extras and not getattr(sys, "frozen", False):
            ttk.Button(body, text=T("install_extras"), style="Accent.TButton", command=self.install_extras).pack(
                anchor=self.E, pady=(10, 0))
        if sys.platform in ("win32", "darwin"):
            ttk.Button(body, text=T("open_folder"), command=lambda: (os.startfile(DATA_DIR) if IS_WIN else subprocess.Popen(["open", DATA_DIR]))).pack(anchor=self.E,
                                                                                             pady=(10, 0))
        ttk.Label(body, text=T("privacy"), style="Muted.TLabel", wraplength=280, justify=self.J).pack(
            anchor=self.E, pady=(6, 0))
        ttk.Label(body, text=T("files_note"), style="Muted.TLabel", wraplength=280, justify=self.J).pack(
            anchor=self.E, pady=(6, 0))
        ttk.Label(body, text=T("exe_note"), style="Muted.TLabel", wraplength=280, justify=self.J).pack(
            anchor=self.E, pady=(2, 0))

    def interval_row(self, parent, key, tkey, lang_key):
        """'Every N minutes' + which language (speaking language / Arabic / English / both)."""
        row = ttk.Frame(parent, style="Card.TFrame")
        row.pack(fill="x", pady=(8, 0))
        var = tk.StringVar(value=fmt_num(self.store.get(key, 0) or 0))

        def commit(_=None):
            try:
                v = max(0.0, min(600.0, float(var.get() or 0)))
            except ValueError:
                self.toast(T("need_number"), BAD)
                return
            self.store[key] = v
            if key == "question_every":
                self.next_question = time.time() + self.question_gap()
            for p in self.pets.values():
                p.next_line = time.time() + 5
            self.save(quiet=True)
            self.toast(T("saved_every", n=fmt_num(v)) if v else T("off_every"))
        sb = ttk.Spinbox(row, from_=0, to=600, increment=1, textvariable=var, width=5, justify="center",
                         command=commit)
        sb.pack(side=self.O)
        sb.bind("<FocusOut>", commit)
        sb.bind("<Return>", commit)
        ttk.Label(row, text=T(tkey), style="Card.TLabel").pack(side=self.S)
        Segmented(parent, [("speech", T("lang_speech")), ("ar", "عربي"), ("en", "English"), ("both", T("lang_both"))],
                  self.store.get(lang_key, "speech"), lambda v: self.set_setting(lang_key, v), small=True).pack(
            anchor=self.E, pady=(6, 0))

    def num_row(self, parent, key, tkey, hi, low=1):
        var = tk.StringVar(value=fmt_num(self.store.get(key, 0) or 0))
        self.num_vars[key] = (var, low, hi)
        row = ttk.Frame(parent, style="Card.TFrame")
        row.pack(anchor=self.E, pady=3, fill="x")
        sb = ttk.Spinbox(row, from_=low, to=hi, increment=1, textvariable=var, width=5, justify="center",
                         command=lambda k=key: self.set_num(k))
        sb.pack(side=self.O)
        ttk.Label(row, text=T(tkey), style="Card.TLabel", wraplength=220, justify=self.J).pack(side=self.S)
        sb.bind("<FocusOut>", lambda e, k=key: self.set_num(k))
        sb.bind("<Return>", lambda e, k=key: self.set_num(k))

    def refresh_night_sum(self):
        lbl = getattr(self, "night_sum", None)
        if lbl is None or not lbl.winfo_exists():
            return
        a = int(self.store.get("night_from", 22) or 0)
        b = int(self.store.get("night_to", 6) or 0)
        lbl.config(text=T("night_sum", a=f"{a:02d}:00", b=f"{b:02d}:00"))

    def set_num(self, key):
        var, low, hi = self.num_vars[key]
        try:
            v = max(low, min(hi, float(var.get() or 0)))
        except ValueError:
            self.toast(T("need_number"), BAD)
            return
        self.store[key] = int(v) if key in ("focus_min", "break_min", "rounds", "cold_c", "night_from",
                                            "night_to") else v
        if key in ("night_from", "night_to"):
            self.refresh_night_sum()
        if key == "question_every":
            self.next_question = time.time() + self.question_gap()
        if key == "greet_every":
            self.next_greet = time.time() + self.greet_gap()
        self.save()

    def set_user_name(self):
        v = self.user_e.get().strip()
        if v != self.store.get("user_name", ""):
            self.store["user_name"] = v
            self.save()

    def set_season(self, v):
        self.store["season"] = v
        self.season = season_now(self.store)
        self.save()
        if self.season and self.pets:
            random.choice(list(self.pets.values())).say(say_line(self.season, self.store), 4)

    def backup_now(self):
        try:
            self.save(quiet=True)
            make_backup(force=True)
            self.toast(T("backup_done"))
        except Exception as e:
            self.toast(T("cant_save", e=e), BAD)

    def restore_backup(self):
        path = filedialog.askopenfilename(parent=self.root, initialdir=BACKUP_DIR if os.path.isdir(BACKUP_DIR) else HERE,
                                          filetypes=[("JSON", "*.json")])
        if not path or not messagebox.askyesno(T("restore"), T("restore_confirm"), parent=self.root):
            return
        try:
            _read_json(path)
            self.save(quiet=True)
            make_backup(force=True)
            with open(path, "rb") as src, open(DATA_PATH + ".tmp", "wb") as dst:
                dst.write(src.read())
            os.replace(DATA_PATH + ".tmp", DATA_PATH)
        except Exception:
            self.toast(T("bad_file"), BAD)
            return
        self.stop_pets()
        self.store = load_store()
        set_lang(self.store.get("lang", "ar"))
        apply_store_look(self.store)
        self.setup_style()
        self.selected_char = self.store["active"]
        self.selected_mood = 0
        self.manual = None
        self.build_ui()
        if self.store.get("start_on_open", True):
            self.start_pets()
        self.toast(T("restored"))

    def set_setting(self, key, value):
        self.store[key] = value
        self.save()

    # ----- v16: move every setting to another computer -----
    def export_all(self):
        self.save(quiet=True)
        name = f"pixelpal_settings_{time.strftime('%Y%m%d')}.json"
        path = filedialog.asksaveasfilename(parent=self.root, defaultextension=".json", initialfile=name,
                                            filetypes=[("Pixel Pal", "*.json")])
        if not path:
            return
        data = copy.deepcopy(self.store)
        data["ai_key"] = ""
        try:
            with open(path, "w", encoding="utf-8") as fh:
                json.dump({"pixel_pal": "settings", "app": APP_VERSION, "version": STORE_VERSION,
                           "exported": time.strftime("%Y-%m-%d %H:%M"), "data": data}, fh, ensure_ascii=False, indent=1)
            self.toast(T("move_done", p=os.path.basename(path)))
        except OSError as e:
            self.toast(T("cant_save", e=e), BAD)

    def import_all(self, path=None):
        path = path or filedialog.askopenfilename(parent=self.root, filetypes=[("Pixel Pal", "*.json")])
        if not path:
            return False
        try:
            pack = _read_json(path)
            data = pack.get("data") if isinstance(pack, dict) and pack.get("pixel_pal") == "settings" else None
            if not isinstance(data, dict) or not isinstance(data.get("characters"), dict):
                raise ValueError
        except Exception:
            self.toast(T("move_bad"), BAD)
            return False
        if not messagebox.askyesno(T("move_import"), T("move_confirm"), parent=self.root):
            return False
        data["ai_key"] = self.store.get("ai_key", "")
        try:
            self.save(quiet=True)
            make_backup(force=True)
            with open(DATA_PATH + ".tmp", "w", encoding="utf-8") as fh:
                json.dump(data, fh, ensure_ascii=False)
            os.replace(DATA_PATH + ".tmp", DATA_PATH)
        except OSError as e:
            self.toast(T("cant_save", e=e), BAD)
            return False
        self.stop_pets()
        self.store = load_store()
        set_lang(self.store.get("lang", "ar"))
        apply_store_look(self.store)
        self.setup_style()
        self.selected_char = self.store["active"]
        self.selected_mood = 0
        self.manual = None
        self.build_ui()
        if self.store.get("start_on_open", True):
            self.start_pets()
        self.toast(T("move_ok"))
        return True

    # ----- v16: student mode (news + calendar) -----
    def student_window(self):
        top = tk.Toplevel(self.root)
        top.title(T("st_title"))
        top.configure(bg=BG)
        top.transient(self.root)
        wrap = ttk.Frame(top, padding=16)
        wrap.pack(fill="both", expand=True)
        card, body = self.card(wrap, T("st_title"), T("add_student"), wrap=420)
        card.pack(fill="both", expand=True)
        self.switch_row(body, T("ad_student"), self.addon("student"), lambda v: self.set_addon("student", v))
        self.switch_row(body, T("st_morning"), self.store.get("news_on", False),
                        lambda v: self.set_store("news_on", v))
        ttk.Label(body, text=T("st_news"), style="CardBold.TLabel").pack(anchor=self.E, pady=(10, 2))
        ne = ttk.Entry(body, width=52, justify="left")
        ne.insert(0, self.store.get("news_url", ""))
        ne.pack(fill="x")
        ttk.Label(body, text=T("st_news_hint"), style="Muted.TLabel").pack(anchor=self.E)
        ttk.Label(body, text=T("st_ics"), style="CardBold.TLabel").pack(anchor=self.E, pady=(10, 2))
        ie = ttk.Entry(body, width=52, justify="left")
        ie.insert(0, self.store.get("ics_url", ""))
        ie.pack(fill="x")
        ttk.Label(body, text=T("st_ics_hint"), style="Muted.TLabel", wraplength=420, justify=self.J).pack(
            anchor=self.E)

        def save_(e=None):
            self.store["news_url"] = ne.get().strip()
            self.store["ics_url"] = ie.get().strip()
            self.news_cache = None
            self.cal_cache = None
            self.save(quiet=True)
            self.toast(T("st_saved"))
        ttk.Button(body, text=T("st_save"), style="Accent.TButton", command=save_).pack(fill="x", pady=(10, 4))
        row = ttk.Frame(body, style="Card.TFrame")
        row.pack(fill="x")
        ttk.Button(row, text=T("st_tell_news"), command=lambda: (save_(), self.tell_news())).pack(
            side=self.S, fill="x", expand=True)
        ttk.Button(row, text=T("st_tell_cal"), command=lambda: (save_(), self.tell_calendar())).pack(
            side=self.S, fill="x", expand=True, padx=(6, 0) if not self.rtl else (0, 6))

    def get_news(self, done):
        """Calls done(list or None) on the Tk thread; headlines are kept for 30 minutes."""
        cache = getattr(self, "news_cache", None)
        if cache and time.time() - cache[0] < 1800:
            done(cache[1])
            return
        box = {}
        url = news_url_for(speech(self.store), self.store.get("news_url", ""))

        def work():
            try:
                box["r"] = fetch_news(url)
            except Exception:
                box["r"] = None

        def wait():
            if "r" not in box:
                self.root.after(300, wait)
                return
            if box["r"]:
                self.news_cache = (time.time(), box["r"])
            done(box["r"])
        threading.Thread(target=work, daemon=True).start()
        wait()

    def get_calendar(self, done):
        url = self.store.get("ics_url", "").strip()
        if not url:
            done(None)
            return
        cache = getattr(self, "cal_cache", None)
        if cache and time.time() - cache[0] < 1800:
            done(cache[1])
            return
        box = {}

        def work():
            try:
                box["r"] = parse_ics(http_text(url.replace("webcal://", "https://"), 15))
            except Exception:
                box["r"] = None

        def wait():
            if "r" not in box:
                self.root.after(300, wait)
                return
            if box["r"] is not None:
                self.cal_cache = (time.time(), box["r"])
            done(box["r"])
        threading.Thread(target=work, daemon=True).start()
        wait()

    def news_text(self, items, n=3):
        ar = speech(self.store) == "ar"
        if not items:
            return "مقدرتش أجيب الأخبار دلوقتي، اتأكد من النت 📶" if ar else "Couldn't get the news right now 📶"
        lines = [f"{i + 1}. {t}" for i, (t, src) in enumerate(items[:n])]
        return ("📰 أهم الأخبار:\n" if ar else "📰 Top headlines:\n") + "\n".join(lines)

    def cal_text(self, events):
        ar = speech(self.store) == "ar"
        if events is None:
            return ("حط رابط الكالندر في «وضع الطالب» من صفحة الإضافات 📅" if ar
                    else "Add your calendar link in «Student mode» on the Add-ons page 📅")
        today_end = time.mktime(time.localtime()[:3] + (23, 59, 59, 0, 0, -1))
        todays = [e for e in events if e[0] <= today_end]
        if not todays:
            return "مفيش مواعيد النهارده في الكالندر 🎉" if ar else "No events today 🎉"
        parts = []
        for t, allday, title, place in todays[:5]:
            when = ("طول اليوم" if ar else "all day") if allday else fmt_clock(t, ar)
            parts.append(f"• {when}: {title}" + (f" ({place})" if place else ""))
        return ("📅 مواعيدك النهارده:\n" if ar else "📅 Today:\n") + "\n".join(parts)

    def tell_news(self, pet=None):
        p = self.pick_pet(pet)
        if not p:
            return
        p.say(T("st_loading"), 3, kind="info")
        self.get_news(lambda items: (not p.stopped) and p.say(self.news_text(items), 14, kind="info"))

    def tell_calendar(self, pet=None):
        p = self.pick_pet(pet)
        if not p:
            return
        self.get_calendar(lambda ev: (not p.stopped) and p.say(self.cal_text(ev), 12, kind="info"))

    def student_tick(self, now):
        if not self.addon("student") or not self.pets or now - getattr(self, "app_start", now) < 40:
            return
        lt = time.localtime(now)
        today = today_key(now)
        idle = self.ctx.get("idle", 0) if isinstance(getattr(self, "ctx", None), dict) else 0
        if (self.store.get("news_on") and self.store.get("last_news") != today and 7 <= lt.tm_hour < 13
                and idle < 60 and self.phase != "focus" and not self.game):
            self.store["last_news"] = today
            self.save(quiet=True)
            p = self.pick_pet()
            if p:
                ar = speech(self.store) == "ar"
                p.ask_choices("📰 تحب أقولك أهم أخبار النهارده؟" if ar else "📰 Want today's top headlines?",
                              ["آه" if ar else "Yes", "لا شكرا" if ar else "No thanks"],
                              lambda k, p=p: k == 0 and self.tell_news(p))
        if self.store.get("ics_url") and now >= getattr(self, "cal_next", 0):
            self.cal_next = now + 60

            def check(events):
                if not events:
                    return
                warned = getattr(self, "cal_warned", set())
                self.cal_warned = warned
                for t, allday, title, place in events:
                    key = (t, title)
                    if not allday and 0 < t - time.time() <= 600 and key not in warned:
                        warned.add(key)
                        p = self.pick_pet()
                        if p:
                            ar = speech(self.store) == "ar"
                            mins = max(1, int((t - time.time()) / 60))
                            p.reminder = (f"📅 بعد {say_duration(mins * 60)}: {title}" if ar
                                          else f"📅 In {say_duration(mins * 60, False)}: {title}")
                            p.wave_until = time.time() + 3
                            play_sound(self.store, "chime")
            self.get_calendar(check)

    def set_win_startup(self, value):
        try:
            set_startup(bool(value))
            self.toast(T("saved"))
        except OSError as e:
            self.toast(T("startup_err", e=e), BAD)

    def set_size(self, value):
        self.store["size"] = int(value)
        self.save()
        self.restart_pets()

    # ----- add-ons page -----
    def build_addons_page(self, f):
        a_sf = ScrollFrame(f, bg=BG, width=350)
        a_sf.pack(side=self.S, fill="y")
        a = a_sf.inner
        cpanel = ttk.Frame(f)
        cpanel.config(width=350)
        cpanel.pack_propagate(False)
        cpanel.pack(side=self.O, fill="y", padx=(12, 0) if not self.rtl else (0, 12))
        mid = ttk.Frame(f)
        mid.pack(side=self.S, fill="both", expand=True, padx=12)

        # city, weather and prayer
        cc, body = self.card(a, T("city"), T("city_hint"))
        cc.pack(fill="x")
        cur = self.store["city"]
        code = cur.get("country") or "EG"
        if code not in COUNTRY:
            code = "EG"
        self.city_country = code
        ordered = sorted(COUNTRIES, key=lambda c_: (c_[0] != "EG", c_[1] if self.rtl else c_[2]))
        clab = {c_[0]: (c_[1] if self.rtl else c_[2]) for c_ in ordered}
        ttk.Label(body, text=T("country"), style="CardBold.TLabel").pack(anchor=self.E, pady=(4, 2))
        self.country_box = Choice(body, [c_[0] for c_ in ordered], clab, command=self.pick_country, width=24,
                                  icons={c_[0]: "🌍" for c_ in ordered})
        self.country_box.set_value(code)
        self.country_box.pack(fill="x")
        ttk.Label(body, text=T("city_word"), style="CardBold.TLabel").pack(anchor=self.E, pady=(8, 2))
        self.city_box = Choice(body, ["__other__"], {}, command=self.pick_city, width=24)
        self.fill_cities(code)
        if cur.get("name_en") in self.city_box.vals:
            self.city_box.set_value(cur["name_en"])
        elif cur.get("name"):
            self.city_box.set(cur["name"])
        self.city_box.pack(fill="x")
        srow = ttk.Frame(body, style="Card.TFrame")
        srow.pack(fill="x", pady=(8, 0))
        ttk.Button(srow, text=T("search"), command=self.search_city).pack(side=self.O)
        self.city_entry = ttk.Entry(srow, justify=self.J)
        self.city_entry.pack(side=self.S, fill="x", expand=True, padx=(0, 6) if not self.rtl else (6, 0))
        self.city_entry.bind("<Return>", lambda e: self.search_city())
        self.city_msg = ttk.Label(body, text="", style="Muted.TLabel")
        self.city_msg.pack(anchor=self.E, pady=(4, 0))
        info = tk.Frame(body, bg=CARD)
        info.pack(fill="x", pady=(6, 0))
        self.addon_stats = {}
        for i, (key, icon, col) in enumerate((("weather_now", "☁", pal("sky")), ("next_prayer", "☪", pal("teal")))):
            t = StatTile(info, icon, T(key), col, self.rtl)
            t.pack(fill="x", pady=2)
            self.addon_stats[key] = t
        ttk.Button(body, text=T("update_now"), command=lambda: (self.refresh_weather(force=True),
                                                                self.toast(T("searching")))).pack(anchor=self.E, pady=(6, 0))
        self.prayer_lbl = ttk.Label(body, text="", style="Muted.TLabel", wraplength=290, justify=self.J)
        self.prayer_lbl.pack(anchor=self.E, pady=(6, 0))
        st, body = self.card(a)
        st.pack(fill="x", pady=(12, 0))
        self.num_row(body, "cold_c", "cold_at", 35, low=-20)
        ttk.Label(body, text=T("cold_hint"), style="Muted.TLabel", wraplength=300, justify=self.J).pack(
            anchor=self.E, pady=(0, 10))
        self.num_row(body, "night_from", "night_from", 23, low=0)
        self.num_row(body, "night_to", "night_to", 23, low=0)
        self.night_sum = ttk.Label(body, text="", style="Muted.TLabel", wraplength=300, justify=self.J)
        self.night_sum.pack(anchor=self.E, pady=(4, 0))
        self.refresh_night_sum()

        # to-do list
        td, body = self.card(mid, T("todo"))
        td.pack(fill="both", expand=True)
        row = ttk.Frame(body, style="Card.TFrame")
        row.pack(fill="x")
        ttk.Button(row, text=T("todo_add"), style="Accent.TButton",
                   command=lambda: self.todo_submit()).pack(side=self.O)
        self.todo_entry = tk.Entry(row, justify=self.J, font=(AR_FONT, 11), bg=INPUT, fg=TEXT, insertbackground=TEXT,
                                   relief="flat", highlightthickness=2, highlightbackground=BORDER,
                                   highlightcolor=ACCENT)
        self.todo_entry.pack(side=self.S, fill="x", expand=True, ipady=5, padx=(0, 8) if not self.rtl else (8, 0))
        self.todo_entry.bind("<Return>", lambda e: self.todo_submit())
        ttk.Label(body, text=T("todo_ph"), style="Muted.TLabel").pack(anchor=self.E, pady=(4, 6))
        self.todo_list = TodoList(body, lambda k: None, height=330)
        self.todo_list.pack(fill="both", expand=True)
        foot = ttk.Frame(body, style="Card.TFrame")
        foot.pack(fill="x", pady=(8, 0))
        self.todo_count = ttk.Label(foot, text="", style="Muted.TLabel")
        self.todo_count.pack(side=self.S)
        ttk.Button(foot, text=T("todo_clear"), command=self.clear_done).pack(side=self.O)
        self.refresh_todos()

        # add-on switches and games
        al, body = self.card(cpanel, T("addons_list"), T("try_hint"), wrap=300)
        al.pack(fill="both", expand=True)
        self.addon_cards = CardList(body, self.try_addon, height=300)
        self.addon_cards.pack(fill="both", expand=True)
        icons = {"weather": ("☂", "sky"), "prayer": ("☪", "teal"), "todo": ("✓", "green"), "typing": ("⌨", "mauve"),
                 "lid": ("☺", "peach"), "battery": ("▮", "red"), "net": ("≋", "blue"), "night": ("☾", "lavender"),
                 "shake": ("✶", "yellow"), "files": ("▤", "sapphire"), "morning": ("☀", "flamingo"),
                 "games": ("♟", "pink"), "student": ("🎓", "green")}
        items = []
        for k in ADDON_KEYS:
            ic, col = icons[k]
            items.append({"key": k, "title": T("ad_" + k), "subtitle": T("add_" + k), "icon": ic, "icon_bg": pal(col),
                          "wrap": 190,
                          "switch": (self.addon(k), lambda v, k=k: self.set_addon(k, v))})
        self.addon_cards.set_items(items, None)
        self.games_lbl = None
        self.update_addons_status()

    # ----- v16: My day (habits, mood diary, badges, eye rest) -----
    def build_day_page(self, f):
        hb, body = self.card(f, T("habits"), T("habits_hint"), wrap=300)
        hb.config(width=360)
        hb.pack_propagate(False)
        hb.pack(side=self.S, fill="y", padx=(12, 0) if self.rtl else (0, 12))
        self.habit_box = tk.Frame(body, bg=CARD)
        self.habit_box.pack(fill="x")
        ttk.Label(body, text=T("habit_new"), style="CardBold.TLabel").pack(anchor=self.E, pady=(14, 4))
        row = ttk.Frame(body, style="Card.TFrame")
        row.pack(fill="x")
        self.h_icon = Choice(row, HABIT_ICONS, {i: i for i in HABIT_ICONS}, width=4)
        self.h_icon.set_value("💧")
        self.h_icon.pack(side=self.O)
        self.h_name = ttk.Entry(row, justify=self.J)
        self.h_name.pack(side=self.S, fill="x", expand=True, padx=(0, 6) if self.rtl else (6, 0))
        ttk.Label(body, text=T("habit_name_hint"), style="Muted.TLabel").pack(anchor=self.E)
        r2 = ttk.Frame(body, style="Card.TFrame")
        r2.pack(fill="x", pady=(6, 0))
        self.h_target = ttk.Spinbox(r2, from_=1, to=30, width=4, justify="center")
        self.h_target.set(1)
        self.h_target.pack(side=self.O)
        ttk.Label(r2, text=T("habit_target"), style="Card.TLabel").pack(side=self.S)
        r3 = ttk.Frame(body, style="Card.TFrame")
        r3.pack(fill="x", pady=(4, 0))
        self.h_every = ttk.Spinbox(r3, from_=0, to=600, increment=15, width=4, justify="center")
        self.h_every.set(0)
        self.h_every.pack(side=self.O)
        ttk.Label(r3, text=T("habit_every"), style="Card.TLabel").pack(side=self.S)
        ttk.Button(body, text=T("habit_add"), style="Accent.TButton", command=self.add_habit).pack(fill="x",
                                                                                                   pady=(10, 0))

        side = ttk.Frame(f)
        side.pack(side=self.O, fill="y", padx=(12, 0) if not self.rtl else (0, 12))
        bd, bbody = self.card(side, T("badges"))
        bd.config(width=330)
        bd.pack(fill="x")
        self.badge_n = ttk.Label(bbody, text="", style="Muted.TLabel")
        self.badge_n.pack(anchor=self.E)
        self.badge_cat = ttk.Label(bbody, text="", style="CardBold.TLabel")
        self.badge_cat.pack(anchor=self.E, pady=(6, 0))
        self.badge_cv = tk.Canvas(bbody, width=300, height=376, bg=CARD, highlightthickness=0)
        self.badge_cv.pack(pady=(6, 0))
        self.badge_tabs = tk.Frame(bbody, bg=CARD)
        self.badge_tabs.pack(pady=(8, 0))
        self.badge_page = getattr(self, "badge_page", 0)
        self.badge_cv.bind("<Motion>", self.badge_hover)
        self.badge_cv.bind("<Leave>", lambda e: self.badge_tip(None))

        mid = ttk.Frame(f)
        mid.pack(side=self.S, fill="both", expand=True)
        dy, dbody = self.card(mid, T("diary"))
        dy.pack(fill="x")
        ttk.Label(dbody, text=T("diary_q"), style="Card.TLabel").pack(anchor=self.E)
        mrow = tk.Frame(dbody, bg=CARD)
        mrow.pack(anchor=self.E, pady=(4, 8))
        self.mood_btns = []
        order = range(len(MOOD_LEVELS))
        for i in (reversed(list(order)) if self.rtl else order):
            emo, ar_, en_, col = MOOD_LEVELS[i]
            b = tk.Canvas(mrow, width=74, height=58, bg=CARD, highlightthickness=0, cursor="hand2")
            b.pack(side="left", padx=3)
            b.bind("<Button-1>", lambda e, i=i: self.log_mood(i))
            self.mood_btns.append((i, b))
        nav = tk.Frame(dbody, bg=CARD)
        nav.pack(fill="x")
        lt = time.localtime()
        self.diary_month = getattr(self, "diary_month", (lt.tm_year, lt.tm_mon))
        ttk.Button(nav, text="◀", width=3, command=lambda: self.diary_step(1 if self.rtl else -1)).pack(side="left")
        ttk.Button(nav, text="▶", width=3, command=lambda: self.diary_step(-1 if self.rtl else 1)).pack(side="right")
        self.diary_title = ttk.Label(nav, text="", style="CardBold.TLabel", anchor="center")
        self.diary_title.pack(side="left", fill="x", expand=True)
        self.diary_cv = tk.Canvas(dbody, height=250, bg=CARD, highlightthickness=0)
        self.diary_cv.pack(fill="x", pady=(6, 0))
        self.diary_cv.bind("<Configure>", lambda e: self.draw_diary())
        self.diary_sum = ttk.Label(dbody, text="", style="Muted.TLabel")
        self.diary_sum.pack(anchor=self.E, pady=(4, 0))

        wb, wbody = self.card(mid, T("wellbeing"))
        wb.pack(fill="x", pady=(12, 0))
        self.switch_row(wbody, T("eye_rest"), self.store.get("eye_rest", True),
                        lambda v: self.set_store("eye_rest", v))
        self.num_row(wbody, "eye_every", "eye_every", 120, 5)
        ttk.Label(wbody, text=T("eye_hint"), style="Muted.TLabel", wraplength=480, justify=self.J).pack(
            anchor=self.E)
        self.switch_row(wbody, T("pomo_cheer"), self.store.get("pomo_cheer", True),
                        lambda v: self.set_store("pomo_cheer", v))
        brow = ttk.Frame(wbody, style="Card.TFrame")
        brow.pack(fill="x", pady=(8, 0))
        ttk.Button(brow, text=T("pomo_start"), style="Accent.TButton", command=self.day_pomodoro).pack(
            side=self.S, fill="x", expand=True)
        ttk.Button(brow, text=T("eye_try"), command=lambda: self.eye_break(force=True)).pack(
            side=self.S, fill="x", expand=True, padx=(6, 0) if not self.rtl else (0, 6))
        self.pomo_lbl = ttk.Label(wbody, text="", style="Muted.TLabel")
        self.pomo_lbl.pack(anchor=self.E, pady=(4, 0))
        self.refresh_day()

    def set_store(self, key, value):
        self.store[key] = value
        self.save(quiet=True)

    def day_pomodoro(self):
        if not self.pets:
            self.start_pets()
        self.start_focus(1)
        self.toast(T("pomo_line", a=self.store.get("focus_min", 25), b=self.store.get("break_min", 5),
                     c=self.store.get("rounds", 4)))

    def refresh_day(self):
        if not getattr(self, "habit_box", None) or not self.habit_box.winfo_exists():
            return
        self.draw_habits()
        self.draw_moodbtns()
        self.draw_diary()
        self.draw_badges()
        try:
            self.pomo_lbl.config(text=T("pomo_line", a=self.store.get("focus_min", 25),
                                        b=self.store.get("break_min", 5), c=self.store.get("rounds", 4)))
        except tk.TclError:
            pass

    # habits
    def habit_name(self, h):
        return h.get("ar" if speech(self.store) == "ar" else "en") or h.get("ar") or h.get("en") or ""

    def habit_streak(self, h):
        """(current streak, best streak) in days where the daily target was reached."""
        log, tgt = h.get("log", {}), int(h.get("target", 1))
        done = {d for d, n in log.items() if int(n) >= tgt}
        cur, t = 0, time.time()
        if today_key(t) not in done:
            t -= 86400                              # today isn't finished yet: count from yesterday
        while today_key(t) in done:
            cur += 1
            t -= 86400
        best, run, prev = 0, 0, None
        for d in sorted(done):
            ts = time.mktime(time.strptime(d, "%Y-%m-%d"))
            run = run + 1 if prev is not None and abs(ts - prev - 86400) < 7200 else 1
            prev = ts
            best = max(best, run)
        return cur, max(best, cur)

    def draw_habits(self):
        box = self.habit_box
        for w in box.winfo_children():
            w.destroy()
        today = today_key()
        for i, h in enumerate(self.store.get("habits", [])):
            n, tgt = int(h["log"].get(today, 0)), int(h["target"])
            cur, best = self.habit_streak(h)
            cv = tk.Canvas(box, height=58, bg=CARD, highlightthickness=0)
            cv.pack(fill="x", pady=3)

            def paint(e=None, cv=cv, h=h, n=n, tgt=tgt, cur=cur, best=best):
                cv.delete("all")
                w = max(cv.winfo_width(), 300)
                done = n >= tgt
                fill = _hexmix(CARD, GOOD if done else ACCENT, 0.16 if done else 0.07)
                round_rect(cv, 2, 2, w - 2, 56, 16, fill=fill, outline="")
                ix = w - 26 if self.rtl else 26
                cv.create_text(ix, 29, text=h["icon"], font=(EMOJI_FONT, 16))
                tx = w - 50 if self.rtl else 50
                name = self.habit_name(h)
                cv.create_text(tx, 18, text=rlm(name) if self.rtl else name, anchor="e" if self.rtl else "w",
                               font=("Segoe UI Semibold", 10), fill=TEXT)
                bar_w = 110
                bx0 = tx - bar_w if self.rtl else tx
                round_rect(cv, bx0, 34, bx0 + bar_w, 42, 4, fill=_hexmix(CARD, TEXT, 0.12), outline="")
                frac = min(1.0, n / max(1, tgt))
                if frac > 0:
                    fx0, fx1 = (bx0 + bar_w * (1 - frac), bx0 + bar_w) if self.rtl else (bx0, bx0 + bar_w * frac)
                    round_rect(cv, fx0, 34, fx1, 42, 4, fill=GOOD if done else ACCENT, outline="")
                lx = bx0 - 8 if self.rtl else bx0 + bar_w + 8
                cv.create_text(lx, 38, text=f"{n}/{tgt}", anchor="e" if self.rtl else "w", font=SMALL_FONT,
                               fill=MUTED)
                sx = 74 if self.rtl else w - 74
                if cur:
                    cv.create_text(sx, 20, text=T("streak", n=cur), font=("Segoe UI Semibold", 9),
                                   fill=pal("peach"))
                cv.create_text(sx, 40, text=T("best_streak", n=best), font=(UI_FONT, 8), fill=MUTED)
                px_ = 26 if self.rtl else w - 26
                cv.create_oval(px_ - 15, 14, px_ + 15, 44, fill=GOOD if done else ACCENT, outline="", tags="plus")
                cv.create_text(px_, 29, text="✓" if done else "+", fill=ON_ACCENT, font=("Segoe UI Semibold", 13),
                               tags="plus")
            cv.bind("<Configure>", paint)
            cv.tag_bind("plus", "<Button-1>", lambda e, i=i: self.habit_tick(i, 1))
            cv.tag_bind("plus", "<Enter>", lambda e, cv=cv: cv.config(cursor="hand2"))
            cv.tag_bind("plus", "<Leave>", lambda e, cv=cv: cv.config(cursor=""))
            menu = tk.Menu(cv, tearoff=0)
            menu.add_command(label=T("habit_minus"), command=lambda i=i: self.habit_tick(i, -1))
            menu.add_command(label=T("habit_del"), command=lambda i=i: self.del_habit(i))
            cv.bind("<Button-3>", lambda e, m=menu: m.tk_popup(e.x_root, e.y_root))
            if IS_MAC:
                cv.bind("<Button-2>", lambda e, m=menu: m.tk_popup(e.x_root, e.y_root))
            paint()

    def habit_tick(self, i, step=1, pet=None, quiet=False):
        hb = self.store.get("habits", [])
        if not 0 <= i < len(hb):
            return None
        h = hb[i]
        today = today_key()
        before = int(h["log"].get(today, 0))
        n = max(0, before + step)
        h["log"][today] = n
        h["last_said"] = time.time()
        self.save(quiet=True)
        tgt = int(h["target"])
        msg = None
        if step > 0 and not quiet:
            ar = speech(self.store) == "ar"
            name = self.habit_name(h)
            cur, _b = self.habit_streak(h)
            if n == tgt:
                msg = (f"{h['icon']} خلّصت «{name}» النهارده! 🔥 {cur} يوم ورا بعض" if ar
                       else f"{h['icon']} «{name}» done for today! 🔥 {cur} days in a row")
                p = self.pick_pet(pet)
                if p:
                    p.celebrate(msg)
            elif n > tgt:
                msg = (f"{h['icon']} {name}: {n} النهارده، زيادة الخير خيرين 👏" if ar
                       else f"{h['icon']} {name}: {n} today, even better 👏")
                p = self.pick_pet(pet)
                if p:
                    p.say(msg, 4, kind="good")
            elif n < tgt:
                msg = (f"{h['icon']} {name}: {n} من {tgt}، كمّل!" if ar else f"{h['icon']} {name}: {n} of {tgt}, keep going!")
                p = self.pick_pet(pet)
                if p:
                    p.say(msg, 4, kind="good")
                    p.do_action("wave", 1.5)
        self.refresh_day()
        self.check_badges()
        return msg or ""

    def add_habit(self):
        name = self.h_name.get().strip()
        if not name:
            self.toast(T("habit_name"), BAD)
            return
        try:
            tgt = max(1, min(30, int(float(self.h_target.get() or 1))))
            every = max(0, min(600, int(float(self.h_every.get() or 0))))
        except ValueError:
            self.toast(T("need_number"), BAD)
            return
        self.store["habits"].append({"icon": self.h_icon.get_value() or "✅", "ar": name, "en": name,
                                     "target": tgt, "every": every, "log": {}})
        self.store.setdefault("flags", {})["habit_new"] = 1
        self.h_name.delete(0, "end")
        self.save(quiet=True)
        self.refresh_day()

    def del_habit(self, i):
        hb = self.store.get("habits", [])
        if 0 <= i < len(hb) and messagebox.askyesno(T("habit_del"), self.habit_name(hb[i]) + " ?", parent=self.root):
            del hb[i]
            self.save(quiet=True)
            self.refresh_day()

    # mood diary
    def log_mood(self, level, quiet=False):
        self.store.setdefault("mood_diary", {})[today_key()] = int(level)
        self.save(quiet=True)
        if not quiet:
            self.toast(T("diary_saved"))
            p = self.pick_pet()
            if p:
                ar = speech(self.store) == "ar"
                lines = [("الله! يوم حلو إن شاء الله 😄", "Yay! Have a great day 😄"),
                         ("حلو، ربنا يديمها 🙂", "Nice, keep it up 🙂"),
                         ("ماشي، يمكن نعمل حاجة تفرحك؟ 😉", "Okay, maybe something fun later? 😉"),
                         ("خد بريك صغير واشرب مية 💧", "Take a short break and drink water 💧"),
                         ("أنا جنبك، لو حابب تتكلم كلمني 💜", "I'm here if you want to talk 💜")][int(level)]
                p.say(lines[0] if ar else lines[1], 5, kind="good" if level < 2 else "info")
                if level == 0:
                    p.do_action("dance", 3)
        self.refresh_day()
        self.check_badges()

    def draw_moodbtns(self):
        today = self.store.get("mood_diary", {}).get(today_key())
        for i, b in self.mood_btns:
            emo, ar_, en_, col = MOOD_LEVELS[i]
            b.delete("all")
            on = today == i
            round_rect(b, 2, 2, 72, 56, 14, fill=_hexmix(CARD, col, 0.45 if on else 0.12),
                       outline=col if on else "", width=2)
            b.create_text(37, 21, text=emo, font=(EMOJI_FONT, 15))
            b.create_text(37, 44, text=ar_ if self.rtl else en_, font=(UI_FONT, 8), fill=TEXT)

    def diary_step(self, d):
        y, m = self.diary_month
        m += d
        if m < 1:
            y, m = y - 1, 12
        elif m > 12:
            y, m = y + 1, 1
        self.diary_month = (y, m)
        self.draw_diary()

    def draw_diary(self):
        cv = getattr(self, "diary_cv", None)
        if cv is None or not cv.winfo_exists():
            return
        cv.delete("all")
        y, m = self.diary_month
        name = (AR_MONTHS[m - 1] if self.rtl else time.strftime("%B", (y, m, 1, 0, 0, 0, 0, 1, -1))) + f" {y}"
        self.diary_title.config(text=name)
        w = max(cv.winfo_width(), 420)
        cols, cell_w, cell_h = 7, (w - 8) / 7, 34
        heads = ("سبت", "حد", "اتنين", "تلات", "أربع", "خميس", "جمعة") if self.rtl else \
            ("Sat", "Sun", "Mon", "Tue", "Wed", "Thu", "Fri")
        for c_ in range(cols):
            x = w - 4 - (c_ + 0.5) * cell_w if self.rtl else 4 + (c_ + 0.5) * cell_w
            cv.create_text(x, 10, text=heads[c_], font=(UI_FONT, 8), fill=MUTED)
        first = time.mktime((y, m, 1, 12, 0, 0, 0, 0, -1))
        wd = (time.localtime(first).tm_wday + 2) % 7           # Saturday = 0
        days = calendar_days(y, m)
        diary = self.store.get("mood_diary", {})
        counts = [0] * len(MOOD_LEVELS)
        today = today_key()
        for d in range(1, days + 1):
            idx = wd + d - 1
            r_, c_ = divmod(idx, 7)
            x0 = w - 4 - (c_ + 1) * cell_w if self.rtl else 4 + c_ * cell_w
            y0 = 22 + r_ * (cell_h + 4)
            key = f"{y:04d}-{m:02d}-{d:02d}"
            lv = diary.get(key)
            if lv is not None and 0 <= int(lv) < len(MOOD_LEVELS):
                counts[int(lv)] += 1
                col = MOOD_LEVELS[int(lv)][3]
                round_rect(cv, x0 + 2, y0, x0 + cell_w - 2, y0 + cell_h, 9, fill=_hexmix(CARD, col, 0.55),
                           outline="")
                cv.create_text(x0 + cell_w / 2, y0 + cell_h / 2 + 1, text=MOOD_LEVELS[int(lv)][0],
                               font=(EMOJI_FONT, 11))
                cv.create_text(x0 + 9 if not self.rtl else x0 + cell_w - 9, y0 + 8, text=str(d),
                               font=(UI_FONT, 7), fill=TEXT)
            else:
                round_rect(cv, x0 + 2, y0, x0 + cell_w - 2, y0 + cell_h, 9, fill=_hexmix(CARD, TEXT, 0.06),
                           outline=ACCENT if key == today else "", width=2)
                cv.create_text(x0 + cell_w / 2, y0 + cell_h / 2, text=str(d), font=(UI_FONT, 9), fill=MUTED)
        if any(counts):
            top = max(range(len(counts)), key=lambda k: counts[k])
            self.diary_sum.config(text=T("diary_top", m=MOOD_LEVELS[top][0] + " " +
                                          (MOOD_LEVELS[top][1] if self.rtl else MOOD_LEVELS[top][2])) +
                                  "    " + "  ".join(f"{MOOD_LEVELS[k][0]} {counts[k]}" for k in range(len(counts))
                                                     if counts[k]))
        else:
            self.diary_sum.config(text=T("diary_none"))

    # badges
    def badge_totals(self):
        st = self.store.get("stats", {})
        tot = lambda k: sum(float(d.get(k, 0) or 0) for d in st.values())
        return {"chats": tot("chats"), "focus": tot("focus"), "focus_min": tot("focus_min"), "tasks": tot("tasks"),
                "coffee": max([int(d.get("best", 0) or 0) for d in st.values()] + [0]), "days": len(st),
                "bugs": max([int(d.get("bug_best", 0) or 0) for d in st.values()] + [0])}

    def badge_done(self, key, t=None):
        st, fl = self.store, self.store.get("flags", {})
        t = t or self.badge_totals()
        streak = max([self.habit_streak(h)[1] for h in st.get("habits", [])] + [0])
        xo = st.get("xo_score", {}).get("me", 0)
        return {"first_chat": t["chats"] >= 1, "chatty": t["chats"] >= 100, "focus1": t["focus"] >= 1,
                "focus10": t["focus"] >= 10, "focus_h": t["focus_min"] >= 600, "tasks10": t["tasks"] >= 10,
                "xo_win": xo >= 1, "xo_5": xo >= 5, "chicken20": int(st.get("chicken_best", 0) or 0) >= 20,
                "coffee15": t["coffee"] >= 15, "memory": int(st.get("memory_best", 0) or 0) > 0,
                "quiz5": int(st.get("quiz_best", 0) or 0) >= 5, "habit7": streak >= 7, "habit30": streak >= 30,
                "diary7": len(st.get("mood_diary", {})) >= 7, "days7": t["days"] >= 7,
                "gallery": bool(fl.get("gallery")), "study": bool(fl.get("study")),
                "eyes10": int(fl.get("eyes", 0)) >= 10, "owl": bool(fl.get("owl")),
                "chat500": t["chats"] >= 500, "chat1000": t["chats"] >= 1000,
                "chars3": len(st.get("characters", {})) >= 3, "chars6": len(st.get("characters", {})) >= 6,
                "named": bool(str(st.get("user_name", "")).strip()), "dressed": bool(fl.get("dressed")),
                "focus50": t["focus"] >= 50, "focus_50h": t["focus_min"] >= 3000, "tasks50": t["tasks"] >= 50,
                "tasks100": t["tasks"] >= 100, "eyes50": int(fl.get("eyes", 0)) >= 50, "xo_20": xo >= 20,
                "chicken40": int(st.get("chicken_best", 0) or 0) >= 40, "coffee25": t["coffee"] >= 25,
                "bugs15": t["bugs"] >= 15, "bugs30": t["bugs"] >= 30,
                "memory_fast": 0 < int(st.get("memory_best", 0) or 0) <= 12, "quiz_perfect": bool(fl.get("quiz_perfect")),
                "quiz_cats5": len([c for c in fl.get("quiz_cats", []) if c != "mix"]) >= 5,
                "games25": int(fl.get("games", 0)) >= 25, "habit_new": bool(fl.get("habit_new")),
                "habit3": streak >= 3, "habit14": streak >= 14, "habit60": streak >= 60, "habit100": streak >= 100,
                "diary30": len(st.get("mood_diary", {})) >= 30, "days30": t["days"] >= 30, "days100": t["days"] >= 100,
                "early": bool(fl.get("early")), "ramadan": bool(fl.get("ramadan")), "eid": bool(fl.get("eid")),
                "event1": len(st.get("events", [])) >= 1, "events10": len(st.get("events", [])) >= 10}.get(key, False)

    def check_badges(self):
        got = self.store.setdefault("achievements", {})
        t = self.badge_totals()
        new = []
        for key, icon, ar_, en_, _h, _e in ACHIEVEMENTS:
            if key not in got and self.badge_done(key, t):
                got[key] = time.time()
                new.append((icon, ar_, en_))
        if new:
            self.save(quiet=True)
            icon, ar_, en_ = new[-1]
            ar = speech(self.store) == "ar"
            msg = (f"🏅 وسام جديد: {icon} {ar_}!" if ar else f"🏅 New badge: {icon} {en_}!")
            self.toast(msg.replace("🏅 ", ""))
            p = self.pick_pet()
            if p and self.app_ready():
                p.celebrate(msg)
                play_sound(self.store, "done")
            self.draw_badges()

    def app_ready(self):
        return time.time() - getattr(self, "app_start", 0) > 8

    def draw_badges(self):
        cv = getattr(self, "badge_cv", None)
        if cv is None or not cv.winfo_exists():
            return
        cv.delete("all")
        got = self.store.get("achievements", {})
        known = {a[0]: a for a in ACHIEVEMENTS}
        self.badge_n.config(text=T("badges_n", a=len([k for k in got if k in known]), b=len(ACHIEVEMENTS)))
        page = max(0, min(getattr(self, "badge_page", 0), len(BADGE_CATS) - 1))
        self.badge_page = page
        ck, cicon, car, cen, keys = BADGE_CATS[page]
        have = len([k for k in keys if k in got])
        self.badge_cat.config(text=(rlm(f"{car}  {cicon}   ({have} من {len(keys)})") if self.rtl
                                    else f"{cicon}  {cen}   ({have}/{len(keys)})"))
        self.badge_rects = []
        cols, bw, bh = 4, 72, 90
        for i, key in enumerate(keys):
            _k, icon, ar_, en_, ha, he = known[key]
            r_, c_ = divmod(i, cols)
            if self.rtl:
                c_ = cols - 1 - c_
            x0, y0 = 4 + c_ * (bw + 2), r_ * (bh + 4)
            on = key in got
            col = pal(("mauve", "peach", "green", "blue", "pink", "yellow", "teal", "red")[(i + page * 3) % 8])
            fill = _hexmix(CARD, col, 0.3) if on else _hexmix(CARD, TEXT, 0.06)
            round_rect(cv, x0, y0, x0 + bw, y0 + bh, 14, fill=fill, outline=col if on else "", width=2)
            cv.create_text(x0 + bw / 2, y0 + 30, text=icon if on else "🔒", font=(EMOJI_FONT, 18 if on else 14),
                           fill=TEXT if on else MUTED)
            cv.create_text(x0 + bw / 2, y0 + 66, text=ar_ if self.rtl else en_, font=(UI_FONT, 8),
                           fill=TEXT if on else MUTED, width=bw - 6, justify="center")
            self.badge_rects.append((x0, y0, x0 + bw, y0 + bh, ha if self.rtl else he, on, key))
        tabs = self.badge_tabs
        for w_ in tabs.winfo_children():
            w_.destroy()
        order = list(range(len(BADGE_CATS)))
        for j in (order[::-1] if self.rtl else order):
            on = j == page
            lbl = tk.Label(tabs, text=str(j + 1), width=3, pady=3, cursor="hand2", font=("Segoe UI Semibold", 10),
                           bg=ACCENT if on else _hexmix(CARD, TEXT, 0.07), fg=ON_ACCENT if on else TEXT)
            lbl.pack(side="left", padx=3)
            lbl.bind("<Button-1>", lambda e, j=j: self.badge_go(j))
            Tooltip(lbl, BADGE_CATS[j][2] if self.rtl else BADGE_CATS[j][3])

    def badge_go(self, j):
        self.badge_page = j
        self.badge_tip(None)
        self.draw_badges()

    def badge_hover(self, e):
        for x0, y0, x1, y1, how, on, key in getattr(self, "badge_rects", []):
            if x0 <= e.x <= x1 and y0 <= e.y <= y1:
                when = self.store.get("achievements", {}).get(key)
                extra = ("  ✓ " + time.strftime("%Y-%m-%d", time.localtime(when))) if when else ""
                self.badge_tip(how + extra, e)
                return
        self.badge_tip(None)

    def badge_tip(self, text, e=None):
        tip = getattr(self, "_badge_tip", None)
        if text is None:
            if tip is not None:
                try:
                    tip.destroy()
                except tk.TclError:
                    pass
                self._badge_tip = None
            return
        if tip is None or not tip.winfo_exists():
            tip = tk.Toplevel(self.root)
            borderless(tip)
            tip.attributes("-topmost", True)
            tk.Label(tip, text="", bg=TEXT, fg=CARD, font=SMALL_FONT, padx=8, pady=4).pack()
            self._badge_tip = tip
        tip.winfo_children()[0].config(text=text)
        tip.geometry(f"+{e.x_root + 12}+{e.y_root + 14}")

    # eye rest, habit reminders, badges, night owl
    def day_tick(self, now):
        store = self.store
        idle = self.ctx.get("idle", 0) if isinstance(getattr(self, "ctx", None), dict) else 0
        if idle > 60 or getattr(self, "eye_since", None) is None:
            self.eye_since = now
        if (store.get("eye_rest", True) and self.pets and now - self.eye_since >= store.get("eye_every", 20) * 60
                and not self.game and not self.bugs and not getattr(self, "fs_hidden", False)):
            self.eye_break()
        lt = time.localtime(now)
        if 2 <= lt.tm_hour < 5 and idle < 60:
            store.setdefault("flags", {})["owl"] = 1
        if 4 <= lt.tm_hour < 6 and idle < 60:
            store.setdefault("flags", {})["early"] = 1
        if getattr(self, "_occ_day", None) != today_key(now):
            self._occ_day = today_key(now)
            try:
                d_ = _dt.date.today()
                fl_ = store.setdefault("flags", {})
                if hijri_of(d_, store)[1] == 9:
                    fl_["ramadan"] = 1
                if any(k.rstrip("+") in ("eid_fitr", "eid_adha") for k in occasions_on(d_, store)):
                    fl_["eid"] = 1
            except Exception:
                log_error()
        if self.pets and now - getattr(self, "app_start", now) > 30:
            today = today_key(now)
            ar = speech(store) == "ar"
            for i, h in enumerate(store.get("habits", [])):
                ev = int(h.get("every", 0))
                if ev and int(h["log"].get(today, 0)) < int(h["target"]) and 8 <= lt.tm_hour < 23 and idle < 120:
                    if now - float(h.get("last_said", 0) or 0) >= ev * 60:
                        h["last_said"] = now
                        p = self.pick_pet()
                        if p:
                            name = self.habit_name(h)
                            n = int(h["log"].get(today, 0))
                            p.ask_choices((f"{h['icon']} فكّرتك بـ «{name}» ({n} من {h['target']}). عملتها؟" if ar
                                           else f"{h['icon']} Reminder: «{name}» ({n} of {h['target']}). Done?"),
                                          ["✓ آه" if ar else "✓ Yes", "⏰ بعدين" if ar else "⏰ Later"],
                                          lambda k, i=i: k == 0 and self.habit_tick(i, 1))
                        break
        if int(now) % 60 < SLOW_TICK:
            self.check_badges()

    def eye_break(self, force=False):
        self.eye_since = time.time() + 20
        p = self.pick_pet()
        if p is None:
            if force:
                self.toast(T("no_chars_yet"), BAD)
            return
        ar = speech(self.store) == "ar"
        p.say("👀 بص على حاجة بعيدة 6 متر لمدة 20 ثانية… وأنا هعد معاك" if ar
              else "👀 Look at something 6 m away for 20 seconds… I'll count", 20, kind="info")
        p.wave_until = time.time() + 2
        play_sound(self.store, "chime")

        def done():
            if p.stopped:
                return
            fl = self.store.setdefault("flags", {})
            fl["eyes"] = int(fl.get("eyes", 0)) + 1
            self.save(quiet=True)
            p.say("تمام، عينك ارتاحت ✓ يلا نكمل" if ar else "Done, your eyes had a rest ✓ Let's go on", 4,
                  kind="good")
            self.check_badges()
        self.root.after(20000, done)

    # ----- v17: calendar (Hijri + Gregorian, holidays, your events) -----
    def build_cal_page(self, f):
        self.cal_month = getattr(self, "cal_month", (_dt.date.today().year, _dt.date.today().month))
        self.cal_sel = getattr(self, "cal_sel", _dt.date.today())
        side = ttk.Frame(f)
        side.config(width=380)
        side.pack_propagate(False)
        side.pack(side=self.O, fill="y", padx=(12, 0) if not self.rtl else (0, 12))
        dc, self.cal_day_body = self.card(side, T("cal_day"))
        dc.pack(fill="both", expand=True)
        up, ubody = self.card(side, T("cal_upcoming"))
        up.pack(fill="x", pady=(12, 0))
        self.cal_up_sf = ScrollFrame(ubody, bg=CARD, height=270)
        self.cal_up_sf.pack(fill="x")
        self.cal_up_box = self.cal_up_sf.inner

        mc, body = self.card(f)
        mc.pack(side=self.O, fill="both", expand=True)
        nav = tk.Frame(body, bg=CARD)
        nav.pack(fill="x")
        ttk.Button(nav, text="◀", width=3, command=lambda: self.cal_step(1 if self.rtl else -1)).pack(side="left")
        ttk.Button(nav, text="▶", width=3, command=lambda: self.cal_step(-1 if self.rtl else 1)).pack(side="right")
        ttk.Button(nav, text=T("cal_today"), style="Accent.TButton", command=self.cal_go_today).pack(
            side="right" if not self.rtl else "left", padx=6)
        tbox = tk.Frame(nav, bg=CARD)
        tbox.pack(side="left", fill="x", expand=True)
        self.cal_title = ttk.Label(tbox, text="", style="CardTitle.TLabel", anchor="center")
        self.cal_title.pack(fill="x")
        self.cal_htitle = ttk.Label(tbox, text="", style="Muted.TLabel", anchor="center")
        self.cal_htitle.pack(fill="x")
        self.cal_cv = tk.Canvas(body, height=430, bg=CARD, highlightthickness=0)
        self.cal_cv.pack(fill="both", expand=True, pady=(8, 0))
        self.cal_cv.bind("<Configure>", lambda e: self.cal_draw())
        self.cal_cv.bind("<Button-1>", self.cal_click)
        sett = tk.Frame(body, bg=CARD)
        sett.pack(fill="x", pady=(8, 0))
        row = ttk.Frame(sett, style="Card.TFrame")
        row.pack(fill="x")
        Segmented(row, [(str(v), ("+" if v > 0 else "") + str(v)) for v in (-2, -1, 0, 1, 2)],
                  str(self.store.get("hijri_adjust", 0)), self.cal_set_adjust, small=True).pack(side=self.S)
        ttk.Label(row, text=T("cal_adjust"), style="Card.TLabel").pack(side=self.S, padx=8)
        sw = ttk.Frame(sett, style="Card.TFrame")
        sw.pack(fill="x")
        for key in ("cal_eg", "cal_christian", "cal_announce"):
            r_ = ttk.Frame(sw, style="Card.TFrame")
            r_.pack(side=self.S, padx=(0, 14) if not self.rtl else (14, 0), pady=4)
            Switch(r_, self.store.get(key, True), lambda v, k=key: self.cal_set_flag(k, v)).pack(side=self.S)
            ttk.Label(r_, text=T(key), style="Card.TLabel").pack(side=self.S, padx=6)
        leg = tk.Frame(sett, bg=CARD)
        leg.pack(anchor=self.E, pady=(2, 2))
        for col, key in (("green", "cal_l_islamic"), ("red", "cal_l_eg"), ("blue", "cal_l_christian"),
                         ("mauve", "cal_l_event")):
            it = tk.Frame(leg, bg=CARD)
            it.pack(side=self.S, padx=(0, 12) if not self.rtl else (12, 0))
            dot = tk.Canvas(it, width=12, height=12, bg=CARD, highlightthickness=0)
            dot.create_oval(1, 1, 11, 11, fill=pal(col), outline="")
            dot.pack(side=self.S)
            tk.Label(it, text=T(key), bg=CARD, fg=MUTED, font=SMALL_FONT).pack(side=self.S, padx=4)
        ttk.Label(sett, text=T("cal_note"), style="Muted.TLabel").pack(anchor=self.E)
        self.cal_refresh()

    def cal_set_adjust(self, v):
        self.store["hijri_adjust"] = int(v)
        self.save(quiet=True)
        self.season = season_now(self.store)
        self.cal_refresh()

    def cal_set_flag(self, key, v):
        self.store[key] = bool(v)
        self.save(quiet=True)
        self.cal_refresh()

    def cal_step(self, d):
        y, m = self.cal_month
        m += d
        if m < 1:
            y, m = y - 1, 12
        elif m > 12:
            y, m = y + 1, 1
        self.cal_month = (y, m)
        self.cal_draw()

    def cal_go_today(self):
        t = _dt.date.today()
        self.cal_month, self.cal_sel = (t.year, t.month), t
        self.cal_refresh()

    def cal_refresh(self):
        if not getattr(self, "cal_cv", None) or not self.cal_cv.winfo_exists():
            return
        self.cal_draw()
        self.cal_show_day(self.cal_sel)
        self.cal_upcoming()

    def cal_geom(self):
        cv = self.cal_cv
        w = max(cv.winfo_width(), 560)
        h = max(cv.winfo_height(), 380)
        return w, h, (w - 8) / 7, (h - 26) / 6

    def cal_draw(self):
        cv = getattr(self, "cal_cv", None)
        if cv is None or not cv.winfo_exists():
            return
        cv.delete("all")
        y, m = self.cal_month
        ar = self.rtl
        self.cal_title.config(text=(AR_MONTHS[m - 1] if ar else _dt.date(y, m, 1).strftime("%B")) + f" {y}")
        first, last = _dt.date(y, m, 1), _dt.date(y, m, calendar_days(y, m))
        h1, h2 = hijri_of(first, self.store), hijri_of(last, self.store)
        hn = lambda h: HIJRI_MONTHS[h[1] - 1][0 if ar else 1]
        self.cal_htitle.config(text=(f"{hn(h1)} {h1[0]}" if h1[1] == h2[1] else
                                     f"{hn(h1)} – {hn(h2)} {h2[0]}"))
        w, h, cw, ch = self.cal_geom()
        heads = ("سبت", "حد", "اتنين", "تلات", "أربع", "خميس", "جمعة") if ar else \
            ("Sat", "Sun", "Mon", "Tue", "Wed", "Thu", "Fri")
        X = lambda col: (w - 4 - (col + 1) * cw) if ar else (4 + col * cw)
        for col in range(7):
            cv.create_text(X(col) + cw / 2, 10, text=heads[col], font=("Segoe UI Semibold", 9), fill=MUTED)
        lead = (first.weekday() + 2) % 7
        today = _dt.date.today()
        for i in range(calendar_days(y, m)):
            d = first + _dt.timedelta(days=i)
            r_, col = divmod(lead + i, 7)
            x0, y0 = X(col), 24 + r_ * ch
            occ = occasions_on(d, self.store)
            evs = events_on(self.store, d)
            fill = _hexmix(CARD, TEXT, 0.04 if d.weekday() != 4 else 0.08)
            if occ:
                grp = OCCASIONS[occ[0].rstrip("+")][3]
                fill = _hexmix(CARD, pal({"islamic": "green", "eg": "red", "christian": "blue",
                                          "world": "peach"}.get(grp, "mauve")), 0.22)
            if d == self.cal_sel:
                fill = _hexmix(CARD, ACCENT, 0.3)
            round_rect(cv, x0 + 2, y0 + 2, x0 + cw - 2, y0 + ch - 2, 12, fill=fill,
                       outline=ACCENT if d == today else "", width=2)
            nx = x0 + cw - 12 if ar else x0 + 12
            cv.create_text(nx, y0 + 15, text=str(d.day), font=("Segoe UI Semibold", 12), fill=TEXT)
            hy, hm_, hd = hijri_of(d, self.store)
            hx = x0 + 12 if ar else x0 + cw - 12
            if hd == 1:
                hname = HIJRI_MONTHS[hm_ - 1][0 if ar else 1]
                cv.create_text(hx, y0 + 14, text=(f"{hname} 1" if ar else f"1 {hname}"), font=("Segoe UI Semibold", 8),
                               fill=pal("green"), anchor="w" if ar else "e")
            else:
                cv.create_text(hx, y0 + 14, text=str(hd), font=(UI_FONT, 8), fill=MUTED)
            if occ:
                big = ch > 62
                cv.create_text(x0 + cw / 2, y0 + (ch * 0.42 if big else ch / 2 + 4), text=OCCASIONS[occ[0].rstrip("+")][2],
                               font=(EMOJI_FONT, 13))
                if big:
                    nm = occ_name(occ[0], ar)
                    nm = re.sub(r"\s*\(.*?\)", "", nm)
                    cv.create_text(x0 + cw / 2, y0 + ch * 0.74, text=(rlm(nm) if ar else nm),
                                   font=("Segoe UI Semibold", 9), fill=TEXT, width=cw - 10, justify="center")
            if evs:
                for j in range(min(3, len(evs))):
                    ex = (x0 + 12 + j * 9) if not ar else (x0 + cw - 12 - j * 9)
                    cv.create_oval(ex - 3, y0 + ch - 24 - (0 if not occ else 0), ex + 3, y0 + ch - 18,
                                   fill=pal("mauve"), outline="")
                if not occ and ch > 62:
                    cv.create_text(x0 + cw / 2, y0 + ch / 2 + 2, text=evs[0][1].get("icon", "📌"),
                                   font=(EMOJI_FONT, 12))
                    t_ = evs[0][1].get("title", "")
                    t_ = (t_[:28] + "…") if len(t_) > 29 else t_
                    cv.create_text(x0 + cw / 2, y0 + ch * 0.74, text=(rlm(t_) if ar else t_),
                                   font=("Segoe UI Semibold", 9), fill=TEXT, width=cw - 10, justify="center")
        self.cal_lead = lead

    def cal_click(self, e):
        y, m = self.cal_month
        w, h, cw, ch = self.cal_geom()
        if e.y < 24:
            return
        col = int((w - 4 - e.x) // cw) if self.rtl else int((e.x - 4) // cw)
        r_ = int((e.y - 24) // ch)
        idx = r_ * 7 + col - getattr(self, "cal_lead", 0)
        if 0 <= col < 7 and 0 <= idx < calendar_days(y, m):
            self.cal_sel = _dt.date(y, m, idx + 1)
            self.cal_draw()
            self.cal_show_day(self.cal_sel)

    def cal_show_day(self, d):
        fr = self.cal_day_body
        for w_ in fr.winfo_children():
            w_.destroy()
        ar = self.rtl
        lt = d.timetuple()
        hy, hm_, hd = hijri_of(d, self.store)
        ttk.Label(fr, text=date_str(lt, ar), style="CardTitle.TLabel").pack(anchor=self.E)
        ttk.Label(fr, text=hijri_text((hy, hm_, hd), ar), style="Muted.TLabel").pack(anchor=self.E, pady=(0, 6))
        for k in occasions_on(d, self.store):
            o = OCCASIONS[k.rstrip("+")]
            ttk.Label(fr, text=f"{o[2]}  {occ_name(k, ar)}" if not ar else f"{occ_name(k, ar)}  {o[2]}",
                      style="CardBold.TLabel").pack(anchor=self.E)
        ttk.Label(fr, text=T("cal_events"), style="CardBold.TLabel").pack(anchor=self.E, pady=(10, 2))
        evs = events_on(self.store, d)
        if not evs:
            ttk.Label(fr, text=T("cal_no_events"), style="Muted.TLabel").pack(anchor=self.E)
        for i, ev in evs:
            row = tk.Frame(fr, bg=_hexmix(CARD, ACCENT, 0.08))
            row.pack(fill="x", pady=2)
            tk.Button(row, text="✕", relief="flat", bd=0, bg=row["bg"], fg=BAD, cursor="hand2",
                      command=lambda i=i: self.cal_delete(i)).pack(side=self.O, padx=6)
            when = ev.get("time") or ("طول اليوم" if ar else "all day")
            rp = ev.get("repeat", "once")
            txt = f"{ev.get('icon', '📌')} {when}  ·  {ev['title']}" + ("" if rp == "once" else f"  ({T('rep_' + rp)})")
            tk.Label(row, text=rlm(txt) if ar else txt, bg=row["bg"], fg=TEXT, font=UI_FONT, anchor=self.E,
                     justify=self.J, wraplength=280).pack(side=self.S, fill="x", expand=True, padx=8, pady=5)
        ttk.Label(fr, text=T("cal_add"), style="CardBold.TLabel").pack(anchor=self.E, pady=(12, 2))
        r1 = ttk.Frame(fr, style="Card.TFrame")
        r1.pack(fill="x")
        icon = Choice(r1, EV_ICONS, {i: i for i in EV_ICONS}, width=4)
        icon.set_value("📌")
        icon.pack(side=self.O)
        title = ttk.Entry(r1, justify=self.J)
        title.pack(side=self.S, fill="x", expand=True, padx=(0, 6) if self.rtl else (6, 0))
        ttk.Label(fr, text=T("cal_title"), style="Muted.TLabel").pack(anchor=self.E)
        r2 = ttk.Frame(fr, style="Card.TFrame")
        r2.pack(fill="x", pady=(4, 0))
        tm = ttk.Entry(r2, width=7, justify="center")
        tm.pack(side=self.O)
        ttk.Label(r2, text=T("cal_time"), style="Card.TLabel").pack(side=self.S)
        r3 = ttk.Frame(fr, style="Card.TFrame")
        r3.pack(fill="x", pady=(4, 0))
        rem = ttk.Spinbox(r3, from_=0, to=1440, increment=5, width=5, justify="center")
        rem.set(30)
        rem.pack(side=self.O)
        ttk.Label(r3, text=T("cal_remind"), style="Card.TLabel").pack(side=self.S)
        rep_seg = Segmented(fr, [(v, T("rep_" + v)) for v in REPEATS_EV], "once", lambda v: None, small=True)
        rep_seg.pack(anchor=self.E, pady=(6, 0))

        def add(e=None):
            t_ = title.get().strip()
            hm_txt = tm.get().strip().translate(AR_DIGITS)
            if not t_:
                self.toast(T("cal_title"), BAD)
                return
            if hm_txt:
                mm = re.fullmatch(r"(\d{1,2})[:.](\d{2})", hm_txt) or re.fullmatch(r"(\d{1,2})()", hm_txt)
                if not mm or int(mm.group(1)) > 23 or (mm.group(2) and int(mm.group(2)) > 59):
                    self.toast(T("cal_bad_time"), BAD)
                    return
                hm_txt = f"{int(mm.group(1)):02d}:{int(mm.group(2) or 0):02d}"
            try:
                rmin = max(0, min(1440, int(float(rem.get() or 30))))
            except ValueError:
                rmin = 30
            self.add_event(t_, d, hm_txt, rep_seg.value, rmin, icon.get_value() or "📌")
            self.toast(T("cal_added"))
        title.bind("<Return>", add)
        ttk.Button(fr, text=T("cal_add_btn"), style="Accent.TButton", command=add).pack(fill="x", pady=(8, 0))

    def add_event(self, title, d, hm="", repeat="once", remind=30, icon="📌"):
        self.store.setdefault("events", []).append({"title": title.strip()[:80], "date": day_key(d), "time": hm,
                                                    "repeat": repeat if repeat in REPEATS_EV else "once",
                                                    "remind": int(remind), "icon": icon})
        self.save(quiet=True)
        self.cal_refresh()

    def cal_delete(self, i):
        evs = self.store.get("events", [])
        if 0 <= i < len(evs):
            del evs[i]
            self.save(quiet=True)
            self.cal_refresh()

    def cal_upcoming(self):
        box = self.cal_up_box
        for w_ in box.winfo_children():
            w_.destroy()
        ar = self.rtl
        today = _dt.date.today()
        items = [(d, "occ", k) for d, k in upcoming_occasions(self.store, today, 370)]
        seen = set()
        for i in range(0, 60):
            d = today + _dt.timedelta(days=i)
            for j, ev in events_on(self.store, d):
                if j not in seen:                       # a repeating event shows once (its next date)
                    seen.add(j)
                    items.append((d, "ev", ev))
        items.sort(key=lambda x: x[0])
        for d, kind, val in items[:60]:
            n = (d - today).days
            when = T("cal_is_today") if n == 0 else (T("cal_tomorrow") if n == 1 else T("cal_in", n=n))
            if kind == "occ":
                o = OCCASIONS[val]
                name, icon = occ_name(val, ar), o[2]
            else:
                name, icon = val["title"], val.get("icon", "📌")
            row = tk.Frame(box, bg=_hexmix(CARD, TEXT, 0.035), cursor="hand2")
            row.pack(fill="x", pady=2, padx=(0, 4) if ar else (4, 0))
            rb = row["bg"]
            lbl = f"{icon}  {name}" if not ar else f"{name}  {icon}"
            tk.Label(row, text=lbl, bg=rb, fg=TEXT, font=("Segoe UI Semibold", 10), anchor=self.E, justify=self.J,
                     wraplength=290).pack(fill="x", padx=8, pady=(4, 0))
            dshort = f"{d.day} {AR_MONTHS[d.month - 1]} {d.year}" if ar else d.strftime("%d %b %Y")
            tk.Label(row, text=(rlm(f"{when}  ·  {dshort}") if ar else f"{when}  ·  {dshort}"), bg=rb,
                     fg=ACCENT if n <= 7 else MUTED, font=SMALL_FONT, anchor=self.E).pack(fill="x", padx=8, pady=(0, 4))
            for wdg in (row, *row.winfo_children()):
                wdg.bind("<Button-1>", lambda e, d=d: (setattr(self, "cal_month", (d.year, d.month)),
                                                       setattr(self, "cal_sel", d), self.cal_refresh()))

    # chat and the character
    def occ_line(self, d, key, ar):
        """'رمضان يوم الاتنين 8 فبراير 2027، فاضل 72 يوم 🌙'"""
        n = (d - _dt.date.today()).days
        o = OCCASIONS[key]
        hy, hm_, hd = hijri_of(d, self.store)
        if ar:
            left = "النهارده! " if n == 0 else ("بكره! " if n == 1 else f"فاضل {say_days(n)} ")
            note = " (حسب رؤية الهلال)" if o[3] == "islamic" else ""
            return f"{o[2]} {o[0]}: {left}— يوم {date_str(d.timetuple())}{note}"
        left = "today! " if n == 0 else ("tomorrow! " if n == 1 else f"in {n} days ")
        return f"{o[2]} {o[1]}: {left}— {date_str(d.timetuple(), False)}"

    def cal_tick(self, now):
        store = self.store
        if not self.pets or now - getattr(self, "app_start", now) < 25:
            return
        today = _dt.date.today()
        tk_ = day_key(today)
        ar = speech(store) == "ar"
        lt = time.localtime(now)
        idle = self.ctx.get("idle", 0) if isinstance(getattr(self, "ctx", None), dict) else 0
        said = store.setdefault("cal_said", {})
        if said.get("day") != tk_:
            said.clear()
            said["day"] = tk_
        # holidays today and countdowns (once a day, when you're around)
        if store.get("cal_announce", True) and not said.get("occ") and lt.tm_hour >= 7 and idle < 60 \
                and not self.game and self.phase != "focus":
            said["occ"] = 1
            user = user_word(store)
            occ = occasions_on(today, store)
            p = self.pick_pet()
            if occ and p:
                k = occ[0]
                g = OCC_GREET.get(k, ("كل سنة وانت طيب! 🎉", "Happy holiday! 🎉"))
                p.celebrate((g[0] if ar else g[1]).replace("{u}", user))
            elif p:
                for d, k in upcoming_occasions(store, today + _dt.timedelta(days=1), 31, majors_only=True):
                    n = (d - today).days
                    if n in (30, 14, 7, 3, 2, 1):
                        o = OCCASIONS[k]
                        p.say((f"{o[2]} فاضل {say_days(n)} على {o[0]}!" if n > 1 else f"{o[2]} بكره {o[0]}!") if ar
                              else (f"{o[2]} {o[1]} in {n} days!" if n > 1 else f"{o[2]} {o[1]} is tomorrow!"),
                              7, kind="info")
                        p.wave_until = now + 3
                        break
            todays = events_on(store, today)
            if todays and p:
                names = "، ".join((e.get("time") + " " if e.get("time") else "") + e["title"] for _i, e in todays[:4])
                self.root.after(9000, lambda: (not p.stopped) and p.say(
                    (f"📅 عندك النهارده: {names}" if ar else f"📅 Today: {names}"), 9, kind="info"))
            self.save(quiet=True)
        # reminders before timed events
        for i, ev in events_on(store, today):
            if not ev.get("time"):
                continue
            try:
                hh, mm = (int(x) for x in ev["time"].split(":"))
            except ValueError:
                continue
            at = time.mktime((today.year, today.month, today.day, hh, mm, 0, 0, 0, -1))
            left = at - now
            key_b, key_n = f"b{i}{ev['time']}", f"n{i}{ev['time']}"
            rmin = int(ev.get("remind", 30) or 0)
            p = None
            if rmin and 60 < left <= rmin * 60 and key_b not in said:
                said[key_b] = 1
                p = self.pick_pet()
                if p:
                    p.reminder = (f"{ev.get('icon', '📌')} بعد {say_duration(left)}: {ev['title']}" if ar
                                  else f"{ev.get('icon', '📌')} In {say_duration(left, False)}: {ev['title']}")
            elif -120 <= left <= 60 and key_n not in said:
                said[key_n] = 1
                p = self.pick_pet()
                if p:
                    p.reminder = (f"{ev.get('icon', '📌')} دلوقتي: {ev['title']} ⏰" if ar
                                  else f"{ev.get('icon', '📌')} Now: {ev['title']} ⏰")
            if p:
                p.wave_until = now + 3
                play_sound(store, "chime")
                self.save(quiet=True)

    def build_games_page(self, f):
        """Every game in one place: a big card for each, with its best score and a Play button."""
        self.game_cards = []
        sf = ScrollFrame(f, bg=BG)
        sf.pack(fill="both", expand=True)
        grid = tk.Frame(sf.inner, bg=BG)
        grid.pack(anchor="n", pady=(4, 0))
        games = [("xo", "❌", "g_xo", "gd_xo", "sapphire"), ("chicken", "🐔", "g_chicken", "gd_chicken", "peach"),
                 ("bugs", "🐞", "g_bug", "gd_bug", "red"), ("coffee", "☕", "g_coffee", "gd_coffee", "yellow"),
                 ("memory", "🧠", "g_memory", "gd_memory", "mauve"), ("quiz", "❓", "g_quiz", "gd_quiz", "green"),
                 ("rps", "✊", "g_rps", "gd_rps", "pink"), ("guess", "🔢", "g_guess", "gd_guess", "teal"),
                 ("type", "⌨", "g_type", "gd_type", "lavender"), ("simon", "🎨", "g_simon", "gd_simon", "flamingo"),
                 ("snake", "🐍", "g_snake", "gd_snake", "green"), ("tf", "✅", "g_tf", "gd_tf", "sky")]
        cols = 4 if self.root.winfo_width() >= 1450 or self.root.winfo_screenwidth() >= 1600 else 3
        for i, (key, icon, tkey, dkey, col) in enumerate(games):
            card = GameCard(grid, icon, T(tkey), T(dkey), pal(col), lambda k=key: self.play_game(k), key)
            card.new = key in ("rps", "guess", "type", "simon", "snake", "tf")
            card.paint("idle")
            r_, c_ = divmod(i, cols)
            card.grid(row=r_, column=(cols - 1 - c_) if self.rtl else c_, padx=10, pady=10)
            self.game_cards.append(card)
        self.refresh_games()

    def refresh_games(self):
        for card in getattr(self, "game_cards", []):
            try:
                card.set_best(self.game_best(card.key))
            except tk.TclError:
                pass

    def game_best(self, key):
        st = self.store
        if key == "xo":
            sc = st.get("xo_score", {})
            return T("xo_line", a=sc.get("me", 0), b=sc.get("pet", 0), c=sc.get("draw", 0))
        if key == "bugs":
            best = max([int(d.get("bug_best", 0)) for d in st.get("stats", {}).values()] + [0])
            return T("best_n", n=best) + "   ⏱ " + fmt_mmss(self.game_secs("bugs"))
        if key == "coffee":
            return T("best_n", n=best_score(st)) + "   ⏱ " + fmt_mmss(self.game_secs("coffee"))
        if key == "chicken":
            return T("best_n", n=int(st.get("chicken_best", 0) or 0)) + "   ⏱ " + \
                fmt_mmss(self.game_secs("chicken"))
        if key == "memory":
            b = int(st.get("memory_best", 0) or 0)
            return T("best_moves", n=b) if b else T("not_yet")
        if key == "quiz":
            return T("best_n", n=int(st.get("quiz_best", 0) or 0))
        if key in ("type", "tf"):
            return T("best_n", n=int(st.get(key + "_best", 0) or 0)) + "   ⏱ " + fmt_mmss(self.game_secs(key))
        if key == "guess":
            b = int(st.get("guess_best", 0) or 0)
            return T("best_tries", n=b) if b else T("not_yet")
        if key in ("rps", "simon", "snake"):
            return T("best_n", n=int(st.get(key + "_best", 0) or 0))
        return ""

    def todo_submit(self):
        text = self.todo_entry.get().strip()
        if text:
            self.todo_entry.delete(0, "end")
            self.add_todo(text)

    def set_addon(self, key, value):
        self.store["addons"][key] = bool(value)
        self.save(quiet=True)
        if key == "weather" and value:
            self.refresh_weather(force=True)
        self.update_addons_status()

    def fill_cities(self, code):
        rows = cities_of(code)
        lab_map = {r_[1]: (r_[0] if self.rtl else r_[1]) for r_ in rows}
        lab_map["__other__"] = T("other_city")
        self.city_box.set_options([r_[1] for r_ in rows] + ["__other__"], lab_map,
                                  icons={**{r_[1]: "📍" for r_ in rows}, "__other__": "🔎"})

    def pick_country(self, code):
        self.city_country = code
        self.fill_cities(code)
        rows = cities_of(code)
        if rows:                                         # the capital (first city) until you pick another one
            self.pick_city(rows[0][1])
            self.city_box.set_value(rows[0][1])

    def pick_city(self, v):
        if v == "__other__":
            self.city_entry.focus_set()
            return
        code = getattr(self, "city_country", "EG")
        for ar_, en, lat, lon, tz in cities_of(code):
            if en == v:
                c_ = COUNTRY[code]
                self.set_city({"name": ar_, "name_en": en, "lat": lat, "lon": lon, "country": code, "tz": tz,
                               "std": c_[4]})
                return

    def set_city(self, city):
        self.store["city"] = city
        self.prayer_cache = (None, {})
        self.weather = None
        self.save(quiet=True)
        self.refresh_weather(force=True)
        self.toast(T("city_saved"))
        if getattr(self, "city_msg", None) and self.city_msg.winfo_exists():
            self.city_msg.config(text=T("city_saved"))
        self.update_addons_status()

    def search_city(self):
        name = self.city_entry.get().strip()
        if not name:
            return
        code = getattr(self, "city_country", "EG")
        for ar_, en, lat, lon, tz in cities_of(code):
            if name in (ar_, en) or name.lower() == en.lower():
                self.set_city({"name": ar_, "name_en": en, "lat": lat, "lon": lon, "country": code, "tz": tz,
                               "std": COUNTRY[code][4]})
                self.city_box.set_value(en)
                return
        self.city_msg.config(text=T("searching"))
        self.geo_result = None

        def work():
            try:
                self.geo_result = geocode_city(name, LANG, code) or "none"
            except Exception:
                self.geo_result = "none"
        threading.Thread(target=work, daemon=True).start()
        self.root.after(300, self.wait_geo)

    def wait_geo(self):
        res = self.geo_result
        if res is None:
            self.root.after(300, self.wait_geo)
            return
        self.geo_result = None
        if res == "none":
            if self.city_msg.winfo_exists():
                self.city_msg.config(text=T("city_not_found"))
            return
        self.set_city(res)
        if self.city_box.winfo_exists():
            self.city_box.set(res["name"])

    def update_addons_status(self):
        if not getattr(self, "addon_stats", None) or not self.addon_stats["weather_now"].winfo_exists():
            return
        self.addon_stats["weather_now"].set(self.weather_text())
        self.addon_stats["next_prayer"].set(self.prayer_text())
        times = self.prayers_today() if self.addon("prayer") else {}
        if times:
            self.prayer_lbl.config(text=T("prayer_today") + ":\n" + "   ".join(
                f"{T('p_' + p)} {fmt_minutes(times[p])}" for p in PRAYERS))
        else:
            self.prayer_lbl.config(text="")
        sc = self.store["xo_score"]
        best = max([int(d.get("bug_best", 0)) for d in self.store.get("stats", {}).values()] + [0])
        if self.games_lbl is None:
            return
        self.games_lbl.config(text=f"XO:  {T('xo_you')} {sc['me']}  ·  O {sc['pet']}  ·  {T('xo_draws')} {sc['draw']}\n"
                                   f"{T('bugs_best')}: {best}    ·    {T('st_best')}: {best_score(self.store)}")

    # ----- welcome screen -----
    def show_welcome(self):
        self.root.deiconify()
        w = tk.Toplevel(self.root)
        self.welcome = w
        w.title(T("w_title"))
        w.configure(bg=CARD)
        w.resizable(False, False)
        w.transient(self.root)
        W, H = 540, 600
        x = self.root.winfo_rootx() + (self.root.winfo_width() - W) // 2
        y = self.root.winfo_rooty() + 60
        w.geometry(f"{W}x{H}+{max(0, x)}+{max(0, y)}")
        anchor = self.E
        hero = tk.Canvas(w, width=W, height=120, bg=ACCENT, highlightthickness=0)
        hero.pack(fill="x")
        chars = [cfg for cfg in self.store["characters"].values()][:3]
        for k, cfg in enumerate(chars):
            img = self.sprites.get(cfg, "wave", 1, CALM_FACE, 0, False, False, 3, None)
            hero.create_image(W / 2 + (k - (len(chars) - 1) / 2) * 90, 116, image=img, anchor="s")
        body = tk.Frame(w, bg=CARD, padx=28, pady=16)
        body.pack(fill="both", expand=True)
        tk.Label(body, text=T("w_title"), bg=CARD, fg=TEXT, font=("Segoe UI Semibold", 17)).pack(anchor=anchor)
        tk.Label(body, text=T("w_sub"), bg=CARD, fg=MUTED, font=SMALL_FONT, wraplength=470,
                 justify=self.J).pack(anchor=anchor, pady=(2, 12))

        def field(label):
            tk.Label(body, text=label, bg=CARD, fg=TEXT, font=("Segoe UI Semibold", 10)).pack(anchor=anchor, pady=(6, 2))

        def entry(value):
            e = tk.Entry(body, justify=self.J, font=(AR_FONT, 11), bg=INPUT, fg=TEXT, insertbackground=TEXT,
                         relief="flat", highlightthickness=2, highlightbackground=BORDER, highlightcolor=ACCENT)
            e.insert(0, value)
            e.pack(fill="x", ipady=4)
            return e
        field(T("w_name"))
        name_e = entry(self.store.get("user_name", ""))
        field(T("w_char"))
        char_e = entry(self.store["active"])
        row = tk.Frame(body, bg=CARD)
        row.pack(fill="x", pady=(10, 0))
        g = self.store["characters"][self.store["active"]].get("gender", "male")
        gseg = Segmented(row, [(v, lab("gender", v)) for v in GENDERS], g, None)
        gseg.pack(side=self.S)
        lseg = Segmented(row, [("ar", "عربي"), ("en", "English")], LANG, None)
        lseg.pack(side=self.O)
        tseg = Segmented(row, [("light", "☀ " + T("light")), ("dark", "☾ " + T("dark"))], THEME, None)
        tseg.pack(side=self.O, padx=8)
        field(T("w_city"))
        lab_map = {c_[1]: (c_[0] if self.rtl else c_[1]) for c_ in CITIES}
        city_box = Choice(body, [c_[1] for c_ in CITIES], lab_map, width=30)
        if self.store["city"].get("name_en") in lab_map:
            city_box.set_value(self.store["city"]["name_en"])
        city_box.pack(fill="x")
        btns = tk.Frame(body, bg=CARD)
        btns.pack(fill="x", side="bottom", pady=(14, 0))

        def finish(apply=True):
            if apply:
                self.store["user_name"] = name_e.get().strip()
                cname = char_e.get().strip()
                self.selected_char = self.store["active"]
                if cname and cname != self.store["active"]:
                    self.rename_char(cname)
                if gseg.value != self.store["characters"][self.store["active"]].get("gender"):
                    self.selected_char = self.store["active"]
                    self.set_gender(gseg.value)
                v = city_box.get_value()
                for ar_, en, lat, lon in CITIES:
                    if en == v:
                        self.store["city"] = {"name": ar_, "name_en": en, "lat": lat, "lon": lon}
                        self.prayer_cache = (None, {})
                        self.refresh_weather(force=True)
            self.store["welcome_done"] = True
            self.save(quiet=True)
            try:
                w.destroy()
            except tk.TclError:
                pass
            if apply and (lseg.value != LANG or tseg.value != THEME):
                set_lang(lseg.value)
                self.store["lang"] = lseg.value
                self.store["theme"] = tseg.value
                apply_theme(tseg.value)
                self.save(quiet=True)
                self.setup_style()
                self.build_ui()
                for p in self.pets.values():
                    p.build_menu()
            for p in self.pets.values():
                p.introduce()
        ttk.Button(btns, text=T("w_start"), style="Accent.TButton", command=finish).pack(side=self.S)
        ttk.Button(btns, text=T("w_skip"), command=lambda: finish(False)).pack(side=self.O)
        w.protocol("WM_DELETE_WINDOW", lambda: finish(False))

    # ----- help window -----
    def show_guide(self):
        lang = "ar" if self.rtl else "en"
        blocks = [("h1", T("help_win"))]
        for title, lines in HELP_TEXT[lang]:
            blocks.append(("h", title))
            blocks.append(("list", lines))
        blocks.append(("h", T("copy_h")))
        blocks.append(("copyright",))
        self.info_window(T("help_win"), blocks)

    def show_guide_old(self):
        top = tk.Toplevel(self.root)
        top.title(T("help_win"))
        top.configure(bg=CARD)
        top.geometry("640x620")
        txt = tk.Text(top, wrap="word", font=UI_FONT, bg=CARD, fg=TEXT, relief="flat", padx=22, pady=16,
                      highlightthickness=0)
        txt.pack(fill="both", expand=True)
        txt.tag_configure("h1", font=("Segoe UI Semibold", 16), spacing3=8, foreground=ACCENT)
        txt.tag_configure("h", font=("Segoe UI Semibold", 12), spacing1=12, spacing3=4)
        txt.tag_configure("li", lmargin1=8, lmargin2=22, rmargin=8, spacing1=3)
        txt.tag_configure("all", justify=self.J)
        txt.insert("end", T("help_win") + "\n", "h1")
        for title, lines in HELP_TEXT["ar" if self.rtl else "en"]:
            txt.insert("end", title + "\n", "h")
            for line in lines:
                txt.insert("end", "•  " + line + "\n", "li")
        txt.tag_add("all", "1.0", "end")
        txt.config(state="disabled")

    # ----- install the optional libraries -----
    def install_extras(self):
        missing = list(getattr(self, "missing_extras", []))
        if not missing:
            return
        py = sys.executable
        if py.lower().endswith("pythonw.exe"):
            py = py[:-5] + ".exe"
        cmd = [py, "-m", "pip", "install", *missing]
        self.toast(T("installing"))
        state = {}

        def work():
            try:
                flags = 0x08000000 if sys.platform == "win32" else 0
                r = subprocess.run(cmd, capture_output=True, text=True, timeout=600, creationflags=flags)
                state["ok"] = r.returncode == 0
            except Exception:
                state["ok"] = False

        def wait():
            if "ok" not in state:
                self.root.after(500, wait)
                return
            if state["ok"]:
                self.toast(T("installed"))
            else:
                self.toast(T("install_fail", cmd="pip install " + " ".join(missing)), BAD)
        threading.Thread(target=work, daemon=True).start()
        self.root.after(500, wait)

    # ----- studio animation -----
    def draw_mascot(self, t):
        c = self.mascot
        c.delete("all")
        chars = [cfg for cfg in self.store["characters"].values() if cfg.get("on_desktop")] or \
                list(self.store["characters"].values())
        c.create_rectangle(10, 76, 190, 79, fill=SIDEBAR_ACT, outline="")
        n = min(3, len(chars))
        for k, cfg in enumerate(chars[:3]):
            x = 100 + (k - (n - 1) / 2) * 52 + math.sin(t * 0.8 + k) * 10
            direction = 1 if math.cos(t * 0.8 + k) > 0 else -1
            img = self.sprites.get(cfg, "walk", frame_for("walk", t + k * 0.2), CALM_FACE, direction,
                                   False, False, 2, None)
            c.create_image(x, 77, image=img, anchor="s")
        if len(chars) > 3:
            c.create_text(186, 14, text=f"+{len(chars) - 3}", anchor="ne", fill=SIDEBAR_SUB,
                          font=("Segoe UI Semibold", 10))

    def animate(self):
        try:
            self.tick += 1
            t = self.tick * 0.09
            pump_file_drops()
            if self.root.state() not in ("iconic", "withdrawn"):
                if self.mascot.winfo_ismapped():
                    self.draw_mascot(t)
                if self.page == "home":
                    self.draw_home(t)
                    if UI_STYLE in ("clay", "glass"):
                        mask_corners(self.scene, max(int(self.scene.winfo_width()), 300),
                                     max(int(self.scene.winfo_height()), 100), 16, CARD)
                    if self.tick % 4 == 0:
                        self.update_now()
                elif self.page == "chars":
                    self.draw_preview(t)
                elif self.page == "moods":
                    self.draw_mood_preview(t)
                    if self.tick % 20 == 0:
                        self.mood_cards_mark()
                elif self.page == "rem":
                    if self.tick % 20 == 1:
                        self.update_stats()
                elif self.page == "addons":
                    if self.tick % 22 == 2:
                        self.update_addons_status()
                elif self.page == "look":
                    if self.tick % 2 == 0:
                        self.paint_bubble_tiles()
        except Exception:
            log_error()
        self.root.after(90, self.animate)

    def mood_cards_mark(self):
        name = self.mood.get("name")
        if getattr(self, "_marked", None) != name:
            self._marked = name
            self.refresh_moods()


def show_splash(seconds=2.6):
    """A launch screen: the app name, a little character waving and "Welcome", then the studio opens."""
    root = tk.Tk()
    root.withdraw()
    try:
        store = load_store()
        apply_store_look(store)
        set_lang(store.get("lang", "ar"))
    except Exception:
        store = None
    W, H = 520, 340
    top = tk.Toplevel(root)
    borderless(top)
    top.attributes("-topmost", True)
    sw, sh = top.winfo_screenwidth(), top.winfo_screenheight()
    top.geometry(f"{W}x{H}+{(sw - W) // 2}+{(sh - H) // 2}")
    top.config(bg=TRANSBG)
    make_transparent(top)
    c = tk.Canvas(top, width=W, height=H, bg=TRANSBG, highlightthickness=0)
    c.pack()
    cfgs = []
    if store:
        cfgs = [v for v in store["characters"].values() if v.get("on_desktop")][:2] or \
            list(store["characters"].values())[:2]
    if not cfgs:
        cfgs = [new_character("male")]
    sprites = SpriteCache()
    t0 = time.time()
    a1, a2 = ACCENT, PAL.get("pink", ACCENT)
    ar = LANG == "ar"

    def frame():
        t = time.time() - t0
        k = min(1.0, t / 0.45)
        e = 1 - (1 - k) ** 3
        fade = max(0.0, (t - (seconds - 0.4)) / 0.4)
        c.delete("all")
        sc = 0.9 + 0.1 * e
        x1, y1, x2, y2 = W / 2 - 240 * sc, H / 2 - 150 * sc, W / 2 + 240 * sc, H / 2 + 150 * sc
        round_rect(c, x1, y1 + 8, x2, y2 + 8, 36, fill=_hexmix(BG, "#000000", 0.25), outline="")
        round_rect(c, x1, y1, x2, y2, 36, fill=CARD, outline=_hexmix(CARD, a1, 0.35), width=2)
        c.create_text(W / 2, y1 + 62, text="Pixel Pal", font=("Segoe UI Black", int(30 * sc)), fill=a1)
        c.create_text(W / 2, y1 + 98, text=(rlm("أهلاً بيك 👋") if ar else "Welcome 👋") if t > 0.4 else "",
                      font=("Segoe UI Semibold", 15), fill=TEXT)
        n = len(cfgs)
        for i, cfg in enumerate(cfgs):
            pose = "wave" if t > 0.5 else "stand"
            img = sprites.get(cfg, pose, int(t * 5) % 2, CALM_FACE, 0, False, False, 4, None)
            x = W / 2 + (i - (n - 1) / 2) * 120
            bob = -abs(math.sin(t * 4 + i)) * 6 if t < 1.2 else 0
            c.create_image(x, y2 - 48 + bob, image=img, anchor="s")
            frame.keep = getattr(frame, "keep", []) + [img]
        bw = (x2 - x1 - 120) * min(1.0, t / (seconds - 0.4))
        round_rect(c, x1 + 60, y2 - 30, x2 - 60, y2 - 24, 3, fill=_hexmix(CARD, a1, 0.18), outline="")
        if bw > 6:
            round_rect(c, x1 + 60, y2 - 30, x1 + 60 + bw, y2 - 24, 3, fill=a2, outline="")
        c.create_text(W / 2, y2 - 12, text="© Ahmed Hallawa", font=(UI_FONT, 8), fill=MUTED)
        if len(getattr(frame, "keep", [])) > 60:
            frame.keep = frame.keep[-6:]
        try:
            top.attributes("-alpha", 1 - fade)
        except tk.TclError:
            pass
        if t < seconds:
            top.after(30, frame)
        else:
            top.destroy()
            root.quit()
    frame()
    root.mainloop()
    try:
        root.destroy()
    except tk.TclError:
        pass


SELFTEST_REPORT = os.path.join(DATA_DIR, "selftest_report.txt")


def run_selftest():
    """Checks every feature that can run without a person at the mouse or keyboard, writes
    selftest_report.txt (PASS / FAIL per check, SKIP for the checks that need a real person) and exits.
    Started with the environment variable PIXELPAL_SELFTEST=1."""
    rows = []                       # (status, name, detail)
    state = {}

    def check(name, fn):
        try:
            ok, detail = fn()
            rows.append(("PASS" if ok else "FAIL", name, str(detail)))
        except Exception as e:
            rows.append(("FAIL", name, f"exception: {e!r}"))
            log_error()

    def skip(name, why):
        rows.append(("SKIP", name, why))

    def pump(sec):
        end = time.time() + sec
        while time.time() < end:
            state["app"].root.update()
            time.sleep(0.02)

    # ---- data and files
    def t_data_dir():
        probe = os.path.join(DATA_DIR, "selftest_probe.tmp")
        with open(probe, "w", encoding="utf-8") as f:
            f.write("ok")
        os.remove(probe)
        return True, DATA_DIR
    check("data folder is writable", t_data_dir)

    def t_app():
        state["app"] = App()
        state["app"].apply_alpha()
        return True, f"version {APP_VERSION}, lang {state['app'].store.get('lang')}"
    check("app window and settings start", t_app)

    def t_save_load():
        app = state["app"]
        stamp = f"selftest-{int(time.time())}"
        app.store["selftest_stamp"] = stamp
        app.save(quiet=True)
        ok = load_store().get("selftest_stamp") == stamp
        app.store.pop("selftest_stamp", None)
        app.save(quiet=True)
        return ok, f"saved and reloaded: {ok}"
    if "app" in state:
        check("save and reload data (pet_data.json)", t_save_load)

    def t_backup():
        p = make_backup(force=True)
        return bool(p) and os.path.exists(p), p or "no backup made"
    check("manual backup of data", t_backup)

    def t_update_protect():
        protect_data_on_update()
        return True, f"backups kept: {len(list_backups())}"
    check("update protection runs without error", t_update_protect)

    def t_sounds():
        if not IS_MAC:
            return True, "not macOS: this check is for the Mac build"
        prepare_sounds()
        made = [n for n in SOUND_SPECS if os.path.exists(os.path.join(SOUND_DIR, n + ".wav"))]
        play_sound({"sounds": True}, "chime")
        ok = len(made) == len(SOUND_SPECS) and (shutil.which("afplay") is not None or not IS_MAC)
        return ok, f"{len(made)}/{len(SOUND_SPECS)} sound files, afplay found: {shutil.which('afplay') is not None}"
    check("sound files are made and played", t_sounds)

    # ---- Mac system readings
    def t_idle():
        v = seconds_since_input()
        return isinstance(v, (int, float)) and v >= 0, f"idle {float(v):.1f} s"
    check("idle time (ioreg HIDIdleTime) reads", t_idle)

    def t_frontmost():
        v = foreground_title()
        return isinstance(v, str), f"frontmost app: {v!r}"
    check("frontmost app name (lsappinfo) reads", t_frontmost)

    def t_battery():
        v = battery_status()
        return isinstance(v, tuple) and len(v) == 2, f"battery: {v} (None means no battery, normal on a Mac mini / VM)"
    check("battery reading (pmset) runs", t_battery)

    def t_boot():
        if not IS_MAC:
            return True, "not macOS"
        out = _run_text(["sysctl", "-n", "kern.boottime"]).strip()
        return bool(out), out[:80] or "empty"
    check("boot time (sysctl) reads", t_boot)

    def t_internet():
        return True, f"internet reachable from this machine: {internet_ok()}"
    check("internet check runs", t_internet)

    # ---- the window and the pet (needs a real Tk window; the macOS runner has one)
    def t_work_area():
        l, t, r, b = work_area(state["app"].root)
        return all(isinstance(v, int) for v in (l, t, r, b)) and r > l and b > t, f"work area {(l, t, r, b)}"

    def t_pets():
        app = state["app"]
        if not app.pets:
            app.start_pets()
        pump(1.5)
        if not app.pets:
            return False, "no pet window appeared"
        state["pet"] = next(iter(app.pets.values()))
        return True, f"pet windows: {len(app.pets)}"

    if "app" in state:
        check("work area (above Dock) is read", t_work_area)
        check("pet window opens", t_pets)

    if "pet" in state:
        pet = state["pet"]

        def t_visible():
            pump(1)
            return bool(pet.win.winfo_viewable()), f"viewable: {bool(pet.win.winfo_viewable())}"
        check("pet is visible on screen", t_visible)

        def t_transparent():
            if not IS_MAC:
                return True, "not macOS: this check is for the Mac build"
            v = pet.win.attributes("-transparent")
            return bool(v) and str(v) not in ("0", ""), f"-transparent = {v}"
        check("pet background is see-through (window setting)", t_transparent)

        def t_position():
            app = state["app"]
            sw, sh = app.root.winfo_screenwidth(), app.root.winfo_screenheight()
            pump(1)
            x, y = pet.win.winfo_rootx(), pet.win.winfo_rooty()
            w, h = pet.win.winfo_width(), pet.win.winfo_height()
            ok = w > 1 and h > 1 and 0 <= x < sw and 0 <= y < sh
            return ok, f"screen {sw}x{sh}, window at ({x},{y}) size {w}x{h}"
        check("pet window is inside the screen", t_position)

        def t_above_dock():
            l, t, r, b = work_area(state["app"].root)
            return pet.ground_y <= b + 1, f"pet ground y={pet.ground_y:.0f}, Dock/taskbar top={b}"
        check("pet stands above the Dock/taskbar", t_above_dock)

        def t_walk():
            pet.do_action("walk", 4.0)
            x0 = pet.x
            pump(4.5)
            x1 = pet.x
            return abs(x1 - x0) > 1, f"x {x0:.0f} -> {x1:.0f}"
        check("pet walks along the screen", t_walk)

        def t_intents():
            app = state["app"]
            total, bad = 0, []
            for lang in LANGS:
                for keys, _ in SUGGEST[lang]:
                    total += 1
                    msg = keys[0]
                    got = []
                    try:
                        pet.handle_message(msg, on_reply=lambda r, g=got: g.append(r))
                        end = time.time() + 8
                        while not got and time.time() < end:
                            app.root.update()
                            time.sleep(0.02)
                        if not (got and isinstance(got[0], str) and got[0].strip()):
                            bad.append(f"{lang}:{msg} no reply")
                    except Exception as e:
                        bad.append(f"{lang}:{msg} {e!r}")
                    pump(0.2)
            detail = f"{total - len(bad)}/{total} chat topics answered"
            if bad:
                detail += " | failed: " + "; ".join(bad[:8])
            return not bad, detail
        check("every built-in chat topic gets an answer", t_intents)

        def t_talk_bar(text, lang):
            got = []
            state["app"].talk_to_pet(text, on_reply=lambda r: got.append(r))
            end = time.time() + 15
            while not got and time.time() < end:
                state["app"].root.update()
                time.sleep(0.02)
            return bool(got), (f"{text!r} -> {got[0][:60]!r}" if got else f"{text!r}: no reply in 15 s")
        check("talk bar (Arabic) answers", lambda: t_talk_bar("عامل ايه؟", "ar"))
        check("talk bar (English) answers", lambda: t_talk_bar("hello, how are you?", "en"))

    # ---- checks that need a person (cannot be automated on a CI machine)
    skip("drag the pet with the mouse", "needs a person: press on the pet and move it")
    skip("type in the chat box with the keyboard", "needs a person: focus the box and type")
    skip("parachute from a height", "needs a person: drag the pet up and let go")
    skip("transparency over a real wallpaper", "needs a person: look at the pet on a coloured desktop")
    skip("sits on top of a window", "not built for macOS yet")
    skip("music detection, typing counter, tray icon, lid events, run at login", "not built for macOS yet")

    # ---- close and read the error log
    def t_errors():
        if not os.path.exists(LOG_PATH):
            return True, "no error log"
        txt = open(LOG_PATH, encoding="utf-8", errors="replace").read()
        return not txt.strip(), (f"error log has {len(txt.splitlines())} lines: {txt[-300:]!r}" if txt.strip() else "error log is empty")
    check("no errors were written to the error log", t_errors)

    if "app" in state:
        try:
            state["app"].root.destroy()
        except Exception as e:
            rows.append(("FAIL", "app closes cleanly", repr(e)))

    passed = sum(1 for r in rows if r[0] == "PASS")
    failed = sum(1 for r in rows if r[0] == "FAIL")
    skipped = sum(1 for r in rows if r[0] == "SKIP")
    lines = [f"Pixel Pal {APP_VERSION} self-test",
             f"Platform: {sys.platform} | Python {sys.version.split()[0]} | Tk {tk.TkVersion} | {time.strftime('%Y-%m-%d %H:%M:%S')}",
             ""]
    lines += [f"[{st}] {name}: {detail}" for st, name, detail in rows]
    lines += ["", f"Result: {passed} PASS, {failed} FAIL, {skipped} SKIP (SKIP = needs a person at the mouse or keyboard)"]
    text = "\n".join(lines)
    try:
        with open(SELFTEST_REPORT, "w", encoding="utf-8") as f:
            f.write(text + "\n")
    except OSError:
        pass
    print("SELFTEST_BEGIN")
    print(text)
    print("SELFTEST_END", flush=True)
    sys.stdout.flush()
    os._exit(0)


def main():
    make_dpi_aware()
    if os.environ.get("PIXELPAL_SELFTEST") == "1":
        run_selftest()
        return
    try:
        # The welcome splash is off by default: on Python 3.14 its images were freed after its
        # Tk window closed ("main thread is not in main loop") and the program aborted at start.
        # Use  --splash  to show it again.
        if "--splash" in sys.argv:
            show_splash()
    except Exception:
        log_error()
    try:
        app = App()
        app.apply_alpha()
        app.root.mainloop()
    except Exception:
        log_error()
        try:
            messagebox.showerror(APP_NAME, f"حصل خطأ. التفاصيل في:\n{LOG_PATH}")
        except Exception:
            pass


if __name__ == "__main__":
    main()
