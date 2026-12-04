---
title: Ubuntu တွင် ထည့်သွင်းခြင်း
date: 2019-03-01 17:23:00 +06:30
lang: my
ref: docs/installation/ubuntu
---

## အမြန် ထည့်သွင်းခြင်း

Ubuntu တွင် KeyMagic 3 ကို ထည့်သွင်းရန် အလွယ်ကူဆုံး နည်းလမ်း:

```bash
curl -fsSL https://thantthet.github.io/keymagic-3/install.sh | bash
```

## ကိုယ်တိုင် ထည့်သွင်းခြင်း

1. GPG key ကို ထည့်သွင်းပါ:
```bash
curl -fsSL https://thantthet.github.io/keymagic-3/keymagic.gpg | sudo gpg --dearmor -o /usr/share/keyrings/keymagic.gpg
```

2. repository ကို ထည့်သွင်းပါ:
```bash
echo "deb [signed-by=/usr/share/keyrings/keymagic.gpg] https://thantthet.github.io/keymagic-3/deb stable main" | \
  sudo tee /etc/apt/sources.list.d/keymagic.list
```

3. KeyMagic 3 ကို ထည့်သွင်းပါ:
```bash
sudo apt update
sudo apt install keymagic3
```

## ထည့်သွင်းပြီးနောက်

1. IBus က KeyMagic ကို ရှာတွေ့နိုင်စေရန် log out လုပ်ပြီး ပြန်ဝင်ပါ။
2. KeyMagic ကို input source တစ်ခုအဖြစ် ထည့်သွင်းပြီး ၎င်းသို့ ပြောင်းလဲအသုံးပြုပါ။ [စတင်အသုံးပြုခြင်း](/my/docs/getting-started/linux) တွင် ကြည့်ရှုပါ။

## စနစ်လိုအပ်ချက်များ

- Ubuntu 20.04 သို့မဟုတ် နောက်ပိုင်းဗားရှင်း
- Debian 10 သို့မဟုတ် နောက်ပိုင်းဗားရှင်း
- ပံ့ပိုးပေးသည့် architecture များ: amd64, arm64

နောက်ပိုင်းတွင် KeyMagic ကို ဖယ်ရှားလိုပါက [KeyMagic ကို ဖယ်ရှားခြင်း](/my/docs/uninstalling/linux) တွင် ကြည့်ရှုပါ။
