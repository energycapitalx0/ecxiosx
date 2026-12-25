#!/usr/bin/env python3
"""Verify authentik-lqhe live CORE OE wire."""
from __future__ import annotations
import json, sys
from pathlib import Path

EXPECT_IDS = {
    "authentik-lqhe-authentik-server-1": "41eace658564",
    "authentik-lqhe-authentik-worker-1": "9254cdae72f8",
    "authentik-lqhe-postgresql-1": "8c19849ecee3",
    "authentik-lqhe-redis-1": "4afaa62dee02",
}

def main():
    roots = [
        Path(__file__).resolve().parents[1],
        Path("/opt/data/github-energycapitalx0/ecxiosx"),
        Path("/opt/data/ECXIOSX-ECXIBOT-CORE-OE-LIVE-AUTHENTIK-LQHE-WIRE-20261225"),
    ]
    reg = None
    path = None
    for r in roots:
        for rel in (
            "oe/core/AUTHENTIK-LQHE-LIVE.json",
            "oe/live/authentik-lqhe/REGISTER.json",
            "registers/AUTHENTIK-LQHE-LIVE.json",
        ):
            p = r / rel
            if p.exists():
                reg = json.loads(p.read_text()); path = p; break
        if reg:
            break
    if not reg:
        print("FAIL no register"); return 1
    print("register", path)
    ids = reg.get("container_ids_of_record") or {}
    for k, v in EXPECT_IDS.items():
        if ids.get(k) != v:
            print("FAIL id", k, ids.get(k), "!=", v); return 1
    if reg.get("stack_up") is not True:
        print("FAIL stack_up"); return 1
    if not reg.get("urls", {}).get("host_auth_flow"):
        print("FAIL urls"); return 1
    print("ids_ok", True)
    print("stack_up", reg.get("stack_up"))
    print("all_core_up", reg.get("all_core_up"))
    print("PASS"); return 0

if __name__ == "__main__":
    raise SystemExit(main())
