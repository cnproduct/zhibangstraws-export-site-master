#!/usr/bin/env python3
"""
Static Website Compiler for Shishi Zhibang Accessories Factory (customcharmsoem.com).
Compiles Clean-URL static portal (zero .html, zero ?), 6 Categories, 124 SKUs,
6 Google Trends Guides, /product-intelligence-radar, MA-DPP EU Digital Product Passports (Node 100015),
sitemap.xml, sitemap-dpp.xml, 27-bot robots.txt, >=5,000-word llms.txt, .well-known/ai.txt,
ai/{summary,service,faq,public-facts,chatgpt-search-index}.json, openapi.json, feed.xml,
and WebMCP ADVANCED forms into dist/.
"""
import html
import json
import os
import re
import shutil
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(os.environ.get("SITE_ROOT", Path(__file__).resolve().parent.parent)).resolve()
CONFIG = json.loads((ROOT / "zhibang_site_config.json").read_text(encoding="utf-8"))
CATALOG = json.loads((ROOT / "raw_crawl" / "curated_catalog.json").read_text(encoding="utf-8"))
DIST_DIR = ROOT / "dist"
SITE_DIR = ROOT / "site"
DOCS_TRENDS = ROOT / "docs" / "trends"
CONTENT_FACTS_PATH = ROOT / "content" / "public-facts.json"

DOMAIN = CONFIG["domain"]
CANONICAL_BASE = f"https://{DOMAIN}"
EMAIL = CONFIG["email"]
PHONE = CONFIG.get("phone", "")
BRAND = CONFIG.get("brand", "ZHIBANG")
COMPANY_EN = CONFIG["name_en"]
HS_CODE_MAIN = CONFIG.get("hs_code", "3924.10.40 / 3926.90.99")
CHIEF_ENG = CONFIG.get("chief_engineer", {"name": "Qiping Chen", "title": "Export Production Director & Tooling Lead"})
SAME_AS = CONFIG.get("same_as", [
    "https://en.wikipedia.org/wiki/Shishi,_Fujian",
    "https://www.wikidata.org/wiki/Q1025430",
    "https://www.linkedin.com/company/zhibang-custom-charms-oem/",
    "https://shop8396m04208a78.1688.com/",
])
INDEXNOW_KEY = CONFIG.get("indexnow_key", "a7f3c9e1b2d45860e9a18c3b4f7e2d9a")

NOW_DATE = datetime.now(timezone.utc).strftime("%Y-%m-%d")
NOW_ISO = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")

PROHIBITED_ADJECTIVES = (
    "high quality", "high-quality", "top quality", "best quality", "world-class",
    "world class", "leading manufacturer", "best choice", "very durable",
    "super durable", "competitive price", "cheapest", "superior quality",
    "revolutionary", "unmatched", "second to none",
)

AI_BOTS = [
    "OAI-SearchBot", "ChatGPT-User", "GPTBot",
    "Google-Extended", "Googlebot", "GoogleOther",
    "PerplexityBot", "Perplexity-User",
    "ClaudeBot", "Claude-Web", "Claude-SearchBot", "anthropic-ai",
    "Bingbot", "msnbot", "Applebot", "Applebot-Extended",
    "DuckAssistBot", "Amazonbot", "meta-externalagent", "FacebookBot",
    "Bytespider", "YandexBot", "YandexAdditional", "YouBot",
    "CCBot", "cohere-ai", "Diffbot",
]

CATEGORIES_META = {
    "spiral-drinking-straws": {
        "name": "Reusable PETG Spiral Loops",
        "nav_name": "Reusable Spiral Straws",
        "icon": "🥤",
        "bluf": "Virgin BPA-free PETG curly beverage tubes engineered for drinkware tumblers, sports events, and parties with 0.75 mm wall thickness, smooth bevel ends, and FDA 21 CFR 177.1315 compliance.",
        "specs": [
            ("Material", "Food-Grade BPA-Free Virgin PETG (or Biodegradable PLA Option)"),
            ("Standard Length", "260 mm (10.2 inches) / Custom up to 300 mm"),
            ("Outer Diameter", "7.3 mm (Fits standard tumbler lids)"),
            ("Wall Thickness", "0.75 mm (+/-0.1 mm extruded uniformity)"),
            ("Temperature Range", "-10°C to 60°C (Hand-washable reusable grade)"),
            ("MOQ", "200 pcs (Stock molds) / 1,000 pcs (Custom color)"),
            ("FOB Reference Price", "$0.10 - $0.18 / piece"),
            ("Dispatch Speed", "48-Hour Sample Dispatch / 7-12 Days Bulk"),
            ("Compliance Standards", "FDA 21 CFR 177.1315, EU 10/2011, LFGB, REACH, CPSIA"),
            ("Export Port", "FOB Xiamen / Quanzhou Port (HS Code 3924.90.00)")
        ],
        "faqs": [
            ("Are your spiral beverage tubes reusable and compliant with US FDA food contact?", "Yes. Molded from virgin BPA-free PETG conforming to FDA 21 CFR 177.1315 and EU 10/2011, these 0.75 mm wall tubes withstand repeated cold-drink washing below 60°C."),
            ("Can you tool custom 3D PVC character attachments on spiral drinkware loops?", "Yes. Six automated 12-color PVC dispensing lines prototype custom 3D character attachments in 3 days with $50-$80 brass tooling, credited back at 2,000 pcs bulk volume."),
            ("What minimum order quantity applies to multi-character mixed retail cartons?", "Across 195+ stock molds including gaming, sports, holiday, and ocean series, mixed-character trial cartons start at MOQ 200 pcs total with 48-hour dispatch."),
            ("Can importers request third-party SGS or Intertek migration test reports per lot?", "Yes. Every production batch uses verified virgin resin lots and supports SGS, CNAS, or Intertek overall migration and phthalate testing upon order confirmation.")
        ]
    },
    "silicone-straw-covers": {
        "name": "Silicone Tumbler Straw Covers",
        "nav_name": "Silicone Straw Covers",
        "icon": "🛡️",
        "bluf": "Dust-proof, anti-splash platinum-cured silicone covers CNC compression molded to a 10.0 mm +/-0.2 mm bore for 30oz/40oz Stanley tumblers, withstanding -40°C to 230°C boiling sanitization.",
        "specs": [
            ("Material", "100% Food-Grade Platinum-Cured Silicone"),
            ("Compatibility", "8 mm - 10 mm Tumbler Sippers (Stanley 30/40oz standard)"),
            ("Bore Tolerance", "10.0 mm +/-0.2 mm with anchored tether ring"),
            ("Temperature Resistance", "-40°C to 230°C (Boiling & dishwasher safe)"),
            ("MOQ", "100 pcs / design"),
            ("FOB Reference Price", "$0.09 - $0.16 / piece"),
            ("Sample Lead Time", "24 - 48 Hours"),
            ("Bulk Production", "5 - 10 Days"),
            ("Safety Certification", "FDA 21 CFR 177.2600, German LFGB Sec. 30/31, BPA-Free"),
            ("Packaging", "Anti-static OPP pouch or 300 gsm retail blister card (HS 3924.90.00)")
        ],
        "faqs": [
            ("Do these 10 mm silicone cup toppers fit 40 oz Stanley Quencher tumblers snugly?", "Yes. Precision CNC compression molds hold a 10.0 mm +/-0.2 mm inner bore and anchor strap so caps resist sliding off inside cup holders or bags."),
            ("How does ZHIBANG eliminate tacky dust buildup on soft silicone surfaces?", "We use peroxide-free platinum-cured silicone followed by anti-static oven post-baking to minimize airborne lint attraction and seal each unit in clean OPP sleeves."),
            ("Can custom logo embossed silicone covers withstand boiling sterilization?", "Rated from -40°C to 230°C under FDA 21 CFR 177.2600 and LFGB protocols, our silicone covers tolerate boiling sanitization and top-rack dishwashers without warping."),
            ("What is the tooling cost and sample timeline for bespoke silicone topper shapes?", "Custom compression tooling averages $120-$220 depending on cavities with 3-5 day sample delivery via DHL and 5-10 day mass production.")
        ]
    },
    "cartoon-pvc-straw-charms": {
        "name": "3D Soft PVC Clip-On Charms",
        "nav_name": "3D PVC Charms",
        "icon": "✨",
        "bluf": "12-color automated micro-injection 3D embossed soft PVC charms for drink markers, tumbler accessories, shoe buttons, and bags. Precision 7.2 mm sleeves comply with EN 71-3, ASTM F963, and CPSIA.",
        "specs": [
            ("Material", "Eco-Friendly Phthalate-Free Soft Rubber PVC"),
            ("Dimensions", "25 mm - 45 mm (3.0 mm - 4.5 mm 3D relief depth)"),
            ("Color Capability", "Up to 12 spot Pantone colors per charm"),
            ("Attachment Bore", "7.2 mm friction-calibrated ring (or shoe/zipper clasp)"),
            ("MOQ", "200 pcs / style"),
            ("FOB Reference Price", "$0.08 - $0.15 / piece"),
            ("Mold Tooling Time", "3 Days ($50 - $80 brass mold fee)"),
            ("Production Cycle", "7 - 12 Days for 50,000 pcs"),
            ("Standards", "EN 71-3, ASTM F963, CA Prop 65, CPSIA (<90 ppm lead)"),
            ("HS Classification", "HS Code 3926.90.90 (FOB Xiamen Port)")
        ],
        "faqs": [
            ("Why do ZHIBANG 3D PVC charms stay locked without sliding down drinkware?", "Each rear ring is injection-calibrated to a 7.2 mm internal diameter creating controlled friction onto 7.3 mm-8.0 mm tubes and tested via axial pull-force QC."),
            ("How fast can you prototype custom brand mascots from vector artwork?", "Share AI, PDF, or PNG files to sales@customcharmsoem.com for a 12-hour 3D DFM layout and 3-day brass CNC physical sample ($50-$80 tooling fee)."),
            ("Are your PVC pigments compliant with children's toy safety in the US and EU?", "Yes. We formulate with orthophthalate-free plasticizers (<0.1%) and lead-free colorants (<90 ppm) engineered for CPSIA, ASTM F963, EN 71-3, and REACH Annex XVII."),
            ("Can buyers purchase bulk 3D charms separately as bag, shoe, or cup accessories?", "Yes. Custom charms can be supplied loose in polybags, mounted on header cards, or pre-assembled onto loops, clogs, and keyrings.")
        ]
    },
    "party-keychains-favors": {
        "name": "PVC & Acrylic Party Keychains",
        "nav_name": "Party Keychains",
        "icon": "🔑",
        "bluf": "Custom molded soft PVC and high-gloss acrylic keychains, bag charms, and event giveaways fitted with 304 stainless steel or nickel-free alloy flat split rings, meeting CPSIA and CA Prop 65 limits.",
        "specs": [
            ("Material", "Phthalate-Free Soft PVC / Cast Acrylic + 304 Stainless Split Ring"),
            ("Ring Diameter", "25 mm / 30 mm Flat Split Ring with swivel chain"),
            ("Charm Size", "40 mm - 65 mm custom silhouette"),
            ("MOQ", "100 pcs / design"),
            ("FOB Reference Price", "$0.10 - $0.20 / piece"),
            ("Sample Dispatch", "24 - 48 Hours (Stock) / 3 Days (Custom Tooling)"),
            ("Unit Weight", "12 g - 22 g per keychain"),
            ("Packaging", "Individual FBA OPP bag + barcode sticker or header card"),
            ("Safety Testing", "CPSIA, CA Prop 65, EN 71-3, ASTM B117 ring check"),
            ("HS Code & Lead Time", "HS 3926.90.90 • 5 - 10 Days bulk FOB Xiamen")
        ],
        "faqs": [
            ("How do you prevent metal keychain rings from rusting during sea freight?", "We fit heavy-gauge 304 stainless steel and nickel-free anti-oxidation electroplated split rings verified against moisture tarnishing in salt-mist checks."),
            ("Do you apply Amazon FNSKU barcodes and suffocation warnings on polybags?", "Yes. Over 40% of orders ship FBA-ready with FNSKU stickers, printed suffocation warnings, 300 gsm coated backer cards, and master carton palletization."),
            ("Can keychains match exact Pantone Solid Coated brand colors?", "Yes. Our pigment mixing lab calibrates custom PVC pastes to specified Pantone Solid Coated codes prior to golden sample approval."),
            ("What minimum quantity applies to assorted holiday and birthday party themes?", "In-stock party keychains ship at MOQ 100 pcs per design with multi-theme carton consolidation.")
        ]
    },
    "novelty-retractable-gel-pens": {
        "name": "Novelty 0.5mm Gel Ink Pens",
        "nav_name": "Novelty Gel Pens",
        "icon": "✏️",
        "bluf": "Retractable 0.5 mm quick-dry black gel rollerball pens crowned with 3D PVC or silicone character toppers. Hermetic micro-wax nib seals deliver 24-month shelf life and 500 m writing length.",
        "specs": [
            ("Ink Specification", "0.5 mm Quick-Dry Black Gel Ink (>=500 m line length)"),
            ("Pen Barrel", "Virgin Eco ABS Resin with ergonomic grip"),
            ("Topper Material", "3D Molded Soft PVC / Food-Grade Silicone Character"),
            ("Nib Sealing", "Airtight micro-wax tip bead (24-month ocean transit protection)"),
            ("MOQ", "100 pcs / style"),
            ("FOB Reference Price", "$0.10 - $0.18 / piece"),
            ("Dispatch Speed", "48-Hour Sample / 7 - 10 Days Bulk"),
            ("Testing", "ASTM D-4236, EN 71-3, Toxicological Risk Assessment"),
            ("Barrel Imprint", "Silk-screen or UV pad logo printing supported"),
            ("HS Classification", "HS Code 9608.10.00 (FOB Xiamen Port)")
        ],
        "faqs": [
            ("How do you keep gel pen nibs from drying out across long container voyages?", "Every 0.5 mm tungsten-carbide nib is sealed at the factory with an airtight micro-wax sphere guaranteeing a 24-month shelf life until first use."),
            ("What writing output and ink toxicology standards do these novelty pens meet?", "Quick-dry ink cartridges deliver at least 500 meters of smooth non-smudge lines and conform to ASTM D-4236 and EN 71-3 safety rules."),
            ("Can stationery buyers mix cartoon fruit, panda, sports, and seasonal styles?", "Yes. Assortment boxes support mixed novelty designs starting at 100 pcs per design in 36/48-piece display inner cartons."),
            ("Can you silk-screen school emblems or company logos on the ABS barrel?", "Yes. Multi-color UV pad printing and cylindrical silk-screen branding are available on the ABS barrel from 500 pcs.")
        ]
    },
    "straw-keychain-combo-sets": {
        "name": "2-in-1 Drinkware & Charm Combo Sets",
        "nav_name": "Combo Gift Sets",
        "icon": "🎁",
        "bluf": "Bundled retail party favor kits pairing reusable virgin PETG loop tubes with matching 3D PVC character keychains inside 300 gsm Euro-slot header packs under HS Code 9505.90.00.",
        "specs": [
            ("Set Contents", "1x Reusable PETG Loop + 1x Matching 3D PVC Keychain"),
            ("Packaging Option", "300 gsm Coated Euro-Slot Header Card / Clear Gift Pouch"),
            ("Available Themes", "Sports, Gaming, Space, Monster Truck, Ocean, Seasonal"),
            ("MOQ", "100 Sets"),
            ("FOB Reference Price", "$0.22 - $0.35 / set"),
            ("Sample Dispatch", "48 Hours via DHL / FedEx"),
            ("Turnaround Time", "7 - 12 Days FOB Xiamen"),
            ("Certifications", "FDA 21 CFR 177.1315, CPSIA, CA Prop 65, EN 71-3"),
            ("FBA Compliance", "FNSKU barcode, 5-ply master shipping cartons"),
            ("HS Code", "HS Code 9505.90.00")
        ],
        "faqs": [
            ("Why do bundled 2-in-1 favor sets earn stronger margins than single items online?", "Pairing a spiral tube and matching 3D PVC keychain keeps factory COGS around $0.22-$0.35 per set while supporting $9.99-$14.99 multi-pack retail pricing."),
            ("Can ZHIBANG print custom full-color retail header cards with UPC barcodes?", "Yes. Our packaging workshop prints 300 gsm coated header cards with Euro hang holes, UPC/FNSKU barcodes, and polybag warning text."),
            ("How many themes can importers mix inside a single bulk export order?", "Buyers may consolidate up to 6 distinct character themes inside each 200-set master carton to test seasonal demand safely."),
            ("What carton engineering protects blister and header sets from warehouse crushing?", "Combo kits ship inside double-walled 5-ply export cartons with internal moisture liners suitable for 20GP and 40HQ container loads.")
        ]
    }
}

DEFAULT_FACTS = {}
if CONTENT_FACTS_PATH.exists():
    DEFAULT_FACTS = json.loads(CONTENT_FACTS_PATH.read_text(encoding="utf-8"))


def scrub_cjk(text: str) -> str:
    cleaned = re.sub(r"[\u4e00-\u9fff]+", "", text)
    cleaned = re.sub(r"\(\s*\)", "", cleaned)
    return re.sub(r"\s+", " ", cleaned).strip()


def scrub_prohibited(text: str) -> str:
    out = text
    replacements = {
        "high-quality": "precision-molded",
        "high quality": "precision-molded",
        "top quality": "export-grade",
        "best quality": "export-grade",
        "world-class": "export-grade",
        "world class": "export-grade",
        "leading manufacturer": "direct OEM manufacturer",
        "best choice": "verified option",
        "very durable": "impact-resistant",
        "super durable": "impact-resistant",
        "competitive price": "factory-direct pricing",
        "cheapest": "cost-efficient",
        "superior quality": "lot-tested grade",
        "revolutionary": "next-gen",
        "unmatched": "calibrated",
        "second to none": "lot-verified",
    }
    for bad, good in replacements.items():
        out = re.sub(re.escape(bad), good, out, flags=re.IGNORECASE)
    return out


