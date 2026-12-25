#!/bin/sh
# Ensure authentik-lqhe CORE identity stack on BIGBRO
set -eu
echo "AUTHENTIK-LQHE-LIVE ensure BEGIN $(date -u +%Y-%m-%dT%H:%M:%SZ)"
if ! command -v docker >/dev/null 2>&1; then
  echo "docker absent — run on BIGBRO"
  exit 0
fi
for c in authentik-lqhe-redis-1 authentik-lqhe-postgresql-1 \
         authentik-lqhe-authentik-worker-1 authentik-lqhe-authentik-server-1; do
  if docker ps -a --format '{{.Names}}' | grep -qx "$c"; then
    docker start "$c" >/dev/null 2>&1 || true
    id=$(docker inspect -f '{{.Id}}' "$c" | cut -c1-12)
    st=$(docker inspect -f '{{.State.Running}} health={{if .State.Health}}{{.State.Health.Status}}{{else}}none{{end}}' "$c")
    echo "C $c id=$id $st"
  else
    echo "ABSENT $c"
  fi
done
echo "PROBE flow=$(curl -sS -m 3 -o /dev/null -w '%{http_code}' 'http://127.0.0.1:32770/if/flow/default-authentication-flow/?next=%2F' || echo 0)"
echo "PROBE ready=$(curl -sS -m 3 -o /dev/null -w '%{http_code}' http://127.0.0.1:32770/-/health/ready/ || echo 0)"
echo "AUTHENTIK-LQHE-LIVE ensure END $(date -u +%Y-%m-%dT%H:%M:%SZ)"
