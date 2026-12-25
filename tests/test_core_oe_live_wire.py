#!/usr/bin/env python3
from __future__ import annotations
import json, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]

def test_live_register():
    reg = json.loads((ROOT / "oe/core/CORE-OE-LIVE.json").read_text())
    ids = [s["id"] for s in reg["stacks"]]
    for c in ["traefik", "authentik-lqhe", "globexdata-appstack", "perplexica-xlet", "hermes-webui-ewej"]:
        assert c in ids
    assert reg["all_core_up"] is True

def test_endpoints():
    ep = json.loads((ROOT / "oe/live/ENDPOINTS.json").read_text())
    assert ep.get("endpoints")
    names = [e["id"] for e in ep["endpoints"]]
    assert "perplexica-xlet-tinyauth" in names
    assert "hermes-webui-ewej-webui" in names

def test_scripts():
    assert (ROOT / "scripts/core-oe-live-ensure.sh").exists()
    assert (ROOT / "scripts/core-oe-live-verify.py").exists()
    assert (ROOT / "oe/stages/S7g-core-oe-live.sh").exists()

def test_estate_bind():
    p = ROOT / "estate-bind/ECXIOSX-CORE-OE-LIVE-PERPLEXICA-HERMES-WEBUI-20261225.md"
    assert p.exists() and "loopback" in p.read_text().lower()

def main():
    failed = 0
    tests = [v for k, v in sorted(globals().items()) if k.startswith("test_")]
    for t in tests:
        try:
            t(); print("PASS", t.__name__)
        except Exception as e:
            failed += 1; print("FAIL", t.__name__, e)
    print(f"RESULT {len(tests)-failed}/{len(tests)} fail={failed}")
    return 0 if failed == 0 else 1
if __name__ == "__main__":
    raise SystemExit(main())
