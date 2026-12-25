#!/bin/sh
set -eu
echo "HANDBOOK-GUIDE-CORE-OE ensure BEGIN $(date -u +%Y-%m-%dT%H:%M:%SZ)"
if command -v docker >/dev/null 2>&1; then
  for c in traefik-traefik-1 authentik-lqhe-redis-1 authentik-lqhe-postgresql-1 \
    authentik-lqhe-authentik-worker-1 authentik-lqhe-authentik-server-1 \
    globexdata-appstack-db-1 globexdata-appstack-wp-1 \
    perplexica-xlet-tinyauth-1 perplexica-xlet-perplexica-1; do
    if docker ps -a --format '{{.Names}}' | grep -qx "$c"; then
      docker start "$c" >/dev/null 2>&1 || true
      echo "C $c running=$(docker inspect -f '{{.State.Running}}' "$c" 2>/dev/null || echo false)"
    else
      echo "ABSENT $c"
    fi
  done
fi
echo "COMMAND=observe_only issue=receipt_only"
echo "SECURITY=draft_only fail_closed"
echo "ANDROID=BUILD_STARTED live_dispatch=false"
echo "HANDBOOK-GUIDE-CORE-OE ensure END $(date -u +%Y-%m-%dT%H:%M:%SZ)"
