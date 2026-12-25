#!/bin/sh
# ensure CORE containers on BIGBRO if reachable — knowledge/handbook wire does not own compose bodies
set -eu
SEAT=/opt/data/.seat/id_ed25519_seat
if [ -f "$SEAT" ]; then
  ssh -i "$SEAT" -oBatchMode=yes -oIdentitiesOnly=yes -oConnectTimeout=12 root@172.16.1.1 \
    'for s in traefik authentik-lqhe globexdata-appstack perplexica-xlet; do docker ps --format "{{.Names}}" | grep -q "$s" && echo UP "$s" || echo DOWN "$s"; done' || true
fi
echo ensure_done stage=S7l
