---
title: Uninstalling KeyMagic on Linux
date: 2026-12-04 12:00:00 +07:00
lang: en
ref: docs/uninstalling/linux
---

Uninstalling removes KeyMagic 3 from your computer. The keyboards you added and your settings are kept, so they're still there if you install KeyMagic again.

First take KeyMagic out of your input sources. In GNOME, open **Settings → Keyboard**, and under **Input Sources** click **⋮** next to KeyMagic and choose **Remove**.

Then remove the package:

- **Debian/Ubuntu:** `sudo apt remove keymagic3`
- **Fedora/RHEL/CentOS:** `sudo dnf remove keymagic3`
- **Built from source:** in the `keymagic-3` source folder, run:
  ```bash
  sudo make -C keymagic-ibus uninstall
  sudo rm /usr/bin/keymagic3-gui /usr/share/applications/keymagic3.desktop /usr/share/icons/hicolor/256x256/apps/keymagic3.png
  sudo rm -r /usr/share/keymagic3
  ```

If you won't install it again, remove KeyMagic's package repository too:

- **Debian/Ubuntu:** `sudo rm /etc/apt/sources.list.d/keymagic.list /usr/share/keyrings/keymagic.gpg`
- **Fedora/RHEL/CentOS:** `sudo rm /etc/yum.repos.d/keymagic.repo`

To remove your keyboards and settings too, delete `~/.local/share/keymagic3` (your keyboards) and `~/.config/keymagic3` (your settings).
