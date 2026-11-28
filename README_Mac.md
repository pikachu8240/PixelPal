# Pixel Pal for Mac

## Install (first time)
1. Download `PixelPal-mac-apple-silicon.dmg` (M1/M2/M3/M4 Macs) or `PixelPal-mac-intel.dmg` (older Intel Macs).
   Not sure? Apple menu > About This Mac: "Chip: Apple ..." = apple-silicon, "Processor: Intel" = intel.
2. Open the .dmg and drag **PixelPal** into **Applications**.
3. First launch: the app is not signed with a paid Apple certificate, so macOS blocks a double-click.
   Right-click (or Control-click) **PixelPal** in Applications > **Open** > **Open**.
   If it still says "damaged" or "can't be opened", run once in Terminal:
   `xattr -cr /Applications/PixelPal.app`
   (Or: System Settings > Privacy & Security > "Open Anyway".)
4. If the characters walk along the bottom of the screen above the Dock, that's normal.

## Update (never loses your data)
Download the new .dmg, drag PixelPal into Applications and choose **Replace**. Your stats, badges, scores and
settings live in `~/Library/Application Support/PixelPal` (outside the app), and the app keeps a
`before_update` backup there on the first start of every new version.

## Uninstall
Drag PixelPal to the Trash. To also delete the data, remove `~/Library/Application Support/PixelPal`.

## What differs from Windows
Works the same: characters, studio, chat (Egyptian Arabic), games, calendar, My day, gallery, themes.
Windows only for now: music detection, typing detection, sitting on other windows, tray icon, laptop-lid events.
Right-click on a character: right button, or Control-click.
