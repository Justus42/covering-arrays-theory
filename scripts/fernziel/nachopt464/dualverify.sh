#!/bin/bash
# dualverify.sh file t v N k : both verifiers with exit codes and timing, sha256, negative control
f=$1; t=$2; v=$3; n=$4; k=$5
date -u +"verify %FT%TZ"
s=$(date +%s.%N); ./verifiers/ca_verify $f $t $v; e=$?; echo "ca_verify exit=$e time=$(echo "$(date +%s.%N)-$s"|bc) s"
s=$(date +%s.%N); python3 verifiers/verify_independent.py $f $t $v -n $n -k $k; e=$?; echo "verify_independent exit=$e time=$(echo "$(date +%s.%N)-$s"|bc) s"
sha256sum $f
head -n $((n-1)) $f > /tmp/claude-0/s/493637010734/scratchpad/neg.txt; ./verifiers/ca_verify /tmp/claude-0/s/493637010734/scratchpad/neg.txt $t $v >/dev/null; echo "negativkontrolle (letzte Zeile gestrichen) ca_verify exit=$?"
