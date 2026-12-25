"""{c["id"]} — lawful OSINT product class (no covert surveillance)."""
from __future__ import annotations
from dataclasses import dataclass, field
from typing import Any

SERIES = "ECXIOSX-DUALUSE-A2A-OSINT-LOS-THIRE360-LIVE-HUD-20261225"
ATTR = "POWERED BY ECXI · MANAGED BY ENERGY CAPITAL LLC"
CLASS_ID = "ecxi-osint-tech-dash"
ROLE = "tech_dashboard"
LAW = "LAWFUL_OSINT_ONLY — tech metrics from estate registers and public sources"
ROUTES = ['/osint/tech/dash', '/osint/tech/status', '/osint/tech/metrics']


@dataclass
class EcxiOsintTechDash:
    """Extended DUALUSE/ECXIOSX class for {CLASS_ID}."""
    draft_only: bool = True
    live_code: str = "LIVE"  # surface code LIVE for HUD/LOS observe
    cap_suppress: bool = True
    status_code: str = "LIVE"
    entries: list[dict] = field(default_factory=list)

    def status(self) -> dict[str, Any]:
        return {
            "id": CLASS_ID,
            "class": "EcxiOsintTechDash",
            "role": ROLE,
            "routes": list(ROUTES),
            "draft_only": self.draft_only,
            "live_code": self.live_code,
            "status_code": self.status_code,
            "cap_suppress": self.cap_suppress,
            "law": LAW,
            "n_entries": len(self.entries),
            "los_surface": "dashboard+gateway observation",
            "attribution": ATTR,
        }

    def intake(self, item: dict | None = None) -> dict:
        """Observe/queue only — never executes unauthorized collection."""
        item = dict(item or {})
        item.setdefault("lawful", True)
        item.setdefault("source_class", "public_or_authorized")
        self.entries.append(item)
        return {"ok": True, "queued": True, "id": CLASS_ID, "n": len(self.entries), "draft_only": True}

    def ledger_snapshot(self) -> dict:
        return {"id": CLASS_ID, "entries": list(self.entries), "status_code": self.status_code}

    def to_dict(self) -> dict:
        return self.status()


def productization_package() -> dict:
    inst = EcxiOsintTechDash()
    st = inst.status()
    return {
        "package": "ai.ecxi.osint_tech_dash",
        "series": SERIES,
        "class_id": CLASS_ID,
        "verdict": "OSINT_CLASS_EXTENDED_LIVE" if st["status_code"] == "LIVE" else "INCOMPLETE",
        "status": st,
        "attribution": ATTR,
    }
