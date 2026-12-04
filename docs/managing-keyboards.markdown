---
title: Adding and Managing Keyboards
date: 2026-12-03 12:00:00 +07:00
lang: en
ref: docs/managing-keyboards
---

Keyboards are `.km2` files. You manage them on the **Keyboards** page of the KeyMagic app: the list on the left shows your keyboards, and the pane on the right shows the one you select.

## Keyboards that come with KeyMagic

The first time you open KeyMagic, the **Add Keyboards** window lists the keyboards that come with it. Tick the ones you want and click **Add**. When a newer KeyMagic comes with updated versions of keyboards you have, the window offers those updates.

## Adding a keyboard

1. On the Keyboards page, click **Add**. **Browse Keyboards** opens with the keyboards in the [KeyMagic keyboard collection](/keyboards).
2. Search, or pick a language, and click **Install** next to the keyboard you want. KeyMagic checks the file before it adds it.

If you have a different copy of a keyboard, it shows **Replace**. Replacing it keeps the keyboard's hotkey and settings.

To add a `.km2` file you already have, click **Add from File…** at the bottom of Browse Keyboards and choose the file.

If it's your first keyboard, KeyMagic starts using it straight away.

To build your own keyboard, see [Creating a Keyboard in KeyMagic 3](/docs/kms-to-km2-conversion).

## Using a keyboard

Select a keyboard and click **Use this keyboard**. The keyboard you're typing with is marked **In use**.

To try a keyboard without switching your system's input, type in the **Try it** field in the pane.

## Hotkeys

A hotkey switches to a keyboard from any app.

1. Select the keyboard, and next to **Hotkey** click **Change**.
2. Press the keys you want, for example **Ctrl + Shift + M**.
3. Click **Save**.

Some keyboards come with a default hotkey. In the same window, **Use default** puts it back and **No hotkey** removes it.

### Next and previous keyboard

You can also move through your keyboards with one shortcut. In **Settings → Hotkeys**, click **Change** next to **Next keyboard** or **Previous keyboard** and press the keys you want. Both are off until you set them.

- A quick press switches to the next or previous keyboard, in the same order as your keyboard list.
- Keep holding the modifier keys (such as Ctrl + Shift) to see the keyboard list. Each press moves to the next keyboard. Let go to stay on it, or press Esc to go back to the keyboard you started from.

To stop the notice that shows the keyboard after a switch, turn off **Show the keyboard when switching** in the same section.

### Windows' own switching shortcuts <i class="fab fa-windows" title="Windows only"></i> {#windows-switching-shortcuts}

This part is for Windows only. Besides **Win + Space**, Windows has two older shortcuts that switch input:

| Shortcut | What it switches |
|---|---|
| **Left Alt + Shift** | The input language, for example English to Burmese |
| **Ctrl + Shift** | The keyboard within one language. KeyMagic 3 is one of these keyboards |

If one of them gets in your way, for example Windows switches away from KeyMagic when you press a hotkey that starts with Ctrl + Shift, change it or turn it off:

1. In the KeyMagic app, go to **Settings → Languages** and click **Open Windows input settings** under the language list. Windows' Text Services and Input Languages window opens on **Advanced Key Settings**.
2. Select **Between input languages** and click **Change Key Sequence…**.
3. Under **Switch Input Language** and **Switch Keyboard Layout**, choose the keys you want, or **Not Assigned** to turn that shortcut off. Click **OK** in both windows.

You can reach the same window from Windows itself: **Settings → Time & language → Typing → Advanced keyboard settings → Input language hot keys** (on Windows 10, **Settings → Devices → Typing → Advanced keyboard settings**).

{% include mockups/windows-key-sequence.html caption="Select Between input languages and click Change Key Sequence…, then choose the keys for each kind of switch, or Not Assigned to turn it off." %}

Win + Space keeps working whatever you choose here.

## Viewing and printing a layout

Next to **Layout**, click **Show layout** to see which key types what. Hold Shift to see the Shift layer, and click a key for details.

From the layout view you can:
- click **Print…** to print the layout or save it as a PDF
- click **Pop out** to keep the layout in its own window while you type

## Turning a keyboard off

Click **Disable** to hide a keyboard from hotkeys and KeyMagic's menus without removing it. Click **Enable** to bring it back.

## Removing a keyboard

Click **Remove keyboard…** at the bottom of the pane, then **Remove**. This takes the keyboard out of KeyMagic. You can add it again later from its `.km2` file.

## Where keyboards are kept

KeyMagic keeps its own copy of each keyboard you add:

| System | Folder |
|--------|--------|
| macOS | `~/Library/Application Support/KeyMagic/Keyboards` |
| Windows | `%LOCALAPPDATA%\KeyMagic\Keyboards` |
| Linux | `~/.local/share/keymagic3/keyboards` |

To open it, go to **Settings** and click **Open Folder** next to **Keyboards folder**.
