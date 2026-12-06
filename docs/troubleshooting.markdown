---
title: Troubleshooting
date: 2026-12-03 12:00:00 +07:00
lang: en
ref: docs/troubleshooting
---

## All systems

### KeyMagic types the wrong characters

- Check which keyboard is marked **In use** on the Keyboards page. Hotkeys switch keyboards too, so you may have pressed one by accident.
- Type in the keyboard's **Try it** field. If it's right there but wrong in one app, the app is the problem: see your system's section below.

### Nothing happens when I press a keyboard's hotkey

- Make sure the keyboard isn't disabled. Disabled keyboards don't respond to hotkeys.
- Another app may use the same shortcut. Pick a different one: see [Hotkeys](/docs/managing-keyboards#hotkeys).
- On Windows, Ctrl + Shift and Left Alt + Shift are Windows' own shortcuts for switching input. If Windows switches away from KeyMagic when you press your hotkey, change or turn them off: see [Windows' own switching shortcuts](/docs/managing-keyboards#windows-switching-shortcuts).

### The first letter in a spreadsheet cell stays a Latin letter {#spreadsheet-cells}

Some web spreadsheets, such as ones built with jspreadsheet, start editing a cell only when you press a key on it. While a cell is only selected, there's no text field for KeyMagic to type into, so the cell can start with the plain letter, for example "a" where ZawCode types ‌ေ.

- **Windows:** KeyMagic corrects that letter itself.
- **macOS:** KeyMagic corrects it when you've let it type (see [Letting KeyMagic type](/docs/direct-mode-macos#allow)). To correct it, KeyMagic notes the keys you press only while nothing that takes text has focus, and keeps just the last few for a moment. Without that access, double-click the cell or press Return before you type.

Google Sheets isn't affected.

## macOS <i class="fab fa-apple"></i>

### KeyMagic isn't in the list of input sources, or doesn't type at all

1. Open the KeyMagic app and go to **Settings**. Under **Input Method**, check the status.
2. If it says **Not installed** or **Update available**, click **Install** or **Update**. If it's installed but typing doesn't work, click **Reinstall**.
3. Quit and reopen the app you're typing in. Apps that were open while the input method was installed or updated may not use it until they restart. Logging out and back in also works.
4. Make sure KeyMagic is added in **System Settings → Keyboard → Text Input** and selected in the input menu. See [Getting Started on macOS](/docs/getting-started/macos).

### Text comes out wrong in one app

Characters are duplicated, or the caret jumps. Try composition mode for that app: see [Direct and Composition Mode on macOS](/docs/direct-mode-macos).

### Text is underlined in every app {#underlined}

KeyMagic hasn't been allowed to send key presses yet, so it uses composition mode everywhere. Open the KeyMagic app and click **Allow…** on the Keyboards page, or in **Settings → Input Method** next to **Permission to type**, and turn on **KeyMagic3-Server**. See [Letting KeyMagic type](/docs/direct-mode-macos#allow).

If **KeyMagic3-Server** is already on but Settings still says **Not allowed**, turn it off and on again, or click **Reinstall** under **Input Method**.

### KeyMagic's input menu has no keyboards

Open the KeyMagic app and add a keyboard, or enable one you've disabled. See [Adding and Managing Keyboards](/docs/managing-keyboards).

## Windows <i class="fab fa-windows"></i>

### KeyMagic isn't in the Win + Space list

KeyMagic is listed under particular languages. Open the KeyMagic app, go to **Settings → Languages** and add the language you use. Changing languages asks for administrator permission.

### There's no KeyMagic icon in the tray

The icon only shows while KeyMagic is the selected input method. Press **Win + Space** and choose **KeyMagic 3**.

### Text comes out wrong in one app

Some apps work better in composition mode. See [Direct and Composition Mode on Windows](/docs/composition-mode-windows).

### Typing in Discord {#discord}

Many keyboards change characters you've already typed, for example ZawCode when you type ေ before its consonant. KeyMagic makes those changes by deleting a character or two and typing the new ones, but Discord's message box deletes a whole character cluster with each Backspace. KeyMagic notices this the first time it happens in a message box, puts back what was deleted, and from then on deletes the way the message box does. Other editors built like Discord's are handled the same way.

- Keep Discord in direct mode. In composition mode, its message box can stop taking input. If Discord is in the composition mode list, remove it (**Settings → Typing**).
- If the message box stops taking input, restart Discord.

## Linux <i class="fab fa-linux"></i>

### KeyMagic isn't in GNOME's Add Input Source list

1. Open the KeyMagic app, go to **Settings** and click **Restart IBus**. Or log out and back in.
2. Look for it under **⋮ → Other**, named **Other (KeyMagic 3)**.

You can check that IBus knows about KeyMagic with:

```bash
ibus list-engine | grep -i keymagic
```

### KeyMagic doesn't type anything

KeyMagic runs inside IBus, so IBus has to be running. GNOME starts it for you. On other desktops, start it with:

```bash
ibus-daemon -drx
```

Apps also need to use IBus. If one doesn't, set these in your environment, for example in `~/.profile`, then log out and back in:

```bash
export GTK_IM_MODULE=ibus
export QT_IM_MODULE=ibus
export XMODIFIERS=@im=ibus
```

## Still stuck?

[Report an issue](/report) and tell us your system, its version, the app you were typing in and the keyboard you were using.
