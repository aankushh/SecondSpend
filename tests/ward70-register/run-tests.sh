#!/usr/bin/env bash
# Runs the Ward 70 register validator tests. Python 3 is required (no third-party packages).
set -u
cd "$(dirname "$0")/../.." || exit 2
command -v python3 >/dev/null 2>&1 || { echo "ERROR: python3 is required for the Ward 70 register tests"; exit 2; }
exec python3 -I -m unittest discover -s tests/ward70-register -p 'test_*.py' -v
