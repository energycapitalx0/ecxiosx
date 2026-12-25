#!/usr/bin/env python3
from __future__ import annotations
import json, sys
from pathlib import Path
ROOTS = [
    Path(__file__).resolve().parents[1],
    Path("/opt/data/ECXIOSX-DUALUSE-A2A-OSINT-LOS-THIRE360-LIVE-HUD-20261225"),
    Path("/opt/data/github-energycapitalx0/ecxiosx"),
]
def load(rel):
    for r in ROOTS:
        p = r / rel
        if p.exists():
            return json.loads(p.read_text()), p
    return None, None
def main():
    cap, _ = load("registers/CAP-SUPPRESS.json")
    if not cap:
        cap, _ = load("oe/core/CAP-SUPPRESS.json")
    # also try dualuse path on floor only
    if not cap:
        for r in ROOTS:
            p = r / "dualuse/CAP-SUPPRESS.json"
            if p.exists():
                cap = json.loads(p.read_text()); break
    assert cap and cap.get("cap_suppress") is True, "CAP suppress missing"
    hud, hp = load("registers/HUD-GATEWAY-LIVE.json")
    if not hud:
        hud, hp = load("oe/hud/GATEWAY-LIVE.json")
    if not hud:
        hud, hp = load("oe/core/HUD-GATEWAY-LIVE.json")
    assert hud and hud.get("code") == "LIVE", f"HUD not LIVE: {hud}"
    osint, _ = load("registers/OSINT-CLASSES.json")
    if not osint:
        osint, _ = load("oe/osint/REGISTER.json")
    assert osint and len(osint.get("classes") or []) == 3
    ids = {c["id"] for c in osint["classes"]}
    assert ids == {"ecxi-osint-intel-intake", "ecxi-osint-tech-dash", "ecxi-osint-bugbounty-ledgers"}
    print("PASS cap_suppress", True)
    print("PASS hud", hud.get("code"), hp)
    print("PASS osint", sorted(ids))
    print("PASS")
    return 0
if __name__ == "__main__":
    raise SystemExit(main())
