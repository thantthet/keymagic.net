---
title: Moving from KeyMagic 2
date: 2026-12-03 12:00:00 +07:00
lang: en
ref: docs/moving-from-keymagic-2
---

KeyMagic 3 replaces KeyMagic 2 and kEditor on Windows, macOS and Linux. Your keyboards still work. To read why, see [Why KeyMagic 3?](/docs/why-keymagic-3).

## Your keyboards

KeyMagic 3 uses the same `.km2` keyboard files as KeyMagic 2. It doesn't pick up KeyMagic 2's keyboards by itself, so add the ones you use:

1. Find your `.km2` files. If you no longer have them, download them again from the [Keyboards](/keyboards) page.
2. Open KeyMagic 3, go to the Keyboards page, click **Add** and choose a `.km2` file.

KeyMagic 3 comes with popular keyboards and offers them the first time you open it. See [Adding and Managing Keyboards](/docs/managing-keyboards).

## Creating keyboards without kEditor

You don't need kEditor any more. KeyMagic 3's **Create Keyboard** page opens a `.kms` script, recompiles it each time you save, lets you try it as you type, and adds it to your keyboards. Your existing `.kms` scripts work as they are. See [Creating a Keyboard in KeyMagic 3](/docs/kms-to-km2-conversion).

## What's different

| | KeyMagic 2 | KeyMagic 3 |
|---|---|---|
| How it types | Input Method Kit on macOS, IBus on Linux, and outside TSF on Windows | Your system's input methods on every system: TSF on Windows, Input Method Kit on macOS, IBus on Linux |
| Switching | KeyMagic's hotkeys and menu | Your system's input switcher, plus KeyMagic's hotkeys and menu |
| Creating keyboards | kEditor, Windows only | Built into the KeyMagic app on every system |

KeyMagic 3 also checks for updates once a day: see [Keeping KeyMagic Up to Date](/docs/updates).

Because KeyMagic 3 is a system input method, you turn it on once in your system's settings. See [Getting Started](/docs/getting-started).

## Removing KeyMagic 2

You can keep both installed, but having two KeyMagics in your input menu, both answering the same hotkeys, gets confusing. Once KeyMagic 3 works for you:

- **Windows**: uninstall KeyMagic 2 from **Settings → Apps → Installed apps**.
- **macOS**: remove the old KeyMagic from **System Settings → Keyboard → Text Input → Edit…**. Keep **KeyMagic3**.
