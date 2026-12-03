---
title: Keeping KeyMagic Up to Date
date: 2026-12-03 12:00:00 +07:00
lang: en
ref: docs/updates
---

## Automatic update checks

KeyMagic checks for a new version once a day, even when the KeyMagic app is closed. When there's one, a window shows what's new, with two buttons:

- **Download** opens the download for your system.
- **Remind Me Tomorrow** hides the window for a day.

If there's no new version, you won't see anything.

Automatic checks start in KeyMagic 3 1.0. Earlier versions only checked when you opened the KeyMagic app.

## Checking by hand

Open the KeyMagic app, go to **Settings** and click **Check for Updates**. The About page has the same button.

## Turning automatic checks off

Go to **Settings** and turn off **Check for updates automatically**. You can still check by hand.

## Installing an update

| System | How to update |
|--------|---------------|
| Windows | Run the new installer. It replaces the old version and keeps your keyboards and settings. |
| macOS | Open the new DMG and drag KeyMagic to Applications, replacing the old one. Then open KeyMagic: if the input method needs updating, it asks to install it. |
| Linux | If you installed from the KeyMagic repository, your system's updates include KeyMagic, for example `sudo apt update && sudo apt upgrade` or `sudo dnf upgrade`. Otherwise install the new `.deb` or `.rpm` package. |

After updating, quit and reopen apps you were typing in, so they use the new version.
