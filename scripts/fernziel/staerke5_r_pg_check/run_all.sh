#!/bin/sh
set -eu
cd "$(dirname "$0")"
for q in 5 7 11; do python3 mixed.py $q; done
