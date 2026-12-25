#!/bin/sh
# S8 — DUALUSE A2A OSINT LOS THIRE360 LIVE HUD
set -eu
ECXIOSX_PREFIX="${ECXIOSX_PREFIX:-/opt/ecxiosx}"
LOG_DIR="${ECXIOSX_LOG:-/var/lib/ecxiosx/log}"
mkdir -p "$LOG_DIR" "$ECXIOSX_PREFIX/core" "$ECXIOSX_PREFIX/los" "$ECXIOSX_PREFIX/hud" \
  "$ECXIOSX_PREFIX/a2a" "$ECXIOSX_PREFIX/osint" "$ECXIOSX_PREFIX/dualuse" 2>/dev/null || true
TS=$(date -u +%Y-%m-%dT%H:%M:%SZ)
echo "$TS STAGE S8 BEGIN dualuse-a2a-osint-los-hud LIVE" | tee -a "$LOG_DIR/boot.log"
SRC="$(dirname "$0")/.."
for rel in core/HUD-GATEWAY-LIVE.json core/ECXIOSX-LOS-OE.json los/REGISTER.json hud/GATEWAY-LIVE.json a2a/REGISTER.json osint/REGISTER.json; do
  s="$SRC/$rel"
  [ -f "$s" ] || s="$SRC/oe/$rel"
  if [ -f "$s" ]; then
    mkdir -p "$ECXIOSX_PREFIX/$(dirname "$rel")"
    cp -a "$s" "$ECXIOSX_PREFIX/$rel" 2>/dev/null || true
  fi
done
echo "CAP_SUPPRESS=true" > "$ECXIOSX_PREFIX/core/CAP-SUPPRESS.env"
echo "HUD_GATEWAY_CODE=LIVE" > "$ECXIOSX_PREFIX/hud/GATEWAY-CODE.env"
echo "$TS STAGE S8 OK LIVE" | tee -a "$LOG_DIR/boot.log"
