# Zertifikatsliste

Erzeugt von `zertifikate_liste.py` aus `output.txt`.

## UNSAT (LRAT)

Jeder Beweis wurde von `lrat-check` (drat-trim) und `lrat-trim -S` angenommen. Beweise ueber 3 MB (gzip) entstehen mit `run_all.sh` bytegleich neu (CaDiCaL 3.1.1, ein Thread).

| Lauf | Aufruf | SHA-256 CNF | LRAT Bytes | SHA-256 LRAT | Pruefer 1 | Pruefer 2 | Ablage |
|---|---|---|---:|---|---|---|---|
| g3-A2-s1 | `3 --stack 1 --T 2 --mbound --heavy 2 --closure` | `a9f4cfc46dbdf2aa9973ff190b876badf221b5de16c901012204e2d85556aed1` | 20509 | `cde7abb8bed4cc37e667708a156e592ed64a5519e44a50f088e10c191252e9ed` | lrat-check VERIFIED | lrat-trim VERIFIED | zertifikate/g3-A2-s1.lrat.gz |
| g3-A3-s3 | `3 --stack 3 --T 3 --heavy 2 --closure` | `4a6744b2a43f0d3999aa0b782c96523e084d0164a32303782012ae37ea8a06ed` | 37542 | `e2416d98fb04b67692018e83075b17df4b121e45b08926f8606b9263df02d3a3` | lrat-check VERIFIED | lrat-trim VERIFIED | zertifikate/g3-A3-s3.lrat.gz |
| g3-Ainf-n1 | `3 --stack 1 --nabe --heavy 2 --closure` | `ee26378d511c8693eefa4a30bc9fa281d277a9587d319bd940cb8f8f63897c94` | 544008 | `dcd58de3684edc8f21a8b12905bd21ab880c43ad7395dabb65fc5e65a08ca85a` | lrat-check VERIFIED | lrat-trim VERIFIED | zertifikate/g3-Ainf-n1.lrat.gz |
| g3-Ainf-s3 | `3 --stack 3 --heavy 2 --closure` | `d6742c3b88a941340d826dd8e495a1003f677246a00d9fc61a04e3ad74c85eda` | 25913 | `d393c752bdd97d70f760367b61e6df6db67f8e355006ad23621f749086dbb6c1` | lrat-check VERIFIED | lrat-trim VERIFIED | zertifikate/g3-Ainf-s3.lrat.gz |
| g5-erk-n5-T3 | `5 --stack 5 --nabe --heavy 2,3 --T 3 --closure --fix faelle/erk-n5.fix` | `d99a07f515a4f5f0c33055c82b2556e69cd712886cce2ada4a3ef6f65a63b4bd` | 4901981 | `0906f0bf50b5630c70e8e68635af2eb29ebe9c6c926cbb9823be7fc549bece9a` | lrat-check VERIFIED | lrat-trim VERIFIED | zertifikate/g5-erk-n5-T3.lrat.gz |
| g5-erk-s5-T3 | `5 --stack 5 --heavy 2,3 --T 3 --closure --fix faelle/erk-s5.fix` | `bb20e98f11007b5a3ff6eede70b7a59ea2ce16a40d1289c27e4d40dad79fe23c` | 5402073 | `6f8f831fe3c178a0b345ce4372dc67005e7f3795aa4ccbc8cd196df026460ea0` | lrat-check VERIFIED | lrat-trim VERIFIED | zertifikate/g5-erk-s5-T3.lrat.gz |
| gsb-roh-sb | `5 --stack 0 --T 2 --mbound --heavy 2 --closure --sb --fix faelle/sb-roh.fix` | `3e26a62d70f85b0bb8ea2188348b7ecfe7a29769f205c3f1f452db47b5b8d9a8` | 1170395 | `68d08835494892fef183c5f422b6ceccc1bd4c3082cd45ab170ef417b342b0e8` | lrat-check VERIFIED | lrat-trim VERIFIED | zertifikate/gsb-roh-sb.lrat.gz |
| gsb-roh-sb3col | `5 --stack 0 --T 2 --mbound --heavy 2 --closure --sb3 --sbcol --fix faelle/sb-roh.fix` | `fe379ee6e403a2b88ee89ffcc93735d919be57950971e7c502bdac0be51219ba` | 1180119 | `22f1f9e124e59efe1db9a589c8a914245c5b44757cd6cd879ffd7e8ad09099ee` | lrat-check VERIFIED | lrat-trim VERIFIED | zertifikate/gsb-roh-sb3col.lrat.gz |

