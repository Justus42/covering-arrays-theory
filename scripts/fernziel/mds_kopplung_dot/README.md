# MDS quotient coupling (Dot, 26.12.2026)

Run from this directory:

    PYTHONSAFEPATH=1 sh run.sh

Dependencies: g++ (C++17), Python 3 standard library, POSIX shell and cmp.
No network access or external data needed. The complete run uses a single
process at a time; the p=7 branch pilot is explicitly capped. No randomness.
The generated files are in work/ and result.txt; none of them are required at start.

Own programs: search.cpp (matrix-domain DFS), couple.cpp (pair-domain
coupling, support deletion and matching), summary.py (all original depth
histograms compared), controls.py (independent incidence and full block rank),
trace.py (two explicit local certificates), alignment.py (algebraic finite
checks), choose49.py (deterministic branch selection).

Inputs from Justus42/covering-arrays-theory:
Pinned commit: 11101814c6975e8b006f696797a9c21f3297b036 (all ten original files compared byte-wise).
- scripts/fernziel/staerke5_additiv/c25.txt (Fable)
- scripts/fernziel/staerke5_z2/{mkpair.py,z2lib.py,spreads49.py,output.txt}
  (Opus; output.txt is included under the name opus-output.txt)
- SOURCE_SHA256.txt records the exact source texts and files read;
  it is an inventory of sources, not a local checksum manifest.
- reference.txt is this report's generated output, checked byte-for-byte.

The p=5 search tests one marked pair in every one of Fable's 21 supplied
representatives. No claim to repeat the complete classification of spreads
or all marked-pair orbits. The p=7 André test is restricted to four forced
fourth-matrix values and 30 depth-seven prefixes per value; surviving edges
do not assert existence of complete compatible families or a code.

The optional deeper branch pilot is now part of run.sh: deep49.cpp is the
same DFS with records at target depth (here 9) rather than fixed depth 7.
run_deep_core.sh compares against deep-reference.txt via run.sh. It is also
limited to 30 prefixes per chosen fourth-matrix value, not a full search.
