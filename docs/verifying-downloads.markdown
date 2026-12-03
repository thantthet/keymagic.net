---
title: Is My Download Genuine?
date: 2026-12-03 12:00:00 +07:00
lang: en
ref: docs/verifying-downloads
---

KeyMagic reads everything you type, so only install a copy you know came from us. Every KeyMagic 3 release is digitally signed. A signature proves who built the file and that nobody has changed it since.

## Why a copy that looks right isn't enough

KeyMagic is open source: anyone can read its code and see what it does. Genuine KeyMagic doesn't record, save or send anything you type. Your typing stays on your computer.

Being open source also means anyone can take that code, add something that secretly records what you type, such as passwords and messages, and build a copy that looks and works exactly like KeyMagic. You can't tell the two apart by using them.

What such a copy can't have is our signature. That's why the checks below matter more than where the file seems to come from or what it's called.

## How releases are built

KeyMagic's source code is public on GitHub. Each release is built and signed by GitHub Actions, GitHub's build service, from the source code tagged for that release, not on anyone's own computer. The build for every release is listed, with its full log, on the [release builds page](https://github.com/thantthet/keymagic-3/actions/workflows/release.yml).

## Where to download

Download KeyMagic only from:

- the [Downloads](/downloads) page on keymagic.net
- the [releases page on GitHub](https://github.com/thantthet/keymagic-3/releases)
- the KeyMagic package repositories for Linux, set up as in the [installation guide](/docs/installation)

KeyMagic's own update check also downloads from GitHub.

**Don't install a copy from anywhere else**, such as a file shared in a chat or group, or a download site. If its signature is missing or shows a different name from the ones below, delete it.

## Windows <i class="fab fa-windows"></i>

The installer and the programs it installs are signed. The publisher is **SignPath Foundation**, which signs KeyMagic for us through its program for open-source projects.

To check the installer before you run it:

1. Right-click `KeyMagic3-Setup-….exe` and choose **Properties**.
2. Open the **Digital Signatures** tab. The signer should be **SignPath Foundation**.
3. Select it and click **Details**. Windows should say **This digital signature is OK**.

When you run the installer, the Windows permission prompt should show **Verified publisher: SignPath Foundation**. If it says **Unknown publisher**, don't continue.

{% include mockups/windows-digital-signatures.html caption="The installer's Properties → Digital Signatures tab should list SignPath Foundation." %}

## macOS <i class="fab fa-apple"></i>

KeyMagic for macOS is signed with the Apple Developer ID of **Big IMPACT Media Company Limited (4M4NDB57J9)** and notarized by Apple. macOS checks this when you first open the app, and won't open a copy that has been changed.

To check it yourself after installing, run this in Terminal:

```bash
spctl -a -vv /Applications/KeyMagic3.app
```

It should say `accepted`, `source=Notarized Developer ID` and `origin=Developer ID Application: Big IMPACT Media Company Limited (4M4NDB57J9)`.

## Linux <i class="fab fa-linux"></i>

The .deb and .rpm packages and the KeyMagic package repositories are signed with the KeyMagic package signing key:

- **Name:** KeyMagic (KeyMagic Package Signing Key)
- **Fingerprint:** `9EA7 59F2 A335 528D F940 FFCD CD60 2989 8AAF 745A`

If you installed from the KeyMagic repository, apt or dnf checks every update against this key for you. To check the key you added, run:

```bash
gpg --show-keys --with-fingerprint /usr/share/keyrings/keymagic.gpg
```

The fingerprint should match the one above.

To check a downloaded .rpm package, import the key, then run `rpm -K`:

```bash
sudo rpm --import https://thantthet.github.io/keymagic-3/keymagic.gpg
rpm -K keymagic3-*.rpm
```

It should end with `digests signatures OK`.

## Something doesn't match?

Don't install it. [Report it](/report) and tell us where you got the file.
