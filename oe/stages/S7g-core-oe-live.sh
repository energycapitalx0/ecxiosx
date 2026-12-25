#!/bin/sh
# S7g — CORE OE live refresh (perplexica + hermes-webui companion)
set -eu
ECXIOSX_PREFIX="${ECXIOSX_PREFIX:-/opt/ecxiosx}"
LOG_DIR="${ECXIOSX_LOG:-/var/lib/ecxiosx/log}"
mkdir -p "$LOG_DIR" "$ECXIOSX_PREFIX/core" "$ECXIOSX_PREFIX/var-run" "$ECXIOSX_PREFIX/live" 2>/dev/null || true
TS=$(date -u +%Y-%m-%dT%H:%M:%SZ)
echo "$TS STAGE S7g BEGIN core-oe-live" | tee -a "$LOG_DIR/boot.log"
for s in traefik authentik-lqhe globexdata-appstack perplexica-xlet hermes-webui-ewej; do
  echo "$TS STAGE S7g STACK=$s" | tee -a "$LOG_DIR/boot.log"
done
REG_SRC="$(dirname "$0")/../core/CORE-OE-LIVE.json"
[ -f "$REG_SRC" ] || REG_SRC="$(dirname "$0")/../core/CORE-OE-STACKS.json"
if [ -f "$REG_SRC" ]; then
  cp -a "$REG_SRC" "$ECXIOSX_PREFIX/core/CORE-OE-LIVE.json" 2>/dev/null || true
  cp -a "$REG_SRC" "$ECXIOSX_PREFIX/live/CORE-OE-LIVE.json" 2>/dev/null || true
fi
EP="$(dirname "$0")/../live/ENDPOINTS.json"
[ -f "$EP" ] && cp -a "$EP" "$ECXIOSX_PREFIX/live/ENDPOINTS.json" 2>/dev/null || true
echo "$TS STAGE S7g OK" | tee -a "$LOG_DIR/boot.log"
