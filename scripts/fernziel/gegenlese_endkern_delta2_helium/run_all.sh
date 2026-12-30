#!/usr/bin/env bash
set -euo pipefail

DIR="$(cd "$(dirname "$0")" && pwd)"
cd "$DIR"

gcc -O2 -std=c99 -Wall -Wextra -o teil_a_doppeldreier teil_a_doppeldreier.c
gcc -O2 -std=c99 -Wall -Wextra -o teil_b_lemma_q teil_b_lemma_q.c

TMP="$(mktemp)"
trap 'rm -f "$TMP" "$DIR/teil_a_doppeldreier" "$DIR/teil_b_lemma_q"' EXIT

{
  python3 teil_a_analyse.py
  echo ""
  python3 teil_b_verify.py
  echo ""
  echo "=== Teil B.1b: Lemma Q Spaltenschritt (C99 vollstaendig fuer p=5, 7, 11, 13) ==="
  ./teil_b_lemma_q 5
  ./teil_b_lemma_q 7
  ./teil_b_lemma_q 11
  ./teil_b_lemma_q 13
} > "$TMP"

cat "$TMP"

if [ "${UPDATE_REF:-0}" = "1" ]; then
  cp "$TMP" reference.txt
  echo "reference.txt aktualisiert."
else
  diff -u reference.txt "$TMP"
  echo "OK: Ausgabe stimmt exakt mit reference.txt ueberein."
fi
