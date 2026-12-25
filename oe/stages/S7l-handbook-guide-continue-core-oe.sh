#!/bin/sh
# S7l handbook+guide continue CORE OE — observe/ensure only
set -eu
ROOT="$(CDPATH= cd -- "$(dirname "$0")/../.." && pwd)"
echo "stage=S7l series=ECXIOSX-ECXIBOT-CORE-OE-HANDBOOK-GUIDE-CONTINUE-S7L-20261225"
python3 "$ROOT/scripts/handbook-guide-core-oe-verify.py" || true
if [ -x /opt/data/github-energycapitalx0/ecxiosx/scripts/handbook-guide-core-oe-ensure.sh ]; then
  /opt/data/github-energycapitalx0/ecxiosx/scripts/handbook-guide-core-oe-ensure.sh || true
fi
echo ATTR="POWERED BY ECXI · MANAGED BY ENERGY CAPITAL LLC"
