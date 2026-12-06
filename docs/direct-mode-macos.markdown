---
title: Direct and Composition Mode - macOS
date: 2025-01-07 12:00:00 +06:30
lang: en
ref: docs/direct-mode-macos
---

## Overview

KeyMagic for macOS types in one of two ways, depending on the app:

- **Direct mode** (default): text goes straight into the app as you type. KeyMagic sends key presses, the same way as on Windows: when a keyboard rule changes earlier characters, it sends backspaces and types the new ones. This needs your permission: see [Letting KeyMagic type](#allow).
- **Composition mode**: the text you're composing is shown underlined until it's finished, then committed.

Both modes produce the same final text. The only difference is how the text looks while you type.

Direct mode is the default for all apps, the same as on Windows. It works in most apps, including Safari, Chrome, Google Docs, Keep and Sheets, Notion, Microsoft Word, TextEdit and chat apps.

A few editors, such as Discord's message box, delete more than one character per backspace. KeyMagic notices, puts back what was deleted, and changes the text in that field directly from then on.

## Letting KeyMagic type {#allow}

macOS has to allow KeyMagic to send key presses. Until you do, KeyMagic uses composition mode in every app, so the text is underlined as you type.

KeyMagic asks when it installs its input method, and the Keyboards page shows **Let KeyMagic type** until you allow it:

1. Click **Allow…** (or open **Settings** and, under **Input Method**, click **Allow…** next to **Permission to type**).
2. In the request from macOS, click **Open System Settings**.
3. Turn on **KeyMagic3-Server**. It's in **Privacy & Security → Device Control and Data Access** (**Accessibility** on older macOS).

**Permission to type** in Settings shows **Allowed** a moment later. KeyMagic only asks when you click **Allow…**, never while you type.

## Which apps use composition mode

Some apps need composition mode to show text correctly. KeyMagic uses it for:

- **Terminals**, by default: Terminal, iTerm2, Ghostty, Warp, kitty, Alacritty, WezTerm and Hyper.
- **Every app, until you let KeyMagic type** (see above).
- **Apps that don't report where the caret is**, such as Photoshop. KeyMagic switches these to composition mode by itself, so you don't need to add them.
- **Any app you add** to the composition mode list.

## Adding an app to composition mode

If text comes out wrong in an app, for example characters are duplicated or the caret jumps, try composition mode for that app.

1. Open the KeyMagic app from the Applications folder or Launchpad.
2. Click **Settings** in the sidebar.
3. Under **Typing**, find **Underline composing text in these apps** and click **+ Add App…**.
4. Pick the app from the list of running apps, or search for it. If the app isn't running, enter its bundle ID instead, for example `com.apple.TextEdit`.
5. Click **Add**.

The change takes effect the next time you switch to that app. You don't need to restart it.

To move an app back to direct mode, click the **×** next to it in the list.

{% include mockups/app-composition-list.html os="macos" caption="In the KeyMagic app: Settings → Typing → + Add App…" %}

## Finding an app's bundle ID

You only need this when the app isn't running.

- **Terminal**: run `osascript -e 'id of app "Application Name"'`. For example, `osascript -e 'id of app "Safari"'` gives `com.apple.Safari`.
- **Finder**: right-click the app, choose **Show Package Contents**, open `Contents/Info.plist` and look for `CFBundleIdentifier`.

## Troubleshooting

If text comes out wrong in one app:

1. Add the app to composition mode (see above) and try again.
2. Make sure KeyMagic is added in System Settings → Keyboard → Input Sources and selected.
3. Switch to another app and back.
4. If the app was already running when KeyMagic was installed or updated, quit and reopen it.

If an app works badly in composition mode, remove it from the list to go back to direct mode.

## Upgrading from an earlier version

In KeyMagic 3 1.2 and earlier, direct mode changed the app's text through the input method, and the **Type with key presses where needed** setting used key presses only in editors such as Google Docs. Now direct mode always types with key presses, so that setting is gone, and KeyMagic asks for permission once.

Before KeyMagic 3 0.0.12, composition mode was the default on macOS and apps had to be added to a direct mode list. The first time a newer version runs, KeyMagic moves your settings over: the old direct mode list is no longer used, and terminals are put in the composition mode list.
