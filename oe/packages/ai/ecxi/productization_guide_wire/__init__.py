"""Productization Developer Guide catalog bind."""
from __future__ import annotations
import json
from pathlib import Path
SERIES = "ECXIOSX-ECXIBOT-CORE-OE-HANDBOOK-PRODUCTIZATION-GUIDE-WIRE-20261225"
ATTR = "POWERED BY ECXI · MANAGED BY ENERGY CAPITAL LLC"

def load() -> dict:
    cands = [
        Path(__file__).resolve().parents[4] / "registers" / "PRODUCTIZATION-DEVELOPER-GUIDE-CATALOG-BIND.json",
        Path("/opt/data/ECXIOSX-ECXIBOT-CORE-OE-HANDBOOK-PRODUCTIZATION-GUIDE-WIRE-20261225/registers/PRODUCTIZATION-DEVELOPER-GUIDE-CATALOG-BIND.json"),
        Path("/opt/data/github-energycapitalx0/ecxiosx/oe/core/PRODUCTIZATION-DEVELOPER-GUIDE-CATALOG-BIND.json"),
        Path("/opt/data/github-energycapitalx0/ECXIBOT/estate-bind/PRODUCTIZATION-DEVELOPER-GUIDE-CATALOG-BIND.json"),
    ]
    for p in cands:
        if p.exists():
            return json.loads(p.read_text())
    raise FileNotFoundError("catalog bind")

def verify() -> dict:
    d = load()
    ok = d.get("catalog_law", "").startswith("navigation") and d.get("branches_n", 0) >= 1
    return {
        "ok": ok,
        "branches_n": d.get("branches_n"),
        "enterprise_dirs": (d.get("enterprise_2027") or {}).get("directories_n"),
        "guide_sha16": d.get("guide_sha256_16"),
        "ci_docker_law": d.get("ci_docker_law"),
    }

def productization_package() -> dict:
    v = verify()
    return {
        "package": "ai.ecxi.productization_guide_wire",
        "series": SERIES,
        "verdict": "PRODUCTIZATION_GUIDE_WIRED" if v["ok"] else "INCOMPLETE",
        "verify": v,
        "attribution": ATTR,
    }
