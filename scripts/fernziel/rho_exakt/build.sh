#!/bin/sh
# Build the C tools of task A3 into ./build (gcc/cc, -O2, no external libraries).
set -e
cd "$(dirname "$0")"
mkdir -p build
cc -O2 -o build/enum_q3 enum_q3.c
cc -O2 -o build/enum_q4 enum_q4.c
cc -O2 -o build/enum_skel enum_skel.c
cc -O2 -DBREAK_T -o build/enum_skel_breakT enum_skel.c
echo built: build/enum_q3 build/enum_q4 build/enum_skel build/enum_skel_breakT
