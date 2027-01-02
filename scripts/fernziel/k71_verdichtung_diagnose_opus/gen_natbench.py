"""Messung 1: Mikrobenchmark Nat.land/Nat.lor auf großen Zahlen.
Schreibt ein Lean-Modul (ohne Mathlib) mit Sätzen `chain N A B % p = r := by decide +kernel`
für Bitbreiten BITS und Kettenlängen ITERS[Bits]. Die Kette (a, b) -> (b, (a &&& K1) ||| (b &&& K2))
hält die Zahlen auf voller Breite (3 Nat-Operationen je Schritt). Erwartete Werte rechnet Python.
Aufruf: gen_natbench.py OUT.lean"""
import random, sys
out = sys.argv[1]
BITS = [64, 13000, 80000, 1000000]
# Der Kernel behält alle Zwischenwerte (whnf-Cache): bei 10^6 Bit nur kurze Ketten, sonst > 15 GiB.
ITERS = {64: [1000, 10000, 100000], 13000: [1000, 10000, 100000], 80000: [1000, 10000, 100000], 1000000: [1000, 3000]}
P = 1000003
rng = random.Random(20270102)
L = ["set_option maxRecDepth 100000", "set_option maxHeartbeats 0", "set_option Elab.async false",
     "set_option profiler true", "set_option profiler.threshold 1", "namespace NB",
     "def chain (K1 K2 : Nat) : Nat → Nat → Nat → Nat",
     "  | 0, a, _ => a",
     "  | n + 1, a, b => chain K1 K2 n b ((a &&& K1) ||| (b &&& K2))"]
for bits in BITS:
    A, B, K1, K2 = (rng.getrandbits(bits) | (1 << (bits - 1)) for _ in range(4))
    for nm, v in zip("ABCD", (A, B, K1, K2)):
        L.append(f"def {nm}{bits} : Nat := 0x{v:x}")
    for it in ITERS[bits]:
        a, b = A, B
        for _ in range(it):
            a, b = b, (a & K1) | (b & K2)
        assert a.bit_length() > bits * 0.9
        L.append(f"theorem t{bits}_{it} : chain C{bits} D{bits} {it} A{bits} B{bits} % {P} = {a % P} := by decide +kernel")
L.append("end NB")
open(out, "w").write("\n".join(L) + "\n")
for i, l in enumerate(L, 1):
    if l.startswith("theorem "): print(f"NB.{l.split()[1]} {i}")
