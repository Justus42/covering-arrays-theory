#!/usr/bin/env python3
"""Schreibt alle Erweiterungen eines (n, p^3, n-2)-Codes um eine Spalte (Zerlegungen in p Netze) als Dateien.
Netze je Wort mit aufstieg.c (p11_tripelzwang), Zerlegungen wie zerlegung.py (vollstaendige exakte Ueberdeckung).
Aufruf: sechste.py CODE p AUSGABEPRAEFIX
"""
import os
import subprocess
import sys

TZ = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "p11_tripelzwang")


def main():
    path, p, pre = sys.argv[1], int(sys.argv[2]), sys.argv[3]
    code = [tuple(map(int, l.split())) for l in open(path)]
    exe = os.path.join(TZ, "aufstieg")
    nets = set()
    for w in range(len(code)):
        out = subprocess.run([exe, path, str(p), str(w), "-100000000"], capture_output=True, text=True,
                             check=True).stdout
        for line in out.splitlines():
            if line.startswith("N "):
                nets.add(frozenset(map(int, line.split()[1:])))
    nets = sorted(nets, key=sorted)
    by_word = {}
    for i, N in enumerate(nets):
        for w in N:
            by_word.setdefault(w, []).append(i)
    sols = []

    def rec(chosen, covered):
        if len(covered) == len(code):
            sols.append(list(chosen))
            return
        w = min(x for x in range(len(code)) if x not in covered)
        for i in by_word.get(w, []):
            if not nets[i] & covered:
                chosen.append(i)
                rec(chosen, covered | nets[i])
                chosen.pop()

    rec([], frozenset())
    print(f"{os.path.basename(path)}: Netze {len(nets)}, Erweiterungen {len(sols)}")
    for k, s in enumerate(sols):
        ext = [None] * len(code)
        for lab, i in enumerate(s):
            for w in nets[i]:
                ext[w] = code[w] + (lab,)
        name = f"{pre}_{k}.txt"
        with open(name, "w") as f:
            for c in sorted(ext):
                f.write(" ".join(map(str, c)) + "\n")
        print("  geschrieben:", name)


if __name__ == "__main__":
    main()
