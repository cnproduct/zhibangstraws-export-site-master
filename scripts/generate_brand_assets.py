import os
#!/usr/bin/env python3
"""
Generate vector SVG brand logos, favicons, and category hero banners for Shishi Zhibang Accessories Factory (spiralstrawoem.com).
"""
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

ROOT = Path(os.environ.get("SITE_ROOT", Path(__file__).resolve().parent.parent)).resolve()
IMG_DIR = ROOT / "site" / "images"
BANNER_DIR = IMG_DIR / "banners"
IMG_DIR.mkdir(parents=True, exist_ok=True)
BANNER_DIR.mkdir(parents=True, exist_ok=True)

CONFIG = json.loads((ROOT / "zhibang_site_config.json").read_text(encoding="utf-8"))

def generate_svg_logos():
    # 1. Dark Logo for Light Backgrounds
    logo_svg = f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 460 70" width="460" height="70">
  <defs>
    <linearGradient id="strawGrad" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#0284C7" />
      <stop offset="50%" stop-color="#38BDF8" />
      <stop offset="100%" stop-color="#0284C7" />
    </linearGradient>
    <linearGradient id="charmGrad" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#F59E0B" />
      <stop offset="100%" stop-color="#D97706" />
    </linearGradient>
  </defs>
  <!-- Spiral Loop Straw Icon -->
  <g transform="translate(10, 8)">
    <!-- Curly Straw Path -->
    <path d="M 12 50 L 12 36 C 12 20 32 20 32 30 C 32 38 18 38 18 24 C 18 10 38 10 38 22 L 38 4" 
          fill="none" stroke="url(#strawGrad)" stroke-width="6.5" stroke-linecap="round" stroke-linejoin="round" />
    <!-- 3D Star / Charm Accent -->
    <circle cx="36" cy="12" r="7" fill="url(#charmGrad)" />
    <path d="M 36 7 L 37.5 10.5 L 41 11 L 38.5 13.5 L 39 17 L 36 15.2 L 33 17 L 33.5 13.5 L 31 11 L 34.5 10.5 Z" fill="#FFFFFF" />
  </g>
  <!-- Brand Wordmark -->
  <text x="68" y="34" font-family="-apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, Helvetica, Arial, sans-serif" font-size="24" font-weight="800" fill="#0F172A" letter-spacing="1.5">ZHIBANG</text>
  <text x="188" y="34" font-family="-apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, Helvetica, Arial, sans-serif" font-size="20" font-weight="600" fill="#0284C7" letter-spacing="0.5">STRAWS</text>
  <text x="68" y="52" font-family="-apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, Helvetica, Arial, sans-serif" font-size="10.5" font-weight="600" fill="#64748B" letter-spacing="2.2">REUSABLE SPIRAL STRAWS &amp; ACCESSORIES OEM</text>
</svg>"""

    # 2. Light Logo for Dark Header / Footer
    logo_light_svg = f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 460 70" width="460" height="70">
  <defs>
    <linearGradient id="strawGradLight" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#38BDF8" />
      <stop offset="50%" stop-color="#7DD3FC" />
      <stop offset="100%" stop-color="#38BDF8" />
    </linearGradient>
    <linearGradient id="charmGradLight" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#FBBF24" />
      <stop offset="100%" stop-color="#F59E0B" />
    </linearGradient>
  </defs>
  <!-- Spiral Loop Straw Icon -->
  <g transform="translate(10, 8)">
    <path d="M 12 50 L 12 36 C 12 20 32 20 32 30 C 32 38 18 38 18 24 C 18 10 38 10 38 22 L 38 4" 
          fill="none" stroke="url(#strawGradLight)" stroke-width="6.5" stroke-linecap="round" stroke-linejoin="round" />
    <circle cx="36" cy="12" r="7" fill="url(#charmGradLight)" />
    <path d="M 36 7 L 37.5 10.5 L 41 11 L 38.5 13.5 L 39 17 L 36 15.2 L 33 17 L 33.5 13.5 L 31 11 L 34.5 10.5 Z" fill="#0F172A" />
  </g>
  <text x="68" y="34" font-family="-apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, Helvetica, Arial, sans-serif" font-size="24" font-weight="800" fill="#FAF9F5" letter-spacing="1.5">ZHIBANG</text>
  <text x="188" y="34" font-family="-apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, Helvetica, Arial, sans-serif" font-size="20" font-weight="600" fill="#38BDF8" letter-spacing="0.5">STRAWS</text>
  <text x="68" y="52" font-family="-apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, Helvetica, Arial, sans-serif" font-size="10.5" font-weight="600" fill="#94A3B8" letter-spacing="2.2">REUSABLE SPIRAL STRAWS &amp; ACCESSORIES OEM</text>
</svg>"""

    (IMG_DIR / "logo.svg").write_text(logo_svg, encoding="utf-8")
    (IMG_DIR / "logo-light.svg").write_text(logo_light_svg, encoding="utf-8")
    print("Generated SVG logos.")

