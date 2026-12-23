#!/bin/bash
# getrep.sh RUN NAME : fetch the report job log of a run and extract the mechanical report JSON
cd /tmp/claude-0/s/860457038260/scratchpad
j=$(gh api repos/Justus42/combinatorics-lean/actions/runs/$1/jobs --jq '.jobs[] | select(.name=="report") | .id')
gh api repos/Justus42/combinatorics-lean/actions/jobs/$j/logs > reports/$2.log
a=$(grep -n -- "^[0-9TZ:.-]* ----- BEGIN mechanical-report.json" reports/$2.log | cut -d: -f1)
b=$(grep -n -- "^[0-9TZ:.-]* ----- END mechanical-report.json" reports/$2.log | cut -d: -f1)
sed -n "$((a+1)),$((b-1))p" reports/$2.log | sed -E 's/^[0-9]{4}-[0-9]{2}-[0-9]{2}T[0-9:.]+Z //' > reports/$2.json
python3 summ.py reports/$2.json
