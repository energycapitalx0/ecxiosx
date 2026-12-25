"""{c["id"]} — lawful OSINT product class (no covert surveillance)."""
from __future__ import annotations
from dataclasses import dataclass, field
from typing import Any

SERIES = "ECXIOSX-DUALUSE-A2A-OSINT-LOS-THIRE360-LIVE-HUD-20261225"
ATTR = "POWERED BY ECXI · MANAGED BY ENERGY CAPITAL LLC"
CLASS_ID = "ecxi-osint-bugbounty-ledgers"
ROLE = "bugbounty_ledger"
LAW = "LAWFUL_OSINT_ONLY — authorized bug-bounty program ledgers; no unauthorized exploit ops"
ROUTES = ['/osint/bugbounty/ledgers', '/osint/bugbounty/status', '/osint/bugbounty/entries']


@dataclass
class EcxiOsintBugbountyLedgers:
    """Extended DUALUSE/ECXIOSX class for {CLASS_ID}."""
    draft_only: bool = True
    live_code: str = "LIVE"  # surface code LIVE for HUD/LOS observe
    cap_suppress: bool = True
    status_code: str = "LIVE"
    entries: list[dict] = field(default_factory=list)

    def status(self) -> dict[str, Any]:
        return {
            "id": CLASS_ID,
            "class": "EcxiOsintBugbountyLedgers",
            "role": ROLE,
            "routes": list(ROUTES),
            "draft_only": self.draft_only,
            "live_code": self.live_code,
            "status_code": self.status_code,
            "cap_suppress": self.cap_suppress,
            "law": LAW,
            "n_entries": len(self.entries),
            "los_surface": "activevuln+shop observation",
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
    inst = EcxiOsintBugbountyLedgers()
    st = inst.status()
    return {
        "package": "ai.ecxi.osint_bugbounty_ledgers",
        "series": SERIES,
        "class_id": CLASS_ID,
        "verdict": "OSINT_CLASS_EXTENDED_LIVE" if st["status_code"] == "LIVE" else "INCOMPLETE",
        "status": st,
        "attribution": ATTR,
    }
