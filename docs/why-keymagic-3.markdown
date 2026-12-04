---
title: Why KeyMagic 3?
date: 2026-12-04 12:00:00 +07:00
lang: en
ref: docs/why-keymagic-3
---

KeyMagic 3 replaces KeyMagic 2, which is no longer updated. It reads the same `.km2` keyboard files, so your keyboards still work. It was built for three reasons.

## Typing through TSF on Windows

On macOS and Linux, KeyMagic 2 already worked through the system's own input method frameworks: Input Method Kit on macOS and IBus on Linux. On Windows, it didn't use the Text Services Framework (TSF), the framework Windows provides for input methods.

Some Windows apps only take Myanmar text correctly when the text is composed first and then committed: shown underlined while you type, then put in as a whole. That's composition mode. KeyMagic 2 couldn't do it on Windows; KeyMagic 3 is a TSF input method, so it can, and it types correctly in those apps. See [Direct and Composition Mode on Windows](/docs/composition-mode-windows).

As a TSF input method, KeyMagic 3 is also listed with your other Windows input methods, and you can switch to it with Win + Space like any of them.

### No more keylogger warnings

To catch your key presses outside TSF, KeyMagic 2 watched the keyboard across the whole system. Keyloggers do the same, so some antivirus programs flagged KeyMagic 2 as one, even though it wasn't. KeyMagic 3 gets key presses from Windows through TSF, and only while you're typing with it, so it doesn't watch the keyboard and isn't mistaken for a keylogger.

## One engine on every system

The part of KeyMagic that runs your keyboard's rules, the engine, is now the same code on Windows, macOS and Linux. A keyboard types the same text on every system, and a fix to the engine reaches all three at once.

## The same tools on every system

KeyMagic 3 has the same app on Windows, macOS and Linux, for adding and managing keyboards, settings, and updates.

Creating keyboards is built into that app on every system. With KeyMagic 2 you needed kEditor, which ran only on Windows. See [Creating a Keyboard in KeyMagic 3](/docs/kms-to-km2-conversion).

## Moving over

Your keyboards and `.kms` scripts work as they are. See [Moving from KeyMagic 2](/docs/moving-from-keymagic-2) for adding your keyboards, what's different, and removing KeyMagic 2.
