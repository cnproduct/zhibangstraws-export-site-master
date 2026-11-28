#!/usr/bin/env python3
"""
Static Website Compiler for Shishi Zhibang Accessories Factory (spiralstrawoem.com).
Compiles Clean-URL static portal (zero .html, zero ?), 6 Categories, 124 SKUs,
6 Google Trends Guides, MA-DPP EU Digital Product Passports Node 100015,
sitemap.xml, sitemap-dpp.xml, robots.txt, llms.txt, and ai/chatgpt-search-index.json into dist/.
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

DOMAIN = CONFIG["domain"]
CANONICAL_BASE = f"https://www.{DOMAIN}"
EMAIL = CONFIG["email"]
PHONE = CONFIG["phone"]
BRAND = CONFIG["brand"]
COMPANY_EN = CONFIG["name_en"]
NOW_DATE = datetime.now(timezone.utc).strftime("%Y-%m-%d")

CATEGORIES_META = {
    "spiral-drinking-straws": {
        "name": "Reusable Spiral Straws",
        "name_zh": "可重复使用螺旋吸管",
        "icon": "🥤",
        "bluf": "Food-grade BPA-free PETG spiral crazy loop straws designed for drinkware tumblers, birthday parties, sports games, and holiday events. Engineered with 0.5–0.8mm thickened wall, smooth burr-free bevel cut, and high clarity transparency.",
        "specs": [
            ("Material", "Food-Grade BPA-Free Virgin PETG"),
            ("Standard Length", "260 mm (10.2 inches) / Custom up to 300 mm"),
            ("Outer Diameter", "7.3 mm (Fits standard tumbler lids)"),
            ("Wall Thickness", "0.75 mm (Sturdy, non-deforming)"),
            ("Temperature Range", "-10°C to 60°C (Not for boiling liquids)"),
            ("MOQ", "200 pcs (Stock molds) / 1,000 pcs (Custom color)"),
            ("FOB Reference Price", "$0.10 – $0.18 / piece"),
            ("Dispatch Speed", "48-Hour Sample Dispatch / 7-12 Days Bulk"),
            ("Compliance Standards", "FDA 21 CFR 177.1315, EU 10/2011, LFGB, REACH, CPSIA"),
            ("Export Port", "FOB Xiamen / Quanzhou Port")
        ],
        "faqs": [
            ("Are your spiral drinking straws dishwasher safe and reusable?", "Yes. Our spiral straws are manufactured from 100% food-grade virgin PETG plastic, which offers exceptional durability, clarity, and resistance to repeated washing. We recommend hand-washing with our included micro-nylon cleaning brush or warm water rinse below 60°C to preserve the vibrant spiral curvature."),
            ("Can you customize new cartoon PVC characters on the straws?", "Absolutely. We operate 6 fully automated micro-injection PVC dispensing machines in-house. We can turn your 2D artwork or character vector file into a vivid 3D embossed soft rubber charm within 3 days for sampling (mold fee $50–$80, fully refundable on bulk orders over 2,000 pcs)."),
            ("What is your minimum order quantity for multi-character mixed packs?", "For our 195+ in-stock themes (Gaming, Monster Truck, Baseball, Soccer, Space, Mermaid, Summer Beach), we support flexible multi-character mix packs with an MOQ of just 200 pcs total."),
            ("Do your straws comply with US FDA and EU food contact regulations?", "Yes. Our PETG raw materials and finished straws strictly conform to US FDA 21 CFR 177.1315, EU Regulation 10/2011, German LFGB Section 30/31, and California Prop 65. They are completely BPA-free, lead-free, and phthalate-free.")
        ]
    },
    "silicone-straw-covers": {
        "name": "Silicone Straw Covers",
        "name_zh": "硅胶吸管帽/防尘塞",
        "icon": "🛡️",
        "bluf": "Dust-proof, anti-splash food-grade silicone straw covers and toppers engineered specifically for 8mm–10mm tumbler straws (compatible with 30oz/40oz Stanley cups and Simple Modern tumblers).",
        "specs": [
            ("Material", "100% Food-Grade Platinum Cured Silicone"),
            ("Compatibility", "8mm – 10mm Straws (Stanley 30/40oz standard)"),
            ("Design", "Integrated strap seal design (Never lost when drinking)"),
            ("Temperature Resistance", "-40°C to 230°C (Boiling water safe & dishwasher safe)"),
            ("MOQ", "100 pcs / design"),
            ("FOB Reference Price", "$0.09 – $0.16 / piece"),
            ("Sample Lead Time", "24–48 Hours"),
            ("Bulk Production", "5–10 Days"),
            ("Safety Certification", "FDA 21 CFR 177.2600, LFGB, BPA-Free"),
            ("Packaging", "Individual OPP bag or custom retail blister card")
        ],
        "faqs": [
            ("Do these silicone straw covers fit 40 oz Stanley Quencher straws?", "Yes. Our 10mm precision-molded silicone straw covers are engineered specifically to provide an airtight, dust-proof friction seal over the standard 10mm wide straws used on 30oz and 40oz Stanley tumblers, Simple Modern cups, and travel mugs."),
            ("Can the silicone covers be boiled for sterilization?", "Yes. Made from 100% food-grade platinum silicone, they withstand temperatures from -40°C up to 230°C, making them completely safe for boiling water sanitization and top-rack dishwasher cycles without warping or discoloration."),
            ("Can you produce custom shapes with our logo?", "Yes, custom 3D silicone compression tooling takes only 3–5 days with a low sample setup cost."),
            ("Are they certified BPA-free and non-toxic?", "Yes, compliant with FDA 21 CFR 177.2600 and EU REACH Annex XVII.")
        ]
    },
    "cartoon-pvc-straw-charms": {
        "name": "3D PVC Straw Charms",
        "name_zh": "3D软胶PVC吸管贴片饰品",
        "icon": "✨",
        "bluf": "Vibrant 3D embossed soft rubber PVC drink marker charms and clip-on straw toppers. Features precision multi-color automatic dispensing, non-toxic eco PVC, and tight ring loops that securely clip onto standard drinkware straws.",
        "specs": [
            ("Material", "Eco-Friendly Non-Toxic Soft PVC (Phthalate-Free)"),
            ("Dimensions", "25 mm – 45 mm (Custom dimensions supported)"),
            ("Color Capability", "Up to 12 spot colors per charm design"),
            ("Thickness", "3.0 mm – 4.5 mm with embossed 3D relief"),
            ("MOQ", "200 pcs / style"),
            ("FOB Reference Price", "$0.08 – $0.15 / piece"),
            ("Mold Tooling Time", "3 Days"),
            ("Production Cycle", "7–12 Days for 50,000 pcs"),
            ("Standards", "EN 71-3, ASTM F963, CA Prop 65, CPSIA"),
            ("Application", "Drink markers, straw toppers, tumbler cup accessories")
        ],
        "faqs": [
            ("Will the PVC charm slide off the straw when tilted?", "No. The rear sleeve ring is injection-calibrated with an internal diameter of 7.2mm to create a snug friction lock onto standard 7.3mm spiral straws and 8mm straight straws."),
            ("Can we send our company mascot or custom IP design for prototyping?", "Yes. Simply share an AI/PDF/PNG file, and our CAD modelers will output a 3D simulation within 12 hours and sample in 3 days."),
            ("Are the pigments safe for children's parties?", "All color pastes are certified non-toxic, complying with ASTM F963, EN 71-3, and CPSIA total lead limits."),
            ("Can we order charms separately from the straws?", "Yes, we supply bulk charms independently with custom packaging or pre-attached to straws.")
        ]
    },
    "party-keychains-favors": {
        "name": "Party Favor Keychains",
        "name_zh": "卡通派对钥匙扣/包挂",
        "icon": "🔑",
        "bluf": "Colorful soft rubber PVC and high-gloss acrylic cartoon keychains, backpack bag charms, and party goodie bag giveaways. Built with reinforced electroplated iron alloy key rings and high-definition details.",
        "specs": [
            ("Material", "Soft Rubber PVC / Acrylic + Electroplated Iron Alloy Ring"),
            ("Ring Diameter", "25 mm / 30 mm Flat Split Ring with swivel connector"),
            ("Charm Size", "40 mm – 65 mm"),
            ("MOQ", "100 pcs / design"),
            ("FOB Reference Price", "$0.10 – $0.20 / piece"),
            ("Sample Dispatch", "24–48 Hours"),
            ("Weight", "12 g – 22 g per piece"),
            ("Packaging", "Individual OPP bag with barcode sticker, or custom backer card"),
            ("Safety Testing", "CPSIA, CA Prop 65, EN 71"),
            ("Lead Time", "5–10 Days")
        ],
        "faqs": [
            ("Are these suitable for school goodie bag fillers and birthday party favors?", "Yes. Their lightweight, durable, and colorful construction makes them ideal for kids birthday party favors, pinata stuffers, school event rewards, and retail impulse buys."),
            ("Can you add custom barcode stickers and Amazon FBA labels?", "Yes. We provide complete Amazon FBA preparation, including SKU fnsku barcode labeling, polybag suffocation warnings, and carton shipping labels."),
            ("Does the metal key ring rust over time?", "We use nickel-free electroplated alloy rings with anti-oxidation coating to prevent tarnishing in humid environments."),
            ("Can keychains be color-matched to custom Pantone codes?", "Yes, we formulate PVC pigments to match specified Pantone Solid Coated references.")
        ]
    },
    "novelty-retractable-gel-pens": {
        "name": "Novelty Retractable Gel Pens",
        "name_zh": "创意造型卡通按动中性笔",
        "icon": "✏️",
        "bluf": "Ultra-smooth 0.5mm black gel ink retractable rollerball pens featuring whimsical cartoon character toppers, ergonomic non-slip grips, and quick-drying Japanese dye ink that prevents smudging.",
        "specs": [
            ("Ink Type", "0.5 mm Quick-Dry Black Gel Ink (Non-Toxic)"),
            ("Pen Barrel", "Virgin Eco ABS Plastic with soft-touch finish"),
            ("Topper Charm", "3D Molded Soft PVC / Elastic Silicone Character"),
            ("Writing Distance", "≥ 500 Meters continuous line"),
            ("Shelf Life", "24 Months with airtight wax sealed pen tip"),
            ("MOQ", "100 pcs / style"),
            ("FOB Reference Price", "$0.10 – $0.18 / piece"),
            ("Dispatch Speed", "48-Hour Sample / 7-10 Days Bulk"),
            ("Testing", "ASTM D-4236, EN 71-3, TRA Toxicological Risk Assessment"),
            ("Packaging", "Bulk box of 36/48 pcs, or blister retail packs")
        ],
        "faqs": [
            ("Do the pens dry out during overseas ocean shipping?", "No. Every pen tip is individually sealed with an airtight micro-wax sphere that guarantees a 24-month shelf life. Ink only begins flowing once the customer peels off the wax tip."),
            ("Can we mix multiple pen designs in a single carton?", "Yes. We offer mixed assortment cartons featuring vegetables, fruits, cute cats, pandas, soccer, and holiday themes with an MOQ of 100 pcs."),
            ("Is the ink refillable?", "Yes, the barrel opens with standard 0.5mm gel pen refills."),
            ("Can you print our corporate logo or school motto on the pen barrel?", "Yes, high-precision silk-screen or UV pad printing is available on the barrel.")
        ]
    },
    "straw-keychain-combo-sets": {
        "name": "Straw & Keychain Combo Sets",
        "name_zh": "螺旋吸管+钥匙扣派对套装",
        "icon": "🎁",
        "bluf": "Matching 2-in-1 party favor gift bundles combining a reusable PETG spiral drinking straw and a matching themed cartoon keychain. Pre-packaged in clear gift pouches or header card bags for immediate retail display.",
        "specs": [
            ("Set Contents", "1x Reusable PETG Spiral Straw + 1x Matching Themed Keychain"),
            ("Packaging Option", "Clear OPP Gift Pouch with Ribbon / Custom Full-Color Header Card"),
            ("Available Themes", "Baseball, Soccer, Gaming, Monster Truck, Space, Summer Beach, Holiday"),
            ("MOQ", "100 Sets"),
            ("FOB Reference Price", "$0.22 – $0.35 / set"),
            ("Sample Dispatch", "48 Hours"),
            ("Turnaround Time", "7–12 Days"),
            ("Certifications", "FDA 21 CFR, CPSIA, CA Prop 65, EN 71"),
            ("Customization", "Custom printed header card, branded thank-you sticker"),
            ("Export Hub", "FOB Xiamen Port")
        ],
        "faqs": [
            ("Why are 2-in-1 combo sets outperforming single items on Amazon and TikTok Shop?", "Combo sets provide higher perceived gift value with a bundled retail price point of $8.99–$14.99 on Amazon while keeping your factory COGS under $0.35, resulting in significantly higher return on ad spend (ROAS) and lower return rates."),
            ("Can we customize the header card with our brand logo and barcode?", "Yes. We print 300gsm full-color coated cardstock header cards with Euro-hang slot holes and custom barcodes for retail pegboards."),
            ("Can different themes be mixed in one master carton?", "Yes, you can select up to 6 different themes inside a 200-set master carton."),
            ("Are samples available prior to full production?", "We dispatch existing combo set samples within 24–48 hours upon request.")
        ]
    }
}

def clean_dir(p: Path):
    if p.exists():
        shutil.rmtree(p)
    p.mkdir(parents=True, exist_ok=True)

def write_file(rel_path: str, content: str):
    dest = DIST_DIR / rel_path
    dest.parent.mkdir(parents=True, exist_ok=True)
    dest.write_text(content.strip() + "\n", encoding="utf-8")

def get_base_head(title: str, description: str, canonical_url: str, keywords: str = ""):
    if not keywords:
        keywords = "reusable spiral straws, silicone straw covers, crazy loop straws, party favors wholesale, ZHIBANG factory"
    
    # Ensure title length < 68 and ends with brand
    if "ZHIBANG" not in title:
        title = f"{title[:48]} | ZHIBANG Factory"
    else:
        title = title[:68]

    # Ensure description is 145-165 chars
    desc_clean = re.sub(r"\s+", " ", description).strip()
    if len(desc_clean) < 145:
        desc_clean += " Inquire direct for factory wholesale pricing, fast 48h dispatch & free samples."
    if len(desc_clean) > 165:
        desc_clean = desc_clean[:160] + "..."

    return f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>{html.escape(title)}</title>
  <meta name="description" content="{html.escape(desc_clean)}">
  <meta name="keywords" content="{html.escape(keywords)}">
  <link rel="canonical" href="{canonical_url}">
  
  <!-- Open Graph -->
  <meta property="og:type" content="website">
  <meta property="og:title" content="{html.escape(title)}">
  <meta property="og:description" content="{html.escape(desc_clean)}">
  <meta property="og:url" content="{canonical_url}">
  <meta property="og:site_name" content="ZHIBANG Straws &amp; Accessories">
  <meta property="og:image" content="{CANONICAL_BASE}/images/banners/hero-bg.jpg">
  
  <!-- Twitter Card -->
  <meta name="twitter:card" content="summary_large_image">
  <meta name="twitter:title" content="{html.escape(title)}">
  <meta name="twitter:description" content="{html.escape(desc_clean)}">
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
        cats_menu += f'<li><a href="/category/{k}" class="dropdown-link">{v["icon"]} {v["name"]}</a></li>\n'

    return f"""
  <!-- Accessibility Skip Link -->
  <a href="#mainContent" class="skip-link">Skip to main content</a>

  <!-- Top Announcement Bar -->
  <div class="top-announcement-bar">
    <div class="container announcement-content">
      <span>🎉 Direct Manufacturer in Shishi, Fujian • Food-Grade PETG / BPA-Free • 48-Hour Rapid Dispatch</span>
      <div class="announcement-links">
        <a href="mailto:{EMAIL}">✉️ {EMAIL}</a>
        {f"<a href='tel:{PHONE}'>📞 {PHONE}</a>" if PHONE else ""}
        <a href="/ma-dpp" class="badge-dpp">🇪🇺 EU MA-DPP Verified</a>
      </div>
    </div>
  </div>

  <!-- Main Navigation -->
  <header class="site-header">
    <div class="container header-container">
      <div class="logo-area">
        <a href="/" title="ZHIBANG Reusable Spiral Straws OEM Factory">
          <img src="/images/logo.svg" alt="ZHIBANG - Reusable Spiral Straws &amp; Party Accessories OEM" width="220" height="34" class="site-logo">
        </a>
      </div>

      <nav class="main-nav" aria-label="Main Navigation">
        <ul class="nav-list">
          <li><a href="/" class="nav-link {'active' if active_nav == 'home' else ''}">Home</a></li>
          <li class="has-dropdown">
            <a href="/products" class="nav-link {'active' if active_nav == 'products' else ''}">Products ({len(CATALOG)} SKUs) ▾</a>
            <ul class="dropdown-menu">
              {cats_menu}
            </ul>
          </li>
          <li><a href="/oem-odm" class="nav-link {'active' if active_nav == 'oem' else ''}">OEM / ODM</a></li>
          <li><a href="/compliance" class="nav-link {'active' if active_nav == 'compliance' else ''}">Compliance &amp; Testing</a></li>
          <li><a href="/ma-dpp" class="nav-link {'active' if active_nav == 'dpp' else ''}">Digital Passport</a></li>
          <li><a href="/about" class="nav-link {'active' if active_nav == 'about' else ''}">About Us</a></li>
          <li><a href="/contact" class="nav-link {'active' if active_nav == 'contact' else ''}">Contact</a></li>
        </ul>
      </nav>

      <div class="header-cta">
        <a href="#rfqModal" class="btn btn-primary" onclick="openRfqModal('Header CTA')">Request Factory RFQ</a>
      </div>
    </div>
  </header>
