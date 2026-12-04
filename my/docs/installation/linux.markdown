---
title: Linux တွင် ထည့်သွင်းခြင်း
date: 2019-03-01 17:23:00 +06:30
lang: my
ref: docs/installation/linux
---

## အမြန်ထည့်သွင်းနည်း (Distribution အားလုံးအတွက်)

မည်သည့် Linux distribution တွင်မဆို KeyMagic 3 ကို ထည့်သွင်းရန် အလွယ်ကူဆုံး နည်းလမ်းမှာ-

```bash
curl -fsSL https://thantthet.github.io/keymagic-3/install.sh | bash
```

## Distribution အလိုက် ထည့်သွင်းနည်း

### Debian/Ubuntu

1. GPG key ကို ထည့်သွင်းပါ-
```bash
curl -fsSL https://thantthet.github.io/keymagic-3/keymagic.gpg | sudo gpg --dearmor -o /usr/share/keyrings/keymagic.gpg
```

2. Repository ကို ထည့်သွင်းပါ-
```bash
echo "deb [signed-by=/usr/share/keyrings/keymagic.gpg] https://thantthet.github.io/keymagic-3/deb stable main" | \
  sudo tee /etc/apt/sources.list.d/keymagic.list
```

3. KeyMagic 3 ကို ထည့်သွင်းပါ-
```bash
sudo apt update
sudo apt install keymagic3
```

### Fedora/RHEL/CentOS

1. Repository ကို ထည့်သွင်းပါ-
```bash
sudo curl -fsSL https://thantthet.github.io/keymagic-3/rpm/keymagic.repo \
  -o /etc/yum.repos.d/keymagic.repo
```

2. KeyMagic 3 ကို ထည့်သွင်းပါ-
```bash
sudo dnf install keymagic3
```

## Source မှ တည်ဆောက်ထည့်သွင်းခြင်း

အထက်တွင် မပါဝင်သော Arch Linux ကဲ့သို့ distribution များအတွက် KeyMagic 3 ကို source မှ တည်ဆောက်နိုင်ပါသည်။ ဤအဆင့်များသည် release package များ တည်ဆောက်ရာတွင် အသုံးပြုသော အဆင့်များအတိုင်းပင် ဖြစ်ပါသည်။

1. တည်ဆောက်ရန် လိုအပ်သော tool များနှင့် library များကို ထည့်သွင်းပါ: Rust၊ C compiler၊ `make`၊ `git`၊ `pkg-config` နှင့် IBus၊ GLib၊ GTK 3၊ WebKitGTK 4.1၊ Ayatana AppIndicator၊ librsvg နှင့် OpenSSL တို့အတွက် development package များ ဖြစ်ပါသည်။ Arch Linux တွင်:
```bash
sudo pacman -S --needed base-devel git rust pkgconf ibus glib2 gtk3 webkit2gtk-4.1 libayatana-appindicator librsvg openssl
```

2. နောက်ဆုံးထွက် release ၏ source code ကို ရယူပါ။ `v1.2.0` နေရာတွင် [releases စာမျက်နှာ](https://github.com/thantthet/keymagic-3/releases) ရှိ နောက်ဆုံးထွက် ဗားရှင်းကို အစားထိုးထည့်သွင်းပါ:
```bash
git clone --depth 1 --branch v1.2.0 https://github.com/thantthet/keymagic-3.git
cd keymagic-3
```

3. engine၊ IBus input method နှင့် KeyMagic အက်ပ်တို့ကို တည်ဆောက်ပါ:
```bash
cargo build -p keymagic-core --release
make -C keymagic-ibus release
(cd keymagic-shared/gui/src-tauri && cargo build --release)
```

4. ၎င်းတို့ကို ထည့်သွင်းပါ:
```bash
sudo make -C keymagic-ibus install
sudo install -Dm755 target/release/keymagic-gui /usr/bin/keymagic3-gui
sudo install -Dm644 keymagic-ibus/data/keymagic3.desktop /usr/share/applications/keymagic3.desktop
sudo install -Dm644 keymagic-ibus/data/icon-256.png /usr/share/icons/hicolor/256x256/apps/keymagic3.png
sudo install -Dm644 -t /usr/share/keymagic3/keyboards keyboards/bundled/*.km2
```

နောက်ပိုင်းတွင် update ပြုလုပ်လိုပါက ဗားရှင်းအသစ်ဖြင့် အဆင့် 2 မှ 4 အထိ ထပ်မံပြုလုပ်ပါ။

GNOME မဟုတ်သော အခြား desktop များတွင် IBus ကို သင့် input method အဖြစ် ဦးစွာ သတ်မှတ်ထားရန် လိုအပ်နိုင်ပါသည်။ သင့် distribution ၏ IBus လမ်းညွှန်ချက်ကို ကြည့်ရှုပါ — ဥပမာ [Arch Wiki ၏ IBus စာမျက်နှာ](https://wiki.archlinux.org/title/IBus)။

## ထည့်သွင်းပြီးနောက်

1. IBus က KeyMagic ကို ရှာတွေ့နိုင်စေရန် log out လုပ်ပြီး ပြန်ဝင်ပါ။
2. KeyMagic ကို input source တစ်ခုအဖြစ် ထည့်သွင်းပြီး ၎င်းသို့ ပြောင်းလဲအသုံးပြုပါ။ [စတင်အသုံးပြုခြင်း](/my/docs/getting-started/linux) တွင် ကြည့်ရှုပါ။

## စနစ်လိုအပ်ချက်များ

### ပံ့ပိုးပေးထားသော Distribution များ
- Debian 10 နှင့်အထက်
- Ubuntu 20.04 နှင့်အထက်
- Fedora 35 နှင့်အထက်
- RHEL 8 နှင့်အထက်
- CentOS 8 နှင့်အထက်

### ပံ့ပိုးပေးထားသော Architecture များ
- amd64 / x86_64
- arm64 / aarch64

နောက်ပိုင်းတွင် KeyMagic ကို ဖယ်ရှားလိုပါက [KeyMagic ကို ဖယ်ရှားခြင်း](/my/docs/uninstalling/linux) တွင် ကြည့်ရှုပါ။
