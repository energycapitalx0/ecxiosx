"""ECXIBOT handbook bind — observe command; no live dispatch."""
from __future__ import annotations
SERIES = "ECXIOSX-ECXIBOT-CORE-OE-HANDBOOK-PRODUCTIZATION-GUIDE-WIRE-20261225"
ATTR = "POWERED BY ECXI · MANAGED BY ENERGY CAPITAL LLC"
CORE = ["traefik", "authentik-lqhe", "globexdata-appstack", "perplexica-xlet"]

def runtime_depends() -> dict:
    return {
        "class": "CORE_RUNTIME_PLUS_HANDBOOK_COMMAND_OBSERVE",
        "stacks": list(CORE),
        "android_status": "BUILD_STARTED",
        "live_dispatch": False,
        "command_execute": False,
        "security_default": "draft_only",
    }

def verify() -> dict:
    r = runtime_depends()
    ok = r["live_dispatch"] is False and r["command_execute"] is False and len(r["stacks"]) == 4
    return {"ok": ok, "runtime": r}

def productization_package() -> dict:
    v = verify()
    return {
        "package": "ai.ecxi.ecxibot_handbook_core",
        "series": SERIES,
        "verdict": "ECXIBOT_HANDBOOK_BOUND" if v["ok"] else "INCOMPLETE",
        "verify": v,
        "attribution": ATTR,
    }