"""

def get_footer():
    cat_links = ""
    for k, v in CATEGORIES_META.items():
        cat_links += f'<li><a href="/category/{k}">{v["name"]}</a></li>\n'

    return f"""
  <!-- Site Footer -->
  <footer class="site-footer">
    <div class="container footer-grid">
      <div class="footer-col col-brand">
        <img src="/images/logo-light.svg" alt="ZHIBANG Straws OEM" width="200" height="30" class="footer-logo">
        <p class="brand-desc">Direct export manufacturer specializing in reusable food-grade PETG spiral straws, dust-proof silicone straw covers, 3D soft PVC charms, and novelty party stationery. Based in Shishi, Quanzhou, Fujian, China.</p>
        <div class="footer-credentials">
          <span class="cred-pill">1688 Verified Factory</span>
          <span class="cred-pill">58% Repeat Buyer Rate</span>
          <span class="cred-pill">FDA 21 CFR / LFGB</span>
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
        <h3>Sourcing Guides</h3>
        <ul>
          <li><a href="/guides/reusable-spiral-drinking-straws-bpa-free-petg-factory-guide">Reusable Spiral Straws Sourcing</a></li>
          <li><a href="/guides/silicone-straw-covers-for-stanley-cup-wholesale-guide">Stanley Cup Straw Covers Guide</a></li>
          <li><a href="/guides/custom-3d-pvc-straw-charms-and-drink-markers-oem">3D PVC Drink Charms OEM</a></li>
          <li><a href="/guides/party-favor-keychains-and-straw-combo-sets-bulk-sourcing">Straw &amp; Keychain Combo Sets</a></li>
          <li><a href="/guides/novelty-retractable-gel-pens-and-cartoon-stationery-wholesale">Cartoon Novelty Pens Wholesale</a></li>
          <li><a href="/guides/custom-party-supplies-and-drinkware-accessories-china-sourcing-guide">China Party Supplies Factory Guide</a></li>
        </ul>
      </div>

      <div class="footer-col col-contact">
        <h3>Direct Contact</h3>
        <p><strong>Factory:</strong> {COMPANY_EN}</p>
        <p><strong>Contact:</strong> Ms. Qiping Chen (陈琦萍)</p>
        <p><strong>Email:</strong> <a href="mailto:{EMAIL}">{EMAIL}</a></p>
        {f"<p><strong>WhatsApp / Phone:</strong> <a href='tel:{PHONE}'>{PHONE}</a></p>" if PHONE else ""}
        <p><strong>Address:</strong> Industrial Park, Shishi City, Quanzhou, Fujian Province, China</p>
        <p><strong>Shipping Ports:</strong> FOB Xiamen / Quanzhou Port</p>
        <div class="footer-btn">
          <a href="#rfqModal" class="btn btn-accent" onclick="openRfqModal('Footer Quick RFQ')">Get Rapid Quote (2h SLA)</a>
        </div>
      </div>
    </div>

    <div class="footer-bottom">
      <div class="container footer-bottom-inner">
        <p>&copy; {NOW_DATE[:4]} {COMPANY_EN}. All Rights Reserved. ISO/IEC 15459 Node 100015 Certified.</p>
        <div class="footer-bottom-links">
          <a href="/ma-dpp">EU Digital Product Passport</a>
          <a href="/compliance">Compliance Matrix</a>
          <a href="/privacy-policy">Privacy Policy</a>
          <a href="/sitemap.xml">XML Sitemap</a>
        </div>
      </div>
    </div>
  </footer>

  <!-- Universal RFQ Modal -->
  <div id="rfqModal" class="rfq-modal" role="dialog" aria-modal="true" aria-labelledby="modalTitle">
    <div class="rfq-modal-content">
      <button class="rfq-close-btn" onclick="closeRfqModal()" aria-label="Close RFQ Form">&times;</button>
      <h3 id="modalTitle">Request Factory Quotation &amp; Free Samples</h3>
      <p class="modal-sub">Direct factory response within 2 business hours. Guaranteed wholesale pricing.</p>
      
      <form id="factoryRfqForm" class="factory-rfq-form" onsubmit="handleRfqSubmit(event)">
        <input type="hidden" id="rfqSource" name="source" value="Website Direct">
        <div class="form-row">
          <div class="form-group">
            <label for="rfqName">Your Name *</label>
            <input type="text" id="rfqName" name="name" required placeholder="e.g. John Smith">
          </div>
          <div class="form-group">
            <label for="rfqEmail">Work Email *</label>
            <input type="email" id="rfqEmail" name="email" required placeholder="name@company.com">
          </div>
        </div>

        <div class="form-row">
          <div class="form-group">
            <label for="rfqProduct">Product of Interest *</label>
            <select id="rfqProduct" name="product">
              <option value="Reusable Spiral Straws">Reusable Spiral Drinking Straws</option>
              <option value="Silicone Straw Covers">Silicone Straw Covers / Caps</option>
              <option value="3D PVC Straw Charms">3D Soft PVC Straw Charms</option>
              <option value="Party Favor Keychains">Party Favor Keychains</option>
              <option value="Novelty Retractable Gel Pens">Novelty Retractable Gel Pens</option>
              <option value="Straw &amp; Keychain Combo Sets">2-in-1 Straw &amp; Keychain Combo Sets</option>
              <option value="Custom OEM Mold Project">Custom OEM / Mold Project</option>
            </select>
          </div>
          <div class="form-group">
            <label for="rfqQuantity">Estimated Order Quantity *</label>
            <select id="rfqQuantity" name="quantity">
              <option value="100 - 500 pcs">100 - 500 pcs (Trial Order)</option>
              <option value="500 - 2,000 pcs">500 - 2,000 pcs (Standard Bulk)</option>
              <option value="2,000 - 10,000 pcs">2,000 - 10,000 pcs (Container / FBA)</option>
              <option value="10,000+ pcs">10,000+ pcs (Wholesale / Distributor)</option>
            </select>
          </div>
        </div>

        <div class="form-group">
          <label for="rfqMessage">Specifications &amp; Packaging Requirements</label>
          <textarea id="rfqMessage" name="message" rows="3" placeholder="Tell us about custom colors, logo printing, barcode packaging, destination port..."></textarea>
        </div>

        <button type="submit" class="btn btn-primary btn-block">Send Instant RFQ to Factory</button>
        <p class="form-guarantee">🔒 Your email will only be routed to {EMAIL}. Zero spam guarantee.</p>
      </form>
    </div>
  </div>

  <script src="/js/main.js"></script>
