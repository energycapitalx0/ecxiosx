# ECXIOSX CORE OE — ecxiosx repo bind — 20261225

Repo: https://github.com/energycapitalx0/ecxiosx
Plane: PRODUCTIZATION-ECXIOSX-ECXIBOT-CORE-OE-ECXIOSX-REPO-WIRE-20261225
Floor: /opt/data/ECXIOSX-ECXIBOT-CORE-OE-ECXIOSX-REPO-WIRE-20261225
Prior: PRODUCTIZATION-ECXIOSX-ECXIBOT-CORE-OE-WIRE-20261225

## CORE stacks (required)
| Stack | Role | Boot |
|-------|------|------|
| traefik | edge_ingress_tls | 10 |
| authentik-lqhe | identity_sso | 20 |
| globexdata-appstack | content_cms | 30 |
| perplexica-xlet | research_rag_ui | 40 |

## Additive paths in ecxiosx
- `estate-bind/ECXIOSX-CORE-OE-*.md|json`
- `oe/core/`
- `scripts/ecxiosx-core-oe-ensure.sh`
- `scripts/ecxiosx-core-oe-verify.py`
- `tests/test_ecxiosx_core_oe_wire.py`

Daylight upstream release/ISO/website paths are **not** modified.

## ECXIBOT
Runtime depends on the same four CORE stacks (identity via authentik-lqhe, edge via traefik).

POWERED BY ECXI · MANAGED BY ENERGY CAPITAL LLC
