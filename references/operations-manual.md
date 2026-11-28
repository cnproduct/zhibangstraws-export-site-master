# ZHIBANG Operations & Build Manual

## 1. Quick Recompilation
```bash
python3 scripts/build_site.py
python3 scripts/optimize_meta_seo.py
python3 scripts/verify_preflight_security.py
python3 scripts/audit_chatgpt_geo_benchmark.py
```

## 2. Local Preview Server
```bash
python3 scripts/server.py
# Open http://localhost:8036
```

## 3. IndexNow Broadcast
```bash
python3 scripts/deploy_and_submit_gsc.py --indexnow
```