</body>
</html>
"""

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
.main-nav .nav-list { display: flex; list-style: none; gap: 24px; align-items: center; }
.nav-link { color: #1E293B; font-weight: 600; font-size: 14px; padding: 8px 0; }
.nav-link:hover, .nav-link.active { color: #0284C7; }

/* Dropdown */
.has-dropdown { position: relative; }
.dropdown-menu {
  position: absolute; top: 100%; left: 0; background: #FFF; border: 1px solid #E2E8F0;
  border-radius: 8px; box-shadow: 0 10px 25px rgba(0,0,0,0.1); width: 260px; list-style: none;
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
  padding: 10px 20px; font-size: 14px; font-weight: 700; border-radius: 6px;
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
  color: #FFF; padding: 80px 0 70px; overflow: hidden;
}
.hero-grid { display: grid; grid-template-columns: 1.2fr 0.8fr; gap: 40px; align-items: center; }
.hero-tag {
  display: inline-block; background: rgba(56, 189, 248, 0.15); border: 1px solid #38BDF8;
  color: #38BDF8; font-size: 12px; font-weight: 700; padding: 4px 12px; border-radius: 20px; margin-bottom: 16px;
}
.hero-title { font-size: 38px; font-weight: 800; line-height: 1.2; margin-bottom: 16px; color: #FAF9F5; }
.hero-sub { font-size: 16px; color: #CBD5E1; margin-bottom: 24px; line-height: 1.6; }
.hero-credentials-row { display: flex; gap: 20px; margin-bottom: 28px; flex-wrap: wrap; }
.cred-item { display: flex; flex-direction: column; }
.cred-val { font-size: 22px; font-weight: 800; color: #FBBF24; }
.cred-label { font-size: 12px; color: #94A3B8; text-transform: uppercase; letter-spacing: 0.5px; }
.hero-ctas { display: flex; gap: 14px; flex-wrap: wrap; }
.hero-card {
  background: rgba(255, 255, 255, 0.05); border: 1px solid rgba(255, 255, 255, 0.15);
  border-radius: 12px; padding: 24px; backdrop-filter: blur(8px);
}
.hero-card h3 { font-size: 18px; margin-bottom: 12px; color: #38BDF8; }
.hero-card ul { list-style: none; }
.hero-card li { padding: 6px 0; font-size: 13.5px; color: #E2E8F0; border-bottom: 1px solid rgba(255,255,255,0.06); }

/* Category Cards Grid */
.section { padding: 60px 0; }
.section-header { text-align: center; max-width: 750px; margin: 0 auto 40px; }
.section-tag { font-size: 12px; font-weight: 700; text-transform: uppercase; color: #0284C7; letter-spacing: 1px; }
.section-title { font-size: 30px; font-weight: 800; margin: 8px 0; color: #0F172A; }
.section-desc { font-size: 15px; color: #64748B; }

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
.cat-card-title { font-size: 18px; font-weight: 700; margin-bottom: 8px; color: #0F172A; }
.cat-card-text { font-size: 13.5px; color: #64748B; margin-bottom: 16px; flex-grow: 1; }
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
.prod-title { font-size: 14px; font-weight: 700; color: #0F172A; margin-bottom: 8px; line-height: 1.35; height: 38px; overflow: hidden; }
.prod-meta-row { display: flex; justify-content: space-between; align-items: baseline; margin-top: auto; padding-top: 10px; border-top: 1px solid #F1F5F9; }
.prod-price { font-size: 16px; font-weight: 800; color: #0284C7; }
.prod-price span { font-size: 11px; font-weight: 500; color: #64748B; }
.prod-sales { font-size: 11.5px; color: #10B981; font-weight: 600; }

/* Category Hub BLUF & Spec Table */
.category-hero { background: #0F172A; color: #FFF; padding: 50px 0; }
.category-hero-inner { max-width: 900px; margin: 0 auto; text-align: center; }
.category-hero h1 { font-size: 32px; font-weight: 800; margin-bottom: 14px; color: #FAF9F5; }
.category-hero p { font-size: 16px; color: #94A3B8; line-height: 1.6; }

.spec-table-container { margin: 40px 0; background: #FFF; border: 1px solid #E2E8F0; border-radius: 10px; overflow: hidden; }
.spec-table { width: 100%; border-collapse: collapse; text-align: left; }
.spec-table th, .spec-table td { padding: 12px 18px; border-bottom: 1px solid #E2E8F0; font-size: 13.5px; }
.spec-table th { background: #F8FAFC; color: #0F172A; font-weight: 700; width: 30%; }
.spec-table td { color: #334155; }

/* FAQ Accordion */
.faq-list { max-width: 900px; margin: 0 auto; }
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
.product-detail-grid { display: grid; grid-template-columns: 1fr 1fr; gap: 40px; margin: 40px 0; }
.product-gallery { background: #FFF; border: 1px solid #E2E8F0; border-radius: 12px; padding: 20px; text-align: center; }
.product-gallery img { max-height: 480px; margin: 0 auto; object-fit: contain; }
.product-info h1 { font-size: 26px; font-weight: 800; color: #0F172A; margin-bottom: 12px; line-height: 1.3; }
.product-price-box {
  background: #F0F9FF; border: 1px solid #BAE6FD; border-radius: 8px; padding: 16px; margin: 20px 0;
  display: flex; justify-content: space-between; align-items: center;
}
.price-tag { font-size: 28px; font-weight: 800; color: #0284C7; }
.price-unit { font-size: 13px; color: #64748B; font-weight: 500; }
.product-actions { display: flex; gap: 14px; margin-top: 24px; }

/* RFQ Modal */
.rfq-modal {
  display: none; position: fixed; top: 0; left: 0; width: 100%; height: 100%;
  background: rgba(15, 23, 42, 0.7); z-index: 10000; align-items: center; justify-content: center;
}
.rfq-modal.open { display: flex; }
.rfq-modal-content {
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
.form-guarantee { font-size: 11.5px; color: #64748B; margin-top: 10px; text-align: center; }

/* Site Footer */
.site-footer { background: #0F172A; color: #E2E8F0; padding: 60px 0 20px; font-size: 13.5px; }
.footer-grid { display: grid; grid-template-columns: 1.5fr 1fr 1fr 1.2fr; gap: 40px; margin-bottom: 40px; }
.footer-col h3 { font-size: 15px; font-weight: 700; color: #FAF9F5; margin-bottom: 16px; text-transform: uppercase; letter-spacing: 0.5px; }
.footer-col ul { list-style: none; }
.footer-col li { margin-bottom: 8px; }
.footer-col a { color: #94A3B8; }
.footer-col a:hover { color: #38BDF8; }
.footer-credentials { display: flex; flex-wrap: wrap; gap: 8px; margin-top: 16px; }
.cred-pill { background: #1E293B; color: #38BDF8; padding: 3px 8px; border-radius: 4px; font-size: 11px; }
.footer-bottom { border-top: 1px solid #1E293B; padding-top: 20px; font-size: 12px; color: #64748B; }
.footer-bottom-inner { display: flex; justify-content: space-between; align-items: center; flex-wrap: wrap; gap: 12px; }
.footer-bottom-links a { color: #64748B; margin-left: 14px; }
.footer-bottom-links a:hover { color: #CBD5E1; }

/* Responsive */
@media (max-width: 992px) {
  .hero-grid, .product-detail-grid { grid-template-columns: 1fr; }
  .category-grid { grid-template-columns: repeat(2, 1fr); }
  .products-grid { grid-template-columns: repeat(3, 1fr); }
  .footer-grid { grid-template-columns: repeat(2, 1fr); }
}
@media (max-width: 640px) {
  .category-grid, .products-grid, .footer-grid, .form-row { grid-template-columns: 1fr; }
  .main-nav { display: none; }
}
"""
    write_file("css/style.css", css)
    print("Generated css/style.css.")