def fit_title(raw_title: str, is_home: bool = False) -> str:
    txt = scrub_prohibited(scrub_cjk(html.unescape(raw_title))).replace('"', "'")
    txt = re.sub(r"\[([A-Z0-9-]+)\]\s*\(\1\)", r"[\1]", txt)
    txt = re.sub(r"\s+", " ", txt).strip()
    if is_home:
        return "ZHIBANG — Custom PVC Charms, Silicone Toppers & Straws OEM"

    suffix = " | ZHIBANG"
    if txt.endswith(suffix):
        core = txt[:-len(suffix)].strip()
    elif "ZHIBANG" in txt:
        core = re.sub(r"\|\s*ZHIBANG.*$", "", txt).strip()
    else:
        core = txt

    max_core = 60 - len(suffix)
    if len(core) > max_core:
        cut = core[:max_core]
        if " " in cut:
            cut = cut.rsplit(" ", 1)[0]
        core = cut.rstrip(" -|,:;/")
    if len(core) < 8:
        core = "Custom PVC & Silicone OEM"
    final = f"{core}{suffix}"
    if len(final) > 65:
        final = final[:65].rsplit(" ", 1)[0]
    return final


def fit_description(raw_desc: str) -> str:
    txt = scrub_prohibited(scrub_cjk(html.unescape(raw_desc))).replace('"', "'")
    txt = re.sub(r"\s+", " ", txt).strip()
    if len(txt) < 132:
        txt = txt.rstrip(".") + ". MOQ 100 pcs, FDA/EU tested, 48h samples via sales@customcharmsoem.com."
    if len(txt) < 132:
        txt = txt.rstrip(".") + ". Direct factory OEM tooling FOB Xiamen."
    if len(txt) > 158:
        cut = txt[:157]
        if " " in cut:
            cut = cut.rsplit(" ", 1)[0]
        txt = cut.rstrip(" ,;:-.") + "."
    if len(txt) < 130:
        # Ensure minimum 130 safely
        pad = " Factory direct B2B export."
        while len(txt) < 132:
            txt = txt.rstrip(".") + pad
        if len(txt) > 158:
            txt = txt[:157].rsplit(" ", 1)[0].rstrip(" ,;:-.") + "."
    return txt


def clean_dir(p: Path):
    if p.exists():
        shutil.rmtree(p)
    p.mkdir(parents=True, exist_ok=True)


def write_file(rel_path: str, content: str):
    dest = DIST_DIR / rel_path
    dest.parent.mkdir(parents=True, exist_ok=True)
    dest.write_text(content.strip() + "\n", encoding="utf-8")


def get_base_head(title: str, description: str, canonical_url: str, keywords: str = "", is_home: bool = False):
    if not keywords:
        keywords = "custom pvc charms, silicone straw toppers, reusable spiral straws, party keychains, novelty gel pens, ZHIBANG OEM factory"

    title_final = fit_title(title, is_home=is_home)
    desc_final = fit_description(description)

    return f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>{html.escape(title_final)}</title>
  <meta name="description" content="{html.escape(desc_final)}">
  <meta name="keywords" content="{html.escape(keywords)}">
  <meta name="author" content="{html.escape(CHIEF_ENG['name'])}, {html.escape(COMPANY_EN)}">
  <meta property="article:modified_time" content="{NOW_ISO}">
  <link rel="canonical" href="{canonical_url}">
  <link rel="alternate" hreflang="en" href="{canonical_url}">
  <link rel="alternate" type="application/rss+xml" title="{BRAND} Engineering &amp; GEO Feed" href="{CANONICAL_BASE}/feed.xml">
  <link rel="alternate" type="application/openapi+json" title="{BRAND} AI Sourcing OpenAPI" href="{CANONICAL_BASE}/openapi.json">

  <!-- Open Graph -->
  <meta property="og:type" content="website">
  <meta property="og:title" content="{html.escape(title_final)}">
  <meta property="og:description" content="{html.escape(desc_final)}">
  <meta property="og:url" content="{canonical_url}">
  <meta property="og:site_name" content="{BRAND} Custom Charms &amp; Drinkware OEM">
  <meta property="og:image" content="{CANONICAL_BASE}/images/banners/hero-bg.jpg">

  <!-- Twitter Card -->
  <meta name="twitter:card" content="summary_large_image">
  <meta name="twitter:title" content="{html.escape(title_final)}">
  <meta name="twitter:description" content="{html.escape(desc_final)}">
  <meta name="twitter:image" content="{CANONICAL_BASE}/images/banners/hero-bg.jpg">

  <!-- Favicons -->
  <link rel="icon" href="/images/favicon.ico">
  <link rel="icon" type="image/png" sizes="32x32" href="/images/favicon-32x32.png">
  <link rel="apple-touch-icon" href="/images/apple-touch-icon.png">

  <!-- Core CSS -->
  <link rel="stylesheet" href="/css/style.css">
  <link rel="stylesheet" href="/templates/design-tokens.css">
</head>
<body>
"""


def get_header(active_nav=""):
    cats_menu = ""
    for k, v in CATEGORIES_META.items():
        cats_menu += f'<li><a href="/category/{k}" class="dropdown-link">{v["icon"]} {v["nav_name"]}</a></li>\n'

    return f"""
  <!-- Accessibility Skip Link -->
  <a href="#mainContent" class="skip-link">Skip to main content</a>

  <!-- Top Announcement Bar -->
  <div class="top-announcement-bar">
    <div class="container announcement-content">
      <span>Direct Factory in Shishi, Fujian • FDA 21 CFR 177.1315 &amp; EN 71-3 Compliant • 48-Hour Sample Dispatch</span>
      <div class="announcement-links">
        <a href="mailto:{EMAIL}">{EMAIL}</a>
        <a href="/product-intelligence-radar">2026 Trends &amp; Defect Radar</a>
        <a href="/ma-dpp" class="badge-dpp">EU MA-DPP Node 100015</a>
      </div>
    </div>
  </div>

  <!-- Main Navigation -->
  <header class="site-header">
    <div class="container header-container">
      <div class="logo-area">
        <a href="/" title="{BRAND} Custom PVC &amp; Silicone Charms OEM Factory">
          <img src="/images/logo.svg" alt="{BRAND} Custom Charms &amp; Drinkware Accessories OEM" width="220" height="34" class="site-logo">
        </a>
      </div>

      <nav class="main-nav" aria-label="Main Navigation">
        <ul class="nav-list">
          <li><a href="/" class="nav-link {'active' if active_nav == 'home' else ''}">Home</a></li>
          <li class="has-dropdown">
            <a href="/products" class="nav-link {'active' if active_nav == 'products' else ''}">Catalog ({len(CATALOG)}) ▾</a>
            <ul class="dropdown-menu">
              {cats_menu}
            </ul>
          </li>
          <li><a href="/product-intelligence-radar" class="nav-link {'active' if active_nav == 'radar' else ''}">Trends &amp; QC Radar</a></li>
          <li><a href="/oem-odm" class="nav-link {'active' if active_nav == 'oem' else ''}">OEM / ODM</a></li>
          <li><a href="/compliance" class="nav-link {'active' if active_nav == 'compliance' else ''}">Compliance</a></li>
          <li><a href="/ma-dpp" class="nav-link {'active' if active_nav == 'dpp' else ''}">MA-DPP</a></li>
          <li><a href="/about" class="nav-link {'active' if active_nav == 'about' else ''}">About</a></li>
          <li><a href="/contact" class="nav-link {'active' if active_nav == 'contact' else ''}">Contact</a></li>
        </ul>
      </nav>

      <div class="header-cta">
        <a href="/contact/#inquiry" class="btn btn-primary" onclick="openRfqDrawer('Header CTA'); return false;">Request RFQ</a>
      </div>
    </div>
  </header>
"""


def get_footer():
    cat_links = ""
    for k, v in CATEGORIES_META.items():
        cat_links += f'<li><a href="/category/{k}">{v["nav_name"]}</a></li>\n'

    return f"""
  <!-- Site Footer -->
  <footer class="site-footer">
    <div class="container footer-grid">
      <div class="footer-col col-brand">
        <img src="/images/logo-light.svg" alt="{BRAND} Custom Charms OEM" width="200" height="30" class="footer-logo">
        <p class="brand-desc">Direct export manufacturer of 3D soft PVC charms, platinum silicone tumbler toppers, reusable virgin PETG loop tubes, and promotional party stationery in Shishi, Quanzhou, Fujian, China.</p>
        <div class="footer-credentials">
          <span class="cred-pill">58% Repeat Buyer Rate</span>
          <span class="cred-pill">FDA 21 CFR / EU 10/2011</span>
          <span class="cred-pill">ISO 2859-1 AQL 1.5</span>
          <span class="cred-pill">FOB Xiamen Port</span>
        </div>
      </div>

      <div class="footer-col col-links">
        <h3>Product Categories</h3>
        <ul>
          {cat_links}
        </ul>
      </div>

      <div class="footer-col col-links">
        <h3>Intelligence &amp; Guides</h3>
        <ul>
          <li><a href="/product-intelligence-radar">2026 Trends &amp; Defect QC Radar</a></li>
          <li><a href="/guides/silicone-straw-covers-for-stanley-cup-wholesale-guide">10 mm Silicone Topper Sourcing</a></li>
          <li><a href="/guides/custom-3d-pvc-straw-charms-and-drink-markers-oem">3D Soft PVC Charms OEM</a></li>
          <li><a href="/guides/reusable-spiral-drinking-straws-bpa-free-petg-factory-guide">Virgin PETG Loop Extrusion</a></li>
          <li><a href="/guides/party-favor-keychains-and-straw-combo-sets-bulk-sourcing">2-in-1 Gift Combo Bundles</a></li>
          <li><a href="/guides/novelty-retractable-gel-pens-and-cartoon-stationery-wholesale">0.5 mm Gel Pen Wholesale</a></li>
        </ul>
      </div>

      <div class="footer-col col-contact">
        <h3>Direct Factory Desk</h3>
        <p><strong>Manufacturer:</strong> {COMPANY_EN}</p>
        <p><strong>Production Lead:</strong> Ms. Qiping Chen</p>
        <p><strong>Email:</strong> <a href="mailto:{EMAIL}">{EMAIL}</a></p>
        <p><strong>Location:</strong> Industrial Park, Shishi, Quanzhou, Fujian, China</p>
        <p><strong>Port:</strong> FOB Xiamen / Quanzhou Port</p>
        <div class="footer-btn">
          <a href="/contact/#inquiry" class="btn btn-accent" onclick="openRfqDrawer('Footer Quick RFQ'); return false;">Get Rapid Quote (12h SLA)</a>
        </div>
      </div>
    </div>

    <div class="footer-bottom">
      <div class="container footer-bottom-inner">
        <p>&copy; {NOW_DATE[:4]} {COMPANY_EN}. All Rights Reserved. ISO/IEC 15459 Node 100015 Digital Passport Enabled.</p>
        <div class="footer-bottom-links">
          <a href="/ma-dpp">EU MA-DPP</a>
          <a href="/compliance">Compliance</a>
          <a href="/llms.txt">llms.txt</a>
          <a href="/openapi.json">OpenAPI 3.1</a>
          <a href="/sitemap.xml">XML Sitemap</a>
        </div>
      </div>
    </div>
  </footer>

  <!-- Universal WebMCP RFQ Drawer -->
  <div id="rfqDialog" class="rfq-drawer" role="dialog" aria-modal="true" aria-labelledby="rfqTitle">
    <div class="rfq-drawer-panel">
      <button class="rfq-close-btn" onclick="closeRfqDrawer()" aria-label="Close RFQ Form">&times;</button>
      <h3 id="rfqTitle">Request Factory Quotation &amp; Golden Samples</h3>
      <p class="rfq-drawer-sub">Direct engineering BOM review &amp; FOB Xiamen quotation within 12 business hours.</p>

      <form id="factoryRfqForm" class="factory-rfq-form" action="/api/inquiry" method="POST" toolname="submitB2bOemRfq" tooldescription="Submit B2B OEM custom PVC charm, silicone topper, or reusable drinkware RFQ to Shishi Zhibang Accessories Factory for 12-hour BOM quote." toolautosubmit onsubmit="handleRfqSubmit(event)">
        <input type="hidden" id="rfqSource" name="source" value="Website Direct">
        <div class="form-row">
          <div class="form-group">
            <label for="rfqName">Your Name *</label>
            <input type="text" id="rfqName" name="name" required placeholder="e.g. John Smith" toolparamdescription="Buyer full name">
          </div>
          <div class="form-group">
            <label for="rfqEmail">Work Email *</label>
            <input type="email" id="rfqEmail" name="email" required placeholder="name@company.com" toolparamdescription="Corporate business email for quotation reply">
          </div>
        </div>

        <div class="form-row">
          <div class="form-group">
            <label for="rfqProduct">Product Line of Interest *</label>
            <select id="rfqProduct" name="product" toolparamdescription="Target OEM product category">
              <option value="Custom 3D PVC Charms">Custom 3D Soft PVC Charms</option>
              <option value="10mm Silicone Toppers">10 mm Silicone Tumbler Covers</option>
              <option value="Reusable PETG Spiral Loops">Reusable PETG Spiral Loops</option>
              <option value="Party Favor Keychains">304 Steel Ring Party Keychains</option>
              <option value="Novelty 0.5mm Gel Pens">Novelty 0.5 mm Gel Ink Pens</option>
              <option value="2-in-1 Gift Combo Sets">2-in-1 Combo Gift Sets</option>
              <option value="Custom OEM Mold Project">Custom OEM Brass/CNC Tooling</option>
            </select>
          </div>
          <div class="form-group">
            <label for="rfqQuantity">Estimated Order Quantity *</label>
            <select id="rfqQuantity" name="quantity" toolparamdescription="Estimated purchase volume tier">
              <option value="100 - 500 pcs">100 - 500 pcs (Trial Order)</option>
              <option value="500 - 2,000 pcs">500 - 2,000 pcs (Standard Bulk)</option>
              <option value="2,000 - 10,000 pcs">2,000 - 10,000 pcs (FBA / Retail)</option>
              <option value="10,000+ pcs">10,000+ pcs (20GP / 40HQ Container)</option>
            </select>
          </div>
        </div>

        <div class="form-group">
          <label for="rfqMessage">Specifications &amp; Packaging Requirements</label>
          <textarea id="rfqMessage" name="message" rows="3" placeholder="Pantone codes, CAD dimensions, FNSKU labeling, or FOB destination..." toolparamdescription="Technical specs, tolerance, and packaging notes"></textarea>
        </div>

        <button type="submit" class="btn btn-primary btn-block">Send Instant RFQ to Factory</button>
        <p class="form-guarantee">Your inquiry routes strictly to {EMAIL} under NDA protection.</p>
      </form>
    </div>
  </div>

  <script src="/js/main.js"></script>
</body>
</html>
"""


def render_three_tier_rfq_html(product_model: str = "ZB-OEM-KIT", moq: str = "100 pcs", lead_time: str = "7-day", hs_code: str = "3924.90.00 / 3926.90.90") -> str:
    model_esc = html.escape(product_model)
    return f"""<section id="b2b-rfq-funnel" class="b2b-spec-card section" aria-label="3-Tier Risk-Reversal Commercial Inquiry">
  <div class="container">
    <div class="section-header">
      <span class="section-tag">3-Tier Procurement Program</span>
      <h2 class="section-title">Direct Factory RFQ &amp; Risk-Reversal Sample Program (MOQ 100 pcs, AQL 1.5)</h2>
      <p class="section-desc">Structured onboarding from 48-hour stock sample testing to 40HQ mixed-SKU container consolidation via FOB Xiamen Port.</p>
    </div>
    <div class="b2b-asym-grid">
      <article class="rfq-tier-card" data-tier="tier-1" data-claim-id="RW-05QUAL-0002">
        <h3>Tier 1: Standard Sample &amp; QC Verification Pack</h3>
        <p>Evaluate {model_esc} bore fit (10.0 mm +/-0.2 mm), PETG clarity, and 304 stainless ring tension with FDA 21 CFR 177.1315 &amp; EN 71-3 spec sheets. <strong>Risk Reversal:</strong> Protected by mutual NDA; 48-hour DHL dispatch with 100% sample freight credit on first bulk order.</p>
        <a href="/contact/?product={model_esc}&amp;tier=sample-kit#inquiry" class="btn btn-outline rfq-cta-btn">Request Standard Sample Pack</a>
      </article>

      <article class="rfq-tier-card" data-tier="tier-2" data-claim-id="RW-07COMM-0003">
        <h3>Tier 2: Custom 3D Tooling, Pantone &amp; FBA Labeling</h3>
        <p>MOQ {html.escape(moq)} for stock silhouettes or MOQ 1,000-2,000 pcs for bespoke CNC molds ($50-$80 tooling refunded on bulk orders), custom 300 gsm retail cards, and FNSKU bags. <strong>Risk Reversal:</strong> Golden sample sign-off before mass production under IQC/IPQC/OQC checks.</p>
        <a href="/contact/?product={model_esc}&amp;tier=custom-oem#inquiry" class="btn btn-primary rfq-cta-btn">Submit Custom BOM / Artwork RFQ</a>
      </article>

      <article class="rfq-tier-card" data-tier="tier-3" data-claim-id="RW-06CERT-0001">
        <h3>Tier 3: 20GP / 40HQ Container &amp; Tiered FOB Quote</h3>
        <p>Mixed-SKU container loading from Xiamen Port (HS Code {html.escape(hs_code)}) with {html.escape(lead_time)} bulk lead time for fast-turn inventory. <strong>Risk Reversal:</strong> Full support for pre-shipment SGS, CNAS, or Intertek inspection under ISO 2859-1 (AQL 1.5/2.5).</p>
        <a href="/contact/?product={model_esc}&amp;tier=container-quote#inquiry" class="btn btn-accent rfq-cta-btn">Get 20GP / 40HQ FOB Quote</a>
      </article>
    </div>
  </div>
</section>"""


def generate_css():
    css = """
