#!/usr/bin/env python3
from __future__ import annotations
import json, sys
from pathlib import Path
CORE = ['traefik', 'authentik-lqhe', 'globexdata-appstack', 'perplexica-xlet']
def main():
    roots = [Path("/opt/data/ECXIOSX-ECXIBOT-CORE-OE-QTRUST-ECXIOSK-THIRE-CO-WIRE-20261225"), Path("/opt/data/github-energycapitalx0/ecxiosx"), Path("/opt/data/github-energycapitalx0/ECXIBOT"), Path(__file__).resolve().parents[1]]
    reg=None
    for r in roots:
        for rel in ("oe/core/CORE-OE-STACKS-QTRUST-ECXIOSK-THIRE-CO.json",
                    "oe/core/CORE-OE-STACKS.json",
                    "registers/CORE-OE-STACKS.json",
                    "estate-bind/CORE-OE-STACKS-QTRUST-ECXIOSK-THIRE-CO.json"):
            p=r/rel
            if p.exists():
                reg=json.loads(p.read_text()); print("register", p); break
        if reg: break
    if not reg:
        print("FAIL no reg"); return 1
    ids=[s.get("id") for s in reg.get("stacks") or []]
    if ids != CORE:
        print("FAIL stacks", ids); return 1
    subs=reg.get("sibling_substrates") or [s.get("url") for s in (reg.get("substrates") or [])]
    need={"https://github.com/energycapitalx0/qtrust",
           "https://github.com/energycapitalx0/ecxiosk",
           "https://github.com/energycapitalx0/thire-co-"}
    if not need.issubset(set(subs or [])):
        print("FAIL substrates", subs); return 1
    if reg.get("live_dispatch") is not False:
        print("FAIL live_dispatch"); return 1
    print("stacks", ids)
    print("substrates_n", len(subs or []))
    print("all_core_up", reg.get("all_core_up"))
    print("stage", reg.get("stage"))
    print("PASS"); return 0
if __name__ == "__main__":
    raise SystemExit(main())