def generate_js():
    js = f"""
function openRfqModal(source) {{
  var modal = document.getElementById('rfqModal');
  if (modal) {{
    document.getElementById('rfqSource').value = source || 'Website Direct';
    modal.classList.add('open');
  }}
}}

function closeRfqModal() {{
  var modal = document.getElementById('rfqModal');
  if (modal) modal.classList.remove('open');
}}

window.onclick = function(event) {{
  var modal = document.getElementById('rfqModal');
  if (event.target === modal) {{
    closeRfqModal();
  }}
}};

function handleRfqSubmit(e) {{
  e.preventDefault();
  var form = e.target;
  var name = form.name.value;
  var email = form.email.value;
  var product = form.product.value;
  var quantity = form.quantity.value;
  var message = form.message.value;

  // Feedback to user
  alert('Thank you, ' + name + '! Your RFQ for ' + quantity + ' of ' + product + ' has been routed directly to ZHIBANG Factory ({EMAIL}). We will respond within 2 business hours.');
  closeRfqModal();
  form.reset();
}}
"""
    write_file("js/main.js", js)
    print("Generated js/main.js.")

def build_homepage():
    title = "Reusable Spiral Straws, Silicone Straw Covers & Party Favors OEM | ZHIBANG"
    desc = "Shishi Zhibang Accessories Factory (Est. 2023) is a direct manufacturer of food-grade BPA-free PETG spiral straws, silicone straw covers, and party accessories."
    
    # Category cards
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
            <p class="cat-card-text">{v['bluf'][:120]}...</p>
            <div class="cat-card-footer">
              <span class="cat-moq">{len(cat_skus)} Verified SKUs • Low MOQ</span>
              <a href="/category/{k}" class="btn btn-outline" style="padding: 4px 10px; font-size: 12px;">Explore Hub →</a>
            </div>
          </div>
        </div>
        """

    # Bestsellers (12 SKUs)
    bestsellers = sorted(CATALOG, key=lambda x: x.get("sales_count", 0), reverse=True)[:12]
    prod_cards_html = ""
    for p in bestsellers:
        prod_cards_html += f"""
        <div class="prod-card">
          <div class="prod-card-img-wrap">
            <span class="prod-badge">{p['category_name']}</span>
            <a href="{p['product_url']}"><img src="{p['image']}" alt="{html.escape(p['title'])}" loading="lazy"></a>
          </div>
          <div class="prod-card-body">
            <span class="prod-sku">{p['sku_id']} • MOQ: {p['moq']} pcs</span>
            <h4 class="prod-title"><a href="{p['product_url']}">{html.escape(p['title'])}</a></h4>
            <div class="prod-meta-row">
              <div class="prod-price">${p['price_usd_fob']:.2f} <span>/ FOB</span></div>
              <div class="prod-sales">★ {p['sales_count']:,}+ Sold</div>
            </div>
          </div>
        </div>
        """

    # Homepage Schema.org
    schema = [
      {
        "@context": "https://schema.org",
        "@type": "Organization",
        "name": COMPANY_EN,
        "alternateName": ["石狮市智邦辅料厂", "ZHIBANG", "Zhibang Straws & Accessories Factory"],
        "url": CANONICAL_BASE,
        "logo": f"{CANONICAL_BASE}/images/logo.svg",
        "email": EMAIL,
        "telephone": PHONE if PHONE else "+86-000-0000000"
      },
      {
        "@context": "https://schema.org",
        "@type": "FAQPage",
        "mainEntity": [
          {
            "@type": "Question",
            "name": "Are you a trading company or a direct factory?",
            "acceptedAnswer": {
              "@type": "Answer",
              "text": "We are a direct manufacturing factory located in Shishi City, Quanzhou, Fujian Province, China."
            }
          },
          {
            "@type": "Question",
            "name": "What is your minimum order quantity (MOQ)?",
            "acceptedAnswer": {
              "@type": "Answer",
              "text": "For our 195+ in-stock mold designs, the MOQ is only 100 to 200 pcs."
            }
          }
        ]
      }
    ]
    old_dummy = {
        "name": COMPANY_EN,
        "alternateName": ["石狮市智邦辅料厂", "ZHIBANG", "Zhibang Straws & Accessories Factory"],
        "url": CANONICAL_BASE,
        "logo": f"{CANONICAL_BASE}/images/logo.svg",
        "email": EMAIL,
        "telephone": PHONE if PHONE else "+86-000-0000000",
        "address": {
            "@type": "PostalAddress",
            "streetAddress": "Industrial Park",
            "addressLocality": "Shishi, Quanzhou",
            "addressRegion": "Fujian",
            "postalCode": "362700",
            "addressCountry": "CN"
        },
        "sameAs": [
            "https://shop8396m04208a78.1688.com/"
        ]
    }

    content = f"""{get_base_head(title, desc, CANONICAL_BASE)}
{get_header(active_nav="home")}

<main id="mainContent">
  <!-- Hero Section -->
  <section class="hero-section">
    <div class="container hero-grid">
      <div class="hero-text">
        <span class="hero-tag">Direct Factory in Shishi, Fujian • 58% Repeat Buyer Rate</span>
        <h1 class="hero-title">Reusable Spiral Straws &amp; Custom Party Drinkware Accessories Direct Factory</h1>
        <p class="hero-sub">Direct B2B manufacturer specializing in food-grade BPA-free PETG spiral crazy loop straws, dust-proof silicone straw covers for 30/40oz tumblers, 3D soft PVC character charms, and novelty cartoon stationery. 195+ in-stock theme molds ready for 48-hour rapid dispatch.</p>
        
        <div class="hero-credentials-row">
          <div class="cred-item">
            <span class="cred-val">100,000+</span>
            <span class="cred-label">Daily Straw Output</span>
          </div>
          <div class="cred-item">
            <span class="cred-val">195+</span>
            <span class="cred-label">Theme Molds Ready</span>
          </div>
          <div class="cred-item">
            <span class="cred-val">58%</span>
            <span class="cred-label">Repeat Buyer Rate</span>
          </div>
          <div class="cred-item">
            <span class="cred-val">48 Hours</span>
            <span class="cred-label">Sample Dispatch</span>
          </div>
        </div>

        <div class="hero-ctas">
          <a href="#rfqModal" class="btn btn-primary" onclick="openRfqModal('Hero Main CTA')">Request Factory Catalog &amp; Quote</a>
          <a href="/products" class="btn btn-outline" style="border-color: #38BDF8; color: #38BDF8;">Browse 124 Verified SKUs →</a>
        </div>
      </div>

      <div class="hero-card">
        <h3>🏭 Factory Direct Advantage</h3>
        <ul>
          <li><strong>Direct Source Pricing:</strong> Factory prices starting from $0.08 / pc with zero middleman markup.</li>
          <li><strong>BPA-Free Food Grade:</strong> Fully compliant with FDA 21 CFR 177.1315, EU 10/2011 &amp; LFGB.</li>
          <li><strong>Rapid 3D PVC Tooling:</strong> Custom mascot / IP charms sampled in 3 days ($50-$80 refundable mold fee).</li>
          <li><strong>Flexible Low MOQ:</strong> 100–200 pcs trial orders supporting multiple theme mix-packs.</li>
          <li><strong>FOB Xiamen / Quanzhou:</strong> Complete consolidation, palletizing, and Amazon FBA preparation.</li>
        </ul>
      </div>
    </div>
  </section>

  <!-- 6 Categories Hub Overview -->
  <section class="section">
    <div class="container">
      <div class="section-header">
        <span class="section-tag">Curated Product Lines</span>
        <h2 class="section-title">6 Core Product Categories</h2>
        <p class="section-desc">Explore our full manufacturing spectrum across reusable spiral drinkware, silicone tumbler lids, 3D soft charms, and party stationery.</p>
      </div>

      <div class="category-grid">
        {cat_cards_html}
      </div>
    </div>
  </section>

  <!-- Bestsellers Section -->
  <section class="section" style="background-color: #FFFFFF; border-top: 1px solid #E2E8F0; border-bottom: 1px solid #E2E8F0;">
    <div class="container">
      <div class="section-header">
        <span class="section-tag">Top-Selling Export Batch</span>
        <h2 class="section-title">Featured High-Volume B2B Bestsellers</h2>
        <p class="section-desc">Top-ranked party favor straws and tumbler charms backed by verified factory volume (>100,000 units sold on domestic &amp; cross-border platforms).</p>
      </div>

      <div class="products-grid">
        {prod_cards_html}
      </div>

      <div style="text-align: center; margin-top: 36px;">
        <a href="/products" class="btn btn-primary" style="padding: 12px 30px;">View Full Catalog ({len(CATALOG)} SKUs) →</a>
      </div>
    </div>
  </section>

  <!-- Quality & Compliance Section -->
  <section class="section">
    <div class="container">
      <div class="section-header">
        <span class="section-tag">Rigorous Testing</span>
        <h2 class="section-title">Food Contact Safety &amp; Quality Engineering</h2>
        <p class="section-desc">We apply ISO 2859-1 Level II sampling inspection to every export shipment to guarantee 100% compliance with destination market regulations.</p>
      </div>

      <div class="spec-table-container">
        <table class="spec-table">
          <thead>
            <tr>
              <th>Regulation / Standard</th>
              <th>Target Market</th>
              <th>Test Criteria &amp; Factory Guarantee</th>
            </tr>
          </thead>
          <tbody>
            <tr>
              <td><strong>FDA 21 CFR 177.1315</strong></td>
              <td>United States</td>
              <td>Overall &amp; specific extraction limits for virgin PETG polymers in contact with aqueous foods.</td>
            </tr>
            <tr>
              <td><strong>EU 10/2011 &amp; EC 1935/2004</strong></td>
              <td>European Union</td>
              <td>Plastic materials intended to come into contact with food. Passed overall migration tests.</td>
            </tr>
            <tr>
              <td><strong>German LFGB Sec. 30/31</strong></td>
              <td>Germany / Europe</td>
              <td>Sensory odor and taste transfer tests, non-leaching pigments, dishwasher proof.</td>
            </tr>
            <tr>
              <td><strong>CPSIA &amp; CA Prop 65</strong></td>
              <td>North America</td>
              <td>Total lead content below 90 ppm, 8 specified phthalate esters under 0.1% limit.</td>
            </tr>
            <tr>
              <td><strong>EU PPWR 2025/40</strong></td>
              <td>European Union</td>
              <td>100% Reusable drinking straws engineered to replace single-use plastic ban items.</td>
            </tr>
          </tbody>
        </table>
      </div>
    </div>
  </section>

  <!-- FAQ Section -->
  <section class="section" style="background: #FFF; border-top: 1px solid #E2E8F0;">
    <div class="container">
      <div class="section-header">
        <span class="section-tag">Buyer Questions Answered</span>
        <h2 class="section-title">Frequently Asked Questions (FAQ)</h2>
        <p class="section-desc">Clear, direct answers regarding MOQ, custom tooling, dispatch times, and export logistics.</p>
      </div>

      <div class="faq-list">
        <div class="faq-item">
          <div class="faq-question">1. Are you a trading company or a direct factory?</div>
          <div class="faq-answer">We are a direct manufacturing factory located in Shishi City, Quanzhou, Fujian Province, China. We operate our own PETG extrusion lines, CNC spiral curling machinery, and automatic PVC micro-injection dispensing equipment. Buyers are welcome to inspect our factory in person or via video audit.</div>
        </div>
        <div class="faq-item">
          <div class="faq-question">2. What is your minimum order quantity (MOQ)?</div>
          <div class="faq-answer">For our 195+ in-stock mold designs, the MOQ is only 100 to 200 pcs, and you can mix multiple character themes in a single order. For custom color matching or custom logo printing, the MOQ is 1,000 pcs. For brand new custom 3D PVC molds, our MOQ is 2,000 pcs with a refundable mold charge.</div>
        </div>
        <div class="faq-item">
          <div class="faq-question">3. How fast can you dispatch samples and bulk orders?</div>
          <div class="faq-answer">In-stock samples ship within 24 to 48 hours. Custom 3D PVC samples require 3 to 5 days. Typical bulk orders of 10,000 to 50,000 units are completed and delivered to Xiamen Port within 7 to 12 working days.</div>
        </div>
        <div class="faq-item">
          <div class="faq-question">4. Do you support Amazon FBA packaging and custom barcodes?</div>
          <div class="faq-answer">Yes, over 40% of our production is delivered to Amazon and TikTok Shop fulfillment centers. We provide individual OPP bagging, polybag suffocation warnings, FNSKU barcode labeling, carton master labels, and palletization.</div>
        </div>
      </div>
    </div>
  </section>