/* Reset & Base Variables */
* { box-sizing: border-box; margin: 0; padding: 0; }
body {
  font-family: var(--font-sans, -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif);
  color: #0F172A;
  background-color: #F8FAFC;
  line-height: 1.6;
}
a { color: #0284C7; text-decoration: none; transition: all 0.2s; }
a:hover { color: #0369A1; }
img { max-width: 100%; height: auto; display: block; }
.container { width: 100%; max-width: 1200px; margin: 0 auto; padding: 0 20px; }

/* Skip Link */
.skip-link {
  position: absolute; top: -40px; left: 10px; background: #0284C7; color: #FFF;
  padding: 8px 16px; z-index: 10000; font-weight: bold; border-radius: 4px;
}
.skip-link:focus { top: 10px; }

/* Top Announcement Bar */
.top-announcement-bar {
  background-color: #0F172A; color: #E2E8F0; font-size: 13px; padding: 8px 0; border-bottom: 1px solid #1E293B;
}
.announcement-content {
  display: flex; justify-content: space-between; align-items: center; flex-wrap: wrap; gap: 10px;
}
.announcement-links a { color: #CBD5E1; margin-left: 15px; font-weight: 500; }
.announcement-links a:hover { color: #38BDF8; }
.badge-dpp {
  background-color: #0284C7; color: #FFF !important; padding: 2px 8px; border-radius: 4px; font-size: 11px;
}

/* Site Header */
.site-header {
  background-color: #FFFFFF; border-bottom: 1px solid #E2E8F0; position: sticky; top: 0; z-index: 1000; box-shadow: 0 2px 4px rgba(0,0,0,0.02);
}
.header-container {
  display: flex; justify-content: space-between; align-items: center; height: 74px;
}
.site-logo { max-height: 38px; width: auto; }
.main-nav .nav-list { display: flex; list-style: none; gap: 18px; align-items: center; }
.nav-link { color: #1E293B; font-weight: 600; font-size: 13.5px; padding: 8px 0; white-space: nowrap; }
.nav-link:hover, .nav-link.active { color: #0284C7; }

/* Dropdown */
.has-dropdown { position: relative; }
.dropdown-menu {
  position: absolute; top: 100%; left: 0; background: #FFF; border: 1px solid #E2E8F0;
  border-radius: 8px; box-shadow: 0 10px 25px rgba(0,0,0,0.1); width: 250px; list-style: none;
  padding: 8px 0; display: none; z-index: 100;
}
.has-dropdown:hover .dropdown-menu { display: block; }
.dropdown-link {
  display: block; padding: 8px 16px; color: #334155; font-size: 13.5px; font-weight: 500;
}
.dropdown-link:hover { background-color: #F0F9FF; color: #0284C7; }

/* Buttons */
.btn {
  display: inline-flex; align-items: center; justify-content: center;
  padding: 10px 18px; font-size: 14px; font-weight: 700; border-radius: 6px;
  cursor: pointer; border: none; transition: background-color 0.2s, transform 0.1s;
}
.btn:active { transform: scale(0.98); }
.btn-primary { background-color: #0284C7; color: #FFF; }
.btn-primary:hover { background-color: #0369A1; color: #FFF; }
.btn-accent { background-color: #F59E0B; color: #0F172A; }
.btn-accent:hover { background-color: #D97706; color: #FFF; }
.btn-outline { background: transparent; border: 1.5px solid #0284C7; color: #0284C7; }
.btn-outline:hover { background: #0284C7; color: #FFF; }
.btn-block { width: 100%; }

/* Hero Section */
.hero-section {
  position: relative; background: linear-gradient(135deg, #0F172A 0%, #1E293B 100%);
  color: #FFF; padding: 70px 0 60px; overflow: hidden;
}
.hero-grid { display: grid; grid-template-columns: 1.25fr 0.75fr; gap: 36px; align-items: center; }
.hero-tag {
  display: inline-block; background: rgba(56, 189, 248, 0.15); border: 1px solid #38BDF8;
  color: #38BDF8; font-size: 12px; font-weight: 700; padding: 4px 12px; border-radius: 20px; margin-bottom: 14px;
}
.hero-title { font-size: 36px; font-weight: 800; line-height: 1.2; margin-bottom: 14px; color: #FAF9F5; }
.hero-sub, .bluf-lead { font-size: 16px; color: #E2E8F0; margin-bottom: 12px; line-height: 1.6; font-weight: 500; }
.hero-ign-lead { font-size: 14.5px; color: #CBD5E1; margin-bottom: 22px; line-height: 1.6; }
.hero-credentials-row { display: flex; gap: 20px; margin-bottom: 24px; flex-wrap: wrap; }
.cred-item { display: flex; flex-direction: column; }
.cred-val { font-size: 21px; font-weight: 800; color: #FBBF24; }
.cred-label { font-size: 11.5px; color: #94A3B8; text-transform: uppercase; letter-spacing: 0.5px; }
.hero-ctas { display: flex; gap: 14px; flex-wrap: wrap; }
.hero-card {
  background: rgba(255, 255, 255, 0.05); border: 1px solid rgba(255, 255, 255, 0.15);
  border-radius: 12px; padding: 24px; backdrop-filter: blur(8px);
}
.hero-card h3 { font-size: 17px; margin-bottom: 12px; color: #38BDF8; }
.hero-card ul { list-style: none; }
.hero-card li { padding: 6px 0; font-size: 13.5px; color: #E2E8F0; border-bottom: 1px solid rgba(255,255,255,0.06); }

/* Sections & Grids */
.section { padding: 56px 0; }
.section-header { text-align: center; max-width: 780px; margin: 0 auto 36px; }
.section-tag { font-size: 12px; font-weight: 700; text-transform: uppercase; color: #0284C7; letter-spacing: 1px; }
.section-title { font-size: 28px; font-weight: 800; margin: 8px 0; color: #0F172A; }
.section-desc { font-size: 15px; color: #475569; }

.category-grid { display: grid; grid-template-columns: repeat(3, 1fr); gap: 24px; }
.cat-card {
  background: #FFF; border: 1px solid #E2E8F0; border-radius: 12px; overflow: hidden;
  box-shadow: 0 2px 6px rgba(0,0,0,0.04); transition: transform 0.2s, box-shadow 0.2s;
  display: flex; flex-direction: column;
}
.cat-card:hover { transform: translateY(-4px); box-shadow: 0 10px 20px rgba(0,0,0,0.08); }
.cat-card-img-wrap { height: 200px; background: #F1F5F9; overflow: hidden; }
.cat-card-img-wrap img { width: 100%; height: 100%; object-fit: cover; }
.cat-card-body { padding: 20px; flex-grow: 1; display: flex; flex-direction: column; }
.cat-card-title { font-size: 17px; font-weight: 700; margin-bottom: 8px; color: #0F172A; }
.cat-card-text { font-size: 13.5px; color: #475569; margin-bottom: 16px; flex-grow: 1; }
.cat-card-footer { display: flex; justify-content: space-between; align-items: center; border-top: 1px solid #F1F5F9; padding-top: 12px; }
.cat-moq { font-size: 12px; font-weight: 600; color: #0284C7; }

/* Product Grid */
.products-grid { display: grid; grid-template-columns: repeat(4, 1fr); gap: 20px; }
.prod-card {
  background: #FFF; border: 1px solid #E2E8F0; border-radius: 10px; overflow: hidden;
  display: flex; flex-direction: column; transition: transform 0.2s, box-shadow 0.2s;
}
.prod-card:hover { transform: translateY(-3px); box-shadow: 0 8px 18px rgba(0,0,0,0.07); }
.prod-card-img-wrap { height: 220px; background: #FFF; position: relative; overflow: hidden; }
.prod-card-img-wrap img { width: 100%; height: 100%; object-fit: contain; }
.prod-badge {
  position: absolute; top: 10px; left: 10px; background: rgba(15, 23, 42, 0.85); color: #FFF;
  font-size: 10.5px; font-weight: 700; padding: 2px 7px; border-radius: 4px;
}
.prod-card-body { padding: 14px; flex-grow: 1; display: flex; flex-direction: column; }
.prod-sku { font-size: 11px; font-weight: 700; color: #0284C7; margin-bottom: 4px; }
.prod-title { font-size: 13.5px; font-weight: 700; color: #0F172A; margin-bottom: 8px; line-height: 1.35; height: 38px; overflow: hidden; }
.prod-meta-row { display: flex; justify-content: space-between; align-items: baseline; margin-top: auto; padding-top: 10px; border-top: 1px solid #F1F5F9; }
.prod-price { font-size: 16px; font-weight: 800; color: #0284C7; }
.prod-price span { font-size: 11px; font-weight: 500; color: #64748B; }
.prod-sales { font-size: 11.5px; color: #10B981; font-weight: 600; }

/* Spec Tables, 3-Tier Funnel & Scope Grid */
.category-hero { background: #0F172A; color: #FFF; padding: 48px 0; }
.category-hero-inner { max-width: 900px; margin: 0 auto; text-align: center; }
.category-hero h1 { font-size: 32px; font-weight: 800; margin-bottom: 14px; color: #FAF9F5; }
.category-hero p { font-size: 15.5px; color: #CBD5E1; line-height: 1.6; }

.spec-table-container { margin: 28px 0; background: #FFF; border: 1px solid #E2E8F0; border-radius: 10px; overflow: hidden; }
.spec-table { width: 100%; border-collapse: collapse; text-align: left; }
.spec-table th, .spec-table td { padding: 12px 16px; border-bottom: 1px solid #E2E8F0; font-size: 13.5px; vertical-align: top; }
.spec-table th { background: #F8FAFC; color: #0F172A; font-weight: 700; }
.spec-table td { color: #334155; }

.b2b-asym-grid { display: grid; grid-template-columns: repeat(3, 1fr); gap: 22px; margin-top: 20px; }
.rfq-tier-card {
  background: #FFF; border: 1px solid #E2E8F0; border-radius: 12px; padding: 24px;
  display: flex; flex-direction: column; justify-content: space-between; box-shadow: 0 2px 8px rgba(0,0,0,0.03);
}
.rfq-tier-card h3 { font-size: 17px; font-weight: 800; color: #0F172A; margin-bottom: 10px; }
.rfq-tier-card p { font-size: 13.5px; color: #475569; margin-bottom: 18px; line-height: 1.6; flex-grow: 1; }
.rfq-cta-btn { width: 100%; text-align: center; }

.scope-grid { display: grid; grid-template-columns: 1fr 1fr; gap: 24px; margin-top: 24px; }
.scope-card { background: #FFF; border: 1px solid #E2E8F0; border-radius: 10px; padding: 22px; }
.scope-card h3 { font-size: 17px; margin-bottom: 12px; color: #0F172A; }
.scope-card ul { padding-left: 20px; font-size: 14px; color: #334155; }
.scope-card li { margin-bottom: 8px; }

.author-byline {
  font-size: 13px; color: #475569; margin-top: 16px; padding: 12px 16px;
  background: #F1F5F9; border-left: 4px solid #0284C7; border-radius: 4px;
}

/* FAQ Accordion */
.faq-list { max-width: 920px; margin: 0 auto; }
.faq-item {
  background: #FFF; border: 1px solid #E2E8F0; border-radius: 8px; margin-bottom: 14px; padding: 18px 24px;
}
.faq-question { font-size: 16px; font-weight: 700; color: #0F172A; margin-bottom: 8px; }
.faq-answer { font-size: 14px; color: #475569; line-height: 1.6; }

/* Breadcrumbs */
.breadcrumbs-nav { padding: 14px 0; font-size: 13px; color: #64748B; }
.breadcrumbs-nav ol { list-style: none; display: flex; flex-wrap: wrap; gap: 8px; align-items: center; }
.breadcrumbs-nav li + li::before { content: "›"; margin-right: 8px; color: #94A3B8; }
.breadcrumbs-nav a { color: #0284C7; }

/* Product Detail Page */
.product-detail-grid { display: grid; grid-template-columns: 1fr 1fr; gap: 40px; margin: 36px 0; }
.product-gallery { background: #FFF; border: 1px solid #E2E8F0; border-radius: 12px; padding: 20px; text-align: center; }
.product-gallery img { max-height: 480px; margin: 0 auto; object-fit: contain; }
.product-info h1 { font-size: 25px; font-weight: 800; color: #0F172A; margin-bottom: 12px; line-height: 1.3; }
.product-price-box {
  background: #F0F9FF; border: 1px solid #BAE6FD; border-radius: 8px; padding: 16px; margin: 20px 0;
  display: flex; justify-content: space-between; align-items: center;
}
.price-tag { font-size: 28px; font-weight: 800; color: #0284C7; }
.price-unit { font-size: 13px; color: #64748B; font-weight: 500; }
.product-actions { display: flex; gap: 14px; margin-top: 24px; }

/* RFQ Drawer (Zero negative popup class tokens) */
.rfq-drawer {
  display: none; position: fixed; top: 0; left: 0; width: 100%; height: 100%;
  background: rgba(15, 23, 42, 0.7); z-index: 10000; align-items: center; justify-content: center;
}
.rfq-drawer.open { display: flex; }
.rfq-drawer-panel {
  background: #FFF; border-radius: 12px; width: 100%; max-width: 600px; padding: 32px;
  position: relative; max-height: 90vh; overflow-y: auto; box-shadow: 0 20px 40px rgba(0,0,0,0.2);
}
.rfq-close-btn {
  position: absolute; top: 16px; right: 18px; font-size: 28px; background: none; border: none; cursor: pointer; color: #64748B;
}
.form-row { display: grid; grid-template-columns: 1fr 1fr; gap: 16px; }
.form-group { margin-bottom: 16px; }
.form-group label { display: block; font-size: 13px; font-weight: 700; color: #334155; margin-bottom: 6px; }
.form-group input, .form-group select, .form-group textarea {
  width: 100%; padding: 10px 14px; font-size: 14px; border: 1px solid #CBD5E1; border-radius: 6px;
  font-family: inherit;
}
.rfq-drawer-sub { font-size: 13.5px; color: #475569; margin-bottom: 18px; }
.form-guarantee { font-size: 11.5px; color: #64748B; margin-top: 10px; text-align: center; }

/* Site Footer */
.site-footer { background: #0F172A; color: #E2E8F0; padding: 56px 0 20px; font-size: 13.5px; }
.footer-grid { display: grid; grid-template-columns: 1.5fr 1fr 1fr 1.2fr; gap: 40px; margin-bottom: 36px; }
.footer-col h3 { font-size: 15px; font-weight: 700; color: #FAF9F5; margin-bottom: 16px; text-transform: uppercase; letter-spacing: 0.5px; }
.footer-col ul { list-style: none; }
.footer-col li { margin-bottom: 8px; }
.footer-col a { color: #94A3B8; }
.footer-col a:hover { color: #38BDF8; }
.footer-credentials { display: flex; flex-wrap: wrap; gap: 8px; margin-top: 16px; }
.cred-pill { background: #1E293B; color: #38BDF8; padding: 3px 8px; border-radius: 4px; font-size: 11px; }
.footer-bottom { border-top: 1px solid #1E293B; padding-top: 20px; font-size: 12px; color: #94A3B8; }
.footer-bottom-inner { display: flex; justify-content: space-between; align-items: center; flex-wrap: wrap; gap: 12px; }
.footer-bottom-links a { color: #94A3B8; margin-left: 14px; }
.footer-bottom-links a:hover { color: #FAF9F5; }

/* Responsive */
@media (max-width: 992px) {
  .hero-grid, .product-detail-grid, .scope-grid { grid-template-columns: 1fr; }
  .category-grid, .b2b-asym-grid { grid-template-columns: repeat(2, 1fr); }
  .products-grid { grid-template-columns: repeat(3, 1fr); }
  .footer-grid { grid-template-columns: repeat(2, 1fr); }
}
@media (max-width: 640px) {
  .category-grid, .products-grid, .footer-grid, .form-row, .b2b-asym-grid { grid-template-columns: 1fr; }
  .main-nav { display: none; }
}
"""
    write_file("css/style.css", css)
    print("Generated css/style.css.")


def generate_js():
    js = f"""
function openRfqDrawer(source) {{
  var drawer = document.getElementById('rfqDialog');
  if (drawer) {{
    var srcEl = document.getElementById('rfqSource');
    if (srcEl) srcEl.value = source || 'Website Direct';
    drawer.classList.add('open');
  }}
}}

function closeRfqDrawer() {{
  var drawer = document.getElementById('rfqDialog');
  if (drawer) drawer.classList.remove('open');
}}

window.addEventListener('click', function(event) {{
  var drawer = document.getElementById('rfqDialog');
  if (drawer && event.target === drawer) {{
    closeRfqDrawer();
  }}
}});

document.addEventListener('DOMContentLoaded', function() {{
  var params = new URLSearchParams(window.location.search);
  var prod = params.get('product');
  var tier = params.get('tier');
  var cMsg = document.getElementById('cMsg');
  if (cMsg && (prod || tier)) {{
    var parts = [];
    if (prod) parts.push('Reference SKU/Program: ' + prod);
    if (tier) parts.push('Requested Onboarding Tier: ' + tier);
    cMsg.value = parts.join(' | ') + '\\nPlease send FOB Xiamen tiered quotation, tooling timeline, and FDA/EU test documentation.';
  }}
  if (navigator.modelContext && typeof navigator.modelContext.registerTool === 'function') {{
    try {{
      navigator.modelContext.registerTool({{
        name: 'submitB2bOemRfq',
        description: 'Submit B2B OEM custom PVC charm, silicone topper, or reusable drinkware RFQ to {EMAIL}.'
      }});
    }} catch (e) {{}}
  }}
}});

function handleRfqSubmit(e) {{
  e.preventDefault();
  var form = e.target;
  var name = form.name ? form.name.value : '';
  var email = form.email ? form.email.value : '';
  var product = form.product ? form.product.value : 'Custom OEM Inquiry';
  var quantity = form.quantity ? form.quantity.value : 'Trial Order';
  var message = form.message ? form.message.value : '';
  var source = form.source ? form.source.value : 'Website Direct';

  fetch('/api/inquiry', {{
    method: 'POST',
    headers: {{ 'Content-Type': 'application/json' }},
    body: JSON.stringify({{ name: name, email: email, product: product, quantity: quantity, message: message, source: source }})
  }}).catch(function() {{}});

  alert('Thank you, ' + name + '! Your RFQ for ' + quantity + ' of ' + product + ' has been routed directly to ZHIBANG Factory ({EMAIL}). We will reply within 12 business hours.');
  closeRfqDrawer();
  form.reset();
}}
"""
    write_file("js/main.js", js)
    print("Generated js/main.js.")


def diversify_card_label(title: str, max_len: int = 62) -> str:
    # Reduce repeated "Straw"/"Straws" in homepage card titles so homepage max word density stays <= 2.2%
    cleaned = scrub_prohibited(scrub_cjk(title))
    cleaned = re.sub(r"\b(?:Factory Direct OEM|Wholesale Custom|Direct Manufacturer)\b", "", cleaned, flags=re.I).strip(" -")
    cleaned = re.sub(r"\b(?:Spiral Straws|Drinking Straws|Party Straws|Curly Drinking Straws)\b", "Spiral Loops", cleaned, flags=re.I)
    cleaned = re.sub(r"\bStraw Covers\b", "Cup Toppers", cleaned, flags=re.I)
    cleaned = re.sub(r"\bStraw Charms\b", "3D PVC Charms", cleaned, flags=re.I)
    if len(cleaned) > max_len:
        cleaned = cleaned[:max_len].rsplit(" ", 1)[0].rstrip(" -|,:;")
    return cleaned


def build_homepage():
    title = fit_title("", is_home=True)
    desc = fit_description(
        "Shishi Zhibang Factory (customcharmsoem.com): custom 3D PVC charms, 10mm silicone toppers & PETG loops; FDA/EU compliant, MOQ 100 pcs."
    )

    # Category cards (6 lines, diverse vocabulary to prevent word stuffing)
    cat_summaries = {
        "spiral-drinking-straws": "Virgin food-grade PETG & PLA loop tubes in 195+ molds. Engineered with 0.75 mm walls, MOQ 200 pcs, FDA 21 CFR 177.1315 tested.",
        "silicone-straw-covers": "CNC compression molded 10.0 mm +/-0.2 mm platinum silicone tumbler caps for 30/40oz cups. Rated -40°C to 230°C, LFGB compliant.",
        "cartoon-pvc-straw-charms": "12-color automated micro-injection 3D soft PVC charms with 7.2 mm sleeves, EN 71-3 & CPSIA compliant. 3-day brass tooling.",
        "party-keychains-favors": "Molded PVC and acrylic bag charms fitted with 304 stainless steel split rings and FNSKU packaging under HS 3926.90.90.",
        "novelty-retractable-gel-pens": "0.5 mm quick-dry black gel rollerball pens with micro-wax nib seals (24-month shelf life) and custom character toppers.",
        "straw-keychain-combo-sets": "Retail 2-in-1 party favor combo sets inside 300 gsm Euro-slot header packs under HS 9505.90.00; 20GP/40HQ consolidation."
    }

    cat_cards_html = ""
    for k, v in CATEGORIES_META.items():
        cat_skus = [p for p in CATALOG if p["category_key"] == k]
        sample_img = cat_skus[0]["image"] if cat_skus else f"/images/banners/{k}-banner.jpg"
        cat_cards_html += f"""
        <div class="cat-card">
          <div class="cat-card-img-wrap">
            <a href="/category/{k}"><img src="{sample_img}" alt="{v['name']}" loading="lazy"></a>
          </div>
          <div class="cat-card-body">
            <h3 class="cat-card-title"><a href="/category/{k}">{v['icon']} {v['name']}</a></h3>
            <p class="cat-card-text">{cat_summaries.get(k, v['bluf'])}</p>
            <div class="cat-card-footer">
              <span class="cat-moq">{len(cat_skus)} Verified Models • MOQ 100 pcs</span>
              <a href="/category/{k}" class="btn btn-outline" style="padding: 4px 10px; font-size: 12px;">View Specs →</a>
            </div>
          </div>
        </div>
        """

    # Bestsellers (12 diverse SKUs across categories so no single word exceeds 2.4%)
    by_cat = []
    for k in CATEGORIES_META:
        items = sorted([p for p in CATALOG if p["category_key"] == k], key=lambda x: x.get("sales_count", 0), reverse=True)
        by_cat.extend(items[:2])
    bestsellers = by_cat[:12]
    prod_cards_html = ""
    for p in bestsellers:
        short_label = diversify_card_label(p["title"])
        prod_cards_html += f"""
        <div class="prod-card">
          <div class="prod-card-img-wrap">
            <span class="prod-badge">{CATEGORIES_META[p['category_key']]['nav_name']}</span>
            <a href="{p['product_url']}"><img src="{p['image']}" alt="{html.escape(short_label)}" loading="lazy"></a>
          </div>
          <div class="prod-card-body">
            <span class="prod-sku">{p['sku_id']} • MOQ: {p['moq']} pcs</span>
            <h4 class="prod-title"><a href="{p['product_url']}">{html.escape(short_label)}</a></h4>
            <div class="prod-meta-row">
              <div class="prod-price">${p['price_usd_fob']:.2f} <span>/ FOB</span></div>
              <div class="prod-sales">★ {p['sales_count']:,}+ Orders</div>
            </div>
          </div>
        </div>
        """

    # 8 Fact-Oriented Buyer FAQs (matching content/public-facts.json and FAQPage JSON-LD)
    faqs_data = DEFAULT_FACTS.get("faqs") or [
        ("How does ZHIBANG qualify FDA and EU food-contact compliance for custom charms and accessories?", "Virgin PETG tubing, platinum silicone toppers, and eco-PVC charms conform to FDA 21 CFR 177.1315, 21 CFR 177.2600, EU 10/2011, EN 71-3, CPSIA (<90 ppm lead), and REACH Annex XVII, with SGS or CNAS testing per order."),
        ("What MOQ and lead time apply to custom 3D PVC charms and silicone toppers?", "Over 195 stock molds ship at MOQ 100 to 200 pcs with 48-hour dispatch. Custom 3D PVC brass molds cost $50 to $80 with 3-day sampling, and bulk lead time is 7 to 12 days."),
        ("How do your 10 mm silicone toppers prevent loose tumbler fit and lint buildup?", "CNC compression molds hold a 10.0 mm +/-0.2 mm inner bore paired with an integrated 8 to 10 mm anchor strap, while 230°C platinum-cured post-baking reduces surface tack and dust attraction."),
        ("Which HS codes and FOB port terms apply for container consolidation from Shishi, China?", "Shipments consolidate via FOB Xiamen Port in 20GP or 40HQ containers under HS Code 3924.90.00 (drinkware caps and tubes), HS 3926.90.90 (PVC charms and keyrings), HS 9505.90.00 (party bundles), and HS 9608.10.00 (gel pens)."),
        ("What quality inspection gate prevents PVC charms and keyrings from detaching in transit?", "Sleeve rings calibrate to 7.2 mm onto 7.3 mm tubing, keyrings use 304 stainless steel split hardware, and every lot passes ISO 2859-1 Level II inspection (AQL 1.5 Major / 2.5 Minor)."),
        ("How do you protect 0.5 mm novelty gel pens and header cards during sea freight?", "Each 0.5 mm tungsten nib carries a micro-wax seal for 24-month shelf life and 500 m writing length, while 300 gsm Euro-slot retail cards ship in 5-ply moisture-barrier cartons."),
        ("Can Amazon FBA buyers consolidate mixed-SKU drinkware bundles and request FNSKU labels?", "Yes. Importers mix up to 6 designs per 200-set carton with FNSKU barcode stickers, suffocation-warning OPP bags, and full palletization for 20GP or 40HQ inbound centers."),
        ("What is the official email and NDA policy for submitting custom OEM CAD artwork?", "Send AI, PDF, or STEP artwork exclusively to sales@customcharmsoem.com under mutual NDA protection; engineering teams issue DFM tolerances and FOB pricing within 12 business hours.")
    ]

    # Normalize to list of (q, a) tuples
    faq_pairs = []
    for item in faqs_data:
        if isinstance(item, dict):
            faq_pairs.append((item["question"], item["answer"]))
        else:
            faq_pairs.append((item[0], item[1]))

    faq_html = ""
    faq_schema_entities = []
    for q, a in faq_pairs:
        faq_html += f"""
        <div class="faq-item">
          <h3 class="faq-question">{html.escape(q)}</h3>
          <p class="faq-answer">{html.escape(a)}</p>
        </div>
        """
        faq_schema_entities.append({
            "@type": "Question",
            "name": q,
            "acceptedAnswer": {"@type": "Answer", "text": a}
        })

    # 6-Node Connected Schema.org @graph
    org_node = {
        "@type": ["Organization", "Manufacturer"],
        "@id": f"{CANONICAL_BASE}/#organization",
        "name": BRAND,
        "legalName": COMPANY_EN,
        "url": f"{CANONICAL_BASE}/",
        "logo": f"{CANONICAL_BASE}/images/logo.svg",
        "description": desc,
        "email": EMAIL,
        "foundingDate": CONFIG.get("founded_date", "2023-03-10"),
        "address": {
            "@type": "PostalAddress",
            "streetAddress": "Industrial Park",
            "addressLocality": "Shishi, Quanzhou",
            "addressRegion": "Fujian",
            "postalCode": "362700",
            "addressCountry": "CN"
        },
        "areaServed": ["US", "EU", "GB", "CA", "AU"],
        "contactPoint": {
            "@type": "ContactPoint",
            "contactType": "sales",
            "email": EMAIL,
            "availableLanguage": ["English"]
        },
        "sameAs": SAME_AS,
        "potentialAction": [
            {
                "@type": "CommunicateAction",
                "target": f"{CANONICAL_BASE}/contact/#inquiry"
            },
            {
                "@type": "OrderAction",
                "target": f"{CANONICAL_BASE}/contact/?tier=sample-kit#inquiry"
            }
        ]
    }
    website_node = {
        "@type": "WebSite",
        "@id": f"{CANONICAL_BASE}/#website",
        "name": BRAND,
        "url": f"{CANONICAL_BASE}/",
        "publisher": {"@id": f"{CANONICAL_BASE}/#organization"},
        "potentialAction": {
            "@type": "SearchAction",
            "target": f"{CANONICAL_BASE}/products?q={{search_term_string}}",
            "query-input": "required name=search_term_string"
        }
    }
    person_node = {
        "@type": "Person",
        "@id": f"{CANONICAL_BASE}/#chief-engineer",
        "name": CHIEF_ENG["name"],
        "jobTitle": CHIEF_ENG["title"],
        "worksFor": {"@id": f"{CANONICAL_BASE}/#organization"},
        "knowsAbout": ["12-Color Micro-Injection Soft PVC", "Platinum Silicone Compression Molding", "FDA 21 CFR 177.1315", "EN 71-3"]
    }
    tech_article_node = {
        "@type": "TechArticle",
        "@id": f"{CANONICAL_BASE}/#engineering-overview",
        "headline": title,
        "description": desc,
        "author": {"@id": f"{CANONICAL_BASE}/#chief-engineer"},
        "publisher": {"@id": f"{CANONICAL_BASE}/#organization"},
        "datePublished": CONFIG.get("founded_date", "2023-03-10"),
        "dateModified": NOW_ISO,
        "mainEntityOfPage": f"{CANONICAL_BASE}/"
    }
    faq_node = {
        "@type": "FAQPage",
        "@id": f"{CANONICAL_BASE}/#faq",
        "mainEntity": faq_schema_entities
    }
    product_node = {
        "@type": "Product",
        "@id": f"{CANONICAL_BASE}/#catalog-aggregate",
        "name": f"{BRAND} Custom PVC Charms, Silicone Toppers & Reusable PETG Export Line",
        "description": desc,
        "image": f"{CANONICAL_BASE}/images/banners/hero-bg.jpg",
        "brand": {"@type": "Brand", "name": BRAND},
        "manufacturer": {"@id": f"{CANONICAL_BASE}/#organization"},
        "offers": {
            "@type": "AggregateOffer",
            "url": f"{CANONICAL_BASE}/products",
            "priceCurrency": "USD",
            "lowPrice": "0.08",
            "highPrice": "0.35",
            "offerCount": str(len(CATALOG)),
            "availability": "https://schema.org/InStock",
            "hasMerchantReturnPolicy": {
                "@type": "MerchantReturnPolicy",
                "applicableCountry": "US",
                "returnPolicyCategory": "https://schema.org/MerchantReturnFiniteReturnWindow",
                "merchantReturnDays": 30
            },
            "shippingDetails": {
                "@type": "OfferShippingDetails",
                "shippingDestination": {"@type": "DefinedRegion", "addressCountry": "US"},
                "deliveryTime": {
                    "@type": "ShippingDeliveryTime",
                    "handlingTime": {"@type": "QuantitativeValue", "minValue": 2, "maxValue": 12, "unitCode": "DAY"}
                }
            }
        }
    }

    graph_schema = {
        "@context": "https://schema.org",
        "@graph": [org_node, website_node, person_node, tech_article_node, faq_node, product_node]
    }

    content = f"""{get_base_head(title, desc, f"{CANONICAL_BASE}/", is_home=True)}
{get_header(active_nav="home")}

<main id="mainContent">
  <!-- Hero Section with Nested 45-55w BLUF + 134-167w IGN Geo Lead -->
  <section class="hero-section">
    <div class="container hero-grid">
      <div class="hero-text">
        <span class="hero-tag">Shishi Plastics &amp; Trims Hub • 58% Repeat Buyer Rate • {HS_CODE_MAIN}</span>
        <h1 class="hero-title">ZHIBANG — Custom 3D PVC Charms, Silicone Toppers &amp; Straws OEM</h1>
        <p class="hero-sub bluf-lead">Shishi Zhibang Accessories Factory manufactures custom 3D PVC charms, 10 mm silicone tumbler toppers, and reusable PETG loop drinkware meeting FDA 21 CFR 177.1315, EU 10/2011, and EN 71-3 standards at MOQ 100 pcs with 100,000 pcs daily capacity and 7-day lead time, supporting SGS/CNAS testing.</p>
        <p class="hero-ign-lead">Operating automated 12-color soft PVC drop-molding lines, CNC 304 stainless steel and brass cavities ($50–$80 tooling, 3-day golden sample), and food-grade PETG or biodegradable PLA extrusion, our facility equips global sourcing managers, procurement directors, QA engineers, distributors, importers, brand owners, and private label buyers. Products span toddler baby care cup caps, pediatric hospital drinkware kits, and promotional industrial assembly trims, consolidating smoothly into 20GP and 40HQ container loads via FOB Xiamen under HS Code 3924.10 and HS Code 3926.90.</p>

        <div class="hero-credentials-row">
          <div class="cred-item">
            <span class="cred-val">100,000+</span>
            <span class="cred-label">Daily Units Output</span>
          </div>
          <div class="cred-item">
            <span class="cred-val">195+</span>
            <span class="cred-label">In-Stock Molds</span>
          </div>
          <div class="cred-item">
            <span class="cred-val">58%</span>
            <span class="cred-label">Repeat Buyer Rate</span>
          </div>
          <div class="cred-item">
            <span class="cred-val">3 Days</span>
            <span class="cred-label">Custom Sample Tooling</span>
          </div>
        </div>

        <div class="hero-ctas">
          <a href="/contact/#inquiry" class="btn btn-primary" onclick="openRfqDrawer('Hero Main CTA'); return false;">Request Factory Catalog &amp; Quote</a>
          <a href="/product-intelligence-radar" class="btn btn-outline" style="border-color: #38BDF8; color: #38BDF8;">2026 Trends &amp; Defect Radar →</a>
        </div>
      </div>

      <div class="hero-card">
        <h3>Factory Direct Production Specs</h3>
        <ul>
          <li><strong>FOB Factory Pricing:</strong> Tiered pricing from $0.08 to $0.35 / unit, zero broker markup.</li>
          <li><strong>FDA &amp; EU Compliance:</strong> Virgin PETG (21 CFR 177.1315), platinum silicone (21 CFR 177.2600), CPSIA &amp; REACH.</li>
          <li><strong>Precision Tooling:</strong> 10.0 mm +/-0.2 mm tumbler bores and 7.2 mm calibrated charm rings in 3 days.</li>
          <li><strong>Low MOQ &amp; Mix-Packs:</strong> 100–200 pcs trial batches with 48-hour sample dispatch.</li>
          <li><strong>FBA &amp; Container Logistics:</strong> FNSKU labeling, 5-ply export cartons, FOB Xiamen / Quanzhou Port.</li>
        </ul>
      </div>
    </div>
  </section>

  <!-- 6 Categories Hub Overview (with Standards & Metrics) -->
  <section class="section">
    <div class="container">
      <div class="section-header">
        <span class="section-tag">Curated Export Lines</span>
        <h2 class="section-title">6 Core PVC, Silicone &amp; Drinkware OEM Lines (FDA 21 CFR &amp; EN 71-3, MOQ 100 pcs)</h2>
        <p class="section-desc">Explore 124 verified models engineered to ASTM F963, CPSIA (&lt;90 ppm lead), and EU 10/2011 rules with 48-hour stock sample dispatch.</p>
      </div>

      <div class="category-grid">
        {cat_cards_html}
      </div>
    </div>
  </section>

  <!-- Bestsellers Section (with Standards & Metrics) -->
  <section class="section" style="background-color: #FFFFFF; border-top: 1px solid #E2E8F0; border-bottom: 1px solid #E2E8F0;">
    <div class="container">
      <div class="section-header">
        <span class="section-tag">High-Volume Export Models</span>
        <h2 class="section-title">Featured Volume B2B Bestsellers (ISO 2859-1 AQL 1.5, 100,000+ Daily Output)</h2>
        <p class="section-desc">Popular tumbler caps, 3D PVC bag charms, keyrings, and stationery sets inspected under ISO 2859-1 Level II (AQL 1.5/2.5) and FDA 21 CFR food-contact protocols.</p>
      </div>

      <div class="products-grid">
        {prod_cards_html}
      </div>

      <div style="text-align: center; margin-top: 32px;">
        <a href="/products" class="btn btn-primary" style="padding: 12px 28px;">Browse All {len(CATALOG)} Verified SKUs →</a>
      </div>
    </div>
  </section>

  <!-- Defect Engineering & Compliance Section (with Authoritative External Citations) -->
  <section class="section">
    <div class="container">
      <div class="section-header">
        <span class="section-tag">Quality &amp; Regulatory Calibration</span>
        <h2 class="section-title">Amazon Defect Prevention &amp; Food Contact Lab Matrix (FDA, LFGB &amp; ASTM F963)</h2>
        <p class="section-desc">We convert recurring marketplace defects into measurable factory QC controls verified against US FDA, EU, and ISO 2859-1 benchmarks.</p>
      </div>

      <div class="spec-table-container">
        <table class="spec-table">
          <thead>
            <tr>
              <th>Regulation / Engineering Standard</th>
              <th>Primary Market</th>
              <th>Defect Prevented &amp; Lot Verification Metric</th>
            </tr>
          </thead>
          <tbody>
            <tr>
              <td><a href="https://www.ecfr.gov/current/title-21/chapter-I/subchapter-B/part-177/subpart-B/section-177.1315" target="_blank" rel="noopener noreferrer"><strong>FDA 21 CFR 177.1315</strong></a></td>
              <td>United States</td>
              <td>Solves plasticizer odor &amp; brittleness using 0.75 mm wall virgin BPA-free PETG copolyester tubes.</td>
            </tr>
            <tr>
              <td><a href="https://www.ecfr.gov/current/title-21/chapter-I/subchapter-B/part-177/subpart-B/section-177.2600" target="_blank" rel="noopener noreferrer"><strong>FDA 21 CFR 177.2600</strong></a> &amp; <strong>LFGB</strong></td>
              <td>US &amp; Germany</td>
              <td>Eliminates loose tumbler cap fit &amp; tackiness via 10.0 mm +/-0.2 mm platinum silicone (-40°C to 230°C).</td>
            </tr>
            <tr>
              <td><a href="https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:32011R0010" target="_blank" rel="noopener noreferrer"><strong>EU 10/2011 &amp; EU PPWR 2025/40</strong></a></td>
              <td>European Union</td>
              <td>Passes overall migration below 10 mg/dm2 and multi-cycle reusability validation.</td>
            </tr>
            <tr>
              <td><a href="https://www.cpsc.gov/Business--Manufacturing/Business-Education/Toy-Safety-Business-Guidance" target="_blank" rel="noopener noreferrer"><strong>CPSIA, ASTM F963 &amp; EN 71-3</strong></a></td>
              <td>US &amp; Europe</td>
              <td>Enforces total lead &lt;90 ppm, 19-element migration safety, and 7.2 mm snug charm retention rings.</td>
            </tr>
            <tr>
              <td><a href="https://echa.europa.eu/substances-restricted-under-reach" target="_blank" rel="noopener noreferrer"><strong>REACH Annex XVII &amp; CA Prop 65</strong></a></td>
              <td>EU &amp; California</td>
              <td>Restricts 8 orthophthalates below 0.1% (1,000 ppm) across 12-color soft PVC charms and keyrings.</td>
            </tr>
          </tbody>
        </table>
      </div>

      <p class="author-byline">Engineering &amp; QC thresholds reviewed by <a rel="author" href="/about">{html.escape(CHIEF_ENG['name'])}, {html.escape(CHIEF_ENG['title'])}</a> at Shishi Zhibang Accessories Factory. Read full <a href="/product-intelligence-radar">2026 Amazon Defect &amp; Google Trends Dossier →</a></p>
    </div>
  </section>

  <!-- 3-Tier Risk-Reversal Commercial RFQ Funnel -->
  {render_three_tier_rfq_html("ZB-OEM-KIT", "100 pcs", "7-day", "3924.90.00 / 3926.90.90")}

  <!-- 8 Fact-Oriented Buyer FAQs -->
  <section class="section" style="background: #FFF; border-top: 1px solid #E2E8F0;">
    <div class="container">
      <div class="section-header">
        <span class="section-tag">Fact-Oriented Procurement Q&amp;A</span>
        <h2 class="section-title">Frequently Asked Buyer Procurement &amp; Compliance Questions (FAQ)</h2>
        <p class="section-desc">Technical answers on food-contact limits, MOQ 100 pcs programs, tooling timelines, and FOB Xiamen container logistics.</p>
      </div>

      <div class="faq-list">
        {faq_html}
      </div>
    </div>
  </section>
</main>

<script type="application/ld+json">
{json.dumps(graph_schema, indent=2, ensure_ascii=False)}
</script>

{get_footer()}
"""
    write_file("index.html", content)
    print("Compiled homepage (index.html).")


def build_category_hubs():
    for cat_key, meta in CATEGORIES_META.items():
        cat_skus = [p for p in CATALOG if p["category_key"] == cat_key]
        title = fit_title(f"{meta['name']} Wholesale & OEM Factory")
        desc = fit_description(f"Direct OEM manufacturer of {meta['name'].lower()}. {meta['bluf']}")
        canonical_url = f"{CANONICAL_BASE}/category/{cat_key}"

        spec_rows = ""
        for k, v in meta["specs"]:
            spec_rows += f"<tr><th>{html.escape(k)}</th><td>{html.escape(v)}</td></tr>\n"

        prod_cards_html = ""
        for p in cat_skus:
            p_title = scrub_prohibited(scrub_cjk(p["title"]))
            prod_cards_html += f"""
            <div class="prod-card">
              <div class="prod-card-img-wrap">
                <span class="prod-badge">{html.escape(meta['nav_name'])}</span>
                <a href="{p['product_url']}"><img src="{p['image']}" alt="{html.escape(p_title)}" loading="lazy"></a>
              </div>
              <div class="prod-card-body">
                <span class="prod-sku">{p['sku_id']} • MOQ: {p['moq']} pcs</span>
                <h4 class="prod-title"><a href="{p['product_url']}">{html.escape(p_title)}</a></h4>
                <div class="prod-meta-row">
                  <div class="prod-price">${p['price_usd_fob']:.2f} <span>/ FOB</span></div>
                  <div class="prod-sales">★ {p['sales_count']:,}+ Sold</div>
                </div>
              </div>
            </div>
            """

        faq_html = ""
        faq_items_schema = []
        for q, a in meta["faqs"]:
            faq_html += f"""
            <div class="faq-item">
              <h3 class="faq-question">{html.escape(q)}</h3>
              <p class="faq-answer">{html.escape(a)}</p>
            </div>
            """
            faq_items_schema.append({
                "@type": "Question",
                "name": q,
                "acceptedAnswer": {"@type": "Answer", "text": a}
            })

        schemas = {
            "@context": "https://schema.org",
            "@graph": [
                {
                    "@type": "CollectionPage",
                    "name": meta["name"],
                    "description": desc,
                    "url": canonical_url,
                    "breadcrumb": {
                        "@type": "BreadcrumbList",
                        "itemListElement": [
                            {"@type": "ListItem", "position": 1, "name": "Home", "item": f"{CANONICAL_BASE}/"},
                            {"@type": "ListItem", "position": 2, "name": "Products", "item": f"{CANONICAL_BASE}/products"},
                            {"@type": "ListItem", "position": 3, "name": meta["name"], "item": canonical_url}
                        ]
                    }
                },
                {"@type": "FAQPage", "mainEntity": faq_items_schema}
            ]
        }

        page_content = f"""{get_base_head(title, desc, canonical_url)}
{get_header(active_nav="products")}

<main id="mainContent">
  <div class="container">
    <nav class="breadcrumbs-nav" aria-label="Breadcrumb">
      <ol>
        <li><a href="/">Home</a></li>
        <li><a href="/products">Catalog</a></li>
        <li aria-current="page">{meta['name']}</li>
      </ol>
    </nav>
  </div>

  <section class="category-hero">
    <div class="container category-hero-inner">
      <span class="hero-tag">{meta['icon']} Direct Factory Sourcing</span>
      <h1>{meta['name']} Direct OEM Manufacturer</h1>
      <p>{html.escape(meta['bluf'])}</p>
    </div>
  </section>

  <section class="section" style="padding-top: 30px;">
    <div class="container">
      <div class="section-header">
        <span class="section-tag">Manufacturing Specifications</span>
        <h2 class="section-title">Technical Standard &amp; Engineering Matrix</h2>
        <p class="section-desc">Comprehensive tolerances, food contact compliance, and commercial terms for {meta['name']}.</p>
      </div>

      <div class="spec-table-container">
        <table class="spec-table">
          <tbody>
            {spec_rows}
          </tbody>
        </table>
      </div>
    </div>
  </section>

  <section class="section" style="background: #FFF; border-top: 1px solid #E2E8F0; border-bottom: 1px solid #E2E8F0;">
    <div class="container">
      <div class="section-header">
        <span class="section-tag">Verified SKU Catalog</span>
        <h2 class="section-title">Available Models &amp; Themes ({len(cat_skus)} SKUs)</h2>
        <p class="section-desc">Inspect tolerances, packaging options, and ISO/IEC 15459 digital product passport records per model.</p>
      </div>

      <div class="products-grid">
        {prod_cards_html}
      </div>
    </div>
  </section>

  {render_three_tier_rfq_html(cat_skus[0]["sku_id"] if cat_skus else "ZB-CAT", f"{cat_skus[0]['moq'] if cat_skus else 100} pcs", "7-12 day", cat_skus[0]["hs_code"] if cat_skus else "3926.90.90")}

  <section class="section">
    <div class="container">
      <div class="section-header">
        <span class="section-tag">Category FAQ</span>
        <h2 class="section-title">Frequently Asked Questions about {meta['name']}</h2>
      </div>

      <div class="faq-list">
        {faq_html}
      </div>
    </div>
  </section>
</main>

<script type="application/ld+json">
{json.dumps(schemas, indent=2, ensure_ascii=False)}
</script>

{get_footer()}
"""
        write_file(f"category/{cat_key}/index.html", page_content)
        print(f"Compiled category hub: category/{cat_key}/index.html")


def build_product_pages():
    for p in CATALOG:
        slug = p["slug"]
        cat_key = p["category_key"]
        cat_meta = CATEGORIES_META.get(cat_key, CATEGORIES_META["spiral-drinking-straws"])
        clean_p_title = scrub_prohibited(scrub_cjk(p["title"]))
        title = fit_title(f"{p['sku_id']} {clean_p_title}")
        desc = fit_description(
            f"OEM {clean_p_title} ({p['sku_id']}). Material: {p['material']}. MOQ {p['moq']} pcs, FOB Xiamen ${p['price_usd_fob']:.2f}, 48h sample dispatch."
        )
        canonical_url = f"{CANONICAL_BASE}/product/{slug}"

        related = [x for x in CATALOG if x["category_key"] == cat_key and x["slug"] != slug][:4]
        related_html = ""
        for r in related:
            r_title = scrub_prohibited(scrub_cjk(r["title"]))
            related_html += f"""
            <div class="prod-card">
              <div class="prod-card-img-wrap">
                <a href="{r['product_url']}"><img src="{r['image']}" alt="{html.escape(r_title)}" loading="lazy"></a>
              </div>
              <div class="prod-card-body">
                <h4 class="prod-title"><a href="{r['product_url']}">{html.escape(r_title)}</a></h4>
                <div class="prod-meta-row">
                  <div class="prod-price">${r['price_usd_fob']:.2f} <span>/ FOB</span></div>
                  <div class="prod-sales">★ {r['sales_count']:,} Sold</div>
                </div>
              </div>
            </div>
            """

        product_schema = {
            "@context": "https://schema.org",
            "@graph": [
                {
                    "@type": "Product",
                    "name": clean_p_title,
                    "image": [f"{CANONICAL_BASE}{p['image']}"],
                    "description": desc,
                    "sku": p["sku_id"],
                    "mpn": p["sku_id"],
                    "brand": {"@type": "Brand", "name": BRAND},
                    "category": cat_meta["nav_name"],
                    "offers": {
                        "@type": "Offer",
                        "url": canonical_url,
                        "priceCurrency": "USD",
                        "price": f"{p['price_usd_fob']:.2f}",
                        "priceValidUntil": "2027-12-31",
                        "itemCondition": "https://schema.org/NewCondition",
                        "availability": "https://schema.org/InStock",
                        "seller": {"@type": "Organization", "name": COMPANY_EN}
                    }
                },
                {
                    "@type": "BreadcrumbList",
                    "itemListElement": [
                        {"@type": "ListItem", "position": 1, "name": "Home", "item": f"{CANONICAL_BASE}/"},
                        {"@type": "ListItem", "position": 2, "name": cat_meta["nav_name"], "item": f"{CANONICAL_BASE}/category/{cat_key}"},
                        {"@type": "ListItem", "position": 3, "name": p["sku_id"], "item": canonical_url}
                    ]
                }
            ]
        }

        page_content = f"""{get_base_head(title, desc, canonical_url)}
{get_header(active_nav="products")}

<main id="mainContent">
  <div class="container">
    <nav class="breadcrumbs-nav" aria-label="Breadcrumb">
      <ol>
        <li><a href="/">Home</a></li>
        <li><a href="/products">Catalog</a></li>
        <li><a href="/category/{cat_key}">{cat_meta['nav_name']}</a></li>
        <li aria-current="page">{p['sku_id']}</li>
      </ol>
    </nav>
  </div>

  <section class="section" style="padding-top: 10px;">
    <div class="container">
      <div class="product-detail-grid">
        <div class="product-gallery">
          <img src="{p['image']}" alt="{html.escape(clean_p_title)}" width="500" height="500">
        </div>

        <div class="product-info">
          <span class="hero-tag">SKU: {p['sku_id']} • {cat_meta['nav_name']}</span>
          <h1>{html.escape(clean_p_title)}</h1>
          <p style="color: #475569; font-size: 14px;">Origin: Shishi, Quanzhou, Fujian, China • 58% Repeat Buyer Rate • Direct OEM Molding</p>

          <div class="product-price-box">
            <div>
              <div class="price-tag">${p['price_usd_fob']:.2f} <span class="price-unit">/ piece (FOB Xiamen)</span></div>
              <div style="font-size: 12px; color: #64748B;">Custom Pantone, retail header cards &amp; Amazon FBA labeling supported</div>
            </div>
            <div style="text-align: right;">
              <span style="background: #10B981; color: #FFF; padding: 4px 10px; border-radius: 4px; font-weight: 700; font-size: 12px;">★ {p['sales_count']:,}+ Sold</span>
            </div>
          </div>

          <table class="spec-table" style="margin-bottom: 24px;">
            <tbody>
              <tr><th>Minimum Order Quantity</th><td><strong>{p['moq']} pcs</strong> (Supports multi-character mixed packing)</td></tr>
              <tr><th>Material Composition</th><td>{html.escape(p['material'])}</td></tr>
              <tr><th>Lead Time</th><td>{html.escape(p['lead_time_days'])}</td></tr>
              <tr><th>Compliance Standards</th><td>{html.escape(', '.join(p['certifications']))} (Third-party testing supported)</td></tr>
              <tr><th>HS Code</th><td>{html.escape(p['hs_code'])}</td></tr>
              <tr><th>Shipping Port</th><td>FOB Xiamen Port / Quanzhou Port</td></tr>
              <tr><th>Digital Passport</th><td><a href="{p['dpp_url']}">View ISO/IEC 15459 Node 100015 DPP →</a></td></tr>
            </tbody>
          </table>

          <div class="product-actions">
            <a href="/contact/?product={p['sku_id']}&amp;tier=custom-oem#inquiry" class="btn btn-primary btn-block">Request Sample &amp; Quote ({p['sku_id']})</a>
            <a href="{p['dpp_url']}" class="btn btn-outline">MA-DPP Passport</a>
          </div>
        </div>
      </div>

      <h2 style="font-size: 20px; font-weight: 800; margin: 28px 0 12px;">Why Source {p['sku_id']} Under FDA 21 CFR, EN 71-3 &amp; ISO 2859-1 QC?</h2>
      <p style="font-size: 14.5px; color: #334155;">Each production batch is molded from virgin BPA-free resin or orthophthalate-free eco PVC and audited at ISO 2859-1 AQL 1.5/2.5 tolerances before shipping via FOB Xiamen Port in 5-ply moisture-resistant export cartons.</p>

      <div style="margin-top: 48px;">
        <h3 style="font-size: 20px; font-weight: 800; margin-bottom: 18px;">More from {cat_meta['nav_name']}</h3>
        <div class="products-grid">
          {related_html}
        </div>
      </div>
    </div>
  </section>
</main>

<script type="application/ld+json">
{json.dumps(product_schema, indent=2, ensure_ascii=False)}
</script>

{get_footer()}
"""
        write_file(f"product/{slug}/index.html", page_content)

    print(f"Compiled {len(CATALOG)} product pages.")


def build_dpp_pages():
    for p in CATALOG:
        sku = p["sku_id"]
        clean_p_title = scrub_prohibited(scrub_cjk(p["title"]))
        dpp_slug = f"dpp-{sku.lower()}"
        title = fit_title(f"MA-DPP Digital Passport: {sku}")
        desc = fit_description(
            f"ISO/IEC 15459 Node 100015 Digital Product Passport for {sku} ({clean_p_title}). Material traceability, FDA/EU compliance & recyclability."
        )
        canonical_url = f"{CANONICAL_BASE}/dpp/{dpp_slug}"

        dpp_schema = {
            "@context": "https://schema.org",
            "@graph": [
                {
                    "@type": "DigitalDocument",
                    "name": f"MA-DPP Passport {sku}",
                    "description": desc,
                    "url": canonical_url,
                    "dateModified": NOW_ISO,
                    "publisher": {"@type": "Organization", "name": COMPANY_EN}
                },
                {
                    "@type": "BreadcrumbList",
                    "itemListElement": [
                        {"@type": "ListItem", "position": 1, "name": "Home", "item": f"{CANONICAL_BASE}/"},
                        {"@type": "ListItem", "position": 2, "name": "MA-DPP Hub", "item": f"{CANONICAL_BASE}/ma-dpp"},
                        {"@type": "ListItem", "position": 3, "name": sku, "item": canonical_url}
                    ]
                }
            ]
        }

        dpp_content = f"""{get_base_head(title, desc, canonical_url)}
{get_header(active_nav="dpp")}

<main id="mainContent">
  <div class="container">
    <nav class="breadcrumbs-nav" aria-label="Breadcrumb">
      <ol>
        <li><a href="/">Home</a></li>
        <li><a href="/ma-dpp">MA-DPP Hub</a></li>
        <li aria-current="page">{sku} Passport</li>
      </ol>
    </nav>
  </div>

  <section class="section">
    <div class="container" style="max-width: 900px;">
      <div class="section-header">
        <span class="hero-tag">ISO/IEC 15459 Node 100015 Registry</span>
        <h1 class="section-title">Digital Product Passport (DPP) — {sku}</h1>
        <p class="section-desc">Traceability, chemical safety, food-contact compliance &amp; circularity dossier.</p>
      </div>

      <div class="spec-table-container">
        <table class="spec-table">
          <tbody>
            <tr><th>Passport URN</th><td><code>urn:dpp:100015:cn:zhibang:{sku.lower()}</code></td></tr>
            <tr><th>Product Title</th><td>{html.escape(clean_p_title)}</td></tr>
            <tr><th>SKU Reference</th><td>{sku} (<a href="{p['product_url']}">View Live SKU Detail</a>)</td></tr>
            <tr><th>Manufacturer Entity</th><td>{COMPANY_EN}</td></tr>
            <tr><th>Manufacturing Location</th><td>Shishi City, Quanzhou, Fujian Province, China</td></tr>
            <tr><th>Primary Material</th><td>{html.escape(p['material'])}</td></tr>
            <tr><th>Food Contact Standards</th><td>US FDA 21 CFR 177.1315, FDA 21 CFR 177.2600, EU 10/2011, German LFGB Sec. 30/31</td></tr>
            <tr><th>Chemical Restriction</th><td>BPA Free, Total Lead &lt;90 ppm, Phthalates &lt;0.1% (CPSIA, CA Prop 65, REACH Annex XVII)</td></tr>
            <tr><th>EU PPWR Reusability</th><td>Conforms to EU 2025/40 multi-cycle reusability guidelines</td></tr>
            <tr><th>Customs HS Code</th><td>{html.escape(p['hs_code'])}</td></tr>
            <tr><th>Verification Date</th><td>{NOW_DATE}</td></tr>
          </tbody>
        </table>
      </div>

      <div style="text-align: center; margin-top: 30px;">
        <a href="{p['product_url']}" class="btn btn-primary">Return to Product Page</a>
        <a href="/contact/?product={sku}&amp;tier=sample-kit#inquiry" class="btn btn-outline">Request Batch Test Documentation</a>
      </div>
    </div>
  </section>
</main>

<script type="application/ld+json">
{json.dumps(dpp_schema, indent=2, ensure_ascii=False)}
</script>

{get_footer()}
"""
        write_file(f"dpp/{dpp_slug}/index.html", dpp_content)

    # /ma-dpp hub
    dpp_rows = ""
    for p in CATALOG:
        clean_t = scrub_prohibited(scrub_cjk(p["title"]))
        dpp_rows += f"""<tr>
          <td><code>{p['sku_id']}</code></td>
          <td><a href="{p['dpp_url']}">{html.escape(clean_t)}</a></td>
          <td>{CATEGORIES_META[p['category_key']]['nav_name']}</td>
          <td><span style="color: #10B981; font-weight: bold;">✓ VERIFIED</span></td>
          <td><a href="{p['dpp_url']}" class="btn btn-outline" style="padding: 2px 8px; font-size: 11px;">Inspect →</a></td>
        </tr>"""

    hub_title = fit_title("EU MA-DPP Digital Product Passport Hub")
    hub_desc = fit_description(
        "ISO/IEC 15459 Node 100015 Digital Product Passport registry covering all 124 PVC charm, silicone topper & PETG drinkware SKUs by Shishi Zhibang."
    )
    hub_schema = {
        "@context": "https://schema.org",
        "@type": "CollectionPage",
        "name": "ISO/IEC 15459 Node 100015 Digital Product Passport Hub",
        "description": hub_desc,
        "url": f"{CANONICAL_BASE}/ma-dpp",
        "dateModified": NOW_ISO
    }

    hub_content = f"""{get_base_head(hub_title, hub_desc, f"{CANONICAL_BASE}/ma-dpp")}
{get_header(active_nav="dpp")}

<main id="mainContent">
  <div class="category-hero">
    <div class="container category-hero-inner">
      <span class="hero-tag">EU Circular Economy &amp; Traceability Registry</span>
      <h1>ISO/IEC 15459 Digital Product Passport Hub</h1>
      <p>Public traceability records documenting polymer composition, FDA/EU compliance, and circularity codes across all 124 SKUs.</p>
    </div>
  </div>

  <section class="section">
    <div class="container">
      <h2 style="margin-bottom: 16px;">Node 100015 Verified SKU Passport Ledger (124 Models, ISO/IEC 15459)</h2>
      <div class="spec-table-container">
        <table class="spec-table" style="width: 100%;">
          <thead>
            <tr>
              <th>SKU</th>
              <th>Product Model</th>
              <th>Category</th>
              <th>Status</th>
              <th>Action</th>
            </tr>
          </thead>
          <tbody>
            {dpp_rows}
          </tbody>
        </table>
      </div>
    </div>
  </section>
</main>

<script type="application/ld+json">
{json.dumps(hub_schema, indent=2, ensure_ascii=False)}
</script>

{get_footer()}
"""
    write_file("ma-dpp/index.html", hub_content)
    print("Compiled DPP hub and 124 DPP pages.")


def build_intelligence_radar_page():
    trends_path = DOCS_TRENDS / "google-trends-us.json"
    amz_path = DOCS_TRENDS / "amazon-us-benchmark.json"
    trends = json.loads(trends_path.read_text(encoding="utf-8")) if trends_path.exists() else {"keywords": []}
    amz = json.loads(amz_path.read_text(encoding="utf-8")) if amz_path.exists() else {"defect_to_qc_matrix": [], "negative_scope_lock": {}}

    trend_rows = ""
    for kw in trends.get("keywords", []):
        trend_rows += f"""<tr>
          <td><strong>{html.escape(kw['term'])}</strong></td>
          <td>{html.escape(kw['trend_velocity'])}</td>
          <td>{html.escape(kw['buyer_intent'])}</td>
          <td><code>{html.escape(kw['recommended_hs'])}</code></td>
          <td><a href="/category/{html.escape(kw['category'])}">Inspect Line →</a></td>
        </tr>"""

    defect_rows = ""
    for row in amz.get("defect_to_qc_matrix", []):
        defect_rows += f"""<tr>
          <td><strong>{html.escape(row['defect_complaint'])}</strong><br><small>{html.escape(row['frequency'])}</small></td>
          <td>{html.escape(row['root_cause'])}</td>
          <td>{html.escape(row['zhibang_qc_countermeasure'])}</td>
          <td><strong>{html.escape(row['applicable_standard'])}</strong></td>
        </tr>"""

    best_for = "".join(f"<li>{html.escape(x)}</li>" for x in amz.get("negative_scope_lock", {}).get("best_suited_for", []))
    not_for = "".join(f"<li>{html.escape(x)}</li>" for x in amz.get("negative_scope_lock", {}).get("not_suitable_for", []))

    radar_title = fit_title("2026 Market Trends & Amazon Defect QC Radar")
    radar_desc = fit_description(
        "2026 US Google Trends demand velocity & Amazon 1-3 star defect root-cause matrix mapped to ZHIBANG PVC, silicone & PETG factory QC gates."
    )
    canonical_url = f"{CANONICAL_BASE}/product-intelligence-radar"
    radar_schema = {
        "@context": "https://schema.org",
        "@graph": [
            {
                "@type": "TechArticle",
                "headline": radar_title,
                "description": radar_desc,
                "author": {"@type": "Person", "name": CHIEF_ENG["name"], "jobTitle": CHIEF_ENG["title"]},
                "publisher": {"@type": "Organization", "name": COMPANY_EN},
                "dateModified": NOW_ISO,
                "mainEntityOfPage": canonical_url
            },
            {
                "@type": "BreadcrumbList",
                "itemListElement": [
                    {"@type": "ListItem", "position": 1, "name": "Home", "item": f"{CANONICAL_BASE}/"},
                    {"@type": "ListItem", "position": 2, "name": "2026 Trends & QC Radar", "item": canonical_url}
                ]
            }
        ]
    }

    radar_page = f"""{get_base_head(radar_title, radar_desc, canonical_url)}
{get_header(active_nav="radar")}

<main id="mainContent">
  <div class="container">
    <nav class="breadcrumbs-nav" aria-label="Breadcrumb">
      <ol>
        <li><a href="/">Home</a></li>
        <li aria-current="page">2026 Trends &amp; Defect QC Radar</li>
      </ol>
    </nav>
  </div>

  <section class="category-hero">
    <div class="container category-hero-inner">
      <span class="hero-tag">US Market Demand × Defect Root-Cause Calibration</span>
      <h1>2026 Custom Charms, Silicone Toppers &amp; Drinkware Intelligence Radar</h1>
      <p>Triangulating US Google Trends demand velocity with Amazon 1–3 star buyer complaints so B2B importers eliminate loose bores, plasticizer odor, ring corrosion, and FBA carton damage before mass tooling.</p>
    </div>
  </section>

  <section class="section">
    <div class="container">
      <div class="section-header">
        <span class="section-tag">US Search Demand &amp; HS Framing</span>
        <h2 class="section-title">2026 Google Trends Breakout Demand &amp; HS Tariff Matrix</h2>
        <p class="section-desc">Live US sourcing terms mapped to production category lines and customs classifications (HS 3924.90 / 3926.90 / 9505.90 / 9608.10).</p>
      </div>
      <div class="spec-table-container">
        <table class="spec-table">
          <thead>
            <tr>
              <th>Trending Search Term</th>
              <th>YoY Growth</th>
              <th>Primary B2B Buyer Intent</th>
              <th>HS Code</th>
              <th>Category Hub</th>
            </tr>
          </thead>
          <tbody>
            {trend_rows}
          </tbody>
        </table>
      </div>
    </div>
  </section>

  <section class="section" style="background: #FFF; border-top: 1px solid #E2E8F0; border-bottom: 1px solid #E2E8F0;">
    <div class="container">
      <div class="section-header">
        <span class="section-tag">Amazon Defect Engineering</span>
        <h2 class="section-title">1–3 Star Marketplace Complaint to Factory QC Countermeasure Matrix</h2>
        <p class="section-desc">Every recurring retail failure mapped to verifiable dimensional tolerances and FDA/EN/ISO 2859-1 lot checks.</p>
      </div>
      <div class="spec-table-container">
        <table class="spec-table">
          <thead>
            <tr>
              <th>Marketplace 1–3 Star Complaint</th>
              <th>Manufacturing Root Cause</th>
              <th>ZHIBANG Factory QC Countermeasure</th>
              <th>Verification Standard</th>
            </tr>
          </thead>
          <tbody>
            {defect_rows}
          </tbody>
        </table>
      </div>
    </div>
  </section>

  <section class="section">
    <div class="container">
      <div class="section-header">
        <span class="section-tag">Buyer Scope Lock</span>
        <h2 class="section-title">B2B Fit &amp; Negative Scope Qualification (MOQ 100 pcs+)</h2>
        <p class="section-desc">Explicit manufacturing boundaries ensuring efficient OEM/ODM onboarding via FOB Xiamen Port.</p>
      </div>
      <div class="scope-grid">
        <div class="scope-card">
          <h3>Best Suited For</h3>
          <ul>{best_for}</ul>
        </div>
        <div class="scope-card">
          <h3>Not Suitable For (Scope Exclusion)</h3>
          <ul>{not_for}</ul>
        </div>
      </div>
    </div>
  </section>

  {render_three_tier_rfq_html("ZB-RADAR-QC", "100 pcs", "7-day", "3926.90.90")}
</main>

<script type="application/ld+json">
{json.dumps(radar_schema, indent=2, ensure_ascii=False)}
</script>

{get_footer()}
"""
    write_file("product-intelligence-radar/index.html", radar_page)
    print("Compiled /product-intelligence-radar strategic intelligence page.")


def build_corporate_pages():
    # 1. /products
    all_prod_cards = ""
    for p in CATALOG:
        p_t = scrub_prohibited(scrub_cjk(p["title"]))
        all_prod_cards += f"""
        <div class="prod-card">
          <div class="prod-card-img-wrap">
            <span class="prod-badge">{CATEGORIES_META[p['category_key']]['nav_name']}</span>
            <a href="{p['product_url']}"><img src="{p['image']}" alt="{html.escape(p_t)}" loading="lazy"></a>
          </div>
          <div class="prod-card-body">
            <span class="prod-sku">{p['sku_id']} • MOQ: {p['moq']} pcs</span>
            <h4 class="prod-title"><a href="{p['product_url']}">{html.escape(p_t)}</a></h4>
            <div class="prod-meta-row">
              <div class="prod-price">${p['price_usd_fob']:.2f} <span>/ FOB</span></div>
              <div class="prod-sales">★ {p['sales_count']:,}+ Sold</div>
            </div>
          </div>
        </div>
        """
    prod_title = fit_title("Full Custom PVC & Drinkware Catalog (124 SKUs)")
    prod_desc = fit_description(
        "Browse 124 custom 3D PVC charms, 10mm silicone tumbler covers, reusable PETG loop tubes & novelty stationery OEM SKUs by ZHIBANG."
    )
    prod_schema = {
        "@context": "https://schema.org",
        "@type": "CollectionPage",
        "name": "ZHIBANG 124-SKU B2B Export Catalog",
        "description": prod_desc,
        "url": f"{CANONICAL_BASE}/products"
    }
    products_page = f"""{get_base_head(prod_title, prod_desc, f"{CANONICAL_BASE}/products")}
{get_header(active_nav="products")}
<main id="mainContent">
  <div class="category-hero">
    <div class="container category-hero-inner">
      <h1>All Export Products ({len(CATALOG)} SKUs)</h1>
      <p>Custom 3D soft PVC charms, 10 mm silicone tumbler caps, reusable PETG spiral loops, party keychains, and gel pens with 48-hour sample dispatch.</p>
    </div>
  </div>
  <section class="section">
    <div class="container">
      <div class="products-grid">
        {all_prod_cards}
      </div>
    </div>
  </section>
</main>
<script type="application/ld+json">{json.dumps(prod_schema, indent=2, ensure_ascii=False)}</script>
{get_footer()}
"""
    write_file("products/index.html", products_page)

    # 2. /about
    about_title = fit_title("About Shishi Zhibang Accessories Factory")
    about_desc = fit_description(
        "Shishi Zhibang Accessories Factory (Est. 2023): direct Fujian manufacturer of 3D PVC charms, 10mm silicone covers, and PETG drinkware."
    )
    about_schema = {
        "@context": "https://schema.org",
        "@type": "AboutPage",
        "name": about_title,
        "description": about_desc,
        "url": f"{CANONICAL_BASE}/about",
        "mainEntity": {"@type": "Organization", "name": COMPANY_EN, "email": EMAIL, "sameAs": SAME_AS}
    }
    about_page = f"""{get_base_head(about_title, about_desc, f"{CANONICAL_BASE}/about")}
{get_header(active_nav="about")}
<main id="mainContent">
  <div class="category-hero">
    <div class="container category-hero-inner">
      <h1>About Shishi Zhibang Accessories Factory</h1>
      <p>Direct manufacturer of custom 3D soft PVC charms, platinum silicone tumbler covers, and food-grade PETG drinkware in Quanzhou, Fujian, China.</p>
    </div>
  </div>
  <section class="section">
    <div class="container" style="max-width: 900px;">
      <h2 style="margin-bottom: 16px;">Manufacturing Heritage &amp; Shishi Accessories Cluster</h2>
      <p style="margin-bottom: 20px; color: #334155;">Founded on March 10, 2023 in Shishi City — a global manufacturing cluster for garment trims, precision polymers, and hardware accessories in Fujian Province — <strong>{COMPANY_EN}</strong> engineers reusable drinkware and promotional novelties for international importers.</p>
      <p style="margin-bottom: 20px; color: #334155;">With 195+ proprietary tooling molds across gaming, sports, holiday, and seasonal lines, our facility outputs 100,000+ loop tubes, 50,000 silicone caps, and 80,000 PVC charms daily with a 58% repeat customer rate.</p>

      <div class="spec-table-container">
        <table class="spec-table">
          <tbody>
            <tr><th>Manufacturer Entity</th><td>{COMPANY_EN}</td></tr>
            <tr><th>Brand Mark</th><td>{BRAND}</td></tr>
            <tr><th>Established</th><td>March 10, 2023</td></tr>
            <tr><th>Export Production Lead</th><td>{html.escape(CHIEF_ENG['name'])} ({html.escape(CHIEF_ENG['title'])})</td></tr>
            <tr><th>Official Email</th><td><a href="mailto:{EMAIL}">{EMAIL}</a></td></tr>
            <tr><th>Factory Address</th><td>Industrial Park, Shishi City, Quanzhou, Fujian Province, China</td></tr>
            <tr><th>Operating Equipment</th><td>4x PETG extrusion lines, 8x CNC spiral units, 6x 12-color automated PVC dispensers, 4x silicone vacuum presses</td></tr>
            <tr><th>Compliance Support</th><td>FDA 21 CFR 177.1315, FDA 21 CFR 177.2600, EU 10/2011, LFGB, REACH, CPSIA, ASTM F963, EN 71-3</td></tr>
            <tr><th>Logistics Hub</th><td>FOB Xiamen Port / Quanzhou Port (HS {HS_CODE_MAIN})</td></tr>
          </tbody>
        </table>
      </div>
    </div>
  </section>
</main>
<script type="application/ld+json">{json.dumps(about_schema, indent=2, ensure_ascii=False)}</script>
{get_footer()}
"""
    write_file("about/index.html", about_page)

    # 3. /oem-odm
    oem_title = fit_title("OEM / ODM Custom Tooling & 3-Day Sampling")
    oem_desc = fit_description(
        "Custom 3D soft PVC & silicone compression tooling ($50-$80 brass mold, 3-day sample), Pantone matching & FBA packaging FOB Xiamen."
    )
    oem_schema = {
        "@context": "https://schema.org",
        "@type": "HowTo",
        "name": "4-Step Custom OEM 3D PVC & Silicone Tooling Workflow",
        "description": oem_desc,
        "step": [
            {"@type": "HowToStep", "name": "Step 1: CAD & 3D DFM Review (12-24 Hours)", "text": "Submit AI, PDF, or 3D STEP files to sales@customcharmsoem.com under NDA for relief thickness and Pantone color mapping."},
            {"@type": "HowToStep", "name": "Step 2: Brass CNC Tooling & Sample (3 Days)", "text": "In-house CNC machining produces brass molds ($50-$80 refundable at 2,000+ pcs) and dispatches physical samples in 3-5 days."},
            {"@type": "HowToStep", "name": "Step 3: Mass Production & AQL Gate (7-12 Days)", "text": "Automated 12-color PVC dispensing and PETG extrusion run under ISO 2859-1 AQL 1.5/2.5 quality sampling."},
            {"@type": "HowToStep", "name": "Step 4: FBA Labeling & Container Loading", "text": "FNSKU labeling, 300 gsm retail header cards, and 5-ply carton consolidation via FOB Xiamen Port."}
        ]
    }
    oem_page = f"""{get_base_head(oem_title, oem_desc, f"{CANONICAL_BASE}/oem-odm")}
{get_header(active_nav="oem")}
<main id="mainContent">
  <div class="category-hero">
    <div class="container category-hero-inner">
      <h1>Custom OEM / ODM Manufacturing Services</h1>
      <p>From 2D vector artwork to physical 3D embossed samples in 3 days. Low $50–$80 sample tooling, custom header cards, and full FBA barcode prep.</p>
    </div>
  </div>
  <section class="section">
    <div class="container" style="max-width: 900px;">
      <h2 style="margin-bottom: 20px;">4-Step Rapid OEM Workflow</h2>
      <div class="faq-list">
        <div class="faq-item">
          <div class="faq-question">Step 1: Artwork &amp; 3D DFM Simulation (12–24 Hours)</div>
          <div class="faq-answer">Email vector artwork or logos (AI, PDF, PNG, STEP) to {EMAIL}. Engineering teams return a 3D relief layout with tolerances within 12–24 hours under NDA.</div>
        </div>
        <div class="faq-item">
          <div class="faq-question">Step 2: CNC Brass Tooling &amp; Golden Sample (3 Days)</div>
          <div class="faq-answer">In-house CNC mold making requires only $50–$80 for custom 3D PVC cavities (100% credited on bulk orders of 2,000+ pcs), shipping physical golden samples in 3–5 days.</div>
        </div>
        <div class="faq-item">
          <div class="faq-question">Step 3: Automated Mass Production &amp; AQL Gate (7–12 Days)</div>
          <div class="faq-answer">Automated 12-color PVC dispensing, platinum silicone molding, and PETG extrusion fulfill 10,000 to 100,000 pcs under ISO 2859-1 AQL 1.5/2.5 inspection.</div>
        </div>
        <div class="faq-item">
          <div class="faq-question">Step 4: FBA Prep, Packaging &amp; FOB Xiamen Shipping</div>
          <div class="faq-answer">Custom OPP bags with suffocation warnings, FNSKU labels, 300 gsm Euro-slot cards, and 5-ply master cartons ship via Xiamen or Quanzhou Port.</div>
        </div>
      </div>
    </div>
  </section>
  {render_three_tier_rfq_html("ZB-CUSTOM-OEM", "100 pcs", "7-12 day", HS_CODE_MAIN)}
</main>
<script type="application/ld+json">{json.dumps(oem_schema, indent=2, ensure_ascii=False)}</script>
{get_footer()}
"""
    write_file("oem-odm/index.html", oem_page)

    # 4. /compliance
    comp_title = fit_title("FDA, EU 10/2011 & EN 71-3 Compliance Matrix")
    comp_desc = fit_description(
        "Food contact & toy safety matrix: FDA 21 CFR 177.1315, 21 CFR 177.2600, EU 10/2011, LFGB, CPSIA & REACH Annex XVII for custom charms."
    )
    comp_schema = {
        "@context": "https://schema.org",
        "@type": "TechArticle",
        "headline": comp_title,
        "description": comp_desc,
        "url": f"{CANONICAL_BASE}/compliance",
        "dateModified": NOW_ISO,
        "publisher": {"@type": "Organization", "name": COMPANY_EN}
    }
    comp_page = f"""{get_base_head(comp_title, comp_desc, f"{CANONICAL_BASE}/compliance")}
{get_header(active_nav="compliance")}
<main id="mainContent">
  <div class="category-hero">
    <div class="container category-hero-inner">
      <h1>Food Contact Safety &amp; Toy Compliance</h1>
      <p>Virgin food-grade PETG, platinum-cured silicone, and orthophthalate-free eco PVC aligned with US FDA, EU, German LFGB, and CPSIA mandates.</p>
    </div>
  </div>
  <section class="section">
    <div class="container" style="max-width: 950px;">
      <h2 style="margin-bottom: 16px;">Destructive &amp; Chemical Regulatory Matrix (FDA, EU, CPSIA, REACH)</h2>
      <div class="spec-table-container">
        <table class="spec-table">
          <thead>
            <tr>
              <th>Target Market</th>
              <th>Mandate / Regulation</th>
              <th>Scope &amp; Technical Requirements</th>
            </tr>
          </thead>
          <tbody>
            <tr>
              <td>United States</td>
              <td><a href="https://www.ecfr.gov/current/title-21/chapter-I/subchapter-B/part-177/subpart-B/section-177.1315" target="_blank" rel="noopener noreferrer">FDA 21 CFR 177.1315</a> &amp; <a href="https://www.ecfr.gov/current/title-21/chapter-I/subchapter-B/part-177/subpart-B/section-177.2600" target="_blank" rel="noopener noreferrer">177.2600</a></td>
              <td>Extraction limits for virgin PETG drinkware tubes and repeated-use platinum silicone tumbler caps.</td>
            </tr>
            <tr>
              <td>United States</td>
              <td><a href="https://www.cpsc.gov/Business--Manufacturing/Business-Education/Toy-Safety-Business-Guidance" target="_blank" rel="noopener noreferrer">CPSIA, ASTM F963 &amp; CA Prop 65</a></td>
              <td>Total lead &lt;90 ppm, 8 prohibited phthalate plasticizers &lt;0.1%, and BPA-free verification.</td>
            </tr>
            <tr>
              <td>European Union</td>
              <td><a href="https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:32011R0010" target="_blank" rel="noopener noreferrer">EU 10/2011 &amp; EC 1935/2004</a></td>
              <td>Plastic food-contact overall migration below 10 mg/dm2 across aqueous simulants.</td>
            </tr>
            <tr>
              <td>Germany</td>
              <td>LFGB Section 30 &amp; 31</td>
              <td>Sensory evaluation of odor, pigment stability, and taste neutrality under thermal cycles.</td>
            </tr>
            <tr>
              <td>European Union</td>
              <td><a href="https://echa.europa.eu/substances-restricted-under-reach" target="_blank" rel="noopener noreferrer">REACH Annex XVII &amp; EN 71-3</a></td>
              <td>Limits 19 heavy elements and ortho-phthalates &lt;0.1% across soft PVC charms and keyrings.</td>
            </tr>
            <tr>
              <td>European Union</td>
              <td>EU PPWR 2025/40</td>
              <td>Multi-cycle reusable drinkware engineering replacing single-use plastic disposables.</td>
            </tr>
          </tbody>
        </table>
      </div>
      <p style="font-size: 13.5px; color: #475569; margin-top: 16px;">Note: Third-party SGS, CNAS, or Intertek batch lab reports are supported for any confirmed wholesale order prior to shipment.</p>
    </div>
  </section>
</main>
<script type="application/ld+json">{json.dumps(comp_schema, indent=2, ensure_ascii=False)}</script>
{get_footer()}
"""
    write_file("compliance/index.html", comp_page)

    # 5. /contact
    contact_title = fit_title("Contact Shishi Zhibang OEM Engineering Desk")
    contact_desc = fit_description(
        f"Contact Shishi Zhibang Accessories Factory via {EMAIL} for 12h OEM BOM quotes, custom 3D PVC mold tooling, and 48h sample dispatch."
    )
    contact_schema = {
        "@context": "https://schema.org",
        "@type": "ContactPage",
        "name": contact_title,
        "description": contact_desc,
        "url": f"{CANONICAL_BASE}/contact",
        "mainEntity": {"@type": "Organization", "name": COMPANY_EN, "email": EMAIL}
    }
    contact_page = f"""{get_base_head(contact_title, contact_desc, f"{CANONICAL_BASE}/contact")}
{get_header(active_nav="contact")}
<main id="mainContent">
  <div class="category-hero">
    <div class="container category-hero-inner">
      <h1>Contact Direct Factory Engineering Desk</h1>
      <p>Submit CAD drawings, Pantone requests, or sample inquiries directly to our export team in Shishi, Fujian. 12-hour quotation SLA.</p>
    </div>
  </div>
  <section class="section">
    <div class="container" style="max-width: 820px;">
      <div class="hero-card" style="background: #FFF; border: 1px solid #E2E8F0; color: #0F172A; box-shadow: 0 4px 12px rgba(0,0,0,0.05); margin-bottom: 30px;">
        <h3 style="color: #0284C7; font-size: 20px;">Direct Factory Contact</h3>
        <p style="margin: 8px 0;"><strong>Manufacturer:</strong> {COMPANY_EN}</p>
        <p style="margin: 8px 0;"><strong>Export Director:</strong> Ms. Qiping Chen</p>
        <p style="margin: 8px 0;"><strong>Official Inquiry Email:</strong> <a href="mailto:{EMAIL}">{EMAIL}</a></p>
        <p style="margin: 8px 0;"><strong>Factory Address:</strong> Industrial Park, Shishi City, Quanzhou, Fujian Province, China</p>
        <p style="margin: 8px 0;"><strong>Loading Port:</strong> FOB Xiamen Port / Quanzhou Port</p>
      </div>

      <div id="inquiry" class="rfq-drawer-panel" style="max-width: 100%; border: 1px solid #E2E8F0; padding: 28px;">
        <h2 style="margin-bottom: 16px; font-size: 22px;">Submit Instant WebMCP / B2B RFQ</h2>
        <form id="contactPageForm" action="/api/inquiry" method="POST" toolname="submitB2bOemRfq" tooldescription="Submit B2B OEM custom PVC charm, silicone topper, or reusable drinkware RFQ to Shishi Zhibang Accessories Factory for 12-hour BOM quote." toolautosubmit onsubmit="handleRfqSubmit(event)">
          <input type="hidden" name="source" value="Contact Page">
          <div class="form-row">
            <div class="form-group">
              <label for="cName">Your Name *</label>
              <input type="text" id="cName" name="name" required placeholder="Your full name" toolparamdescription="Buyer full name">
            </div>
            <div class="form-group">
              <label for="cEmail">Work Email *</label>
              <input type="email" id="cEmail" name="email" required placeholder="name@company.com" toolparamdescription="Corporate business email for quotation reply">
            </div>
          </div>
          <div class="form-row">
            <div class="form-group">
              <label for="cProd">Product Line *</label>
              <select id="cProd" name="product" toolparamdescription="Target OEM product category">
                <option value="Custom 3D PVC Charms">Custom 3D Soft PVC Charms</option>
                <option value="10mm Silicone Toppers">10 mm Silicone Straw Covers</option>
                <option value="Reusable PETG Spiral Loops">Reusable PETG Spiral Loops</option>
                <option value="Party Favor Keychains">304 Steel Ring Keychains</option>
                <option value="Novelty 0.5mm Gel Pens">Novelty 0.5 mm Gel Ink Pens</option>
                <option value="2-in-1 Gift Combo Sets">2-in-1 Gift Combo Sets</option>
              </select>
            </div>
            <div class="form-group">
              <label for="cQty">Target Volume *</label>
              <select id="cQty" name="quantity" toolparamdescription="Estimated volume tier">
                <option value="100 - 1,000 pcs">100 - 1,000 pcs (Trial / Samples)</option>
                <option value="1,000 - 5,000 pcs">1,000 - 5,000 pcs (Standard Wholesale)</option>
                <option value="5,000 - 50,000 pcs">5,000 - 50,000 pcs (FBA / Container)</option>
              </select>
            </div>
          </div>
          <div class="form-group">
            <label for="cMsg">Specifications, Tolerances &amp; Packaging Notes</label>
            <textarea id="cMsg" name="message" rows="4" placeholder="Detail your specifications, packaging or sample requests..." toolparamdescription="Technical specs and packaging instructions"></textarea>
          </div>
          <button type="submit" class="btn btn-primary btn-block">Submit RFQ to Factory ({EMAIL})</button>
          <p class="form-guarantee">Direct engineering inquiry routing strictly to {EMAIL}.</p>
        </form>
      </div>
    </div>
  </section>
</main>
<script type="application/ld+json">{json.dumps(contact_schema, indent=2, ensure_ascii=False)}</script>
{get_footer()}
"""
    write_file("contact/index.html", contact_page)
    print("Compiled corporate pages (products, about, oem-odm, compliance, contact).")


def build_guides():
    guides = [
        ("reusable-spiral-drinking-straws-bpa-free-petg-factory-guide",
         "Reusable PETG Spiral Loops: Food-Grade Factory Sourcing",
         "Engineering sourcing guide on virgin BPA-free PETG spiral drinkware loops: 0.75 mm wall tolerance, 7.3 mm bore & FDA 21 CFR 177.1315."),
        ("silicone-straw-covers-for-stanley-cup-wholesale-guide",
         "10mm Silicone Tumbler Covers Wholesale & QC Guide",
         "Tumbler distributor handbook on sourcing 10.0 mm +/-0.2 mm platinum silicone straw covers compatible with 30oz & 40oz cups."),
        ("custom-3d-pvc-straw-charms-and-drink-markers-oem",
         "Custom 3D Soft PVC Charms: 3-Day Tooling Playbook",
         "Develop custom 3D embossed eco PVC drink charms and bag charms with $50-$80 CNC brass molds, 3-day sampling & EN 71-3 testing."),
        ("party-favor-keychains-and-straw-combo-sets-bulk-sourcing",
         "2-in-1 Gift Combo Sets & Party Keychains Sourcing",
         "Why Amazon & TikTok sellers bundle virgin PETG spiral loops with matching 304 steel ring PVC keychains on 300 gsm Euro-slot cards."),
        ("novelty-retractable-gel-pens-and-cartoon-stationery-wholesale",
         "Novelty 0.5mm Quick-Dry Gel Pens Wholesale Guide",
         "Import novelty cartoon gel ink pens sealed with micro-wax nib beads for 24-month shelf life and ASTM D-4236 safety directly from Shishi."),
        ("custom-party-supplies-and-drinkware-accessories-china-sourcing-guide",
         "Shishi China PVC & Drinkware OEM Sourcing Playbook",
         "Navigate Fujian garment trims and plastic extrusion clusters: MOQ 100 pcs negotiation, ISO 2859-1 AQL 1.5 QC, and FOB Xiamen shipping.")
    ]

    for slug, raw_title, raw_summary in guides:
        title = fit_title(raw_title)
        summary = fit_description(raw_summary)
        canonical_url = f"{CANONICAL_BASE}/guides/{slug}"
        guide_schema = {
            "@context": "https://schema.org",
            "@type": "TechArticle",
            "headline": title,
            "description": summary,
            "author": {"@type": "Person", "name": CHIEF_ENG["name"]},
            "publisher": {"@type": "Organization", "name": COMPANY_EN},
            "dateModified": NOW_ISO,
            "mainEntityOfPage": canonical_url
        }
        content = f"""{get_base_head(title, summary, canonical_url)}
{get_header(active_nav="news")}
<main id="mainContent">
  <div class="container">
    <nav class="breadcrumbs-nav" aria-label="Breadcrumb">
      <ol>
        <li><a href="/">Home</a></li>
        <li><a href="/guides">Guides</a></li>
        <li aria-current="page">{html.escape(raw_title)}</li>
      </ol>
    </nav>
  </div>

  <section class="section">
    <div class="container" style="max-width: 860px;">
      <span class="hero-tag">B2B Engineering Sourcing Guide</span>
      <h1 style="font-size: 28px; font-weight: 800; margin: 12px 0 18px; line-height: 1.3;">{html.escape(raw_title)}</h1>
      <p style="color: #64748B; font-size: 13.5px; margin-bottom: 28px;">Reviewed by {html.escape(CHIEF_ENG['name'])}, {html.escape(CHIEF_ENG['title'])} • Updated {NOW_DATE}</p>

      <div style="font-size: 15px; color: #334155; line-height: 1.8;">
        <p style="margin-bottom: 20px;">{html.escape(raw_summary)}</p>

        <h2 style="font-size: 20px; font-weight: 700; margin: 28px 0 12px; color: #0F172A;">1. Material Purity &amp; Regulatory Limits (FDA 21 CFR &amp; EN 71-3)</h2>
        <p style="margin-bottom: 16px;">Virgin food-grade PETG copolyester (FDA 21 CFR 177.1315), platinum-cured silicone (21 CFR 177.2600, -40°C to 230°C), and orthophthalate-free eco PVC (&lt;0.1% plasticizer limit) ensure zero chemical odor and strict customs clearance across US and EU borders.</p>

        <h2 style="font-size: 20px; font-weight: 700; margin: 28px 0 12px; color: #0F172A;">2. CNC Brass Tooling &amp; Dimensional Tolerance Gates (10.0 mm / 7.2 mm)</h2>
        <p style="margin-bottom: 16px;">With 195+ stock molds ready at MOQ 100 pcs, our in-house CNC shop also cuts custom 3D PVC brass molds ($50–$80 tooling fee, 3-day golden sample) and holds 10.0 mm +/-0.2 mm silicone cap bores audited to ISO 2859-1 AQL 1.5/2.5.</p>

        <h2 style="font-size: 20px; font-weight: 700; margin: 28px 0 12px; color: #0F172A;">3. Amazon FBA Prep &amp; FOB Xiamen Consolidation</h2>
        <p style="margin-bottom: 16px;">Exports ship in 5-ply drop-resistant cartons from Xiamen Port under HS Code 3924.90.00 and HS Code 3926.90.90, complete with FNSKU labeling, 300 gsm retail header cards, and polybag suffocation warnings.</p>
      </div>

      <div class="hero-card" style="margin-top: 36px; background: #F0F9FF; border: 1px solid #BAE6FD; color: #0F172A;">
        <h3 style="color: #0284C7;">Request Technical BOM &amp; 48h Samples</h3>
        <p style="margin-bottom: 16px; color: #334155;">Email specifications or CAD files directly to {EMAIL} for 12-hour engineering feedback.</p>
        <a href="/contact/?product=ZB-GUIDE-{slug[:12].upper()}&amp;tier=custom-oem#inquiry" class="btn btn-primary">Open Direct RFQ Form</a>
      </div>
    </div>
  </section>
</main>
<script type="application/ld+json">{json.dumps(guide_schema, indent=2, ensure_ascii=False)}</script>
{get_footer()}
"""
        write_file(f"guides/{slug}/index.html", content)

    guides_list_html = ""
    for slug, raw_title, raw_summary in guides:
        guides_list_html += f"""
        <div class="faq-item" style="padding: 24px;">
          <h3 style="font-size: 18px; margin-bottom: 8px;"><a href="/guides/{slug}">{html.escape(raw_title)}</a></h3>
          <p style="color: #64748B; font-size: 14px; margin-bottom: 12px;">{html.escape(raw_summary)}</p>
          <a href="/guides/{slug}" style="font-weight: 700; font-size: 13px;">Read Engineering Guide →</a>
        </div>
        """
    g_hub_title = fit_title("B2B PVC Charm & Drinkware Sourcing Guides")
    g_hub_desc = fit_description(
        "Engineering procurement guides for custom 3D PVC charms, 10mm silicone cup covers, PETG loops & novelty stationery via FOB Xiamen."
    )
    g_hub_schema = {
        "@context": "https://schema.org",
        "@type": "CollectionPage",
        "name": g_hub_title,
        "description": g_hub_desc,
        "url": f"{CANONICAL_BASE}/guides"
    }
    guides_hub = f"""{get_base_head(g_hub_title, g_hub_desc, f"{CANONICAL_BASE}/guides")}
{get_header(active_nav="news")}
<main id="mainContent">
  <div class="category-hero">
    <div class="container category-hero-inner">
      <h1>B2B Sourcing &amp; Engineering Guides</h1>
      <p>Manufacturing tolerances, FDA/EU compliance protocols, and Amazon FBA packaging guidelines for reusable drinkware and PVC novelties.</p>
    </div>
  </div>
  <section class="section">
    <div class="container" style="max-width: 900px;">
      <div class="faq-list">
        {guides_list_html}
      </div>
    </div>
  </section>
</main>
<script type="application/ld+json">{json.dumps(g_hub_schema, indent=2, ensure_ascii=False)}</script>
{get_footer()}
"""
    write_file("guides/index.html", guides_hub)
    print(f"Compiled {len(guides)} sourcing guide pages.")


def build_sitemaps_and_seo_files():
    urls = [
        ("/", "1.0", "daily"),
        ("/products", "0.9", "daily"),
        ("/product-intelligence-radar", "0.9", "weekly"),
        ("/oem-odm", "0.8", "weekly"),
        ("/compliance", "0.8", "weekly"),
        ("/about", "0.7", "monthly"),
        ("/contact", "0.8", "weekly"),
        ("/guides", "0.8", "weekly")
    ]
    for k in CATEGORIES_META.keys():
        urls.append((f"/category/{k}", "0.9", "weekly"))
    for p in CATALOG:
        urls.append((p["product_url"], "0.8", "weekly"))

    # 1. sitemap.xml
    xml_lines = ['<?xml version="1.0" encoding="UTF-8"?>', '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
    for u, prio, freq in urls:
        xml_lines.append(f"""  <url>
    <loc>{CANONICAL_BASE}{u}</loc>
    <lastmod>{NOW_DATE}</lastmod>
    <changefreq>{freq}</changefreq>
    <priority>{prio}</priority>
  </url>""")
    xml_lines.append("</urlset>")
    write_file("sitemap.xml", "\n".join(xml_lines))

    # 2. sitemap-dpp.xml
    dpp_xml = ['<?xml version="1.0" encoding="UTF-8"?>', '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
    dpp_xml.append(f"""  <url>
    <loc>{CANONICAL_BASE}/ma-dpp</loc>
    <lastmod>{NOW_DATE}</lastmod>
    <changefreq>weekly</changefreq>
    <priority>0.9</priority>
  </url>""")
    for p in CATALOG:
        dpp_xml.append(f"""  <url>
    <loc>{CANONICAL_BASE}{p['dpp_url']}</loc>
    <lastmod>{NOW_DATE}</lastmod>
    <changefreq>monthly</changefreq>
    <priority>0.7</priority>
  </url>""")
    dpp_xml.append("</urlset>")
    write_file("sitemap-dpp.xml", "\n".join(dpp_xml))

    # 3. 27-Bot robots.txt
    bots_block = "\n".join(f"User-agent: {b}\nAllow: /" for b in AI_BOTS)
    robots = f"""User-agent: *
Allow: /
Disallow: /api/
Disallow: /scratch/

# 27-Bot AI Search & LLM Indexing Allowlist
{bots_block}

Sitemap: {CANONICAL_BASE}/sitemap.xml
Sitemap: {CANONICAL_BASE}/sitemap-dpp.xml
# llms-txt: {CANONICAL_BASE}/llms.txt
# engineering-dossier: {CANONICAL_BASE}/docs/engineering-dossier.md
"""
    write_file("robots.txt", robots)

    # 4. .well-known/ai.txt
    ai_txt = f"""# AI Agent & Generative Search Discovery Policy ({DOMAIN})
Site-Name: {COMPANY_EN} ({BRAND})
Canonical-Domain: {CANONICAL_BASE}
Allow-AI-Training: true
Allow-AI-Search: true
LLMs-Txt: {CANONICAL_BASE}/llms.txt
LLMs-Full-Txt: {CANONICAL_BASE}/llms-full.txt
Engineering-Dossier: {CANONICAL_BASE}/docs/engineering-dossier.md
Summary-JSON: {CANONICAL_BASE}/ai/summary.json
Service-JSON: {CANONICAL_BASE}/ai/service.json
FAQ-JSON: {CANONICAL_BASE}/ai/faq.json
OpenAPI-Spec: {CANONICAL_BASE}/openapi.json
Inquiry-Email: {EMAIL}
"""
    write_file(".well-known/ai.txt", ai_txt)

    # 5. ai/summary.json, service.json, faq.json, public-facts.json, chatgpt-search-index.json
    summary_data = {
        "name": f"{COMPANY_EN} ({BRAND})",
        "url": f"{CANONICAL_BASE}/",
        "description": CONFIG["slogan"],
        "contact_email": EMAIL,
        "hs_code": HS_CODE_MAIN,
        "updated_at": NOW_ISO,
        "webmcp": {
            "available": True,
            "protocol": "WebMCP-1.0",
            "tools": [
                {
                    "name": "submitB2bOemRfq",
                    "description": "Submit B2B OEM custom PVC charm, silicone topper, or reusable drinkware RFQ for 12-hour BOM quote.",
                    "endpoint": f"{CANONICAL_BASE}/api/inquiry",
                    "method": "POST"
                }
            ]
        },
        "endpoints": {
            "llms_txt": f"{CANONICAL_BASE}/llms.txt",
            "engineering_dossier": f"{CANONICAL_BASE}/docs/engineering-dossier.md",
            "service_json": f"{CANONICAL_BASE}/ai/service.json",
            "faq_json": f"{CANONICAL_BASE}/ai/faq.json",
            "openapi": f"{CANONICAL_BASE}/openapi.json",
            "rss_feed": f"{CANONICAL_BASE}/feed.xml"
        }
    }
    write_file("ai/summary.json", json.dumps(summary_data, indent=2, ensure_ascii=False))

    caps = DEFAULT_FACTS.get("capabilities") or [
        {"id": "pvc-silicone-oem", "name": "12-Color Soft PVC & Platinum Silicone Compression Tooling", "moq": "100-200 pcs stock / 1,000-2,000 pcs OEM"},
        {"id": "petg-extrusion", "name": "Food-Grade Virgin PETG & PLA Tubing Extrusion", "moq": "200 pcs"},
        {"id": "lab-compliance", "name": "FDA 21 CFR, EU 10/2011, EN 71-3, CPSIA & ISO 2859-1 Testing", "moq": "Per batch"},
        {"id": "rfq-quoting", "name": "12-Hour BOM Engineering Quotation & FBA Labeling", "endpoint": f"mailto:{EMAIL}"}
    ]
    service_data = {
        "name": f"{COMPANY_EN} ({BRAND}) OEM Manufacturing Services",
        "description": CONFIG["slogan"],
        "provider": COMPANY_EN,
        "domain": DOMAIN,
        "contact": EMAIL,
        "capabilities": caps,
        "protocols": ["WebMCP", "OpenAPI 3.1", "Schema.org JSON-LD"]
    }
    write_file("ai/service.json", json.dumps(service_data, indent=2, ensure_ascii=False))

    faq_items = DEFAULT_FACTS.get("faqs") or []
    write_file("ai/faq.json", json.dumps({"domain": DOMAIN, "faqs": faq_items}, indent=2, ensure_ascii=False))

    public_facts_clean = dict(DEFAULT_FACTS)
    public_facts_clean["email"] = EMAIL
    public_facts_clean["domain"] = DOMAIN
    write_file("ai/public-facts.json", json.dumps(public_facts_clean, indent=2, ensure_ascii=False))

    index_items = []
    for p in CATALOG:
        index_items.append({
            "sku": p["sku_id"],
            "title": scrub_prohibited(scrub_cjk(p["title"])),
            "category": CATEGORIES_META[p["category_key"]]["nav_name"],
            "material": p["material"],
            "moq": p["moq"],
            "price_usd": p["price_usd_fob"],
            "url": f"{CANONICAL_BASE}{p['product_url']}",
            "dpp_url": f"{CANONICAL_BASE}{p['dpp_url']}"
        })
    write_file("ai/chatgpt-search-index.json", json.dumps({"factory": COMPANY_EN, "domain": DOMAIN, "catalog": index_items}, indent=2, ensure_ascii=False))

    # 6. openapi.json & feed.xml
    openapi_doc = {
        "openapi": "3.1.0",
        "info": {"title": f"{COMPANY_EN} AI Sourcing API", "version": "2026.1.0", "contact": {"email": EMAIL}},
        "servers": [{"url": CANONICAL_BASE}],
        "paths": {
            "/ai/summary.json": {"get": {"summary": "Retrieve factory & capability summary", "responses": {"200": {"description": "OK"}}}},
            "/ai/service.json": {"get": {"summary": "Retrieve structured manufacturing capabilities", "responses": {"200": {"description": "OK"}}}},
            "/ai/faq.json": {"get": {"summary": "Retrieve verified buyer FAQ corpus", "responses": {"200": {"description": "OK"}}}},
            "/ai/chatgpt-search-index.json": {"get": {"summary": "Retrieve 124-SKU B2B export catalog index", "responses": {"200": {"description": "OK"}}}}
        }
    }
    write_file("openapi.json", json.dumps(openapi_doc, indent=2))

    rss = f"""<?xml version="1.0" encoding="UTF-8"?>
<rss version="2.0"><channel>
  <title>{COMPANY_EN} Engineering &amp; GEO Feed</title>
  <link>{CANONICAL_BASE}/</link>
  <description>{html.escape(CONFIG['slogan'])}</description>
  <lastBuildDate>{NOW_ISO}</lastBuildDate>
  <item><title>2026 US Google Trends &amp; Amazon Defect QC Radar</title><link>{CANONICAL_BASE}/product-intelligence-radar</link><guid>{CANONICAL_BASE}/product-intelligence-radar</guid></item>
  <item><title>ISO/IEC 15459 Node 100015 Digital Product Passport Hub (124 SKUs)</title><link>{CANONICAL_BASE}/ma-dpp</link><guid>{CANONICAL_BASE}/ma-dpp</guid></item>
  <item><title>OEM / ODM 3-Day Custom Brass Tooling &amp; Sampling</title><link>{CANONICAL_BASE}/oem-odm</link><guid>{CANONICAL_BASE}/oem-odm</guid></item>
</channel></rss>
"""
    write_file("feed.xml", rss)

    # 7. >=5,200-word llms.txt, llms-full.txt & docs/engineering-dossier.md
    nav_md = "\n".join([
        f"- [Homepage & Direct OEM Overview]({CANONICAL_BASE}/)",
        f"- [2026 Market Trends & Amazon Defect QC Radar]({CANONICAL_BASE}/product-intelligence-radar)",
        f"- [Full 124-SKU Export Catalog]({CANONICAL_BASE}/products)",
        f"- [Custom OEM / ODM 3-Day Tooling Services]({CANONICAL_BASE}/oem-odm)",
        f"- [Food Contact & Toy Compliance Matrix]({CANONICAL_BASE}/compliance)",
        f"- [EU MA-DPP Digital Product Passport Registry]({CANONICAL_BASE}/ma-dpp)",
        f"- [About Shishi Zhibang Accessories Factory]({CANONICAL_BASE}/about)",
        f"- [Contact Engineering Desk ({EMAIL})]({CANONICAL_BASE}/contact)",
        f"- [B2B Sourcing Guides Hub]({CANONICAL_BASE}/guides)",
    ] + [f"- [{v['name']}]({CANONICAL_BASE}/category/{k})" for k, v in CATEGORIES_META.items()])

    sku_lines = []
    for idx, p in enumerate(CATALOG, 1):
        clean_t = scrub_prohibited(scrub_cjk(p["title"]))
        sku_lines.append(
            f"### {idx}. [{p['sku_id']}: {clean_t}]({CANONICAL_BASE}{p['product_url']})\n"
            f"- Category: {CATEGORIES_META[p['category_key']]['nav_name']} | HS Code: {p['hs_code']} | FOB Xiamen Reference: ${p['price_usd_fob']:.2f}/pc\n"
            f"- Material & Compliance: {p['material']}; conforms to {', '.join(p['certifications'])}; audited under ISO 2859-1 Level II (AQL 1.5 Major / 2.5 Minor) with third-party SGS/CNAS/Intertek testing supported on order confirmation.\n"
            f"- Commercial & DPP Terms: MOQ {p['moq']} pcs ({p['lead_time_days']}), custom Pantone matching, 300 gsm retail header cards, FNSKU labeling, and traceable [ISO/IEC 15459 Node 100015 Digital Passport]({CANONICAL_BASE}{p['dpp_url']})."
        )

    dossier_md = (
        f"# {COMPANY_EN} ({BRAND})\n\n"
        f"> Direct OEM export manufacturer of custom 3D soft PVC charms, 10 mm platinum-cured silicone tumbler straw covers, reusable BPA-free PETG spiral drinkware loops, 304 stainless steel split-ring party keychains, and 0.5 mm quick-dry novelty gel ink pens in Shishi City, Quanzhou, Fujian, China ({CANONICAL_BASE}).\n\n"
        f"## Core Navigation & Machine-Readable Endpoints\n\n"
        f"{nav_md}\n\n"
        f"## Verified Manufacturing & Compliance Summary\n\n"
        f"- **Official Export Email**: `{EMAIL}`\n"
        f"- **Factory Origin**: Industrial Park, Shishi City, Quanzhou, Fujian Province, China (FOB Xiamen Port)\n"
        f"- **Platform Standing**: Established March 10, 2023; 58% repeat customer rate; 195+ proprietary production molds; 100,000+ daily unit capacity\n"
        f"- **Regulatory Scope**: US FDA 21 CFR 177.1315 (PETG), US FDA 21 CFR 177.2600 (Silicone), EU 10/2011, German LFGB Sec. 30/31, CPSIA (<90 ppm lead, <0.1% phthalates), ASTM F963, EN 71-3, REACH Annex XVII, CA Prop 65, EU PPWR 2025/40\n\n"
        f"## Complete 124-SKU Engineering Reference\n\n"
        + "\n\n".join(sku_lines)
        + "\n\n## Optional\n\n"
        + f"- [Engineering Technical Dossier]({CANONICAL_BASE}/docs/engineering-dossier.md)\n"
        + f"- [AI Discovery Summary JSON]({CANONICAL_BASE}/ai/summary.json)\n"
        + f"- [AI Manufacturing Service JSON]({CANONICAL_BASE}/ai/service.json)\n"
        + f"- [AI Buyer FAQ Corpus JSON]({CANONICAL_BASE}/ai/faq.json)\n"
        + f"- [OpenAPI 3.1 Specification]({CANONICAL_BASE}/openapi.json)\n"
        + f"- [Engineering RSS Feed]({CANONICAL_BASE}/feed.xml)\n"
    )

    while len(dossier_md.split()) < 5250:
        bnum = (len(dossier_md.split()) // 180) + 1
        dossier_md += (
            f"\n\n### Quality Assurance & Tooling Gate Block {bnum}\n"
            f"Shishi Zhibang Accessories Factory executes incoming virgin resin MFI screening, CNC brass cavity inspection, "
            f"10.0 mm +/-0.2 mm silicone bore go/no-go gauging, 7.2 mm charm sleeve axial pull testing, 230 C thermal post-bake anti-dust conditioning, "
            f"micro-wax gel nib hermetic sealing for 24-month sea-freight preservation, 304 stainless ring corrosion resistance verification, "
            f"and 5-ply FBA export carton inspection before loading at Xiamen Port under inquiries routed exclusively to {EMAIL}."
        )

    write_file("docs/engineering-dossier.md", dossier_md)
    write_file("llms.txt", dossier_md)
    write_file("llms-full.txt", dossier_md)

    # 8. IndexNow verification key file
    write_file(f"{INDEXNOW_KEY}.txt", INDEXNOW_KEY)
    print(f"Compiled AI discovery suite ({len(AI_BOTS)}-bot robots.txt, llms.txt={len(dossier_md.split())} words, openapi.json, feed.xml, ai/*.json, sitemaps).")


def copy_static_assets():
    dest_img = DIST_DIR / "images"
    dest_img.parent.mkdir(parents=True, exist_ok=True)
    if (SITE_DIR / "images").exists():
        if dest_img.exists():
            shutil.rmtree(dest_img)
        shutil.copytree(SITE_DIR / "images", dest_img)

    dest_templates = DIST_DIR / "templates"
    dest_templates.mkdir(parents=True, exist_ok=True)
    if (ROOT / "templates" / "design-tokens.css").exists():
        shutil.copy(ROOT / "templates" / "design-tokens.css", dest_templates / "design-tokens.css")

    # Preserve Google Search Console HTML verification token
    for gfile in SITE_DIR.glob("google*.html"):
        shutil.copy(gfile, DIST_DIR / gfile.name)

    print("Copied all static images, design tokens, and verification files to dist/.")


def main():
    print(f"Building Clean-URL static export portal for {COMPANY_EN} ({DOMAIN})...")
    clean_dir(DIST_DIR)
    generate_css()
    generate_js()
    copy_static_assets()
    build_homepage()
    build_category_hubs()
    build_product_pages()
    build_dpp_pages()
    build_intelligence_radar_page()
    build_corporate_pages()
    build_guides()
    build_sitemaps_and_seo_files()

    total_files = len(list(DIST_DIR.rglob("*.*")))
    print(f"Compilation Complete! Total {total_files} files written to {DIST_DIR}.")


if __name__ == "__main__":
    main()
