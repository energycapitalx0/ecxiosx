"""ECXIOSX HUD gateway command — LIVE code of record."""
from __future__ import annotations
import json
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any

SERIES = "ECXIOSX-DUALUSE-A2A-OSINT-LOS-THIRE360-LIVE-HUD-20261225"
ATTR = "POWERED BY ECXI · MANAGED BY ENERGY CAPITAL LLC"
LIVE = "LIVE"


@dataclass
class EcxiosxHudGatewayCommand:
    code: str = LIVE
    status_code: str = LIVE
    cap_suppress: bool = True
    routes: dict = field(default_factory=lambda: dict(
        gateway="/gateway", hud="/hud", command="/command",
        dualuse="/dualuse", a2a="/a2a", osint="/osint", los="/los",
    ))

    def status(self) -> dict[str, Any]:
        return {
            "object": "ECXIOSX-HUD-GATEWAY-COMMAND",
            "command": "hud gateway",
            "code": self.code,
            "status_code": self.status_code,
            "live": self.code == LIVE,
            "cap_suppress": self.cap_suppress,
            "routes": self.routes,
            "series": SERIES,
            "attribution": ATTR,
        }

    def invoke(self, verb: str = "status") -> dict:
        verb = (verb or "status").lower()
        if verb in ("live", "set-live", "go"):
            self.code = LIVE
            self.status_code = LIVE
        return {"ok": True, "verb": verb, **self.status()}

    @classmethod
    def load(cls) -> "EcxiosxHudGatewayCommand":
        for p in (
            Path(__file__).resolve().parents[4] / "registers" / "HUD-GATEWAY-LIVE.json",
            Path("/opt/data/ECXIOSX-DUALUSE-A2A-OSINT-LOS-THIRE360-LIVE-HUD-20261225/registers/HUD-GATEWAY-LIVE.json"),
            Path("/opt/data/github-energycapitalx0/ecxiosx/oe/hud/GATEWAY-LIVE.json"),
        ):
            if p.exists():
                d = json.loads(p.read_text())
                return cls(code=d.get("code", LIVE), status_code=d.get("status_code", LIVE),
                           cap_suppress=bool(d.get("cap_suppress", True)),
                           routes=dict(d.get("routes") or {}))
        return cls()


def productization_package() -> dict:
    st = EcxiosxHudGatewayCommand.load().status()
    return {
        "package": "ai.ecxi.ecxiosx_hud_gateway",
        "series": SERIES,
        "verdict": "HUD_GATEWAY_LIVE" if st.get("live") else "INCOMPLETE",
        "status": st,
        "attribution": ATTR,
    }
