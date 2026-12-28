"""Gegenlese Opus: Abgleich der Abstandsliste (katalog_abstand) mit Dots §3.2
und den Ausschlusslisten aus Nr. 421 (neun Typen) und Nr. 425 §3.2 (184 Typen).

Aufruf: python3 typlisten.py abstand.txt STAERKE5_KATALOG49_EINZELNACHBAR_OPUS.md
"""
import re
import sys
from collections import Counter

dist = {}
for line in open(sys.argv[1]):
    i, d = line.split()
    dist[i] = int(d)
assert len(dist) == 1347

doc = open(sys.argv[2], encoding="utf-8").read()
block = doc.split("### 3.2 Erledigte Typen")[1].split("```")[1]
ex425 = [t.split(":")[0] for t in block.split()]
assert len(ex425) == 184 and len(set(ex425)) == 184
old9 = "950 954 965 967 969 970 971 972 973".split()
new4 = "885 896 920 925".split()
excluded = set(ex425) | set(old9) | set(new4)
assert all(x in dist for x in excluded)
print("ausgeschlossen (421 + 425 + Dot):", len(excluded))

dot27 = "934 935 949 950 951 952 953 954 956 962 963 965 966 968 969 970 971".split()
dot28 = ("885 896 897 919 920 925 926 931 934 935 949 950 951 952 953 954 955 956 "
         "962 963 965 966 968 969 970 971").split()
mine27 = sorted(i for i, d in dist.items() if d <= 27 and i not in ("972", "973"))
mine28 = sorted(i for i, d in dist.items() if d <= 28 and i not in ("972", "973"))
print("delta<=27 ohne 972/973:", len(mine27), "gleich Dot:", sorted(dot27) == mine27)
print("delta<=28 ohne 972/973:", len(mine28), "gleich Dot:", sorted(dot28) == mine28)
print("delta(972), delta(973):", dist["972"], dist["973"])
print("Spektrum delta_min:", sorted(Counter(dist.values()).items()))
miss = [i for i in mine28 if i not in excluded]
print("delta<=28 nicht ausgeschlossen:", miss)
rest = sorted((d, i) for i, d in dist.items() if i not in excluded)
dmin = rest[0][0]
print("kleinster delta_min unter den", len(rest), "offenen Typen:", dmin,
      "Typen:", [i for d, i in rest if d == dmin])
print("daraus |S cap S0| <=", 50 - dmin, "(regulaer),", 50 - dmin + 8, "(Hall)")
print("ausgeschlossene Typen mit delta 29..31:",
      sorted((d, i) for i, d in dist.items() if i in excluded and 29 <= d <= 31))
print("offene Typen mit delta <= 33:", [(d, i) for d, i in rest if d <= 33])
