"""Wave facade composing CAP suppress + A2A + OSINT + LOS + HUD LIVE."""
from __future__ import annotations
from ai.ecxi.dualuse_a2a import CapSuppressGate, DualuseA2AClient, productization_package as a2a_pkg
from ai.ecxi.osint_intel_intake import EcxiOsintIntelIntake, productization_package as intel_pkg
from ai.ecxi.osint_tech_dash import EcxiOsintTechDash, productization_package as dash_pkg
from ai.ecxi.osint_bugbounty_ledgers import EcxiOsintBugbountyLedgers, productization_package as bb_pkg
from ai.ecxi.ecxiosx_los_oe import EcxiosxLosOE, productization_package as los_pkg
from ai.ecxi.ecxiosx_hud_gateway import EcxiosxHudGatewayCommand, productization_package as hud_pkg
from ai.ecxi.thire360_plane_wire import productization_package as thire_pkg

SERIES = "ECXIOSX-DUALUSE-A2A-OSINT-LOS-THIRE360-LIVE-HUD-20261225"
ATTR = "POWERED BY ECXI · MANAGED BY ENERGY CAPITAL LLC"


class WaveFacade:
    def __init__(self):
        self.cap = CapSuppressGate(True)
        self.a2a = DualuseA2AClient()
        self.intel = EcxiOsintIntelIntake()
        self.dash = EcxiOsintTechDash()
        self.bb = EcxiOsintBugbountyLedgers()
        self.los = EcxiosxLosOE.load()
        self.hud = EcxiosxHudGatewayCommand.load()

    def status(self) -> dict:
        return {
            "series": SERIES,
            "cap": self.cap.allow("status"),
            "a2a_pkg": a2a_pkg(),
            "osint": {
                "intel": self.intel.status(),
                "tech_dash": self.dash.status(),
                "bugbounty": self.bb.status(),
            },
            "los": self.los.status(),
            "hud_gateway": self.hud.status(),
            "thire360": thire_pkg(),
            "packages": [a2a_pkg(), intel_pkg(), dash_pkg(), bb_pkg(), los_pkg(), hud_pkg(), thire_pkg()],
            "attribution": ATTR,
        }

    def set_hud_live(self) -> dict:
        return self.hud.invoke("live")
