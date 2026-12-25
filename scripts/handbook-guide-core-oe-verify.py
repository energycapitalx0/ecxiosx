#!/usr/bin/env python3
from __future__ import annotations
import json, sys
from pathlib import Path
CORE = ["traefik", "authentik-lqhe", "globexdata-appstack", "perplexica-xlet"]

def main():
    roots = [Path(__file__).resolve().parents[1], Path("/opt/data/ECXIOSX-ECXIBOT-CORE-OE-HANDBOOK-PRODUCTIZATION-GUIDE-WIRE-20261225"),
             Path("/opt/data/github-energycapitalx0/ecxiosx"),
             Path("/opt/data/github-energycapitalx0/ECXIBOT")]
    reg = None
    for r in roots:
        for rel in ("oe/core/CORE-OE-STACKS.json", "registers/CORE-OE-STACKS.json",
                    "estate-bind/CORE-OE-STACKS-HANDBOOK-GUIDE.json"):
            p = r / rel
            if p.exists():
                reg = json.loads(p.read_text()); print("register", p); break
        if reg: break
    if not reg:
        print("FAIL no reg"); return 1
    ids = [s.get("id") for s in reg.get("stacks") or []]
    if ids != CORE:
        print("FAIL stacks", ids); return 1
    auth = None
    for r in roots + [Path("/opt/data/ECXIOSX-ECXIBOT-CORE-OE-HANDBOOK-PRODUCTIZATION-GUIDE-WIRE-20261225")]:
        for rel in ("oe/core/HANDBOOK-AUTHORITY-MODEL.json", "registers/HANDBOOK-AUTHORITY-MODEL.json"):
            p = r / rel
            if p.exists():
                auth = json.loads(p.read_text()); break
        if auth: break
    if not auth or not auth.get("invariant", {}).get("execution"):
        print("FAIL authority"); return 1
    cat = None
    for r in roots + [Path("/opt/data/ECXIOSX-ECXIBOT-CORE-OE-HANDBOOK-PRODUCTIZATION-GUIDE-WIRE-20261225")]:
        p = r / "oe/core/PRODUCTIZATION-DEVELOPER-GUIDE-CATALOG-BIND.json"
        if not p.exists():
            p = r / "registers/PRODUCTIZATION-DEVELOPER-GUIDE-CATALOG-BIND.json"
        if p.exists():
            cat = json.loads(p.read_text()); break
    if not cat or cat.get("branches_n", 0) < 1:
        print("FAIL catalog"); return 1
    print("stacks", ids)
    print("seats", auth.get("seat_n"))
    print("catalog_ent_dirs", cat.get("enterprise_2027", {}).get("directories_n"))
    print("PASS"); return 0
if __name__ == "__main__":
    raise SystemExit(main())
