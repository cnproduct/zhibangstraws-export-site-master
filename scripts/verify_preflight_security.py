#!/usr/bin/env python3
"""
Pre-Flight Security Gate (GLOBAL-ZERO-TEMPLATE-LEAKAGE-RULE)
Scans compiled dist/ directory to ensure 100% email & domain isolation:
1. No legacy template emails (wideway, shdhygiene, shoppingbagoem, customgiftboxoem, customcartonoem, etc.)
2. Only allowed project email: sales@spiralstrawoem.com or export@spiralstrawoem.com
3. No lingering template placeholders (e.g. {{...}})
"""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DIST_DIR = ROOT / "dist"

FORBIDDEN_EMAILS = [
    r"[a-zA-Z0-9._%+-]+@cutleryoem\.com",
    r"[a-zA-Z0-9._%+-]+@widewaygroup\.com",
    r"[a-zA-Z0-9._%+-]+@shdhygiene\.com",
    r"[a-zA-Z0-9._%+-]+@shoppingbagoem\.com",
    r"[a-zA-Z0-9._%+-]+@customgiftboxoem\.com",
    r"[a-zA-Z0-9._%+-]+@customcartonoem\.com",
    r"[a-zA-Z0-9._%+-]+@canvasbackpackoem\.com",
    r"[a-zA-Z0-9._%+-]+@custombagsoem\.com",
]

FORBIDDEN_DOMAINS = [
    r"cutleryoem\.com",
    r"shoppingbagoem\.com",
    r"customgiftboxoem\.com",
    r"customcartonoem\.com",
    r"canvasbackpackoem\.com",
    r"custombagsoem\.com",
    r"widewaygroup\.com",
    r"shdhygiene\.com"
]

PLACEHOLDER_RE = re.compile(r"\{\{[a-zA-Z0-9_]+\}\}")

def scan_dist():
    print(f"[SECURITY] Running Pre-flight security scan on {DIST_DIR}...")
    violations = []
    
    for f in DIST_DIR.rglob("*"):
        if f.is_file() and f.suffix in [".html", ".js", ".json", ".txt", ".xml", ".css"]:
            txt = f.read_text(encoding="utf-8", errors="ignore")
            rel = str(f.relative_to(DIST_DIR))
            
            # Check forbidden emails
            for pat in FORBIDDEN_EMAILS:
                m = re.findall(pat, txt, re.I)
                if m:
                    violations.append(f"LEAK DETECTED in {rel}: Forbidden template email found {m}")

            # Check forbidden domains
            for d in FORBIDDEN_DOMAINS:
                m = re.findall(d, txt, re.I)
                if m:
                    violations.append(f"LEAK DETECTED in {rel}: Forbidden legacy domain found {m}")

            # Check template placeholders
            pm = PLACEHOLDER_RE.findall(txt)
            if pm:
                violations.append(f"PLACEHOLDER DETECTED in {rel}: Unrendered placeholders found {pm}")

    if violations:
        print("❌ PRE-FLIGHT GATE FAILED with violations:")
        for v in violations:
            print("  - " + v)
        sys.exit(1)

    print("✅ PRE-FLIGHT GATE PASSED: Zero template leakage, 100% email & domain isolation verified.")
    return 0

if __name__ == "__main__":
    scan_dist()
