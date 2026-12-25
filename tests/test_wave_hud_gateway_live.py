#!/usr/bin/env python3
from __future__ import annotations
import json, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "oe" / "packages"))
def test_hud_live():
    r = json.loads((ROOT / "oe/hud/GATEWAY-LIVE.json").read_text())
    assert r["code"] == "LIVE"
def test_cap():
    c = json.loads((ROOT / "oe/core/CAP-SUPPRESS.json").read_text())
    assert c["cap_suppress"] is True
def test_osint():
    o = json.loads((ROOT / "oe/osint/REGISTER.json").read_text())
    assert len(o["classes"]) == 3
def test_pkg():
    from ai.ecxi.ecxiosx_hud_gateway import productization_package
    assert productization_package()["verdict"] == "HUD_GATEWAY_LIVE"
def main():
    failed=0
    for t in [test_hud_live, test_cap, test_osint, test_pkg]:
        try: t(); print("PASS", t.__name__)
        except Exception as e:
            failed+=1; print("FAIL", t.__name__, e)
    print(f"RESULT {4-failed}/4 fail={failed}")
    return 0 if failed==0 else 1
if __name__ == "__main__":
    raise SystemExit(main())
