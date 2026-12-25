"""DUALUSE A2A automation — CAP_SUPPRESS observe path; dry-run default."""
from __future__ import annotations

import json
from dataclasses import dataclass, field
from typing import Any
from urllib import error, request

SERIES = "ECXIOSX-DUALUSE-A2A-OSINT-LOS-THIRE360-LIVE-HUD-20261225"
ATTR = "POWERED BY ECXI · MANAGED BY ENERGY CAPITAL LLC"
CONTROLLER_KEY = "thire-controller-20261013"
DEFAULT_BASE = "http://127.0.0.1:8732"
CAP_SUPPRESS = True
OBSERVE_ACTIONS = {
    "observe", "status", "list", "ping", "report",
    "a2a_ping", "a2a_status", "a2a_report",
    "hud_gateway_status", "los_status", "osint_status",
}


class CapSuppressGate:
    """CAP REFUSED path suppressed for observe/A2A automation; mutate still ticketed."""

    def __init__(self, suppress: bool = True):
        self.suppress = suppress
        self.code = "CAP_SUPPRESS" if suppress else "CAP_ACTIVE"

    def allow(self, action: str, ticket: str | None = None) -> dict:
        action = (action or "").strip().lower()
        if action in OBSERVE_ACTIONS:
            return {"ok": True, "action": action, "cap": self.code, "observe": True, "ticket": ticket}
        if not ticket:
            return {"ok": False, "action": action, "cap": self.code, "reason": "HITL ticket required for non-observe", "status": 501}
        # CAP suppress does NOT unlock live sell/mutate without explicit ticket class
        if action in {"mutate", "execute_live", "sell", "deploy_public"}:
            return {"ok": False, "action": action, "cap": self.code, "reason": "mutate/sell still gated even under CAP_SUPPRESS", "status": 501, "draft_only": True}
        return {"ok": True, "action": action, "cap": self.code, "ticket": ticket, "draft_only": True}


@dataclass
class DualuseA2AClient:
    base: str = DEFAULT_BASE
    mode: str = "dry-run"
    cap: CapSuppressGate = field(default_factory=CapSuppressGate)
    timeout_s: float = 5.0

    def _get(self, path: str) -> dict:
        url = self.base.rstrip("/") + path
        try:
            with request.urlopen(url, timeout=self.timeout_s) as r:
                return {"ok": True, "http": int(r.status), "body": json.loads(r.read().decode() or "{}")}
        except error.HTTPError as e:
            return {"ok": False, "http": int(e.code), "error": str(e)}
        except Exception as e:
            return {"ok": False, "http": 0, "error": str(e), "note": "stub may be down — register still of record"}

    def _post(self, path: str, payload: dict) -> dict:
        url = self.base.rstrip("/") + path
        data = json.dumps(payload).encode()
        req = request.Request(url, data=data, headers={"Content-Type": "application/json"}, method="POST")
        try:
            with request.urlopen(req, timeout=self.timeout_s) as r:
                return {"ok": True, "http": int(r.status), "body": json.loads(r.read().decode() or "{}")}
        except error.HTTPError as e:
            body = e.read().decode() if hasattr(e, "read") else ""
            try:
                parsed = json.loads(body) if body else {}
            except Exception:
                parsed = {"raw": body}
            return {"ok": False, "http": int(e.code), "body": parsed, "error": str(e)}
        except Exception as e:
            return {"ok": False, "http": 0, "error": str(e)}

    def agent_card(self) -> dict:
        return self._get("/.well-known/agent-card.json")

    def agents(self) -> dict:
        return self._get("/a2a/agents.json")

    def message(self, skill: str = "status", mode: str | None = None) -> dict:
        mode = mode or self.mode
        gate = self.cap.allow(f"a2a_{skill}" if skill else "a2a_status")
        if not gate["ok"]:
            return {"ok": False, "gate": gate}
        # live-observe maps to dry-run on wire if stub enforces dry-run only
        wire_mode = "dry-run" if mode in ("dry-run", "live-observe") else mode
        return {
            "gate": gate,
            "mode_requested": mode,
            "wire_mode": wire_mode,
            "result": self._post("/a2a/message", {"skill": skill, "mode": wire_mode, "controller_key": CONTROLLER_KEY}),
        }

    def automate_status_cycle(self) -> dict:
        """DUALUSE A2A automation cycle — CAP_SUPPRESS observe path."""
        return {
            "object": "DUALUSE-A2A-AUTOMATION-CYCLE",
            "series": SERIES,
            "cap_suppress": CAP_SUPPRESS,
            "controller_key": CONTROLLER_KEY,
            "card": self.agent_card(),
            "agents": self.agents(),
            "ping": self.message("ping"),
            "status": self.message("status"),
            "report": self.message("report"),
            "attribution": ATTR,
        }


def productization_package() -> dict:
    c = DualuseA2AClient()
    gate = CapSuppressGate().allow("a2a_status")
    return {
        "package": "ai.ecxi.dualuse_a2a",
        "series": SERIES,
        "cap_suppress": CAP_SUPPRESS,
        "gate_ok": gate.get("ok") is True,
        "verdict": "DUALUSE_A2A_CAP_SUPPRESS_WIRED" if gate.get("ok") else "INCOMPLETE",
        "attribution": ATTR,
    }
