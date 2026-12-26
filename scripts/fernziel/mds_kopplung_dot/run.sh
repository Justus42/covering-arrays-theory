#!/bin/sh
set -eu
cd "$(dirname "$0")"
sh run_core.sh > result.txt
cmp result.txt reference.txt
cat result.txt
echo 'Reference comparison: OK'
sh run_deep_core.sh > deep-result.txt
cmp deep-result.txt deep-reference.txt
cat deep-result.txt
echo 'Deep reference comparison: OK'
