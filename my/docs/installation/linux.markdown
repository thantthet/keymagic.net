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

အထက်တွင် မပါဝင်သော distribution များအတွက် KeyMagic 3 ကို source မှ တည်ဆောက် (build) ထည့်သွင်းနိုင်ပါသည်။ ထိုသို့ပြုလုပ်ရန် Rust၊ C compiler၊ `make`၊ `pkg-config` နှင့် IBus နှင့် GLib development package များ လိုအပ်ပါသည်။

1. [KeyMagic 3 releases စာမျက်နှာ](https://github.com/thantthet/keymagic-3/releases) မှ source code ကို ဒေါင်းလုဒ်လုပ်ပါ

2. ဒေါင်းလုဒ်လုပ်ထားသော archive ဖိုင်ကို ဖြည်ချပါ-
```bash
tar -xzf keymagic-3-*.tar.gz
cd keymagic-3-*
```

3. keymagic-ibus directory သို့ ဝင်ရောက်ပါ-
```bash
cd keymagic-ibus
```

4. Build လုပ်ပြီး ထည့်သွင်းပါ-
```bash
make
sudo make install
```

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
