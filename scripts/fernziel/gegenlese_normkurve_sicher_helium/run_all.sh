#!/usr/bin/env bash
set -euo pipefail

DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
cd "$DIR"

sha256sum -c SHA256SUMS

OUT="$(mktemp)"
trap 'rm -f "$OUT"' EXIT

python3 verify_normkurve_sicher.py 11 13 17 19 23 > "$OUT"
python3 verify_lemma_t_satz_b.py >> "$OUT"

diff -u reference.txt "$OUT"
echo "OK: Ausgabe stimmt mit reference.txt ueberein"
