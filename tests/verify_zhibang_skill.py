#!/usr/bin/env python3
"""
Zero-Dependency Verification Test for zhibangstraws-export-site-master skill.
Verifies structure, syntax, sensitive secret exclusions, facts integrity, and benchmark readiness.
"""
import json
import py_compile
import re
import sys
from pathlib import Path

SKILL_ROOT = Path(__file__).resolve().parent.parent
if not (SKILL_ROOT / "SKILL.md").exists() and (SKILL_ROOT / "zhibangstraws-export-site-master" / "SKILL.md").exists():
    SKILL_ROOT = SKILL_ROOT / "zhibangstraws-export-site-master"

REQUIRED_SCRIPTS = [
    "build_kb.py",
    "import_catalog.py",
    "generate_brand_assets.py",
    "build_site.py",
    "optimize_meta_seo.py",
    "verify_preflight_security.py",
    "audit_chatgpt_geo_benchmark.py",
    "run_orchestrator.py",
    "deploy_and_submit_gsc.py",
    "server.py",
]

REQUIRED_TEMPLATES = [
    "public-facts.json",
    "ma_dpp_catalog.json",
    "title-fusion-audit.json",
    "meta-seo-rules.json",
    "chatgpt-top10-trends-benchmark.json",
    "chatgpt-google-trends-top10-keywords.json",
    "design-tokens.css",
    "standards-cross-reference.json",
]

REQUIRED_REFERENCES = [
    "chatgpt-search-geo-standard.md",
    "operations-manual.md",
    "shishi-plastics-accessories-cluster.md",
    "buyer-strategy.md",
]

FORBIDDEN_PATTERNS = [
    re.compile(r"/Users/[a-zA-Z0-9._-]+"),
    re.compile(r"gho_[A-Za-z0-9]{20,}"),
    re.compile(r"AIza[0-9A-Za-z_-]{25,}"),
    re.compile(r"sk-[A-Za-z0-9]{20,}"),
    re.compile(r"\bNaike[0-9]+\b"),
    re.compile(r"\bjunlian\b", re.I),
    re.compile(r"\bshoppingbagoem\b", re.I),
    re.compile(r"travelbagsoem\.com", re.I),
    re.compile(r"wideway", re.I),
    re.compile(r"\baugur\b", re.I),
    re.compile(r"\bzhina\b", re.I),
    re.compile(r"ppwovenbagoem\.com", re.I),
]

def main():
    print("==================================================")
    print("Running ZHIBANG Skill Zero-Dependency Verification")
    print("==================================================")

    # 1. Structural requirements
    assert (SKILL_ROOT / "SKILL.md").exists(), "Missing SKILL.md"
    assert (SKILL_ROOT / "AGENTS.md").exists(), "Missing AGENTS.md"
    assert (SKILL_ROOT / ".env.example").exists(), "Missing .env.example"
    print("✓ Structural files (SKILL.md, AGENTS.md, .env.example) verified.")

    # 2. Python syntax checks
    for s in REQUIRED_SCRIPTS:
        sp = SKILL_ROOT / "scripts" / s
        assert sp.exists(), f"Missing script: {s}"
        py_compile.compile(str(sp), doraise=True)
    print(f"✓ All {len(REQUIRED_SCRIPTS)} Python scripts compiled successfully.")

    # 3. Templates check
    for t in REQUIRED_TEMPLATES:
        assert (SKILL_ROOT / "templates" / t).exists(), f"Missing template: {t}"
    print(f"✓ All {len(REQUIRED_TEMPLATES)} required templates verified.")

    # 4. References check
    for r in REQUIRED_REFERENCES:
        assert (SKILL_ROOT / "references" / r).exists(), f"Missing reference: {r}"
    print(f"✓ All {len(REQUIRED_REFERENCES)} references verified.")

    # 5. Public facts & DPP integrity
    facts = json.loads((SKILL_ROOT / "templates" / "public-facts.json").read_text(encoding="utf-8"))
    assert len(facts) == 8, f"Expected 8 fact modules, got {len(facts)}"
    print(f"✓ Verified 8 RenWork Export KB fact modules.")

    dpp = json.loads((SKILL_ROOT / "templates" / "ma_dpp_catalog.json").read_text(encoding="utf-8"))
    assert len(dpp) == 124, f"Expected 124 DPP SKUs, got {len(dpp)}"
    for item in dpp:
        assert "100015" in item.get("dpp_id", ""), "Missing Node 100015 code"
        assert not item.get("passport_url", "").endswith(".html"), "DPP URL must be Clean URL"
    print(f"✓ Verified 124 ISO/IEC 15459 Node 100015 DPP records.")

    audit = json.loads((SKILL_ROOT / "templates" / "title-fusion-audit.json").read_text(encoding="utf-8"))
    fused = audit if isinstance(audit, list) else audit.get("fused_records", [])
    assert len(fused) == 124, f"Expected 124 fused records, got {len(fused)}"
    print(f"✓ Verified 124 Title-Fusion catalog records.")

    # 6. Leakage & credential scan
    for p in SKILL_ROOT.rglob("*"):
        if ".git" in p.parts or "__pycache__" in p.parts:
            continue
        if p.is_file() and p.suffix in {".py", ".md", ".json", ".css", ".example"}:
            if p.name in ["verify_zhibang_skill.py", "verify_preflight_security.py"]:
                continue
            txt = p.read_text(encoding="utf-8", errors="ignore")
            for pat in FORBIDDEN_PATTERNS:
                m = pat.search(txt)
                assert not m, f"Forbidden leak '{m.group(0)}' found in {p.relative_to(SKILL_ROOT)}"
    print("✓ Zero credentials, personal paths, or foreign customer leaks found.")

    # 7. Benchmark Verification
    dist_dir = SKILL_ROOT / "dist"
    if not dist_dir.exists():
        dist_dir = SKILL_ROOT.parent / "dist"
    if dist_dir.exists():
        sys.path.insert(0, str(SKILL_ROOT / "scripts"))
        from audit_chatgpt_geo_benchmark import run_benchmark
        score, results = run_benchmark(dist_dir)
        assert score == 100, f"Benchmark score is {score}/100, expected 100/100"
        print(f"✓ Verified 100/100 benchmark score on dist/.")
    else:
        print("ℹ dist/ not present in current root (standalone mode), skipped live benchmark execution.")

    print("\n✅ ALL TESTS PASSED: Skill is 100% verified and ready for deployment.")
    return 0

if __name__ == "__main__":
    main()
