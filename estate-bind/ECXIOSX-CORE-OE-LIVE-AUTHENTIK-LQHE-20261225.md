# ECXIOSX CORE OE — LIVE authentik-lqhe — 20261225

Plane: PRODUCTIZATION-ECXIOSX-ECXIBOT-CORE-OE-LIVE-AUTHENTIK-LQHE-WIRE-20261225
Floor: /opt/data/ECXIOSX-ECXIBOT-CORE-OE-LIVE-AUTHENTIK-LQHE-WIRE-20261225
Host: BIGBRO (189.105.39.41)
Stack: authentik-lqhe (CORE identity_sso, boot 20)

## Panel evidence (operator paste)
| Container | ID | State | Publish |
|-----------|-----|-------|---------|
| authentik-lqhe-authentik-server-1 | 41eace658564 | running healthy | 0.0.0.0:32770→9000 |
| authentik-lqhe-authentik-worker-1 | 9254cdae72f8 | running healthy | — |
| authentik-lqhe-postgresql-1 | 8c19849ecee3 | running healthy | 5432 internal |
| authentik-lqhe-redis-1 | 4afaa62dee02 | running healthy | 6379 internal |

## URLs of record
- Auth flow: http://189.105.39.41:32770/if/flow/default-authentication-flow/?next=%2F
- Ready: http://189.105.39.41:32770/-/health/ready/
- Traefik: https://authentik-lqhe.srv2214006.hstgr.cloud

## Verified probes
- loopback checks: {"root": 200, "flow": 200, "api": 200, "ready": 200, "live": 200}
- external: {"host_root": "302", "host_auth_flow": "200", "host_ready": "200"}
- container id match: True
- stack_up: True · all_core_up: True

## Access law
1. Host port **32770 is public** (0.0.0.0) — unlike perplexica tinyauth 57964 loopback-only
2. Default authentication flow path is of record for operator login checks
3. Health gates: `/-/health/ready/` + `/-/health/live/`
4. No credentials stored in this plane

POWERED BY ECXI · MANAGED BY ENERGY CAPITAL LLC
