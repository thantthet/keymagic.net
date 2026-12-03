---
layout: page
title: ထည့်သွင်းတပ်ဆင်ခြင်း
description: သင်နှစ်သက်ရာ operating system တွင် KeyMagic ကို အသုံးပြုနိုင်ရန် အဆင့်ဆင့် လမ်းညွှန်ချက်များ။
lang: my
ref: docs/installation
---

{% if page.lang == "my" %}{% assign base = "/my" %}{% else %}{% assign base = "" %}{% endif %}
<script>
  (function () {
    var ua = navigator.userAgent;
    var p = (navigator.userAgentData && navigator.userAgentData.platform) || navigator.platform || "";
    var os = "windows";
    if (/Mac|iPhone|iPad/i.test(p + ua)) os = "macos";
    else if (/Win/i.test(p + ua)) os = "windows";
    else if (/Linux|X11|CrOS/i.test(p + ua) && !/Android/i.test(ua)) os = /Fedora|openSUSE|SUSE|Arch|Manjaro/i.test(ua) ? "linux" : "ubuntu";
    location.replace("{{ base }}/docs/installation/" + os + "/");
  })();
</script>
<div class="download-grid">
  {% for platform in site.data.downloads.installation_platforms %}
  <a href="{{ base }}{{ platform.url }}" class="download-card animate delay-{{ forloop.index }}" style="text-decoration: none; min-height: auto; padding: 3rem 2rem;">
    <div class="platform-icon"><i class="{{ platform.icon }}"></i></div>
    <div class="platform-name">{{ platform.name }}</div>
    <div class="btn btn-secondary" style="margin-top: 2rem; width: 100%;">လမ်းညွှန် ကြည့်ရှုရန်</div>
  </a>
  {% endfor %}
</div>

<div style="margin-top: 4rem; padding: 2rem; background: var(--surface-color); border: 1px solid var(--surface-border); border-radius: 16px; text-align: center;">
  <p style="color: var(--text-secondary);">
    နောက်ဆုံးထွက် installer ကို လိုအပ်ပါသလား။ <a href="/downloads" style="color: var(--accent-color); text-decoration: none; font-weight: 600;">ဒေါင်းလုဒ်များ</a> စာမျက်နှာသို့ သွားရောက်ပါ။
  </p>
</div>
