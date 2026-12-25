#!/usr/bin/env python3
from __future__ import annotations
import json, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "oe" / "packages"))

def test_reg():
    r = json.loads((ROOT / "oe/core/CORE-OE-STACKS-HANDBOOK-GUIDE.json").read_text())
    assert len(r["stacks"]) == 4
    assert r["live_dispatch"] is False

def test_auth():
    a = json.loads((ROOT / "oe/core/HANDBOOK-AUTHORITY-MODEL.json").read_text())
    assert a["seat_n"] >= 20

def test_pkg():
    from ai.ecxi.handbook_core_oe import productization_package
    assert productization_package()["verdict"] == "HANDBOOK_CORE_OE_WIRED"
    from ai.ecxi.productization_guide_wire import productization_package as g
    assert g()["verdict"] == "PRODUCTIZATION_GUIDE_WIRED"

def main():
    failed=0
    for t in [test_reg, test_auth, test_pkg]:
        try:
            t(); print("PASS", t.__name__)
        except Exception as e:
            failed += 1; print("FAIL", t.__name__, e)
    print(f"RESULT {3-failed}/3 fail={failed}")
    return 0 if failed==0 else 1
if __name__ == "__main__":
    raise SystemExit(main())
