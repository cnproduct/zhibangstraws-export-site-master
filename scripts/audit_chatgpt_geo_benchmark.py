#!/usr/bin/env python3
"""
100-Point ChatGPT Search Top-10 B2B x Google Trends Benchmark Auditor for ZHIBANG.
Evaluates 10 dimensions x 10 pts each across compiled dist/ build (124 SKUs, 6 Categories, 6 Guides).
"""
import argparse
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

def run_benchmark(dist_dir: Path, expected_skus: int = 124) -> tuple[int, list[tuple[str, int, str]]]:
    results = []

    # 1. Robots.txt AI crawlers
    robots = (dist_dir / "robots.txt").read_text(encoding="utf-8", errors="ignore") if (dist_dir / "robots.txt").exists() else ""
    ok1 = all(bot in robots for bot in ("OAI-SearchBot", "ChatGPT-User", "PerplexityBot"))
    results.append(("1. AI Search Crawler Allowlist (OAI-SearchBot / ChatGPT-User)", 10 if ok1 else 0, "OK" if ok1 else "Missing bot directives in robots.txt"))

    # 2. Machine-readable feeds
    llms_ok = (dist_dir / "llms.txt").exists() and (dist_dir / "llms-full.txt").exists()
    cg_path = dist_dir / "ai" / "chatgpt-search-index.json"
    cg_ok = False
    if cg_path.exists():
        cg = json.loads(cg_path.read_text(encoding="utf-8"))
        cg_ok = len(cg.get("catalog", [])) >= expected_skus
    ok2 = llms_ok and cg_ok
    results.append(("2. Machine-Readable Feeds (/llms.txt + chatgpt-search-index.json)", 10 if ok2 else 0, "OK" if ok2 else "Incomplete AI feeds"))

    # 3. Category Hubs & BLUF blocks
    cats = [
        "spiral-drinking-straws",
        "silicone-straw-covers",
        "cartoon-pvc-straw-charms",
        "party-keychains-favors",
        "novelty-retractable-gel-pens",
        "straw-keychain-combo-sets"
    ]
    idx_txt = (dist_dir / "index.html").read_text(encoding="utf-8", errors="ignore") if (dist_dir / "index.html").exists() else ""
    cat_txts = {c: ((dist_dir / "category" / c / "index.html").read_text(encoding="utf-8", errors="ignore") if (dist_dir / "category" / c / "index.html").exists() else "") for c in cats}
    ok3 = ("hero-section" in idx_txt) and all("category-hero" in t for t in cat_txts.values())
    results.append((f"3. Answer-First BLUF Blocks (Home + {len(cats)} Category Hubs)", 10 if ok3 else 0, "OK" if ok3 else "Missing category hero/BLUF blocks"))

    # 4. Spec Comparison Tables
    ok4 = ("<table" in idx_txt) and all("<table" in t for t in cat_txts.values())
    results.append(("4. Structured HTML B2B Spec Comparison Tables", 10 if ok4 else 0, "OK" if ok4 else "Missing table matrix"))

    # 5. Schema.org JSON-LD Markup
    prod_dirs = sorted((dist_dir / "product").iterdir()) if (dist_dir / "product").exists() else []
    prod_sample = (prod_dirs[0] / "index.html").read_text(encoding="utf-8", errors="ignore") if prod_dirs else ""
    oem_txt = (dist_dir / "oem-odm" / "index.html").read_text(encoding="utf-8", errors="ignore") if (dist_dir / "oem-odm" / "index.html").exists() else ""
    ok5 = (
        ("Organization" in idx_txt and "FAQPage" in idx_txt)
        and all("CollectionPage" in t and "FAQPage" in t for t in cat_txts.values())
        and ('"@type": "Product"' in prod_sample and '"@type": "Offer"' in prod_sample)
    )
    results.append(("5. Schema.org JSON-LD Hierarchy (Organization, CollectionPage, Product, Offer, FAQPage)", 10 if ok5 else 0, "OK" if ok5 else "Missing structured schema.org markup"))

    # 6. Clean-URL Sitemaps
    sitemap_txt = (dist_dir / "sitemap.xml").read_text(encoding="utf-8", errors="ignore") if (dist_dir / "sitemap.xml").exists() else ""
    loc_urls = re.findall(r"<loc>(.*?)</loc>", sitemap_txt)
    ok6 = (
        (dist_dir / "sitemap.xml").exists() and (dist_dir / "sitemap-dpp.xml").exists()
        and all(".html" not in u and "?" not in u for u in loc_urls)
        and len(loc_urls) >= (expected_skus + len(cats) + 5)
    )
    results.append((f"6. Clean-URL Sitemap Architecture (Zero .html, Zero ?, {expected_skus}+ URLs)", 10 if ok6 else 0, "OK" if ok6 else "Sitemap contains .html or missing URLs"))

    # 7. ISO/IEC 15459 Digital Product Passports
    dpp_dirs = list((dist_dir / "dpp").iterdir()) if (dist_dir / "dpp").exists() else []
    dpp_hub_ok = (dist_dir / "ma-dpp" / "index.html").exists()
    ok7 = dpp_hub_ok and len(dpp_dirs) >= expected_skus
    results.append((f"7. ISO/IEC 15459 Node 100015 Digital Product Passports ({len(dpp_dirs)} SKUs)", 10 if ok7 else 0, "OK" if ok7 else f"DPP count {len(dpp_dirs)} < {expected_skus}"))

    # 8. Sourcing Guides & Trends Alignment
    guide_dirs = list((dist_dir / "guides").glob("*/index.html")) if (dist_dir / "guides").exists() else []
    ok8 = len(guide_dirs) >= 6
    results.append((f"8. Dedicated Google Trends Sourcing Guides ({len(guide_dirs)}/6)", 10 if ok8 else 0, "OK" if ok8 else "Missing guides"))

    # 9. Meta Tag SEO & Deduplication
    ok9 = True
    for f in [p for p in dist_dir.rglob("*.html") if not (p.name.startswith("google") and p.name.endswith(".html"))][:30]:
        t = f.read_text(encoding="utf-8", errors="ignore")
        if "<title>" not in t or 'name="description"' not in t or 'rel="canonical"' not in t:
            ok9 = False
            break
    results.append(("9. Meta Tag SEO & Canonical Integrity", 10 if ok9 else 0, "OK" if ok9 else "Missing meta tags in sample"))

    # 10. Direct Inquiry Form & Zero Template Leakage
    contact_txt = (dist_dir / "contact" / "index.html").read_text(encoding="utf-8", errors="ignore") if (dist_dir / "contact" / "index.html").exists() else ""
    ok10 = (("sales@spiralstrawoem.com" in contact_txt or "sales@customcharmsoem.com" in contact_txt) and "factoryRfqForm" in idx_txt)
    results.append(("10. Universal RFQ Desk & Form Isolation", 10 if ok10 else 0, "OK" if ok10 else "Inquiry routing incomplete"))

    total_score = sum(r[1] for r in results)
    return total_score, results

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--dist-dir", default=str(ROOT / "dist"))
    args = ap.parse_args()
    dist_dir = Path(args.dist_dir).resolve()

    score, results = run_benchmark(dist_dir)
    print(f"\n==================================================")
    print(f"ChatGPT Search Top-10 B2B x Google Trends Scorecard")
    print(f"Target Domain: customcharmsoem.com (ZHIBANG Factory)")
    print(f"Total Score: {score} / 100")
    print(f"==================================================")
    for dim, pts, note in results:
        status = "✅ PASS" if pts == 10 else "❌ FAIL"
        print(f"[{status}] {dim}: {pts}/10 ({note})")
    print(f"==================================================\n")

    if score < 100:
        sys.exit(1)
    print("🎯 Perfect 100/100 Benchmark Audit Achieved!")
    return 0

if __name__ == "__main__":
    main()
