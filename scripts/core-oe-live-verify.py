#!/usr/bin/env python3
"""Verify CORE OE live wire."""
from __future__ import annotations
import json, sys
from pathlib import Path

NEED = ["traefik", "authentik-lqhe", "globexdata-appstack", "perplexica-xlet"]

def main():
    roots = [
        Path(__file__).resolve().parents[1],
        Path("/opt/data/github-energycapitalx0/ecxiosx"),
        Path("/opt/data/ECXIOSX-ECXIBOT-CORE-OE-LIVE-PERPLEXICA-HERMES-WEBUI-WIRE-20261225"),
    ]
    reg = None
    path = None
    for r in roots:
        for rel in (
            "oe/core/CORE-OE-LIVE.json",
            "oe/live/CORE-OE-LIVE.json",
            "registers/CORE-OE-LIVE.json",
            "oe/core/CORE-OE-STACKS.json",
            "registers/CORE-OE-STACKS.json",
        ):
            p = r / rel
            if p.exists():
                reg = json.loads(p.read_text()); path = p; break
        if reg:
            break
    if not reg:
        print("FAIL no register"); return 1
    print("register", path)
    ids = [s["id"] for s in reg.get("stacks", [])]
    miss = [n for n in NEED if n not in ids]
    print("ids", ids)
    print("all_core_up", reg.get("all_core_up"))
    print("companion_up", reg.get("companion_up"))
    if miss:
        print("FAIL missing", miss); return 1
    if reg.get("all_core_up") is not True:
        print("FAIL all_core_up"); return 1
    print("PASS"); return 0

if __name__ == "__main__":
    raise SystemExit(main())