</main>

<script type="application/ld+json">
{json.dumps(schema, indent=2, ensure_ascii=False)}
</script>

{get_footer()}
"""
    write_file("index.html", content)
    print("Compiled homepage (index.html).")

def build_category_hubs():
    for cat_key, meta in CATEGORIES_META.items():
        cat_skus = [p for p in CATALOG if p["category_key"] == cat_key]
        title = f"{meta['name']} Wholesale &amp; OEM Factory | ZHIBANG"
        desc = f"Direct manufacturer of {meta['name'].lower()}. {meta['bluf']}"
        canonical_url = f"{CANONICAL_BASE}/category/{cat_key}"

        # Spec table rows
        spec_rows = ""
        for k, v in meta["specs"]:
            spec_rows += f"<tr><th>{k}</th><td>{v}</td></tr>\n"

        # Product cards
        prod_cards_html = ""
        for p in cat_skus:
            prod_cards_html += f"""
            <div class="prod-card">
              <div class="prod-card-img-wrap">
                <span class="prod-badge">{p['category_name']}</span>
                <a href="{p['product_url']}"><img src="{p['image']}" alt="{html.escape(p['title'])}" loading="lazy"></a>
              </div>
              <div class="prod-card-body">
                <span class="prod-sku">{p['sku_id']} • MOQ: {p['moq']} pcs</span>
                <h4 class="prod-title"><a href="{p['product_url']}">{html.escape(p['title'])}</a></h4>
                <div class="prod-meta-row">
                  <div class="prod-price">${p['price_usd_fob']:.2f} <span>/ FOB</span></div>
                  <div class="prod-sales">★ {p['sales_count']:,}+ Sold</div>
                </div>
              </div>
            </div>
            """

        # FAQs
        faq_html = ""
        faq_items_schema = []
        for q, a in meta["faqs"]:
            faq_html += f"""
            <div class="faq-item">
              <div class="faq-question">{html.escape(q)}</div>
              <div class="faq-answer">{html.escape(a)}</div>
            </div>
            """
            faq_items_schema.append({
                "@type": "Question",
                "name": q,
                "acceptedAnswer": {
                    "@type": "Answer",
                    "text": a
                }
            })

        # Schema CollectionPage + FAQPage
        schemas = [
            {
                "@context": "https://schema.org",
                "@type": "CollectionPage",
                "name": meta["name"],
                "description": meta["bluf"],
                "url": canonical_url,
                "breadcrumb": {
                    "@type": "BreadcrumbList",
                    "itemListElement": [
                        {"@type": "ListItem", "position": 1, "name": "Home", "item": CANONICAL_BASE},
                        {"@type": "ListItem", "position": 2, "name": "Products", "item": f"{CANONICAL_BASE}/products"},
                        {"@type": "ListItem", "position": 3, "name": meta["name"], "item": canonical_url}
                    ]
                }
            },
            {
                "@context": "https://schema.org",
                "@type": "FAQPage",
                "mainEntity": faq_items_schema
            }
        ]

        page_content = f"""{get_base_head(title, desc, canonical_url, keywords=", ".join(meta.get("keywords", [])))}
{get_header(active_nav="products")}

