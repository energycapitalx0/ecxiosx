"""Stamp THIRE-CONTROLLER-360 integration onto ECXI productization planes."""
from __future__ import annotations
import json
from pathlib import Path
from typing import Any

SERIES = "ECXIOSX-DUALUSE-A2A-OSINT-LOS-THIRE360-LIVE-HUD-20261225"
ATTR = "POWERED BY ECXI · MANAGED BY ENERGY CAPITAL LLC"
MO = "THIRE-CONTROLLER-360"
IDENTITY = "ECXII == VPS-LONW"


def stamp_payload(plane_name: str) -> dict[str, Any]:
    return {
        "object": "THIRE-360-PLANE-STAMP",
        "plane": plane_name,
        "series": SERIES,
        "mo": MO,
        "identity": IDENTITY,
        "cap_suppress": True,
        "dualuse_a2a": True,
        "osint_classes": [
            "ecxi-osint-intel-intake",
            "ecxi-osint-tech-dash",
            "ecxi-osint-bugbounty-ledgers",
        ],
        "los_oe": "ECXIOSX-LOS",
        "hud_gateway_code": "LIVE",
        "attribution": ATTR,
    }


def wire_plane(plane_dir: Path) -> dict:
    plane_dir = Path(plane_dir)
    if not plane_dir.is_dir():
        return {"ok": False, "path": str(plane_dir), "error": "missing"}
    name = plane_dir.name
    dest_dir = plane_dir / "thire360" / "NEXT-WAVE-20261225"
    dest_dir.mkdir(parents=True, exist_ok=True)
    payload = stamp_payload(name)
    (dest_dir / "INTEGRATION.json").write_text(json.dumps(payload, indent=2) + "\n")
    (plane_dir / "THIRE-CONTROLLER-360-ECXII-VPS-LONW.json").write_text(
        json.dumps({"mo": MO, "identity": IDENTITY, "series": SERIES, "plane": name,
                    "cap_suppress": True, "hud_gateway": "LIVE", "attribution": ATTR}, indent=2) + "\n"
    )
    # command-plan pointer
    cp = plane_dir / "command-plan"
    cp.mkdir(parents=True, exist_ok=True)
    (cp / "NEXT-WAVE-POINTER.json").write_text(json.dumps({
        "series": SERIES, "mo": MO, "hud_gateway": "LIVE", "cap_suppress": True,
        "osint": True, "a2a": True, "los_oe": True,
    }, indent=2) + "\n")
    return {"ok": True, "plane": name, "path": str(dest_dir)}


def productization_package() -> dict:
    return {
        "package": "ai.ecxi.thire360_plane_wire",
        "series": SERIES,
        "mo": MO,
        "verdict": "THIRE360_PLANE_WIRE_READY",
        "attribution": ATTR,
    }
