#!/bin/sh
set -eu
cd "$(dirname "$0")"
export LC_ALL=C
python3 -B check.py
