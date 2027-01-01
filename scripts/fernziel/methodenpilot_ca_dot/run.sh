#!/bin/sh
set -eu
cd "$(dirname "$0")"
sha256sum -c SHA256SUMS
sh CA/mds/run.sh
echo 'CA MDS reference identical'
sh CA/lemma_z/run.sh
echo 'CA Lemma Z reference identical'
sh N2M/run.sh
echo 'N2M reference identical'
