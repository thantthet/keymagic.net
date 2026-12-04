---
title: Linux တွင် KeyMagic ကို ဖယ်ရှားခြင်း
date: 2026-12-04 12:00:00 +07:00
lang: my
ref: docs/uninstalling/linux
---

ဖြုတ်လိုက်ခြင်းဖြင့် KeyMagic 3 ကို သင့်ကွန်ပျူတာမှ ဖယ်ရှားပေးပါသည်။ သင်ထည့်သွင်းထားသော ကီးဘုတ်များနှင့် ဆက်တင်များကိုမူ ဆက်လက်သိမ်းဆည်းထားပေးသဖြင့် KeyMagic ကို နောက်တစ်ကြိမ် ပြန်လည်ထည့်သွင်းပါက ယခင်အတိုင်း ပြန်လည်ရှိနေမည်ဖြစ်သည်။

ပထမဦးစွာ KeyMagic ကို သင့် input sources စာရင်းမှ ဖယ်ရှားပါ။ GNOME တွင် **Settings → Keyboard** ကိုဖွင့်ပြီး **Input Sources** အောက်ရှိ KeyMagic ဘေးမှ **⋮** ကိုနှိပ်၍ **Remove** ကို ရွေးချယ်ပါ။

ထို့နောက် package ကို ဖယ်ရှားပါ-

- **Debian/Ubuntu:** `sudo apt remove keymagic3`
- **Fedora/RHEL/CentOS:** `sudo dnf remove keymagic3`
- **Source မှ တည်ဆောက်ထားပါက:** `keymagic-3` source ဖိုဒါထဲတွင် အောက်ပါအတိုင်း run ပါ:
  ```bash
  sudo make -C keymagic-ibus uninstall
  sudo rm /usr/bin/keymagic3-gui /usr/share/applications/keymagic3.desktop /usr/share/icons/hicolor/256x256/apps/keymagic3.png
  sudo rm -r /usr/share/keymagic3
  ```

နောက်ထပ် ပြန်လည်ထည့်သွင်းရန် အစီအစဉ်မရှိပါက KeyMagic ၏ package repository ကိုပါ ဖယ်ရှားနိုင်ပါသည်-

- **Debian/Ubuntu:** `sudo rm /etc/apt/sources.list.d/keymagic.list /usr/share/keyrings/keymagic.gpg`
- **Fedora/RHEL/CentOS:** `sudo rm /etc/yum.repos.d/keymagic.repo`

သင့်ကီးဘုတ်များနှင့် ဆက်တင်များကိုပါ ဖယ်ရှားလိုပါက `~/.local/share/keymagic3` (သင့်ကီးဘုတ်များ) နှင့် `~/.config/keymagic3` (သင့်ဆက်တင်များ) ကို ဖျက်ပစ်ပါ။
