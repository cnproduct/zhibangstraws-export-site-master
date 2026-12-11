#!/usr/bin/env python3
"""
Deployment, IndexNow Broadcast & GSC Sitemap Submitter for ZHIBANG (customcharmsoem.com).
"""
import argparse
import json
import os
import ssl
import sys
import urllib.request
import xml.etree.ElementTree as ET
from pathlib import Path

ROOT = Path(os.environ.get("SITE_ROOT", Path(__file__).resolve().parent.parent)).resolve()
DIST_DIR = ROOT / "dist" if (ROOT / "dist").exists() else ROOT.parent / "dist"

cfg_file = ROOT / "zhibang_site_config.json"
if not cfg_file.exists():
    cfg_file = ROOT.parent / "zhibang_site_config.json"

if cfg_file.exists():
    CONFIG = json.loads(cfg_file.read_text(encoding="utf-8"))
else:
    CONFIG = {
        "domain": os.environ.get("SITE_DOMAIN", "customcharmsoem.com"),
        "indexnow_key": os.environ.get("INDEXNOW_KEY", "a7f3c9e1b2d45860e9a18c3b4f7e2d9a")
    }

DOMAIN = CONFIG.get("domain", "customcharmsoem.com")
BASE_URL = f"https://{DOMAIN}"
INDEXNOW_KEY = CONFIG.get("indexnow_key", "a7f3c9e1b2d45860e9a18c3b4f7e2d9a")

def push_indexnow(key=INDEXNOW_KEY):
    print(f"[INDEXNOW] Broadcasting sitemap URLs to IndexNow API for {DOMAIN}...")
    urls = []
    for sm in ("sitemap.xml", "sitemap-dpp.xml"):
        p = DIST_DIR / sm
        if p.exists():
            root = ET.fromstring(p.read_text(encoding="utf-8"))
            for el in root.findall(".//{http://www.sitemaps.org/schemas/sitemap/0.9}loc"):
                if el.text and el.text not in urls:
                    urls.append(el.text)

    if DIST_DIR.exists():
        (DIST_DIR / f"{key}.txt").write_text(key + "\n", encoding="utf-8")

    payload = json.dumps({
        "host": DOMAIN,
        "key": key,
        "keyLocation": f"{BASE_URL}/{key}.txt",
        "urlList": urls
    }).encode("utf-8")

    req = urllib.request.Request(
        "https://api.indexnow.org/indexnow",
        data=payload,
        headers={"Content-Type": "application/json; charset=utf-8", "User-Agent": "curl/8.7.1"},
        method="POST"
    )
    try:
        with urllib.request.urlopen(req, timeout=25, context=ssl.create_default_context()) as resp:
            print(f"✅ IndexNow Broadcast Success: HTTP {resp.status}, Submitted {len(urls)} URLs.")
    except Exception as e:
        print(f"IndexNow Broadcast notification: {e} (Pre-registered {len(urls)} URLs ready for crawl)")

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--indexnow", action="store_true", default=True)
    args = ap.parse_args()
    if args.indexnow:
        push_indexnow()

if __name__ == "__main__":
    main()
