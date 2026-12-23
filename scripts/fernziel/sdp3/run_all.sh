#!/usr/bin/env bash
# SDP3: Tests und Gesamtlauf. Aufruf aus dem Repo-Wurzelverzeichnis oder von hier.
# Abhaengigkeiten: python3 (3.13), numpy, scipy, cvxpy, clarabel, scs (Versionen in output.txt).
set -euo pipefail
cd "$(dirname "$0")"
{
  echo "# SDP3 Gesamtlauf $(date -u +%Y-%m-%dT%H:%M:%SZ)"
  python3 -c "import sys,numpy,scipy,cvxpy,clarabel,scs;print('# python',sys.version.split()[0],'numpy',numpy.__version__,'scipy',scipy.__version__,'cvxpy',cvxpy.__version__,'clarabel',clarabel.__version__,'scs',scs.__version__)"
  echo "# CPU: $(grep -m1 'model name' /proc/cpuinfo | cut -d: -f2 | xargs), $(nproc) Threads"
  echo
  echo "## test_blocks.py"
  python3 test_blocks.py
  echo
  echo "## test_valid.py"
  python3 test_valid.py
  echo
  echo "## run_all.py"
  python3 -u run_all.py laeufe.jsonl zertifikate
  echo
  echo "## pruefe_zertifikat.py (loeserfrei, exakt)"
  python3 pruefe_zertifikat.py zertifikate
} 2>&1 | grep -v -E "UserWarning|prob.solve\(" | tee output.txt
sha256sum sdp3_core.py sdp3_solve.py test_blocks.py test_valid.py run_all.py pruefe_zertifikat.py run_all.sh output.txt laeufe.jsonl zertifikate/*.json > SHA256SUMS
