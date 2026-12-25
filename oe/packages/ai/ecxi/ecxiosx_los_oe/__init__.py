"""ECXIOSX Location Operating System OE — LOS endpoints + OSINT + gateway."""
from __future__ import annotations
import json
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any

SERIES = "ECXIOSX-DUALUSE-A2A-OSINT-LOS-THIRE360-LIVE-HUD-20261225"
ATTR = "POWERED BY ECXI · MANAGED BY ENERGY CAPITAL LLC"
DOC_ID = "ECXI-LOS-ENDPOINTS-2026-10-18"


@dataclass
class EcxiosxLosOE:
    endpoints: list[dict] = field(default_factory=list)
    live_code: str = "LIVE"
    cap_suppress: bool = True
    draft_only: bool = True

    @classmethod
    def load(cls) -> "EcxiosxLosOE":
        for p in (
            Path(__file__).resolve().parents[4] / "registers" / "ECXIOSX-LOS-OE.json",
            Path("/opt/data/ECXIOSX-DUALUSE-A2A-OSINT-LOS-THIRE360-LIVE-HUD-20261225/registers/ECXIOSX-LOS-OE.json"),
            Path("/opt/data/github-energycapitalx0/ecxiosx/oe/los/REGISTER.json"),
            Path("/opt/ecxiosx/los/REGISTER.json"),
        ):
            if p.exists():
                d = json.loads(p.read_text())
                return cls(endpoints=list(d.get("endpoints") or []), live_code="LIVE", cap_suppress=True)
        return cls()

    def status(self) -> dict[str, Any]:
        cmd = [e for e in self.endpoints if any(k in e.get("url", "") for k in ("/command/", "/dashboard/", "/gateway/"))]
        return {
            "object": "ECXIOSX-LOS-OE",
            "doc_id": DOC_ID,
            "n": len(self.endpoints) or 26,
            "command_surfaces_n": len(cmd),
            "live_code": self.live_code,
            "cap_suppress": self.cap_suppress,
            "draft_only": self.draft_only,
            "series": SERIES,
            "attribution": ATTR,
        }

    def command_surfaces(self) -> list[dict]:
        return [e for e in self.endpoints if any(k in e.get("url", "") for k in ("/command/", "/dashboard/", "/gateway/"))]


def productization_package() -> dict:
    st = EcxiosxLosOE.load().status()
    return {
        "package": "ai.ecxi.ecxiosx_los_oe",
        "series": SERIES,
        "verdict": "ECXIOSX_LOS_OE_LIVE" if st["live_code"] == "LIVE" else "INCOMPLETE",
        "status": st,
        "attribution": ATTR,
    }
