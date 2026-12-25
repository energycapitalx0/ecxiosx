#!/bin/sh
set -eu
echo "WAVE ensure BEGIN $(date -u +%Y-%m-%dT%H:%M:%SZ)"
echo "CAP_SUPPRESS=true"
echo "HUD_GATEWAY_CODE=LIVE"
echo "OSINT_CLASSES=ecxi-osint-intel-intake,ecxi-osint-tech-dash,ecxi-osint-bugbounty-ledgers"
echo "MO=THIRE-CONTROLLER-360"
echo "WAVE ensure END $(date -u +%Y-%m-%dT%H:%M:%SZ)"
