#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
gcc -O3 -Wall -Wextra verify_all.c -o verify_all
{
  echo "=== planes_and_aut.py ==="
  python3 planes_and_aut.py
  echo ""
  echo "=== verify_all ==="
  ./verify_all planes_q9.txt
} | tee output.txt
sha256sum planes_and_aut.py verify_all.c run.sh planes_q9.txt output.txt > SHA256SUMS
echo "=== SHA256SUMS ==="
cat SHA256SUMS
