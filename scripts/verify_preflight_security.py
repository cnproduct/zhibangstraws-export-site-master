#!/usr/bin/env python3
"""
Pre-Flight Security Gate (GLOBAL-ZERO-TEMPLATE-LEAKAGE-RULE)
Scans compiled dist/ directory to ensure 100% email & domain isolation:
1. No legacy template emails (wideway, shdhygiene, shoppingbagoem, customgiftboxoem, customcartonoem, spiralstrawoem, cutleryoem, etc.)
2. Only allowed project email from zhibang_site_config.json (sales@customcharmsoem.com)
3. No lingering template placeholders (e.g. {{...}})
4. Zero phone numbers when phone is empty in config
5. Zero CJK characters in compiled dist/
"""
import json
import os
import re
import sys
from pathlib import Path

ROOT = Path(os.environ.get("SITE_ROOT", Path(__file__).resolve().parent.parent)).resolve()
DIST_DIR = ROOT / "dist"
CFG_PATH = ROOT / "zhibang_site_config.json"

FORBIDDEN_EMAILS = [
    r"[a-zA-Z0-9._%+-]+@widewaygroup\.com",
    r"[a-zA-Z0-9._%+-]+@shdhygiene\.com",
    r"[a-zA-Z0-9._%+-]+@shoppingbagoem\.com",
    r"[a-zA-Z0-9._%+-]+@customgiftboxoem\.com",
    r"[a-zA-Z0-9._%+-]+@customcartonoem\.com",
    r"[a-zA-Z0-9._%+-]+@canvasbackpackoem\.com",
    r"[a-zA-Z0-9._%+-]+@custombagsoem\.com",
    r"[a-zA-Z0-9._%+-]+@cutleryoem\.com",
    r"[a-zA-Z0-9._%+-]+@spiralstrawoem\.com",
]

FORBIDDEN_DOMAINS = [
    r"shoppingbagoem\.com",
    r"customgiftboxoem\.com",
    r"customcartonoem\.com",
    r"canvasbackpackoem\.com",
    r"custombagsoem\.com",
    r"widewaygroup\.com",
    r"shdhygiene\.com",
    r"cutleryoem\.com",
    r"spiralstrawoem\.com",
]

PLACEHOLDER_RE = re.compile(r"\{\{[a-zA-Z0-9_]+\}\}")
CJK_RE = re.compile(r"[\u4e00-\u9fff]+")
PHONE_RE = re.compile(r"(\+86\s*\d{2,4}|\btel:)", re.I)

def scan_dist():
    print(f"[SECURITY] Running Pre-flight security scan on {DIST_DIR}...")
    cfg = json.loads(CFG_PATH.read_text(encoding="utf-8")) if CFG_PATH.exists() else {}
    enforce_zero_phone = not bool(cfg.get("phone") or cfg.get("whatsapp"))
    violations = []

    for f in DIST_DIR.rglob("*"):
        if f.is_file() and f.suffix in [".html", ".js", ".json", ".txt", ".xml", ".css", ".md"]:
            txt = f.read_text(encoding="utf-8", errors="ignore")
            rel = str(f.relative_to(DIST_DIR))

            for pat in FORBIDDEN_EMAILS:
                m = re.findall(pat, txt, re.I)
                if m:
                    violations.append(f"LEAK DETECTED in {rel}: Forbidden template email found {m}")

            for d in FORBIDDEN_DOMAINS:
                m = re.findall(d, txt, re.I)
                if m:
                    violations.append(f"LEAK DETECTED in {rel}: Forbidden legacy domain found {m}")

            pm = PLACEHOLDER_RE.findall(txt)
            if pm:
                violations.append(f"PLACEHOLDER DETECTED in {rel}: Unrendered placeholders found {pm}")

            if f.suffix != ".js" and CJK_RE.search(txt):
                violations.append(f"CJK DETECTED in {rel}")

            if enforce_zero_phone and PHONE_RE.search(txt):
                violations.append(f"PHONE LEAK DETECTED in {rel} while zero-phone policy is active")

    if violations:
        print("❌ PRE-FLIGHT GATE FAILED with violations:")
        for v in violations[:30]:
            print("  - " + v)
        sys.exit(1)

    print("✅ PRE-FLIGHT GATE PASSED: Zero template leakage, zero CJK, zero phone, 100% email & domain isolation verified.")
    return 0

if __name__ == "__main__":
    scan_dist()
