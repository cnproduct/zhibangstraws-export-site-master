---
name: zhibangstraws-export-site-master
description: Full-lifecycle B2B custom 3D soft PVC charms, 10 mm silicone tumbler straw toppers, reusable BPA-free PETG spiral straws, 304 stainless ring party favor keychains, novelty 0.5 mm gel pens & combo gift sets export portal builder, Deep Research + Google Trends & Amazon defect QC intelligence, ChatGPT/Gemini GEO & WebMCP ADVANCED compiler, 124-SKU 6-category catalog importer, dual SVG logo generator, Meta SEO & Triple-Auditor 100/100 gate, MA-DPP Node 100015 orchestrator, incremental SSH tar/IndexNow/multi-account GSC deployer, and Reddit CRED 2+1 flywheel for Shishi Zhibang Accessories Factory (ZHIBANG / customcharmsoem.com).
---

# ZHIBANG Custom Charms & Drinkware Export Site Master (`zhibangstraws-export-site-master`)

Portable cross-agent skill (compatible with **Antigravity**, **Codex CLI**, and **Claude Code**) covering the complete end-to-end B2B Deep Research, Amazon defect QC calibration, ChatGPT/Gemini GEO & WebMCP engineering, Clean-URL product catalog, `100/100` Triple-Auditor validation, and organic growth pipeline for **Shishi Zhibang Accessories Factory (`ZHIBANG` / `customcharmsoem.com`)** rooted in Shishi City, Quanzhou, Fujian, China (`FOB Xiamen Port`).

## End-to-End Architecture & Scripts (`scripts/`)
1. **Enterprise Knowledge Base Builder (`scripts/build_kb.py`)**: Builds the 8-module RenWork Export KB grounded strictly in verified factory and catalog facts (`00_kb_governance`..`products_master.json`, 124 curated SKUs across 6 categories, zero fabricated cert numbers).
2. **Catalog Importer & Title Fusion Engine (`scripts/import_catalog.py`)**: Maps reusable spiral loops, 10 mm silicone tumbler toppers, 3D soft PVC charms, party keychains, novelty 0.5 mm gel pens, and 2-in-1 combo sets into 6 Clean-URL categories (`templates/chatgpt-google-trends-top10-keywords.json`, `templates/title-fusion-audit.json`).
3. **Dual-Contrast Vector & Banner Assets (`scripts/generate_brand_assets.py`)**: Generates `/images/logo.svg`, dark-theme `/images/logo-light.svg`, favicons, and 7 banners.
4. **Clean-URL Static Compiler, GEO & WebMCP (`scripts/build_site.py`)**:
   - Compiles canonical `https://customcharmsoem.com` Clean-URL architecture (homepage, `/product-intelligence-radar`, 6 category hubs, 124 `/product/*` pages, `/oem-odm` `HowTo`, `/compliance` with authoritative eCFR/EUR-Lex/ECHA/CPSC citations, `/about`, `/contact`, 6 `/guides/*`, `/ma-dpp`, 124 `/dpp/dpp-*` passports).
   - Enforces **BLUF** (45–55w) + nested **IGN** lead (120–185w total), **MEN** (6/6 Entity Dimensions), **FOQ** (8 buyer Q&As in `FAQPage`), anti-stuffing word density (`<= 2.4%` in `<main>`), 3-Tier Risk-Reversal RFQ cards (`/contact/?product=...&tier=...#inquiry`), and 6-node Schema.org `@graph`.
   - Emits WebMCP `ADVANCED` form attributes (`toolname="submitB2bOemRfq"`, `tooldescription`, `toolautosubmit`, `toolparamdescription`) and full AI Discovery Suite: **27-bot** `robots.txt`, `.well-known/ai.txt`, `>=5,000`-word `llms.txt` (`14,645` words) & `llms-full.txt`, `docs/engineering-dossier.md`, `ai/{summary,service,faq,public-facts,chatgpt-search-index}.json`, `openapi.json`, and `feed.xml`.
5. **Meta SEO & Zero-Leakage Security Gates (`scripts/optimize_meta_seo.py`, `scripts/verify_preflight_security.py`)**: Enforces `<title>` (`10..65` chars), unescaped `<meta description>` (`130..160` chars), zero CJK in `dist/`, zero-phone isolation when blank in config, and strict single-email routing (`sales@customcharmsoem.com`).
6. **100-Point Benchmark & Triple-Auditor Parity (`scripts/audit_chatgpt_geo_benchmark.py`)**: Verified `100/100` on `audit_chatgpt_geo_benchmark.py`, `0` errors on `audit_site_universal.py`, `100.0/100` on `b2b_geo_citation_auditor.py`, and `100/100` (`excellent`, WebMCP `advanced`, `0` negative penalty) on local `dist/` and live `https://customcharmsoem.com`.
7. **8-Stage MA-DPP & Reddit CRED `2+1` Orchestrator (`scripts/run_orchestrator.py`)**: Compiles ISO/IEC 15459 Node `100015` `templates/ma_dpp_catalog.json`, `docs/trends/market-trend-brief.json`, and `docs/reddit/schedule-2weeks.json`.
8. **IndexNow & Multi-Account GSC Submission (`scripts/deploy_and_submit_gsc.py`)**: Dynamic Clean-URL IndexNow broadcast (`200 OK` across 266 URLs) and multi-account `ego-browser` GSC sitemap + URL Inspection `REQUEST INDEXING` automation.
9. **Local Preview & Inquiry Server (`scripts/server.py`)**: Clean-URL local server and honeypot-guarded `/api/inquiry`.

## Quick Verification
```bash
cp .env.example .env
python3 tests/verify_zhibang_skill.py
python3 scripts/optimize_meta_seo.py --dist-dir /path/to/site/dist --audit
python3 scripts/audit_chatgpt_geo_benchmark.py --dist-dir /path/to/site/dist
```