def generate_favicons():
    # 64x64 favicon
    im = Image.new("RGBA", (128, 128), (2, 132, 199, 255))
    draw = ImageDraw.Draw(im)
    # Draw simple spiral / cup symbol
    draw.rounded_rectangle([16, 16, 112, 112], radius=24, fill=(15, 23, 42, 255))
    draw.arc([30, 30, 98, 98], start=30, end=330, fill=(56, 189, 248, 255), width=8)
    draw.ellipse([54, 54, 74, 74], fill=(245, 158, 11, 255))
    
    im.resize((32, 32)).save(IMG_DIR / "favicon.ico")
    im.resize((32, 32)).save(IMG_DIR / "favicon-32x32.png")
    im.resize((180, 180)).save(IMG_DIR / "apple-touch-icon.png")
    print("Generated favicons.")

def generate_banners():
    banners = [
        ("hero-bg.jpg", "Reusable Spiral Straws & Custom Party Accessories", "Direct Factory OEM/ODM in Shishi, Fujian • Food-Grade PETG / BPA-Free"),
        ("spiral-drinking-straws-banner.jpg", "BPA-Free Reusable Spiral Straws", "195+ Themes: Gaming, Sports, Holiday & Summer Beach Crazy Loops"),
        ("silicone-straw-covers-banner.jpg", "Dust-Proof Silicone Straw Covers", "8-10mm Straw Caps for 30/40oz Tumblers & Stanley Cups"),
        ("cartoon-pvc-straw-charms-banner.jpg", "Custom 3D Soft PVC Straw Charms", "Embossed Pop Culture, Drink Markers & Tumbler Charms"),
        ("party-keychains-favors-banner.jpg", "Cartoon Party Keychains & Favors", "Colorful Soft Rubber & Acrylic Goodie Bag Fillers"),
        ("novelty-retractable-gel-pens-banner.jpg", "Novelty Retractable Gel Pens", "0.5mm Quick-Dry Cartoon Stationery & School Gifts"),
        ("straw-keychain-combo-sets-banner.jpg", "2-in-1 Straw & Keychain Gift Sets", "Matching Themed Party Goodie Packs & Summer Event Supplies")
    ]
    
    for filename, title, subtitle in banners:
        dest = BANNER_DIR / filename
        if dest.exists() and dest.stat().st_size > 5000:
            continue
        im = Image.new("RGB", (1600, 500), (15, 23, 42))
        draw = ImageDraw.Draw(im)
        
        # Draw gradient overlay
        for x in range(1600):
            r = int(2 + (15 - 2) * (x / 1600))
            g = int(132 + (23 - 132) * (x / 1600))
            b = int(199 + (42 - 199) * (x / 1600))
            draw.line([(x, 0), (x, 500)], fill=(r // 4, g // 4, b // 3))
            
        draw.text((80, 160), title, fill=(250, 249, 245))
        draw.text((80, 240), subtitle, fill=(148, 163, 184))
        draw.rectangle([80, 310, 260, 360], fill=(2, 132, 199))
        draw.text((110, 325), "REQUEST RFQ", fill=(255, 255, 255))
        im.save(dest, "JPEG", quality=90)
        print(f"Generated banner {filename}")

if __name__ == "__main__":
    generate_svg_logos()
    generate_favicons()
    generate_banners()
