#!/usr/bin/env python3
"""Fetch KeyMagic 3 releases from GitHub and write _data/releases.json.

The downloads page and the Release Notes page are built from that file.
Run it by hand or from the "Update release data" workflow:

    python3 tools/fetch_releases.py

Set GITHUB_TOKEN to avoid the API's low anonymous rate limit.
"""

import json
import os
import re
import sys
import urllib.request
from pathlib import Path

REPO = "thantthet/keymagic-3"
API = f"https://api.github.com/repos/{REPO}/releases?per_page=100"
OUT = Path(__file__).resolve().parent.parent / "_data" / "releases.json"

# Sections of the GitHub notes that the website already covers.
CUT_HEADINGS = re.compile(r"<h[1-4][^>]*>\s*(Downloads|Installation Instructions)\s*</h[1-4]>", re.I)
# Leading headings that only say "this is a release".
GENERIC_TITLE = re.compile(r"^(what'?s new|release v?[\d.]+.*|keymagic 3 - v?[\d.]+)\W*$", re.I)


def fetch():
    request = urllib.request.Request(API, headers={
        "Accept": "application/vnd.github.html+json",
        "User-Agent": "keymagic.net-release-data",
        "X-GitHub-Api-Version": "2022-11-28",
    })
    token = os.environ.get("GITHUB_TOKEN")
    if token:
        request.add_header("Authorization", f"Bearer {token}")
    with urllib.request.urlopen(request, timeout=30) as response:
        return json.load(response)


def text_of(html):
    return re.sub(r"<[^>]+>", "", html).strip()


def clean_notes(html):
    """Drop the download/installation sections, GitHub's data attributes and
    the generic title, and nest headings under the page's own heading."""
    cut = CUT_HEADINGS.search(html)
    if cut:
        html = html[:cut.start()]
    html = re.sub(r'\s(?:data-[\w-]+|class)="[^"]*"', "", html)

    title = None
    first = re.match(r"\s*<h([1-4])>(.*?)</h\1>", html, re.S)
    if first:
        heading = text_of(first.group(2))
        if not GENERIC_TITLE.match(heading):
            title = heading
        html = html[first.end():]

    # h2 -> h3 and so on, so notes sit below "What's new in …".
    html = re.sub(r"<(/?)h([1-5])>", lambda m: f"<{m.group(1)}h{min(int(m.group(2)) + 1, 6)}>", html)
    return title, html.strip()


def file_kind(name):
    lower = name.lower()
    if lower.endswith(".exe"):
        if "arm64" in lower:
            return "windows_arm64"
        if "x64" in lower:
            return "windows_x64"
        return "windows"
    if lower.endswith(".dmg"):
        return "macos"
    if lower.endswith(".deb"):
        return "deb_arm64" if "arm64" in lower else "deb_amd64"
    if lower.endswith(".rpm"):
        return "rpm_aarch64" if "aarch64" in lower else "rpm_x86_64"
    return None


def main():
    releases = []
    for release in fetch():
        if release["draft"] or release["prerelease"]:
            continue
        title, notes = clean_notes(release.get("body_html") or "")
        files = {}
        for asset in release["assets"]:
            kind = file_kind(asset["name"])
            if kind and kind not in files:
                files[kind] = {
                    "name": asset["name"],
                    "size": asset["size"],
                    "url": asset["browser_download_url"],
                }
        releases.append({
            "tag": release["tag_name"],
            "version": release["tag_name"].lstrip("v"),
            "title": title,
            "date": release["published_at"],
            "url": release["html_url"],
            "notes_html": notes,
            "files": files,
        })

    if not releases:
        sys.exit("No published releases found; leaving the data file as it is.")
    releases.sort(key=lambda r: r["date"], reverse=True)

    data = {"repository": f"https://github.com/{REPO}", "releases": releases}
    OUT.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"Wrote {len(releases)} releases to {OUT.relative_to(OUT.parent.parent)}; latest is {releases[0]['tag']}.")


if __name__ == "__main__":
    main()
