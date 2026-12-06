"""Notify IndexNow search engines (Bing, Yandex, Seznam, ...) about pages that changed.

Usage: python3 .github/scripts/indexnow.py <sitemap.xml> <since-iso8601-or-empty>

Reads the built sitemap, keeps URLs whose <lastmod> is newer than `since` (plus the homepage),
and submits them to https://api.indexnow.org. The key file <INDEXNOW_KEY>.txt must be served
at the site root. Never fails the build: errors are printed and the script exits 0.
"""

import json
import os
import sys
import urllib.request
import xml.etree.ElementTree as ET
from datetime import datetime, timedelta, timezone

HOST = "anas-rz.github.io"
SITE = f"https://{HOST}/"
NS = {"s": "http://www.sitemaps.org/schemas/sitemap/0.9"}


def parse_time(value):
    return datetime.fromisoformat(value.strip().replace("Z", "+00:00"))


def main():
    key = os.environ.get("INDEXNOW_KEY", "").strip()
    if not key:
        print("INDEXNOW_KEY is not set; skipping.")
        return
    sitemap, since_arg = sys.argv[1], (sys.argv[2] if len(sys.argv) > 2 else "")
    since = parse_time(since_arg) if since_arg.strip() else datetime.now(timezone.utc) - timedelta(days=3)

    urls = {SITE}
    for entry in ET.parse(sitemap).getroot().findall("s:url", NS):
        loc = entry.findtext("s:loc", default="", namespaces=NS).strip()
        lastmod = entry.findtext("s:lastmod", default="", namespaces=NS).strip()
        if loc.startswith(SITE) and lastmod and parse_time(lastmod) > since:
            urls.add(loc)

    payload = {
        "host": HOST,
        "key": key,
        "keyLocation": f"{SITE}{key}.txt",
        "urlList": sorted(urls)[:10000],
    }
    print(f"Submitting {len(payload['urlList'])} URL(s) changed since {since.isoformat()}:")
    for url in payload["urlList"]:
        print(f"  {url}")
    request = urllib.request.Request(
        "https://api.indexnow.org/indexnow",
        data=json.dumps(payload).encode("utf-8"),
        headers={"Content-Type": "application/json; charset=utf-8"},
        method="POST",
    )
    try:
        with urllib.request.urlopen(request, timeout=30) as response:
            print(f"IndexNow response: HTTP {response.status}")
    except Exception as error:  # Never fail the deploy over a notification.
        print(f"IndexNow request failed: {error}")


if __name__ == "__main__":
    main()
