---
title: Direct and Composition Mode - Windows
date: 2025-01-07 12:00:00 +06:30
lang: en
ref: docs/composition-mode-windows
---

## Overview

KeyMagic for Windows types in one of two ways, depending on the app:

- **Direct mode** (default): text goes straight into the app as you type. When a keyboard rule changes earlier characters, KeyMagic replaces them in place.
- **Composition mode**: the text you're composing is shown underlined until it's finished, then committed. Space, Enter and Tab also commit it.

Both modes produce the same final text. The only difference is how the text looks while you type.

Direct mode is the default for all apps except Microsoft Excel, which uses composition mode.

## When to use composition mode

Try composition mode for an app if typing there goes wrong in direct mode, for example characters are duplicated, the caret jumps, or text disappears.

Don't use composition mode for Discord: its message box can stop taking input. See [Typing in Discord goes wrong](/docs/troubleshooting#discord).

## Adding an app to composition mode

1. Open the KeyMagic app from the Start menu, or right-click the tray icon and choose **Settings...**.
2. Click **Settings** in the sidebar.
3. Under **Typing**, find **Underline composing text in these apps** and click **+ Add App…**.
4. Pick the app from the list of running apps, or search for it. If the app isn't running, enter its program file name instead, for example `notepad.exe`.
5. Click **Add**.

To move an app back to direct mode, click the **×** next to it in the list.

The change applies the next time you start typing in that app. If it doesn't, restart the app.

{% include mockups/app-composition-list.html os="windows" caption="In the KeyMagic app: Settings → Typing → + Add App…" %}

## Finding an app's program file name

You only need this when the app isn't running. Open Task Manager, go to the **Details** tab and look in the **Name** column, for example `EXCEL.EXE` or `notepad.exe`.

## Troubleshooting

If text still comes out wrong in an app:

1. Check that the program file name in the list is right.
2. Restart the app.
3. Press **Win + Space** to switch away from KeyMagic and back.

See [Troubleshooting](/docs/troubleshooting) for other problems.