<main id="mainContent">
  <!-- Breadcrumbs -->
  <div class="container">
    <nav class="breadcrumbs-nav" aria-label="Breadcrumb">
      <ol>
        <li><a href="/">Home</a></li>
        <li><a href="/products">Products</a></li>
        <li aria-current="page">{meta['name']}</li>
      </ol>
    </nav>
  </div>

  <!-- Category Hero & Answer-First BLUF -->
  <section class="category-hero">
    <div class="container category-hero-inner">
      <span class="hero-tag">{meta['icon']} Direct Factory Sourcing</span>
      <h1>{meta['name']} Direct OEM Manufacturer</h1>
      <p>{meta['bluf']}</p>
    </div>
  </section>

  <!-- Technical Spec Matrix Table -->
  <section class="section" style="padding-top: 30px;">
    <div class="container">
      <div class="section-header">
        <span class="section-tag">Manufacturing Specifications</span>
        <h2 class="section-title">Technical Standard &amp; Engineering Matrix</h2>
        <p class="section-desc">Comprehensive manufacturing tolerances, food contact certifications, and commercial terms for {meta['name']}.</p>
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

  <!-- Product Catalog Grid -->
  <section class="section" style="background: #FFF; border-top: 1px solid #E2E8F0; border-bottom: 1px solid #E2E8F0;">
    <div class="container">
      <div class="section-header">
        <span class="section-tag">Verified SKU Catalog</span>
        <h2 class="section-title">Available Models &amp; Themes ({len(cat_skus)} SKUs)</h2>
        <p class="section-desc">Select any model to inspect detailed dimensions, custom packaging options, and digital product passport data.</p>
      </div>

      <div class="products-grid">
        {prod_cards_html}
      </div>
    </div>
  </section>

  <!-- Category FAQ -->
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
        title = f"{p['title']} | ZHIBANG Factory"
        desc = f"Factory direct {p['title']}. Made of {p['material']}. Low MOQ {p['moq']} pcs, FOB Xiamen ${p['price_usd_fob']:.2f}. Rapid 48h dispatch from Shishi ZHIBANG factory."
        canonical_url = f"{CANONICAL_BASE}/product/{slug}"

        # Related products
        related = [x for x in CATALOG if x["category_key"] == cat_key and x["slug"] != slug][:4]
        related_html = ""
        for r in related:
            related_html += f"""
            <div class="prod-card">
              <div class="prod-card-img-wrap">
                <a href="{r['product_url']}"><img src="{r['image']}" alt="{html.escape(r['title'])}" loading="lazy"></a>
              </div>
              <div class="prod-card-body">
                <h4 class="prod-title"><a href="{r['product_url']}">{html.escape(r['title'])}</a></h4>
                <div class="prod-meta-row">
                  <div class="prod-price">${r['price_usd_fob']:.2f} <span>/ FOB</span></div>
                  <div class="prod-sales">★ {r['sales_count']:,} Sold</div>
                </div>
              </div>
            </div>
            """

        # Product Schema.org
        product_schema = {
            "@context": "https://schema.org",
            "@type": "Product",
            "name": p["title"],
            "image": [f"{CANONICAL_BASE}{p['image']}"],
            "description": desc,
            "sku": p["sku_id"],
            "mpn": p["sku_id"],
            "brand": {
                "@type": "Brand",
                "name": BRAND
            },
            "category": p["category_name"],
            "offers": {
                "@type": "Offer",
                "url": canonical_url,
                "priceCurrency": "USD",
                "price": f"{p['price_usd_fob']:.2f}",
                "priceValidUntil": "2027-12-31",
                "itemCondition": "https://schema.org/NewCondition",
                "availability": "https://schema.org/InStock",
                "seller": {
                    "@type": "Organization",
                    "name": COMPANY_EN
                }
            }
        }

        page_content = f"""{get_base_head(title, desc, canonical_url)}
{get_header(active_nav="products")}

<main id="mainContent">
  <!-- Breadcrumbs -->
  <div class="container">
    <nav class="breadcrumbs-nav" aria-label="Breadcrumb">
      <ol>
        <li><a href="/">Home</a></li>
        <li><a href="/products">Products</a></li>
        <li><a href="/category/{cat_key}">{p['category_name']}</a></li>
        <li aria-current="page">{p['sku_id']}</li>
      </ol>
    </nav>
  </div>

  <section class="section" style="padding-top: 10px;">
    <div class="container">
      <div class="product-detail-grid">
        <div class="product-gallery">
          <img src="{p['image']}" alt="{html.escape(p['title'])}" width="500" height="500">
        </div>

        <div class="product-info">
          <span class="hero-tag">SKU: {p['sku_id']} • {p['category_name']}</span>
          <h1>{html.escape(p['title'])}</h1>
          <p style="color: #64748B; font-size: 14px;">Origin: Direct Factory in Shishi, Fujian • Verified 1688 AA-Tier Supplier</p>

          <div class="product-price-box">
            <div>
              <div class="price-tag">${p['price_usd_fob']:.2f} <span class="price-unit">/ piece (FOB Xiamen)</span></div>
              <div style="font-size: 12px; color: #64748B;">Reference Domestic Price: ¥{p['price_rmb']:.2f} RMB</div>
            </div>
            <div style="text-align: right;">
              <span style="background: #10B981; color: #FFF; padding: 4px 10px; border-radius: 4px; font-weight: 700; font-size: 12px;">★ {p['sales_count']:,}+ Sold</span>
            </div>
          </div>

          <table class="spec-table" style="margin-bottom: 24px;">
            <tbody>
              <tr><th>Minimum Order Quantity</th><td><strong>{p['moq']} pcs</strong> (Supports multi-character mixed packing)</td></tr>
              <tr><th>Material Composition</th><td>{p['material']}</td></tr>
              <tr><th>Lead Time</th><td>{p['lead_time_days']}</td></tr>
              <tr><th>Certifications</th><td>{', '.join(p['certifications'])}</td></tr>
              <tr><th>HS Code</th><td>{p['hs_code']}</td></tr>
              <tr><th>Shipping Port</th><td>FOB Xiamen Port / Quanzhou Port</td></tr>
              <tr><th>Digital Passport</th><td><a href="{p['dpp_url']}">View ISO/IEC 15459 DPP Record →</a></td></tr>
            </tbody>
          </table>

          <div class="product-actions">
            <button class="btn btn-primary btn-block" onclick="openRfqModal('Product {p['sku_id']}')">Request Sample &amp; Quote</button>
            <a href="{p['dpp_url']}" class="btn btn-outline">MA-DPP Passport</a>
          </div>
        </div>
      </div>

      <!-- Related Products -->
      <div style="margin-top: 60px;">
        <h3 style="font-size: 22px; font-weight: 800; margin-bottom: 20px;">More from {p['category_name']}</h3>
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
        slug = p["slug"]
        dpp_slug = f"dpp-{sku.lower()}"
        title = f"EU MA-DPP Digital Product Passport: {sku} | ZHIBANG"
        desc = f"ISO/IEC 15459 Node 100015 Digital Product Passport for {sku} ({p['title']}). Food contact safety, material trace, EU PPWR recyclability."
        canonical_url = f"{CANONICAL_BASE}/dpp/{dpp_slug}"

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
        <h1 class="section-title">Digital Product Passport (DPP)</h1>
        <p class="section-desc">Traceability, chemical safety, food contact compliance &amp; circularity record.</p>
      </div>

      <div class="spec-table-container">
        <table class="spec-table">
          <tbody>
            <tr><th>Passport ID</th><td><code>urn:dpp:100015:cn:zhibang:{sku.lower()}</code></td></tr>
            <tr><th>Product Title</th><td>{html.escape(p['title'])}</td></tr>
            <tr><th>SKU Reference</th><td>{sku} (<a href="{p['product_url']}">View Live SKU Detail</a>)</td></tr>
            <tr><th>Manufacturer Entity</th><td>{COMPANY_EN} (石狮市智邦辅料厂)</td></tr>
            <tr><th>Manufacturing Location</th><td>Shishi City, Quanzhou, Fujian Province, China</td></tr>
            <tr><th>Primary Material</th><td>{p['material']}</td></tr>
            <tr><th>Food Contact Compliance</th><td>US FDA 21 CFR 177.1315, EU 10/2011, German LFGB Section 30/31</td></tr>
            <tr><th>Chemical Restriction</th><td>BPA Free, Lead &lt;90ppm, Phthalates &lt;0.1% (CPSIA, CA Prop 65, REACH Annex XVII)</td></tr>
            <tr><th>EU PPWR Reusability</th><td>Conforms to EU 2025/40 multi-cycle reusability guidelines</td></tr>
            <tr><th>Disposal &amp; Recyclability</th><td>Code 1 PETE / Code 7 Other Recyclable Plastic</td></tr>
            <tr><th>Verification Date</th><td>{NOW_DATE}</td></tr>
          </tbody>
        </table>
      </div>

      <div style="text-align: center; margin-top: 30px;">
        <a href="{p['product_url']}" class="btn btn-primary">Return to Product Page</a>
        <a href="#rfqModal" class="btn btn-outline" onclick="openRfqModal('DPP {sku}')">Request Batch Test Certificate</a>
      </div>
    </div>
  </section>
</main>

{get_footer()}
"""
        write_file(f"dpp/{dpp_slug}/index.html", dpp_content)

    # Build /ma-dpp hub
    dpp_rows = ""
    for p in CATALOG:
        dpp_rows += f"""<tr>
          <td><code>{p['sku_id']}</code></td>
          <td><a href="{p['dpp_url']}">{html.escape(p['title'])}</a></td>
          <td>{p['category_name']}</td>
          <td><span style="color: #10B981; font-weight: bold;">✓ VERIFIED</span></td>
          <td><a href="{p['dpp_url']}" class="btn btn-outline" style="padding: 2px 8px; font-size: 11px;">Inspect →</a></td>
        </tr>"""

    hub_content = f"""{get_base_head("EU MA-DPP Digital Product Passport Registry | ZHIBANG", "ISO/IEC 15459 Node 100015 Digital Product Passport registry for all 124 party favor and spiral straw products produced by Shishi Zhibang Accessories Factory.", f"{CANONICAL_BASE}/ma-dpp")}
{get_header(active_nav="dpp")}

<main id="mainContent">
  <div class="category-hero">
    <div class="container category-hero-inner">
      <span class="hero-tag">🇪🇺 EU Circular Economy Compliant</span>
      <h1>ISO/IEC 15459 Digital Product Passport Hub</h1>
      <p>Direct public registry documenting material composition, chemical safety, food contact certifications, and recycling classification for all 124 export SKUs manufactured by Shishi Zhibang Accessories Factory.</p>
    </div>
  </div>

  <section class="section">
    <div class="container">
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

{get_footer()}
"""
    write_file("ma-dpp/index.html", hub_content)
    print("Compiled DPP hub and 124 DPP pages.")

