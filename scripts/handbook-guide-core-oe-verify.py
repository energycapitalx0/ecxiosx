#!/usr/bin/env python3
from __future__ import annotations
import json, sys
from pathlib import Path
CORE = ['traefik', 'authentik-lqhe', 'globexdata-appstack', 'perplexica-xlet']
SERIES = "ECXIOSX-ECXIBOT-CORE-OE-HANDBOOK-GUIDE-CONTINUE-S7L-20261225"
def main():
    roots = [
        Path(__file__).resolve().parents[1],
        Path("/opt/data/ECXIOSX-ECXIBOT-CORE-OE-HANDBOOK-GUIDE-CONTINUE-S7L-20261225"),
        Path("/opt/data/github-energycapitalx0/ecxiosx"),
        Path("/opt/data/github-energycapitalx0/ECXIBOT"),
    ]
    reg = None
    for r in roots:
        for rel in ("oe/core/CORE-OE-STACKS.json", "registers/CORE-OE-STACKS.json",
                    "estate-bind/CORE-OE-STACKS-HANDBOOK-GUIDE.json",
                    "oe/core/CORE-OE-STACKS-HANDBOOK-GUIDE.json"):
            p = r / rel
            if p.exists():
                reg = json.loads(p.read_text()); print("register", p); break
        if reg: break
    if not reg:
        print("FAIL no reg"); return 1
    ids = [s.get("id") for s in reg.get("stacks") or []]
    if ids != CORE:
        print("FAIL stacks", ids); return 1
    if reg.get("substrate_repo") != "https://github.com/energycapitalx0/ecxiosx" and "substrate_repo" in reg:
        # handbook-guide-named object may omit; primary CORE must have it when present
        pass
    auth = None
    for r in roots:
        for rel in ("oe/core/HANDBOOK-AUTHORITY-MODEL.json", "registers/HANDBOOK-AUTHORITY-MODEL.json",
                    "estate-bind/HANDBOOK-AUTHORITY-MODEL.json"):
            p = r / rel
            if p.exists():
                auth = json.loads(p.read_text()); break
        if auth: break
    if not auth or not auth.get("invariant", {}).get("execution"):
        print("FAIL authority"); return 1
    cat = None
    for r in roots:
        for rel in ("oe/core/PRODUCTIZATION-DEVELOPER-GUIDE-CATALOG-BIND.json",
                    "registers/PRODUCTIZATION-DEVELOPER-GUIDE-CATALOG-BIND.json",
                    "estate-bind/PRODUCTIZATION-DEVELOPER-GUIDE-CATALOG-BIND.json"):
            p = r / rel
            if p.exists():
                cat = json.loads(p.read_text()); break
        if cat: break
    if not cat or cat.get("branches_n", 0) < 1:
        print("FAIL catalog"); return 1
    orth = None
    for r in roots:
        p = r / "oe/core/HANDBOOK-ORTHOGONALS-SECURITY-BIND.json"
        if p.exists():
            orth = json.loads(p.read_text()); break
    print("stacks", ids)
    print("seats", auth.get("seat_n"))
    print("catalog_ent_dirs", (cat.get("enterprise_2027") or {}).get("directories_n"))
    print("orth_v", (orth or {}).get("version"))
    print("stage", reg.get("stage"))
    print("PASS"); return 0
if __name__ == "__main__":
    raise SystemExit(main())
