#!/bin/sh
# S7b — CORE OE bind from ecxiosx substrate repo
set -eu
ECXIOSX_PREFIX="${ECXIOSX_PREFIX:-/opt/ecxiosx}"
LOG_DIR="${ECXIOSX_LOG:-/var/lib/ecxiosx/log}"
mkdir -p "$LOG_DIR" "$ECXIOSX_PREFIX/core" "$ECXIOSX_PREFIX/var-run" 2>/dev/null || true
TS=$(date -u +%Y-%m-%dT%H:%M:%SZ)
echo "$TS STAGE S7b BEGIN ecxiosx-repo-core-oe" | tee -a "$LOG_DIR/boot.log"
for s in traefik authentik-lqhe globexdata-appstack perplexica-xlet; do
  echo "$TS STAGE S7b CORE_STACK=$s substrate=ecxiosx" | tee -a "$LOG_DIR/boot.log"
done
printf '%s
' '{"core_oe_required":true,"substrate":"energycapitalx0/ecxiosx","stacks":["traefik","authentik-lqhe","globexdata-appstack","perplexica-xlet"]}'   > "$ECXIOSX_PREFIX/var-run/core-oe-ecxiosx-repo.json" 2>/dev/null || true
# copy register if present beside stage
REG_SRC="$(dirname "$0")/../core/CORE-OE-STACKS.json"
if [ -f "$REG_SRC" ]; then
  cp -a "$REG_SRC" "$ECXIOSX_PREFIX/core/CORE-OE-STACKS.json" 2>/dev/null || true
fi
echo "$TS STAGE S7b OK" | tee -a "$LOG_DIR/boot.log"
