#!/bin/sh
set -eu
ECXIOSX_PREFIX="${ECXIOSX_PREFIX:-/opt/ecxiosx}"
LOG_DIR="${ECXIOSX_LOG:-/var/lib/ecxiosx/log}"
mkdir -p "$LOG_DIR" "$ECXIOSX_PREFIX/core" "$ECXIOSX_PREFIX/handbook" "$ECXIOSX_PREFIX/productization-guide" 2>/dev/null || true
TS=$(date -u +%Y-%m-%dT%H:%M:%SZ)
echo "$TS STAGE S7k BEGIN" | tee -a "$LOG_DIR/boot.log"
BASE="$(dirname "$0")/.."
for f in CORE-OE-STACKS.json HANDBOOK-AUTHORITY-MODEL.json PRODUCTIZATION-DEVELOPER-GUIDE-CATALOG-BIND.json \
  HANDBOOK-SECURITY-LANES-BIND.json HANDBOOK-ENTERPRISE-IAAS-BIND.json HANDBOOK-ECXIBOT-ANDROID-BIND.json; do
  [ -f "$BASE/core/$f" ] && cp -a "$BASE/core/$f" "$ECXIOSX_PREFIX/core/$f" 2>/dev/null || true
done
echo "$TS STAGE S7k OK handbook+guide" | tee -a "$LOG_DIR/boot.log"
