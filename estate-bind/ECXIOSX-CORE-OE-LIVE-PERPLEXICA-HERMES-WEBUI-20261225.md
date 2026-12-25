# ECXIOSX CORE OE — LIVE perplexica + hermes-webui — 20261225

Plane: PRODUCTIZATION-ECXIOSX-ECXIBOT-CORE-OE-LIVE-PERPLEXICA-HERMES-WEBUI-WIRE-20261225
Floor: /opt/data/ECXIOSX-ECXIBOT-CORE-OE-LIVE-PERPLEXICA-HERMES-WEBUI-WIRE-20261225
Host: BIGBRO (189.105.39.41)
Panel: https://int2.hostingervps.com/5298/

## Panel evidence (operator paste)
| Container | State | Notes |
|-----------|-------|-------|
| perplexica-xlet-perplexica-1 | running | RAM ~280MB |
| perplexica-xlet-tinyauth-1 | running | 127.0.0.1:57964→3000 |
| hermes-webui-ewej-hermes-agent-1 | running | RAM ~3.77GB |
| hermes-webui-ewej-hermes-webui-1 | running | 0.0.0.0:32769→8787 |
| globexdata-appstack-db-1 | running | internal 3306 |

## Verified probes
- tinyauth loopback http://127.0.0.1:57964/ → 200
- hermes-webui http://127.0.0.1:32769/ → 200
- public http://189.105.39.41:57964/ → 000 (expect fail: loopback-only)
- public http://189.105.39.41:32769/ → 302
- panel https://int2.hostingervps.com/5298/ → 200

## Access law
1. perplexica tinyauth is **loopback-only** — do not treat host:57964 as public origin
2. operator path: Traefik host `perplexica-xlet-auth.srv2214006.hstgr.cloud` or panel
3. hermes-webui companion is published on :32769 and Traefik `hermes-webui-ewej.srv2214006.hstgr.cloud`
4. CORE stacks remain traefik → authentik-lqhe → globexdata-appstack → perplexica-xlet
5. hermes-webui-ewej is **COMPANION_RUNTIME** for ECXIBOT operator HUD — not a CORE edge stack

all_core_up=True companion_up=True

POWERED BY ECXI · MANAGED BY ENERGY CAPITAL LLC
