#!/usr/bin/env python3
from __future__ import annotations
import json, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
EXPECT = {
    "authentik-lqhe-authentik-server-1": "41eace658564",
    "authentik-lqhe-authentik-worker-1": "9254cdae72f8",
    "authentik-lqhe-postgresql-1": "8c19849ecee3",
    "authentik-lqhe-redis-1": "4afaa62dee02",
}

def test_register():
    reg = json.loads((ROOT / "oe/core/AUTHENTIK-LQHE-LIVE.json").read_text())
    for k, v in EXPECT.items():
        assert reg["container_ids_of_record"][k] == v
    assert reg["stack_up"] is True

def test_live_dir():
    assert (ROOT / "oe/live/authentik-lqhe/REGISTER.json").exists()
    assert (ROOT / "oe/live/authentik-lqhe/ENDPOINTS.json").exists()

def test_scripts():
    assert (ROOT / "scripts/authentik-lqhe-live-ensure.sh").exists()
    assert (ROOT / "oe/stages/S7h-authentik-lqhe-live.sh").exists()

def test_endpoints_merged():
    ep = json.loads((ROOT / "oe/live/ENDPOINTS.json").read_text())
    ids = [e.get("id") for e in ep.get("endpoints") or []]
    assert "authentik-lqhe-server" in ids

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
