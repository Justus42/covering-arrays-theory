# Hall(s²), s=9: reduced Baer-cap checker

Only the dh/hh gap of theorem 432 is addressed. Read-only input stand: Justus42/covering-arrays-theory, main 2a6bc45733f9f37cbb9c476b048b1245836772d5. Mathematical derivation and status in the separate STAERKE5_HALL_S9_DOT.md. No source data or catalog downloads required.

## Run

    PYTHONSAFEPATH=1 NPROC=8 sh run.sh

POSIX sh, Python 3 + NumPy, g++ (C++17 with OpenMP and AVX2). NPROC defaults to four, choose a suitable count. CXX can select a compiler; `CXXFLAGS=-O3` selects the exact scalar alternative on a machine without AVX2 (much slower). No network or GPU. The full script runs twenty contiguous chunks, compares each stage against its reference, then the final list, independent final rank, separate dh calculation, and summary. `--audit-only` runs the independent cap counts and rank probes; `--block 50000` additionally reproduces a single 10,000-cap chunk that contains the last nine-cap case. Both optional modes explicitly say they are NOT a full run. Temporary directory removed automatically. The scripts unset PYTHONSAFEPATH/PYTHONPATH for local Python imports.

`sha256sum -c SHA256SUMS` verifies the archive sources and references. All reference outputs are text, no timing-dependent data. Program runtime messages are sent to stderr. The initial full run used eight threads in stage 1 and two in stage 2 concurrently; see report. The initial pipeline's outputs are the references, not assembled from sample counts.

## Programs

- `s9.cpp`: tables for F9=F3[i]/(i²−2), F81=F9[theta]/(theta²−(1+i)); fixed seven directions, rank-one and rank-two RREF, cap test and 2-element direction-set stabilizer, degree-31 rank and marked 8th extensions. Exact rank update via deleted-row relation space and right kernel; fallback full rank.
- `conic.hpp`, `stage2.cpp`: conic six-block filter (the infinity Bézout price in §2), degree 32 on eight, degree 31 on nine; dh three candidate extension directions. 
- `stage3.cpp`: final reduced list, degree-32 nine-block cutoff; code for further extension only if needed (not reached in the actual final run).
- `independent.cpp`: independent incidence-table DFS, raw 5-cap enumeration and raw conditional 7-cap slice. Counts agree before symmetry. 
- `audit.cpp`, `audit.py`, `pilot.py`: arithmetic, rank-updates, independent NumPy ranks, independently computed conic filters and curve identity. `pilot.py` provides arithmetic and evaluation helpers; its standalone seeded pilot is exploratory, not used as a proof input.
- `finalcheck.py`: full independent rank 526, threshold 524 for the final 9-cap.
- `summary.py`: exact chunk coverage and totals; separate dh calculation in `dhcheck.txt`.

Offsets in F9 (not Z/9Z) are coded 0…8 per coordinate. Direction 9 is infinity. In the 7-cap normal form the first two offsets are zero, the next five given by two RREF rows; e.g. the last 9-cap has rows 10615/01462, extensions 63/68. Pairs in output give two F9 entries; not decimal integers in the field.
