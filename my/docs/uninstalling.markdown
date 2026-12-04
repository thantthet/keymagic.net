---
layout: page
title: KeyMagic ကို ဖယ်ရှားခြင်း
description: Windows၊ macOS သို့မဟုတ် Linux မှ KeyMagic 3 ကို ဖယ်ရှားပါ။
lang: my
ref: docs/uninstalling
---


{% if page.lang == "my" %}{% assign base = "/my" %}{% else %}{% assign base = "" %}{% endif %}
<script>
  (function () {
    var ua = navigator.userAgent;
    var p = (navigator.userAgentData && navigator.userAgentData.platform) || navigator.platform || "";
    var os = "windows";
    if (/Mac|iPhone|iPad/i.test(p + ua)) os = "macos";
    else if (/Win/i.test(p + ua)) os = "windows";
    else if (/Linux|X11|CrOS/i.test(p + ua) && !/Android/i.test(ua)) os = "linux";
    location.replace("{{ base }}/docs/uninstalling/" + os + "/" + location.hash);
  })();
</script>
<div class="download-grid">
  {% for platform in site.data.downloads.uninstalling_platforms %}
  <a href="{{ base }}{{ platform.url }}" class="download-card animate delay-{{ forloop.index }}" style="text-decoration: none; min-height: auto; padding: 3rem 2rem;">
    <div class="platform-icon"><i class="{{ platform.icon }}"></i></div>
    <div class="platform-name">{{ platform.name }}</div>
    <div class="btn btn-secondary" style="margin-top: 2rem; width: 100%;">လမ်းညွှန်ကြည့်ရန်</div>
  </a>
  {% endfor %}
</div>
