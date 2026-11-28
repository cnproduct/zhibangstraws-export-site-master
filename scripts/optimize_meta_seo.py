from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
#!/usr/bin/env python3
"""
Meta Tag SEO Auditor & Verifier across compiled dist/ HTML files for ZHIBANG.
Checks 100% coverage of <title>, <meta name="description">, <meta name="keywords">,
og:title, og:description, og:image, og:url, twitter:card, rel="canonical",
zero duplicated SKUs in <title>, zero CJK characters inside descriptions,
and verifies ChatGPT Search x Google Trends Top-10 B2B keywords coverage.
"""
import argparse
import re
import sys
from pathlib import Path

CJK_RE = re.compile(r"[\u4e00-\u9fff]")
DUP_SKU_RE = re.compile(r"\[([A-Z0-9-]+)\]\s*\(\1\)")

TOP10_TERMS = (
    "spiral straw",
    "drinking straw",
    "silicone straw",
    "straw cover",
    "straw topper",
    "pvc charm",
    "keychain",
    "gel pen",
    "party favor",
    "tumbler",
    "petg",
    "bpa-free",
    "reusable",
    "wholesale",
    "factory",
    "manufacturer",
    "oem",
    "zhibang"
)

def audit_dist(dist_dir: Path) -> int:
    html_files = [p for p in dist_dir.rglob("*.html")]
    errors = []
    top10_hits = 0

    for f in html_files:
        rel = str(f.relative_to(dist_dir))
        txt = f.read_text(encoding="utf-8", errors="ignore")
        head = txt.split("</head>")[0] if "</head>" in txt else txt
        
        required = {
            "title": bool(re.search(r"<title[^>]*>.+?</title>", head, re.I | re.S)),
            "description": bool(re.search(r'<meta\s+[^>]*name=["\']description["\'][^>]*content=["\'][^"\']+', head, re.I)),
            "keywords": bool(re.search(r'<meta\s+[^>]*name=["\']keywords["\'][^>]*content=["\'][^"\']+', head, re.I)),
            "og:title": 'property="og:title"' in head,
            "og:description": 'property="og:description"' in head,
            "og:image": 'property="og:image"' in head,
            "og:url": 'property="og:url"' in head,
            "twitter:card": 'name="twitter:card"' in head,
            "canonical": 'rel="canonical"' in head,
        }
        missing = [k for k, ok in required.items() if not ok]
        if missing:
            errors.append(f"{rel}: missing {missing}")

        tm = re.search(r"<title[^>]*>(.*?)</title>", head, re.I | re.S)
        if tm and DUP_SKU_RE.search(tm.group(1)):
            errors.append(f"{rel}: duplicated SKU in title -> {tm.group(1).strip()}")

        dm = re.search(r'<meta\s+[^>]*name=["\']description["\'][^>]*content=["\']([^"\']*)["\']', head, re.I)
        if dm and CJK_RE.search(dm.group(1)):
            errors.append(f"{rel}: CJK character in meta description -> {dm.group(1)}")

        head_low = head.lower()
        if any(t in head_low for t in TOP10_TERMS):
            top10_hits += 1

    print(f"Audited {len(html_files)} HTML pages in {dist_dir} (Top-10 Trends keyword coverage: {top10_hits}/{len(html_files)})")
    if errors:
        for e in errors[:20]:
            print("FAIL:", e, file=sys.stderr)
        return 1
    if top10_hits < len(html_files):
        print(f"FAIL: {len(html_files) - top10_hits} pages lack Top-10 Trends keywords in head meta", file=sys.stderr)
        return 1

    print("✅ 100% Meta Tag SEO & Top-10 ChatGPT/Google Trends audit PASSED.")
    return 0

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--dist-dir", default=str(ROOT / "dist"))
    ap.add_argument("--audit", action="store_true", default=True)
    args = ap.parse_args()
    sys.exit(audit_dist(Path(args.dist_dir).resolve()))

if __name__ == "__main__":
    main()
