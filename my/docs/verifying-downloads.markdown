---
title: ကျွန်ုပ်ဒေါင်းလုဒ်လုပ်ထားသောဖိုင်သည် အစစ်အမှန်ဟုတ်ပါသလား။
date: 2026-12-03 12:00:00 +07:00
lang: my
ref: docs/verifying-downloads
---

KeyMagic သည် သင်ရိုက်သမျှ စာအားလုံးကို ဖတ်ရှုနိုင်သောကြောင့် ကျွန်ုပ်တို့ထံမှ တိုက်ရိုက်လာကြောင်း သေချာသည့် ဖိုင်ကိုသာ ထည့်သွင်းအသုံးပြုပါ။ KeyMagic 3 ထုတ်ဝေမှုတိုင်းတွင် ဒစ်ဂျစ်တယ်လက်မှတ် (digital signature) ထည့်သွင်းထားပါသည်။ ထိုလက်မှတ်သည် ဖိုင်ကို မည်သူတည်ဆောက်ထားကြောင်းနှင့် ထုတ်ဝေပြီးနောက်ပိုင်း မည်သူမျှ ပြောင်းလဲပြင်ဆင်ထားခြင်း မရှိကြောင်း သက်သေပြပါသည်။

## ထုတ်ဝေမှုများကို မည်သို့တည်ဆောက်သနည်း

