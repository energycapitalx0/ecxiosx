#!/bin/sh
# S7h — CORE OE live authentik-lqhe identity refresh
set -eu
ECXIOSX_PREFIX="${ECXIOSX_PREFIX:-/opt/ecxiosx}"
LOG_DIR="${ECXIOSX_LOG:-/var/lib/ecxiosx/log}"
mkdir -p "$LOG_DIR" "$ECXIOSX_PREFIX/core" "$ECXIOSX_PREFIX/live/authentik-lqhe" "$ECXIOSX_PREFIX/var-run" 2>/dev/null || true
TS=$(date -u +%Y-%m-%dT%H:%M:%SZ)
echo "$TS STAGE S7h BEGIN authentik-lqhe-live" | tee -a "$LOG_DIR/boot.log"
for c in authentik-lqhe-authentik-server-1 authentik-lqhe-authentik-worker-1 authentik-lqhe-postgresql-1 authentik-lqhe-redis-1; do
  echo "$TS STAGE S7h CONTAINER=$c" | tee -a "$LOG_DIR/boot.log"
done
SRC="$(dirname "$0")/../live/authentik-lqhe"
if [ -d "$SRC" ]; then
  cp -a "$SRC/." "$ECXIOSX_PREFIX/live/authentik-lqhe/" 2>/dev/null || true
fi
REG="$(dirname "$0")/../core/AUTHENTIK-LQHE-LIVE.json"
[ -f "$REG" ] && cp -a "$REG" "$ECXIOSX_PREFIX/core/AUTHENTIK-LQHE-LIVE.json" 2>/dev/null || true
echo "$TS STAGE S7h OK" | tee -a "$LOG_DIR/boot.log"
