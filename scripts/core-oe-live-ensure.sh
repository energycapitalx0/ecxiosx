#!/bin/sh
# Ensure CORE OE + hermes-webui companion on BIGBRO (live wire)
set -eu
echo "CORE-OE-LIVE ensure BEGIN $(date -u +%Y-%m-%dT%H:%M:%SZ)"
if ! command -v docker >/dev/null 2>&1; then
  echo "docker absent — run on BIGBRO host"
  exit 0
fi
for c in traefik-traefik-1 \
         authentik-lqhe-redis-1 authentik-lqhe-postgresql-1 \
         authentik-lqhe-authentik-worker-1 authentik-lqhe-authentik-server-1 \
         globexdata-appstack-db-1 globexdata-appstack-wp-1 \
         perplexica-xlet-tinyauth-1 perplexica-xlet-perplexica-1 \
         hermes-webui-ewej-hermes-webui-1 hermes-webui-ewej-hermes-agent-1; do
  if docker ps -a --format '{{.Names}}' | grep -qx "$c"; then
    docker start "$c" >/dev/null 2>&1 || true
    st=$(docker inspect -f '{{.State.Running}}' "$c" 2>/dev/null || echo false)
    echo "STACK_CONTAINER $c running=$st"
  else
    echo "ABSENT $c"
  fi
done
echo "PROBE tinyauth=$(curl -sS -m 3 -o /dev/null -w '%{http_code}' http://127.0.0.1:57964/ || echo 0)"
echo "PROBE webui=$(curl -sS -m 3 -o /dev/null -w '%{http_code}' http://127.0.0.1:32769/ || echo 0)"
echo "CORE-OE-LIVE ensure END $(date -u +%Y-%m-%dT%H:%M:%SZ)"