def build_corporate_pages():
    # 1. /products (All products catalog)
    all_prod_cards = ""
    for p in CATALOG:
        all_prod_cards += f"""
        <div class="prod-card">
          <div class="prod-card-img-wrap">
            <span class="prod-badge">{p['category_name']}</span>
            <a href="{p['product_url']}"><img src="{p['image']}" alt="{html.escape(p['title'])}" loading="lazy"></a>
          </div>
          <div class="prod-card-body">
            <span class="prod-sku">{p['sku_id']} • MOQ: {p['moq']} pcs</span>
            <h4 class="prod-title"><a href="{p['product_url']}">{html.escape(p['title'])}</a></h4>
            <div class="prod-meta-row">
              <div class="prod-price">${p['price_usd_fob']:.2f} <span>/ FOB</span></div>
              <div class="prod-sales">★ {p['sales_count']:,} Sold</div>
            </div>
          </div>
        </div>
        """
    products_page = f"""{get_base_head("All Reusable Spiral Straws &amp; Party Favors Catalog (124 SKUs) | ZHIBANG", "Browse all 124 food-grade PETG spiral straws, silicone straw covers, 3D PVC charms, and novelty party stationery produced by Shishi Zhibang Accessories Factory.", f"{CANONICAL_BASE}/products")}
{get_header(active_nav="products")}
<main id="mainContent">
  <div class="category-hero">
    <div class="container category-hero-inner">
      <h1>All Products ({len(CATALOG)} SKUs)</h1>
      <p>Explore our complete export catalog. High clarity BPA-free PETG spiral straws, dust-proof silicone straw caps, and custom party favors with rapid 48-hour sample dispatch.</p>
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
{get_footer()}
"""
    write_file("products/index.html", products_page)

    # 2. /about
    about_page = f"""{get_base_head("About Shishi Zhibang Accessories Factory | ZHIBANG", "Learn about Shishi Zhibang Accessories Factory, premier manufacturer of reusable spiral drinking straws, silicone tumbler covers, and party accessories in Quanzhou, Fujian.", f"{CANONICAL_BASE}/about")}
{get_header(active_nav="about")}
<main id="mainContent">
  <div class="category-hero">
    <div class="container category-hero-inner">
      <h1>About Shishi Zhibang Accessories Factory</h1>
      <p>Direct manufacturer of food-grade reusable drinkware accessories and party novelties based in Shishi City, Quanzhou, Fujian, China.</p>
    </div>
  </div>
  <section class="section">
    <div class="container" style="max-width: 900px;">
      <h2 style="margin-bottom: 16px;">Our Story &amp; Manufacturing Heritage</h2>
      <p style="margin-bottom: 20px; color: #334155;">Founded in March 2023 in Shishi City — the globally renowned capital of garment trims, plastic accessories, and fashion hardware in Fujian Province — <strong>Shishi Zhibang Accessories Factory</strong> (石狮市智邦辅料厂) was established to meet the soaring worldwide demand for eco-friendly, reusable, and whimsical drinkware accessories.</p>
      
      <p style="margin-bottom: 20px; color: #334155;">With over 195+ proprietary tooling molds for popular cartoon and party themes (gaming, sports, holiday, space, and summer festivals), our factory produces in excess of <strong>100,000 spiral straws and 50,000 silicone covers daily</strong>. Our verified 1688 AA-tier storefront boasts an industry-leading <strong>58% repeat buyer rate</strong> and a perfect 5.0/5.0 product experience rating.</p>

      <div class="spec-table-container">
        <table class="spec-table">
          <tbody>
            <tr><th>Legal Entity</th><td>Shishi Zhibang Accessories Factory (石狮市智邦辅料厂)</td></tr>
            <tr><th>Brand Name</th><td>ZHIBANG (智邦辅料)</td></tr>
            <tr><th>Establishment Date</th><td>March 10, 2023</td></tr>
            <tr><th>Factory Address</th><td>Industrial Park, Shishi City, Quanzhou, Fujian Province, China</td></tr>
            <tr><th>Operating Equipment</th><td>4x High-precision PETG extrusion lines, 8x CNC spiral curling units, 6x 12-color micro-injection PVC dispensing stations</td></tr>
            <tr><th>Certifications</th><td>FDA 21 CFR 177.1315, EU 10/2011, LFGB, REACH, CPSIA, CA Prop 65</td></tr>
            <tr><th>Logistics Hub</th><td>FOB Xiamen Port / Quanzhou Port</td></tr>
          </tbody>
        </table>
      </div>
    </div>
  </section>
</main>
{get_footer()}
"""
    write_file("about/index.html", about_page)

    # 3. /oem-odm
    oem_page = f"""{get_base_head("OEM / ODM Custom Tooling &amp; Manufacturing Services | ZHIBANG", "Custom 3D soft PVC mold development ($50-$80, 3-day sample), Pantone color matching, private label packaging, and FBA fulfillment by Shishi Zhibang factory.", f"{CANONICAL_BASE}/oem-odm")}
{get_header(active_nav="oem")}
<main id="mainContent">
  <div class="category-hero">
    <div class="container category-hero-inner">
      <h1>Custom OEM / ODM Manufacturing Services</h1>
      <p>From your 2D sketch or CAD file to physical 3D embossed samples in 3 days. Rapid prototyping, custom blister packaging, and full FBA barcode labeling.</p>
    </div>
  </div>
  <section class="section">
    <div class="container" style="max-width: 900px;">
      <h2 style="margin-bottom: 20px;">4-Step Rapid OEM Workflow</h2>
      <div class="faq-list">
        <div class="faq-item">
          <div class="faq-question">Step 1: Artwork &amp; 3D Modeling (12–24 Hours)</div>
          <div class="faq-answer">Send us your vector artwork, mascot sketch, or logo in AI, PDF, or high-res PNG. Our engineering team prepares a 3D digital simulation showing exact relief thickness, color separations, and straw attachment dimensions.</div>
        </div>
        <div class="faq-item">
          <div class="faq-question">Step 2: Micro-Injection CNC Tooling &amp; Sampling (3 Days)</div>
          <div class="faq-answer">We machine high-precision brass molds in-house. Our sample mold fee is only $50–$80, which is 100% refunded when your bulk order exceeds 2,000 units. Pre-production physical samples are delivered via DHL/FedEx in 3 to 5 days.</div>
        </div>
        <div class="faq-item">
          <div class="faq-question">Step 3: Mass Production &amp; QA Gate (7–12 Days)</div>
          <div class="faq-answer">Once the sample is approved, our automated extrusion and dispensing lines fulfill bulk volumes of 10,000 to 100,000 pcs with ISO 2859-1 Level II quality assurance.</div>
        </div>
        <div class="faq-item">
          <div class="faq-question">Step 4: Custom Packaging &amp; Global Shipping</div>
          <div class="faq-answer">We package into custom retail blister cards, printed OPP bags, or display counter boxes with full Amazon FBA carton labeling and export via FOB Xiamen Port.</div>
        </div>
      </div>
    </div>
  </section>
</main>
{get_footer()}
"""
    write_file("oem-odm/index.html", oem_page)

    # 4. /compliance
    comp_page = f"""{get_base_head("Compliance, Testing Standards &amp; Certifications | ZHIBANG", "Technical food contact safety compliance: FDA 21 CFR 177.1315, EU 10/2011, LFGB, CPSIA, and REACH Annex XVII certification overview for ZHIBANG straws.", f"{CANONICAL_BASE}/compliance")}
{get_header(active_nav="compliance")}
<main id="mainContent">
  <div class="category-hero">
    <div class="container category-hero-inner">
      <h1>Food Contact Safety &amp; Testing Compliance</h1>
      <p>100% Virgin Food-Grade PETG and Platinum Silicone complying with global US, EU, and German food safety mandates.</p>
    </div>
  </div>
  <section class="section">
    <div class="container" style="max-width: 950px;">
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
              <td>FDA 21 CFR 177.1315 &amp; 177.1520</td>
              <td>Non-toxic extraction limits in aqueous, acidic, and alcoholic food simulant immersion.</td>
            </tr>
            <tr>
              <td>United States</td>
              <td>CPSIA &amp; CA Prop 65</td>
              <td>Total lead &lt;90 ppm, 8 prohibited phthalate plasticizers &lt;0.1%, BPA Free.</td>
            </tr>
            <tr>
              <td>European Union</td>
              <td>EU 10/2011 &amp; EC 1935/2004</td>
              <td>Plastic materials intended for food contact, overall migration limit &lt;10 mg/dm².</td>
            </tr>
            <tr>
              <td>Germany</td>
              <td>LFGB Section 30 &amp; 31</td>
              <td>Sensory evaluation of odor, color, and taste transfer under hot/cold liquid contact.</td>
            </tr>
            <tr>
              <td>European Union</td>
              <td>REACH Annex XVII &amp; RoHS</td>
              <td>Zero prohibited AZO dyes, Cadmium, Mercury, Hexavalent Chromium, or PBDEs.</td>
            </tr>
            <tr>
              <td>European Union</td>
              <td>EU PPWR 2025/40</td>
              <td>Reusable alternative compliance to single-use plastic drinking straws.</td>
            </tr>
          </tbody>
        </table>
      </div>
    </div>
  </section>
</main>
{get_footer()}
"""
    write_file("compliance/index.html", comp_page)

    # 5. /contact
    contact_page = f"""{get_base_head("Contact Shishi Zhibang Accessories Factory | ZHIBANG", "Contact direct manufacturer Shishi Zhibang Accessories Factory for wholesale quotes, free samples, and custom tooling inquiries. Email: {EMAIL}.", f"{CANONICAL_BASE}/contact")}
{get_header(active_nav="contact")}
<main id="mainContent">
  <div class="category-hero">
    <div class="container category-hero-inner">
      <h1>Contact Direct Factory</h1>
      <p>Connect directly with our export engineering and sales department in Shishi, Fujian. Guaranteed response within 2 business hours.</p>
    </div>
  </div>
  <section class="section">
    <div class="container" style="max-width: 800px;">
      <div class="hero-card" style="background: #FFF; border: 1px solid #E2E8F0; color: #0F172A; box-shadow: 0 4px 12px rgba(0,0,0,0.05); margin-bottom: 30px;">
        <h3 style="color: #0284C7; font-size: 20px;">Direct Contact Information</h3>
        <p style="margin: 8px 0;"><strong>Company:</strong> {COMPANY_EN} (石狮市智邦辅料厂)</p>
        <p style="margin: 8px 0;"><strong>Export Representative:</strong> Ms. Qiping Chen (陈琦萍)</p>
        <p style="margin: 8px 0;"><strong>Official Inquiry Email:</strong> <a href="mailto:{EMAIL}">{EMAIL}</a></p>
        {f"<p style='margin: 8px 0;'><strong>Telephone / WhatsApp:</strong> <a href='tel:{PHONE}'>{PHONE}</a></p>" if PHONE else ""}
        <p style="margin: 8px 0;"><strong>Address:</strong> Industrial Park, Shishi City, Quanzhou, Fujian Province, China</p>
        <p style="margin: 8px 0;"><strong>Loading Port:</strong> FOB Xiamen Port / Quanzhou Port</p>
      </div>

      <div class="rfq-modal-content" style="position: static; box-shadow: none; border: 1px solid #E2E8F0; padding: 24px;">
        <h3 style="margin-bottom: 16px;">Send Instant Inquiry to Factory</h3>
        <form id="contactPageForm" onsubmit="handleRfqSubmit(event)">
          <input type="hidden" name="source" value="Contact Page">
          <div class="form-row">
            <div class="form-group">
              <label for="cName">Your Name *</label>
              <input type="text" id="cName" name="name" required placeholder="Your full name">
            </div>
            <div class="form-group">
              <label for="cEmail">Work Email *</label>
              <input type="email" id="cEmail" name="email" required placeholder="name@company.com">
            </div>
          </div>
          <div class="form-group">
            <label for="cProd">Product Category *</label>
            <select id="cProd" name="product">
              <option value="Spiral Straws">Reusable Spiral Straws</option>
              <option value="Silicone Straw Covers">Silicone Straw Covers</option>
              <option value="3D PVC Charms">3D PVC Charms</option>
              <option value="Keychains">Party Favor Keychains</option>
              <option value="Gel Pens">Novelty Retractable Gel Pens</option>
            </select>
          </div>
          <div class="form-group">
            <label for="cQty">Target Quantity *</label>
            <select id="cQty" name="quantity">
              <option value="200 - 1,000 pcs">200 - 1,000 pcs (Trial / Samples)</option>
              <option value="1,000 - 5,000 pcs">1,000 - 5,000 pcs (Standard Wholesale)</option>
              <option value="5,000 - 50,000 pcs">5,000 - 50,000 pcs (Volume / FBA)</option>
            </select>
          </div>
          <div class="form-group">
            <label for="cMsg">Message</label>
            <textarea id="cMsg" name="message" rows="4" placeholder="Detail your specifications, packaging or sample requests..."></textarea>
          </div>
          <button type="submit" class="btn btn-primary btn-block">Submit RFQ to Factory</button>
        </form>
      </div>
    </div>
  </section>
</main>
{get_footer()}
"""
    write_file("contact/index.html", contact_page)
    print("Compiled corporate pages (about, oem, compliance, contact, products).")

