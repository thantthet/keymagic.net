---
title: Uninstalling KeyMagic on macOS
date: 2026-12-04 12:00:00 +07:00
lang: en
ref: docs/uninstalling/macos
---

Uninstalling removes KeyMagic 3 from your computer. The keyboards you added and your settings are kept, so they're still there if you install KeyMagic again.

1. Take KeyMagic out of your input sources. Open **System Settings → Keyboard**, click **Edit…** next to **Input Sources**, select **KeyMagic3** and click **−**.
2. Open the KeyMagic app and go to **Settings**. Under **Input Method**, click **Uninstall…** next to **Uninstall input method**, then **Uninstall**.
3. Quit KeyMagic and move it from your Applications folder to the Trash.
4. Log out and back in if KeyMagic3 still shows in the input menu.

To remove your keyboards and settings too, delete these two folders. In Finder, press **⇧⌘G** and paste a path to go to it:

- `~/Library/Application Support/KeyMagic` (your keyboards)
- `~/Library/Preferences/net.keymagic` (your settings)
