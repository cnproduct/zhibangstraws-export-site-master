---
name: zhibangstraws-export-site-master
description: Full-lifecycle B2B reusable spiral straws, 10mm silicone straw covers for Stanley cups, 3D soft PVC cartoon straw charms, party favor keychains, novelty 0.5mm retractable gel pens & combo gift sets export portal builder, ChatGPT Search Top-10 B2B & Google Trends fusion benchmark, 124-SKU 6-category catalog importer, dual SVG logo generator, Meta SEO optimizer, 8-stage MA-DPP orchestrator, SSH/IndexNow/GSC deployer, and Reddit CRED 2+1 flywheel for Shishi Zhibang Accessories Factory (ZHIBANG / spiralstrawoem.com).
---

# ZHIBANG Straws Export Site Master (`zhibangstraws-export-site-master`)

Portable cross-agent skill (compatible with **Antigravity**, **Codex CLI**, and **Claude Code**) covering the complete 10-stage B2B export portal engineering, **ChatGPT Search Top-10 B2B × Google Trends Fusion** citation architecture, Clean-URL product catalog, and organic growth pipeline for **Shishi Zhibang Accessories Factory (石狮市智邦辅料厂 / ZHIBANG)** rooted in Shishi City, Quanzhou, Fujian, China ("China Garment Accessories & Plastics Cluster", FOB Xiamen / Quanzhou Port).

## End-to-End 10-Stage Pipeline (`scripts/`)
1. **Enterprise Knowledge Base Builder (`scripts/build_kb.py`)**: Builds the 21-module RenWork Export KB grounded strictly in verified factory and catalog facts (`00_kb_governance`..`products_master.json`, 124 curated SKUs across 6 categories).
2. **Catalog Importer & Title Fusion Engine (`scripts/import_catalog.py`)**: Maps spiral straws, 10mm silicone tumbler toppers, 3D PVC charms, party keychains, gel pens, and combo gift sets into 6 Clean-URL categories, fusing ChatGPT × Google Trends Top-10 keywords (`templates/chatgpt-google-trends-top10-keywords.json`) × Alibaba Top-10 B2B formulas (`templates/title-fusion-audit.json`).
3. **Brand Asset Generator (`scripts/generate_brand_assets.py`)**: Generates `/images/logo.svg` (light backgrounds `#0284C7`), `/images/logo-light.svg` (dark header/footer high contrast `#38BDF8` + `#FFFFFF`), favicons, and 7 category/hero SVG banners.
4. **Clean-URL Static Compiler + ChatGPT Search & Meta SEO (`scripts/build_site.py`)**: Compiles 6 category hubs (each with Answer-First BLUF, Top-10 Spec Matrix Table, Question-Based FAQ & `CollectionPage` JSON-LD), 124 SKU pages (`/product/<slug>` with Question H2 & B2B `Offer` JSON-LD), `/oem-odm` (`HowTo` + `FAQPage`), 6 dedicated Google Trends `/guides/*` pages, Clean-URL `sitemap.xml` (zero `.html`, zero `?`), explicit `OAI-SearchBot` / `ChatGPT-User` `robots.txt`, `/llms.txt`, `/ai/chatgpt-search-index.json`, and `dist/`.
5. **Meta Tag SEO Optimizer & Auditor (`scripts/optimize_meta_seo.py`)**: Enforces concise SKU-deduplicated `<title>`, ChatGPT × Google Trends Top-10 `<meta name="keywords">`, pure-English 145–160 char `<meta name="description">`, `robots`, `og:*`, `twitter:*`, and `canonical` across every page in `dist/` (`templates/meta-seo-rules.json`).
6. **Pre-flight Security Gate (`scripts/verify_preflight_security.py`)**: Strictly enforces zero template data leakage, verifying that all forms route exclusively to configured business email (`sales@spiralstrawoem.com`) and zero legacy domains exist.
7. **ChatGPT Search Top-10 B2B × Google Trends Benchmark Auditor (`scripts/audit_chatgpt_geo_benchmark.py`)**: Runs a 100-point (10 dimensions × 10 pts) automated scorecard against `dist/` (`templates/chatgpt-top10-trends-benchmark.json`, `references/chatgpt-search-geo-standard.md`).
8. **8-Stage MA-DPP & Growth-Loop Orchestrator (`scripts/run_orchestrator.py`)**: Compiles ISO/IEC 15459 Node `100015` digital product passports (`/ma-dpp`, 124 `/dpp/dpp-*` pages with full Meta/OG tags, `sitemap-dpp.xml`), WAI-ARIA breadcrumbs, 60-day social cards, Trend×Reddit CRED `2+1` scheduler, and anti-hallucination FAQ + `market-trend-brief.json` sanitizer.
9. **IndexNow & GSC Broadcast (`scripts/deploy_and_submit_gsc.py`)**: Broadcasts all sitemap URLs to IndexNow API, generates verification key file, and provides Google Search Console auto-submission workflow.
10. **Honeypot-Guarded Export Server (`scripts/server.py`)**: Local dev preview & honeypot-protected `/api/inquiry` handler.

## Quick Verification
```bash
cp .env.example .env
python3 tests/verify_zhibang_skill.py
python3 scripts/optimize_meta_seo.py --dist-dir /path/to/site/dist --audit
python3 scripts/audit_chatgpt_geo_benchmark.py --dist-dir /path/to/site/dist
```

## Structure
```
zhibangstraws-export-site-master/
├── AGENTS.md
├── SKILL.md
├── .env.example
├── .gitignore
├── references/
│   ├── buyer-strategy.md
│   ├── chatgpt-search-geo-standard.md
│   ├── operations-manual.md
│   └── shishi-plastics-accessories-cluster.md
├── scripts/
│   ├── audit_chatgpt_geo_benchmark.py
│   ├── build_kb.py
│   ├── build_site.py
│   ├── crawl_zhibang_offers.js
│   ├── deploy_and_submit_gsc.py
│   ├── generate_brand_assets.py
│   ├── import_catalog.py
│   ├── optimize_meta_seo.py
│   ├── run_orchestrator.py
│   ├── server.py
│   └── verify_preflight_security.py
├── templates/
│   ├── chatgpt-google-trends-top10-keywords.json
│   ├── chatgpt-top10-trends-benchmark.json
│   ├── design-tokens.css
│   ├── ma_dpp_catalog.json
│   ├── meta-seo-rules.json
│   ├── public-facts.json
│   ├── standards-cross-reference.json
│   └── title-fusion-audit.json
└── tests/
    └── verify_zhibang_skill.py
```