## SAT (Zeugen)

Jeder Zeuge erfuellt die CNF (Modellpruefung in `solve.py`) und wurde von `pruefe_zeuge.py` direkt aus den Definitionen geprueft.

| Lauf | Aufruf | Datei | Zeilen | SHA-256 | pruefe_zeuge |
|---|---|---|---:|---|---|
| g3-A2-s0 | `3 --stack 0 --T 2 --mbound --heavy 2 --closure` | `zeugen/g3-A2-s0.txt` | 27 | `b9dc3402e58ea241e102843c9305ace2def4c76becdc10af2d6f11ed081b9c3b` | ZEUGE OK |
| g3-A3-s2 | `3 --stack 2 --T 3 --heavy 2 --closure` | `zeugen/g3-A3-s2.txt` | 30 | `45891a21e8f121232af37deacb6153ee5d08ab5569a661d3ad58f7d84b35c45c` | ZEUGE OK |
| g3-Ainf-s2 | `3 --stack 2 --heavy 2 --closure` | `zeugen/g3-Ainf-s2.txt` | 30 | `45891a21e8f121232af37deacb6153ee5d08ab5569a661d3ad58f7d84b35c45c` | ZEUGE OK |
| g5-erk-n5 | `5 --stack 5 --nabe --heavy 2,3 --closure --fix faelle/erk-n5.fix` | `zeugen/g5-erk-n5.txt` | 536 | `b78b27fc110148d9cd9654834bb0f7a5dcc54d4ed85070b6c2c5e22bbb8f1779` | ZEUGE OK |
| g5-erk-s0 | `5 --stack 0 --heavy 2,3 --closure --fix faelle/erk-s0.fix` | `zeugen/g5-erk-s0.txt` | 564 | `0b1b54f20b8768b967dd8d6af2b26c999a63a7e3bafde54d4ff289f25d0128f8` | ZEUGE OK |
| g5-erk-s3 | `5 --stack 3 --heavy 2,3 --closure --fix faelle/erk-s3.fix` | `zeugen/g5-erk-s3.txt` | 544 | `18bcd48c2b54980d50c23dbc5cc47795b575fc5b3968f2b20a05fa50799c5fa0` | ZEUGE OK |
| g5-erk-s5 | `5 --stack 5 --heavy 2,3 --closure --fix faelle/erk-s5.fix` | `zeugen/g5-erk-s5.txt` | 540 | `36af84e02cf8e3079355112267bc12792b8585be91027e73ad31ad5fa674df48` | ZEUGE OK |
| r4q5-B2-s0 | `5 --stack 0 --T 2 --mbound --heavy 2 --closure --sym cyc,scal` | `zeugen/r4q5-B2-s0.txt` | 561 | `7016a14acd07dc0373988e5afd1d8b8cb13da9a49e1e747b837eda4c6f9b4fb6` | ZEUGE OK |
| r4q5-B2-s1 | `5 --stack 1 --T 2 --mbound --heavy 2 --closure --fix faelle/g2-00.fix --sym gen=1.2.0.4.5.3.6:01324.01324.01234.01234.01234.01234.01234` | `zeugen/r4q5-B2-s1.txt` | 540 | `7aa5f6d2551d926ca562eccdea245bbe18b77835ca5b61f671399074bd06a8fe` | ZEUGE OK |
| r4q5-B2-w4 | `5 --cubes 012,016,046,056 --T 2 --mbound --heavy 2 --closure --fix faelle/g2-00.fix --sym gen=1.2.0.4.5.3.6:01324.01324.01234.01234.01234.01234.01234` | `zeugen/r4q5-B2-w4.txt` | 531 | `706d1d89938d22c01b4a1e5a2c898f07e370964b3fba5d9edc8060f5a51c521f` | ZEUGE OK |
| r4q5-N2-s1 | `5 --stack 1 --T 2 --mbound --heavy 2 --closure --tmin 2 --fix faelle/g2-00.fix --sym gen=1.2.0.4.5.3.6:01324.01324.01234.01234.01234.01234.01234` | `zeugen/r4q5-N2-s1.txt` | 546 | `f33db8bcd95addf96991672f0a5a920d42484e92e569b8d98ab191560b92c6e7` | ZEUGE OK |
| r4q5-N2-w3 | `5 --cubes 012,016,046 --T 2 --mbound --heavy 2 --closure --tmin 2 --fix faelle/g2-00.fix --sym gen=1.2.0.4.5.3.6:01324.01324.01234.01234.01234.01234.01234` | `zeugen/r4q5-N2-w3.txt` | 537 | `ce11ef5e048caf3e7734902615ae5390a37c94ccd8f5f9e0ecb064dc5c3b874a` | ZEUGE OK |
| r4q5-N3-s0 | `5 --stack 0 --T 2 --mbound --heavy 2 --closure --tmin 3 --sym cyc,scal` | `zeugen/r4q5-N3-s0.txt` | 561 | `6650b388fba0c43f93ba53caa69b63b198ee9e0a91568b3c5da10d648585fc26` | ZEUGE OK |
| r4q5-B2-s2 | `5 --stack 2 --T 2 --mbound --heavy 2 --closure --fix faelle/k2.fix` | `zeugen/r4q5-B2-s2.txt` | 540 | `48dd45a7e6ae671610e60bfca36c3f1aabdd8ee9d79851200b00d872b19d6fa4` | ZEUGE OK |
| r4q5-B2-s4 | `5 --stack 4 --T 2 --mbound --heavy 2 --closure --fix faelle/k4.fix` | `zeugen/r4q5-B2-s4.txt` | 531 | `98347e81e24e38c550a28cb0f6faac4b3d21c88db69ffa41def5d36f0dddfb8e` | ZEUGE OK |
| r4q5-N2-s2 | `5 --stack 2 --T 2 --mbound --heavy 2 --closure --tmin 2 --fix faelle/n2k2.fix` | `zeugen/r4q5-N2-s2.txt` | 546 | `524431671566532ffb5a2367121040d2cd30b274b84472e50e99f009e16ddcb9` | ZEUGE OK |
| r4q5-N2-s3 | `5 --stack 3 --T 2 --mbound --heavy 2 --closure --tmin 2 --fix faelle/n2k3.fix` | `zeugen/r4q5-N2-s3.txt` | 537 | `d116d1dee83ae80a8dc6442ed673fdccff37cfe4c36978f90da427a87a4dba40` | ZEUGE OK |
| gsb-norm-sb | `5 --stack 0 --T 2 --mbound --heavy 2 --closure --sb --fix faelle/sb-norm.fix` | `zeugen/gsb-norm-sb.txt` | 561 | `c9bcb20b8af9bd6d291e7d52c9cbe117a09d06832eefdf3da13b9e53cb10aa4a` | ZEUGE OK |
| gsb-norm-sb3col | `5 --stack 0 --T 2 --mbound --heavy 2 --closure --sb3 --sbcol --fix faelle/sb3col-norm.fix` | `zeugen/gsb-norm-sb3col.txt` | 561 | `be03a5c9397b37e46a03742d75755722e9c0c3955cd5ca116d3915895876303d` | ZEUGE OK |