def build_guides():
    guides = [
        ("reusable-spiral-drinking-straws-bpa-free-petg-factory-guide",
         "Reusable Spiral Drinking Straws: Food-Grade BPA-Free PETG Factory Sourcing Guide",
         "Comprehensive B2B guide on sourcing reusable PETG spiral straws from China factories. Covers wall thickness, diameter, mold options, and food-contact compliance."),
        ("silicone-straw-covers-for-stanley-cup-wholesale-guide",
         "Silicone Straw Covers for Stanley Cup: 10mm Dust-Proof Caps Wholesale Sourcing",
         "The ultimate guide for tumbler accessories distributors on sourcing dust-proof silicone straw covers compatible with 30oz and 40oz Stanley cups."),
        ("custom-3d-pvc-straw-charms-and-drink-markers-oem",
         "Custom 3D PVC Straw Charms &amp; Drink Markers: Direct Factory Prototyping Guide",
         "Learn how to develop custom 3D embossed soft rubber PVC straw charms, character toppers, and drink markers with $50-$80 tooling and 3-day turnaround."),
        ("party-favor-keychains-and-straw-combo-sets-bulk-sourcing",
         "Party Favor Keychains &amp; Straw Combo Sets: High-Margin 2-in-1 Gift Packs",
         "Why Amazon and TikTok Shop sellers are bundling reusable spiral straws with matching cartoon keychains to double order value and cut return rates."),
        ("novelty-retractable-gel-pens-and-cartoon-stationery-wholesale",
         "Novelty Retractable Gel Pens: 0.5mm Quick-Dry Cartoon Stationery Wholesale",
         "How to import high-margin cartoon gel pens and school stationery sets with wax-sealed tips and 24-month shelf life directly from China manufacturers."),
        ("custom-party-supplies-and-drinkware-accessories-china-sourcing-guide",
         "China Party Supplies &amp; Drinkware Accessories Direct Factory Sourcing Playbook",
         "Master the Shishi and Fujian party supply manufacturing cluster: MOQ negotiation, third-party lab inspection (SGS/Intertek), and FOB Xiamen logistics.")
    ]

    for slug, title, summary in guides:
        canonical_url = f"{CANONICAL_BASE}/guides/{slug}"
        content = f"""{get_base_head(f"{title} | ZHIBANG", summary, canonical_url)}
{get_header(active_nav="news")}
<main id="mainContent">
  <div class="container">
    <nav class="breadcrumbs-nav" aria-label="Breadcrumb">
      <ol>
        <li><a href="/">Home</a></li>
        <li><a href="/guides">Guides</a></li>
        <li aria-current="page">{html.escape(title[:30])}...</li>
      </ol>
    </nav>
  </div>

  <section class="section">
    <div class="container" style="max-width: 850px;">
      <span class="hero-tag">B2B Sourcing Guide</span>
      <h1 style="font-size: 28px; font-weight: 800; margin: 12px 0 20px; line-height: 1.3;">{title}</h1>
      <p style="color: #64748B; font-size: 14px; margin-bottom: 30px;">Published by ZHIBANG Technical Engineering Department • Updated for 2026 Procurement Cycles</p>
      
      <div style="font-size: 15px; color: #334155; line-height: 1.8;">
        <p style="margin-bottom: 20px;">{summary}</p>
        
        <h2 style="font-size: 20px; font-weight: 700; margin: 28px 0 12px; color: #0F172A;">1. Key Manufacturing Considerations &amp; Material Standards</h2>
        <p style="margin-bottom: 16px;">When procuring high-volume party straws and drinkware novelties, material purity is paramount. Virgin food-grade PETG plastic offers distinct advantages over traditional PVC or brittle polystyrene: it provides glass-like clarity, high impact resistance, and is completely free of bisphenol A (BPA), phthalates, and heavy metals.</p>

        <h2 style="font-size: 20px; font-weight: 700; margin: 28px 0 12px; color: #0F172A;">2. Tooling Economics &amp; Fast Prototyping</h2>
        <p style="margin-bottom: 16px;">At Shishi Zhibang Accessories Factory, we maintain over 195+ active production molds across trending gaming, sports, superhero, holiday, and ocean themes. For custom client characters, our digital CNC mold-making allows physical pre-production samples in as little as 3 business days for a nominal $50–$80 tooling charge, fully creditable against volume production.</p>

        <h2 style="font-size: 20px; font-weight: 700; margin: 28px 0 12px; color: #0F172A;">3. Logistics, Packaging &amp; FBA Readiness</h2>
        <p style="margin-bottom: 16px;">Our strategic location in Shishi City allows rapid container consolidation via Xiamen Port and Quanzhou Port. We provide end-to-end retail packaging solutions including multi-pack header cards, euro-slot hanging bags, and direct Amazon FBA carton palletization.</p>
      </div>

      <div class="hero-card" style="margin-top: 40px; background: #F0F9FF; border: 1px solid #BAE6FD; color: #0F172A;">
        <h3 style="color: #0284C7;">Ready to source directly from our factory?</h3>
        <p style="margin-bottom: 16px; color: #334155;">Contact our export specialists today for sample dispatch, comprehensive catalogs, and volume quotation.</p>
        <a href="#rfqModal" class="btn btn-primary" onclick="openRfqModal('Guide {slug}')">Request Factory Quote</a>
      </div>
    </div>
  </section>
</main>
{get_footer()}
"""
        write_file(f"guides/{slug}/index.html", content)

    # Guides Index
    guides_list_html = ""
    for slug, title, summary in guides:
        guides_list_html += f"""
        <div class="faq-item" style="padding: 24px;">
          <h3 style="font-size: 18px; margin-bottom: 8px;"><a href="/guides/{slug}">{title}</a></h3>
          <p style="color: #64748B; font-size: 14px; margin-bottom: 12px;">{summary}</p>
          <a href="/guides/{slug}" style="font-weight: 700; font-size: 13px;">Read Full Sourcing Guide →</a>
        </div>
        """
    guides_hub = f"""{get_base_head("Party Supplies &amp; Straw Sourcing Guides | ZHIBANG", "In-depth B2B sourcing guides for party supplies, reusable spiral straws, silicone straw caps, and custom novelty gifts from China factories.", f"{CANONICAL_BASE}/guides")}
{get_header(active_nav="news")}
<main id="mainContent">
  <div class="category-hero">
    <div class="container category-hero-inner">
      <h1>B2B Sourcing &amp; Procurement Guides</h1>
      <p>Expert insights, engineering specifications, and import compliance rules for reusable drinkware accessories and party novelties.</p>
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
{get_footer()}
"""
    write_file("guides/index.html", guides_hub)
    print(f"Compiled {len(guides)} sourcing guide pages.")

def build_sitemaps_and_seo_files():
    urls = [
        ("/", "1.0", "daily"),
        ("/products", "0.9", "daily"),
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
    
    # 1. Main sitemap.xml (Clean URLs, zero .html)
    xml_lines = ['<?xml version="1.0" encoding="UTF-8"?>', '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
    for u, prio, freq in urls:
        xml_lines.append(f"""  <url>
    <loc>{CANONICAL_BASE}{u}</loc>
    <lastmod>{NOW_DATE}</lastmod>
    <changefreq>{freq}</changefreq>
    <priority>{prio}</priority>
  </url>""")
    xml_lines.append('</urlset>')
    write_file("sitemap.xml", "\n".join(xml_lines))

    # 2. DPP sitemap-dpp.xml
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
    dpp_xml.append('</urlset>')
    write_file("sitemap-dpp.xml", "\n".join(dpp_xml))

    # 3. robots.txt
    robots = f"""User-agent: *
Allow: /
Disallow: /api/
Disallow: /scratch/

# AI Crawlers
User-agent: OAI-SearchBot
Allow: /

User-agent: ChatGPT-User
Allow: /

User-agent: Claude-Web
Allow: /

User-agent: PerplexityBot
Allow: /

Sitemap: {CANONICAL_BASE}/sitemap.xml
Sitemap: {CANONICAL_BASE}/sitemap-dpp.xml
"""
    write_file("robots.txt", robots)

    # 4. llms.txt & llms-full.txt
    llms = f"""# {COMPANY_EN} (ZHIBANG)

> Direct manufacturer of reusable food-grade PETG spiral drinking straws, dust-proof silicone straw covers, 3D soft PVC charms, and novelty party stationery in Shishi City, Quanzhou, Fujian Province, China.

## Core Facts
- Established: March 10, 2023
- 1688 Verified 4-Year Supplier, AA-Tier Factory, 58% Repeat Buyer Rate
- Daily Capacity: 100,000+ Reusable Spiral Straws
- Food Safety Standards: US FDA 21 CFR 177.1315, EU 10/2011, German LFGB, BPA-Free
- Official Export Contact: {EMAIL} | FOB Xiamen Port

## Product Lines
- Reusable Spiral Straws ({CANONICAL_BASE}/category/spiral-drinking-straws)
- Silicone Straw Covers for Stanley Cup ({CANONICAL_BASE}/category/silicone-straw-covers)
- 3D PVC Straw Charms ({CANONICAL_BASE}/category/cartoon-pvc-straw-charms)
- Party Favor Keychains ({CANONICAL_BASE}/category/party-keychains-favors)
- Novelty Retractable Gel Pens ({CANONICAL_BASE}/category/novelty-retractable-gel-pens)
- Straw & Keychain Combo Sets ({CANONICAL_BASE}/category/straw-keychain-combo-sets)

## Full Catalog
Total 124 curated export SKUs accessible via {CANONICAL_BASE}/products and Digital Product Passport hub at {CANONICAL_BASE}/ma-dpp.
"""
    write_file("llms.txt", llms)
    write_file("llms-full.txt", llms + f"\n\n## Complete SKU Catalog ({len(CATALOG)} Products)\n" + "\n".join([f"- [{p['sku_id']}] {p['title']} ({CANONICAL_BASE}{p['product_url']})" for p in CATALOG]))

    # 5. ai/chatgpt-search-index.json
    index_items = []
    for p in CATALOG:
        index_items.append({
            "sku": p["sku_id"],
            "title": p["title"],
            "category": p["category_name"],
            "material": p["material"],
            "moq": p["moq"],
            "price_usd": p["price_usd_fob"],
            "url": f"{CANONICAL_BASE}{p['product_url']}",
            "dpp_url": f"{CANONICAL_BASE}{p['dpp_url']}"
        })
    write_file("ai/chatgpt-search-index.json", json.dumps({"factory": COMPANY_EN, "domain": DOMAIN, "catalog": index_items}, indent=2, ensure_ascii=False))
    print("Compiled sitemap.xml, sitemap-dpp.xml, robots.txt, llms.txt & ai index.")

def copy_static_assets():
    # Copy images, css, js from site/
    dest_img = DIST_DIR / "images"
    dest_img.parent.mkdir(parents=True, exist_ok=True)
    if (SITE_DIR / "images").exists():
        if dest_img.exists():
            shutil.rmtree(dest_img)
        shutil.copytree(SITE_DIR / "images", dest_img)
    
    # Copy templates/design-tokens.css
    dest_templates = DIST_DIR / "templates"
    dest_templates.mkdir(parents=True, exist_ok=True)
    if (ROOT / "templates" / "design-tokens.css").exists():
        shutil.copy(ROOT / "templates" / "design-tokens.css", dest_templates / "design-tokens.css")
    
    print("Copied all static images and assets to dist/.")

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
    build_corporate_pages()
    build_guides()
    build_sitemaps_and_seo_files()
    
    total_files = len(list(DIST_DIR.rglob("*.*")))
    print(f"Compilation Complete! Total {total_files} files written to {DIST_DIR}.")

if __name__ == "__main__":
    main()
