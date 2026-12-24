#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
python3 verify_h1.py
echo
python3 verify_h2.py
