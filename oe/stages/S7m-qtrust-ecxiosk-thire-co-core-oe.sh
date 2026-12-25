#!/bin/sh
set -eu
echo stage=S7m series=ECXIOSX-ECXIBOT-CORE-OE-QTRUST-ECXIOSK-THIRE-CO-WIRE-20261225
python3 "$(dirname "$0")/../../scripts/qtrust-ecxiosk-thire-co-core-oe-verify.py" || true
echo POWERED BY ECXI · MANAGED BY ENERGY CAPITAL LLC
