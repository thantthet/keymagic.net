---
title: Installation on Linux
date: 2019-03-01 17:23:00 +06:30
lang: en
ref: docs/installation/linux
redirect_from:
  - /installation/linux/
---

## Quick Install (All Distributions)

The easiest way to install KeyMagic 3 on any Linux distribution:

```bash
curl -fsSL https://thantthet.github.io/keymagic-3/install.sh | bash
```

## Distribution-Specific Installation

### Debian/Ubuntu

1. Add the GPG key:
```bash
curl -fsSL https://thantthet.github.io/keymagic-3/keymagic.gpg | sudo gpg --dearmor -o /usr/share/keyrings/keymagic.gpg
```

2. Add the repository:
```bash
echo "deb [signed-by=/usr/share/keyrings/keymagic.gpg] https://thantthet.github.io/keymagic-3/deb stable main" | \
  sudo tee /etc/apt/sources.list.d/keymagic.list
```

3. Install KeyMagic 3:
```bash
sudo apt update
sudo apt install keymagic3
```

### Fedora/RHEL/CentOS

1. Add the repository:
```bash
sudo curl -fsSL https://thantthet.github.io/keymagic-3/rpm/keymagic.repo \
  -o /etc/yum.repos.d/keymagic.repo
```

2. Install KeyMagic 3:
```bash
sudo dnf install keymagic3
```

## Build from Source

For distributions not covered above, such as Arch Linux, you can build KeyMagic 3 from source. These are the same steps the release packages are built with.

1. Install the build tools and libraries: Rust, a C compiler, `make`, `git`, `pkg-config`, and the development packages for IBus, GLib, GTK 3, WebKitGTK 4.1, Ayatana AppIndicator, librsvg and OpenSSL. On Arch Linux:
```bash
sudo pacman -S --needed base-devel git rust pkgconf ibus glib2 gtk3 webkit2gtk-4.1 libayatana-appindicator librsvg openssl
```

2. Get the source code of the latest release. Replace `v1.2.0` with the newest version on the [releases page](https://github.com/thantthet/keymagic-3/releases):
```bash
git clone --depth 1 --branch v1.2.0 https://github.com/thantthet/keymagic-3.git
cd keymagic-3
```

3. Build the engine, the IBus input method and the KeyMagic app:
```bash
cargo build -p keymagic-core --release
make -C keymagic-ibus release
(cd keymagic-shared/gui/src-tauri && cargo build --release)
```

4. Install them:
```bash
sudo make -C keymagic-ibus install
sudo install -Dm755 target/release/keymagic-gui /usr/bin/keymagic3-gui
sudo install -Dm644 keymagic-ibus/data/keymagic3.desktop /usr/share/applications/keymagic3.desktop
sudo install -Dm644 keymagic-ibus/data/icon-256.png /usr/share/icons/hicolor/256x256/apps/keymagic3.png
sudo install -Dm644 -t /usr/share/keymagic3/keyboards keyboards/bundled/*.km2
```

To update later, repeat steps 2 to 4 with the new version.

On desktops other than GNOME, IBus may need to be set up as your input method first. See your distribution's IBus documentation, for example the [Arch Wiki's IBus page](https://wiki.archlinux.org/title/IBus).

## After installing

1. Log out and back in, so IBus finds KeyMagic.
2. Add KeyMagic as an input source and switch to it. See [Getting Started](/docs/getting-started/linux).

## System Requirements

### Supported Distributions
- Debian 10 or later
- Ubuntu 20.04 or later  
- Fedora 35 or later
- RHEL 8 or later
- CentOS 8 or later

### Supported Architectures
- amd64 / x86_64
- arm64 / aarch64

To remove KeyMagic later, see [Uninstalling KeyMagic](/docs/uninstalling/linux).