KeyMagic ၏ ရင်းမြစ်ကုဒ် (source code) ကို GitHub တွင် အများပြည်သူ ကြည့်ရှုနိုင်ရန် ဖွင့်ထားပါသည်။ ထုတ်ဝေမှုတိုင်းကို မည်သူတစ်ဦးတစ်ယောက်၏ ကိုယ်ပိုင်ကွန်ပျူတာပေါ်တွင်မျှ တည်ဆောက်ခြင်း မဟုတ်ဘဲ GitHub ၏ တည်ဆောက်ရေးဝန်ဆောင်မှုဖြစ်သော GitHub Actions ဖြင့် ထိုထုတ်ဝေမှုအတွက် သတ်မှတ် (tag) ထားသည့် ရင်းမြစ်ကုဒ်မှနေ၍ တည်ဆောက်ကာ လက်မှတ်ရေးထိုးထားခြင်း ဖြစ်ပါသည်။ ထုတ်ဝေမှုတိုင်း၏ တည်ဆောက်မှုများကို လုပ်ဆောင်ချက်မှတ်တမ်း (log) အပြည့်အစုံနှင့်တကွ [ထုတ်ဝေမှု တည်ဆောက်မှုများ စာမျက်နှာ](https://github.com/thantthet/keymagic-3/actions/workflows/release.yml) တွင် ဖော်ပြထားပါသည်။

## မည်သည့်နေရာမှ ဒေါင်းလုဒ်လုပ်ရမည်နည်း

KeyMagic ကို အောက်ပါနေရာများမှသာ ဒေါင်းလုဒ်လုပ်ပါ-

- keymagic.net ပေါ်ရှိ [ဒေါင်းလုဒ်များ](/my/downloads) စာမျက်နှာ
- [GitHub ပေါ်ရှိ ထုတ်ဝေမှုများ (releases) စာမျက်နှာ](https://github.com/thantthet/keymagic-3/releases)
- [ထည့်သွင်းအသုံးပြုပုံ လမ်းညွှန်](/my/docs/installation) တွင် ဖော်ပြထားသည့်အတိုင်း ချိတ်ဆက်ထားသော Linux အတွက် KeyMagic package repositories များ

KeyMagic ၏ ကိုယ်ပိုင် အပ်ဒိတ်စစ်ဆေးမှုသည်လည်း GitHub မှတစ်ဆင့်သာ ဒေါင်းလုဒ်လုပ်ပါသည်။

**အခြားမည်သည့်နေရာမှ ဖိုင်ကိုမျှ ထည့်သွင်းခြင်း မပြုပါနှင့်** — ဥပမာ Chat သို့မဟုတ် Group များတွင် မျှဝေထားသောဖိုင်များ၊ သို့မဟုတ် အခြား ဒေါင်းလုဒ်ဝက်ဘ်ဆိုက်များမှ ဖိုင်များကို မထည့်သွင်းပါနှင့်။ ဖိုင်တွင် လက်မှတ်မပါရှိပါက သို့မဟုတ် အောက်တွင်ဖော်ပြထားသော အမည်များနှင့် ကွဲလွဲနေပါက ထိုဖိုင်ကို ဖျက်ပစ်ပါ။

## Windows <i class="fab fa-windows"></i>

Installer ဖိုင်နှင့် ၎င်းမှ ထည့်သွင်းပေးသော ပရိုဂရမ်များအားလုံးတွင် ဒစ်ဂျစ်တယ်လက်မှတ် ထည့်သွင်းထားပါသည်။ ထုတ်ဝေသူ (Publisher) မှာ **SignPath Foundation** ဖြစ်ပြီး ၎င်း၏ open-source ပရောဂျက်များအတွက် အစီအစဉ်မှတစ်ဆင့် KeyMagic ကို ကျွန်ုပ်တို့ကိုယ်စား လက်မှတ်ရေးထိုးပေးထားခြင်း ဖြစ်ပါသည်။

Installer ကို မဖွင့်မီ စစ်ဆေးရန်-

1. `KeyMagic3-Setup-….exe` ကို Right-click နှိပ်ပြီး **Properties** ကို ရွေးချယ်ပါ။
2. **Digital Signatures** တက်ဘ်ကို ဖွင့်ပါ။ လက်မှတ်ရေးထိုးသူ (Signer) နေရာတွင် **SignPath Foundation** ဟု ပြနေရပါမည်။
3. ၎င်းကို ရွေးချယ်ပြီး **Details** ကို နှိပ်ပါ။ Windows မှ **This digital signature is OK** ဟု ဖော်ပြနေရပါမည်။

Installer ကို ဖွင့်သည့်အခါ Windows ၏ ခွင့်ပြုချက်တောင်းခံသည့် ဝင်းဒိုးတွင် **Verified publisher: SignPath Foundation** ဟု ပြသရပါမည်။ အကယ်၍ **Unknown publisher** ဟု ပြသနေပါက ဆက်လက်လုပ်ဆောင်ခြင်း မပြုပါနှင့်။

{% include mockups/windows-digital-signatures.html caption="installer ဖိုင်၏ Properties → Digital Signatures တက်ဘ်တွင် SignPath Foundation ကို ဖော်ပြထားရပါမည်။" %}

## macOS <i class="fab fa-apple"></i>

macOS အတွက် KeyMagic ကို **Big IMPACT Media Company Limited (4M4NDB57J9)** ၏ Apple Developer ID ဖြင့် လက်မှတ်ရေးထိုးထားပြီး Apple မှ တရားဝင် အတည်ပြု (notarize) ထားပါသည်။ အက်ပ်ကို ပထမဆုံးအကြိမ် ဖွင့်သည့်အခါ macOS က ယင်းကို စစ်ဆေးပေးမည်ဖြစ်ပြီး ပြောင်းလဲပြင်ဆင်ထားသော ဖိုင်ဖြစ်ပါက ဖွင့်ခွင့်ပြုမည် မဟုတ်ပါ။

ထည့်သွင်းပြီးနောက် ကိုယ်တိုင် စစ်ဆေးလိုပါက Terminal တွင် အောက်ပါ command ကို run ပါ-

```bash
spctl -a -vv /Applications/KeyMagic3.app
```

ရလဒ်တွင် `accepted`, `source=Notarized Developer ID` နှင့် `origin=Developer ID Application: Big IMPACT Media Company Limited (4M4NDB57J9)` ဟု ဖော်ပြနေရပါမည်။

## Linux <i class="fab fa-linux"></i>

.deb နှင့် .rpm package များအပြင် KeyMagic package repositories များကို KeyMagic package signing key ဖြင့် လက်မှတ်ရေးထိုးထားပါသည်-

- **အမည် (Name):** KeyMagic (KeyMagic Package Signing Key)
- **Fingerprint:** `9EA7 59F2 A335 528D F940 FFCD CD60 2989 8AAF 745A`

သင်သည် KeyMagic repository မှတစ်ဆင့် ထည့်သွင်းထားပါက apt သို့မဟုတ် dnf သည် အပ်ဒိတ်တိုင်းကို ဤ key ဖြင့် အလိုအလျောက် တိုက်ဆိုင်စစ်ဆေးပေးပါသည်။ သင်ထည့်သွင်းထားသော key ကို စစ်ဆေးရန် အောက်ပါအတိုင်း run ပါ-

```bash
gpg --show-keys --with-fingerprint /usr/share/keyrings/keymagic.gpg
```

ပြသလာသော fingerprint သည် အထက်ပါ fingerprint နှင့် တူညီနေရပါမည်။

ဒေါင်းလုဒ်လုပ်ထားသော .rpm package ကို စစ်ဆေးရန် ဦးစွာ key ကို import လုပ်ပြီးနောက် `rpm -K` ကို run ပါ-

```bash
sudo rpm --import https://thantthet.github.io/keymagic-3/keymagic.gpg
rpm -K keymagic3-*.rpm
```

ရလဒ်၏ အဆုံးတွင် `digests signatures OK` ဟု ဖော်ပြနေရပါမည်။

## တစ်ခုခု မတူညီဘဲ ကွဲလွဲနေပါသလား။

ထည့်သွင်းခြင်း မပြုပါနှင့်။ [ကျွန်ုပ်တို့ထံ အကြောင်းကြားပြီး](/report) ထိုဖိုင်ကို မည်သည့်နေရာမှ ရရှိခဲ့ကြောင်း ပြောပြပေးပါ။
