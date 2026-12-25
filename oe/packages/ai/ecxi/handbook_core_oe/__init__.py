"""Handbook-driven CORE OE + authority model."""
from __future__ import annotations
import json
from pathlib import Path
SERIES = "ECXIOSX-ECXIBOT-CORE-OE-HANDBOOK-PRODUCTIZATION-GUIDE-WIRE-20261225"
ATTR = "POWERED BY ECXI · MANAGED BY ENERGY CAPITAL LLC"
CORE = ["traefik", "authentik-lqhe", "globexdata-appstack", "perplexica-xlet"]

def _paths(name: str):
    here = Path(__file__).resolve()
    return [
        here.parents[4] / "registers" / name,
        Path("/opt/data/ECXIOSX-ECXIBOT-CORE-OE-HANDBOOK-PRODUCTIZATION-GUIDE-WIRE-20261225/registers") / name,
        Path("/opt/data/github-energycapitalx0/ecxiosx/oe/core") / name,
        Path("/opt/data/github-energycapitalx0/ECXIBOT/estate-bind") / name.replace("CORE-OE-STACKS.json", "CORE-OE-STACKS-HANDBOOK-GUIDE.json"),
    ]

def load(name: str = "CORE-OE-STACKS.json") -> dict:
    for p in _paths(name):
        if p.exists():
            return json.loads(p.read_text())
    raise FileNotFoundError(name)

def verify() -> dict:
    reg = load()
    auth = load("HANDBOOK-AUTHORITY-MODEL.json")
    ids = [s.get("id") for s in reg.get("stacks") or []]
    ok = ids == CORE and auth.get("command_smoke", {}).get("health_ok") is True
    return {
        "ok": ok,
        "ids": ids,
        "all_core_up": reg.get("all_core_up"),
        "seat_n": auth.get("seat_n"),
        "invariant": auth.get("invariant"),
        "series": reg.get("series"),
    }

def productization_package() -> dict:
    v = verify()
    return {
        "package": "ai.ecxi.handbook_core_oe",
        "series": SERIES,
        "verdict": "HANDBOOK_CORE_OE_WIRED" if v["ok"] else "INCOMPLETE",
        "verify": v,
        "attribution": ATTR,
    }
