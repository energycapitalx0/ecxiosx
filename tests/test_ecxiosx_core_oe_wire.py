#!/usr/bin/env python3
"""In-repo CORE OE wire tests for ecxiosx substrate."""
from __future__ import annotations
import json, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]

def test_core_register():
    reg = json.loads((ROOT / "oe/core/CORE-OE-STACKS.json").read_text())
    ids = [s["id"] for s in reg["stacks"]]
    for c in ["traefik", "authentik-lqhe", "globexdata-appstack", "perplexica-xlet"]:
        assert c in ids, c
    assert reg["substrate_repo"] == "https://github.com/energycapitalx0/ecxiosx"
    assert all(s.get("oe_class") == "CORE" for s in reg["stacks"])

def test_estate_bind_note():
    p = ROOT / "estate-bind/ECXIOSX-CORE-OE-ECXIOSX-REPO-BIND-20261225.md"
    assert p.exists()
    t = p.read_text()
    assert "traefik" in t and "authentik-lqhe" in t

def test_scripts():
    assert (ROOT / "scripts/ecxiosx-core-oe-ensure.sh").exists()
    assert (ROOT / "scripts/ecxiosx-core-oe-verify.py").exists()
    assert (ROOT / "oe/stages/S7b-ecxiosx-repo-core-oe.sh").exists()

def test_compose_overlay():
    y = (ROOT / "oe/compose/docker-compose.core-oe.yml").read_text()
    assert "x-external_compose_projects" in y
    for c in ["traefik", "authentik-lqhe", "globexdata-appstack", "perplexica-xlet"]:
        assert c in y

def test_no_daylight_mutation_markers():
    # ensure we did not drop a marker claiming we rewrote release/
    assert not (ROOT / "release/ECXI-CORE-OE-MUTATION").exists()

def main():
    tests = [v for k, v in sorted(globals().items()) if k.startswith("test_")]
    failed = 0
    for t in tests:
        try:
            t(); print(f"PASS {t.__name__}")
        except Exception as e:
            failed += 1; print(f"FAIL {t.__name__}: {e}")
    print(f"RESULT {len(tests)-failed}/{len(tests)} fail={failed}")
    return 0 if failed == 0 else 1

if __name__ == "__main__":
    raise SystemExit(main())
