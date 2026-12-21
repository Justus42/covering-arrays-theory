#!/usr/bin/env python3
"""Hochrechnung p = 13, K = 6 aus mess/info13.txt und mess/est13_s{1,2,3}.txt (netz13 est ... --detail).
Aufruf: python3 auswertung.py > mess/hochrechnung.txt   (nur Standardbibliothek)"""
import re, math, os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
NS_LO, NS_HI = 3.07, 4.53          # ns je Listeneintrag und Thread (Messung §3: o = 470 / Einheit (0, 58391))
BUDGET_S = 30 * 4 * 3600 * 4        # 30 Shards x 4 h x 4 Threads (Thread-Sekunden)
info = {}
for l in open('mess/info13.txt'):
    if l.startswith('o '):
        f = l.split(); info[int(f[1])] = dict(hb=int(f[2]), b0=int(f[3]), ein=int(f[4]))
def lese(fn):
    r = {}
    for l in open(fn):
        m = re.match(r'o=(\d+): Knoten (\S+) \(SE (\S+)\) Loesungen (\S+)', l)
        if m: r[int(m[1])] = dict(n=float(m[2]), se=float(m[3]), sol=float(m[4]))
        m = re.match(r'D o=(\d+) Bueschel ([0-9.e+ ]+)\|(?: Arbeit (\S+) \|)? ab_voller_Klasse (\S+)', l)
        if m:
            o = int(m[1]); r[o]['B'] = [float(v) for v in m[2].split()]; r[o]['comp'] = float(m[4])
            if m[3]: r[o]['w'] = float(m[3])
    return r
E = [lese(f'mess/est13_s{s}.txt') for s in (1, 2, 3)]
os_ = sorted(info)
print("# Hochrechnung p = 13, K = 6 (9-Netze mit Ankern), Knuth-Schaetzer 3 x 2000 Pfade je o (Saaten 1, 2, 3)")
print(f"# o-Werte {len(os_)}, Einheiten {sum(info[o]['ein'] for o in os_)}, Transversalen {sum(info[o]['hb'] for o in os_)}")
tot = [sum(e[o]['n'] for o in os_) for e in E]
se = [math.sqrt(sum(e[o]['se'] ** 2 for o in os_)) for e in E]
print("Summe Knoten je Saat: " + ", ".join(f"{t:.3g} (SE {s:.2g})" for t, s in zip(tot, se)))
N = sum(tot) / 3
W = sum(E[2][o]['w'] for o in os_)
B6 = sum(sum(e[o]['B'][5] for e in E) / 3 for o in os_)
B5 = sum(sum(e[o]['B'][4] for e in E) / 3 for o in os_)
B4 = sum(sum(e[o]['B'][3] for e in E) / 3 for o in os_)
print(f"Mittel Knoten {N:.3g}; volle Bueschel (6 Ursprungslinien) {B6:.3g}, 5 Linien {B5:.3g}, 4 Linien {B4:.3g}")
print(f"Arbeit (Saat 3) {W:.3g} Listeneintraege = {W / tot[2]:.0f} je Knoten")
lo, hi = W * NS_LO * 1e-9, W * NS_HI * 1e-9
print(f"CPU-Zeit {lo:.3g} .. {hi:.3g} Thread-s = {lo / 3600:.3g} .. {hi / 3600:.3g} Thread-h = {lo / 3.156e7:.3g} .. {hi / 3.156e7:.3g} Thread-Jahre")
print(f"Budget 30 Shards x 4 h x 4 Threads = {BUDGET_S:.4g} Thread-s; Faktor zu gross: {lo / BUDGET_S:.2g} .. {hi / BUDGET_S:.2g}")
print(f"Knoten mit >= 1 voller Klasse (Obergrenze fuer Abschneideregeln an vollen Klassen, z. B. Nr. 343): "
      f"{sum(E[2][o]['comp'] for o in os_):.3g} von {tot[2]:.3g}; o mit Wert > 0: {[o for o in os_ if E[2][o]['comp'] > 0]}")
print()
print("# o  H-Bahn  Einheiten  Knoten(s1)  Knoten(s2)  Knoten(s3)  rel.SE(s3)  Bueschel6(s3)  Arbeit(s3)  kum. Arbeit ab o (Thread-h bei 3,07..4,53 ns)")
rows = []; acc = 0
for o in sorted(os_, reverse=True):
    acc += E[2][o]['w']; rows.append((o, acc))
cum = dict(rows)
for o in os_:
    e = [x[o] for x in E]
    print(f"{o:4d} {info[o]['hb']:6d} {info[o]['ein']:6d}  {e[0]['n']:.3g}  {e[1]['n']:.3g}  {e[2]['n']:.3g}  {e[2]['se'] / max(e[2]['n'], 1e-300):.2f}"
          f"  {e[2]['B'][5]:.3g}  {e[2]['w']:.3g}  {cum[o] * NS_LO * 1e-9 / 3600:.3g}..{cum[o] * NS_HI * 1e-9 / 3600:.3g}")
print()
print("# Teilklasse O(o*) = alle 9-Netze mit minimalem Linientyp >= o*: kleinstes o* mit kum. Arbeit (4,53 ns) <= Budget")
for frac, name in ((1.0, "volles Budget 480 Thread-h"), (0.25, "Viertel (Reserve Faktor 4)")):
    ok = [o for o, a in rows if a * NS_HI * 1e-9 <= frac * BUDGET_S]
    o_star = min(ok)
    ntr = sum(info[o]['hb'] for o in os_ if o >= o_star)
    nein = sum(info[o]['ein'] for o in os_ if o >= o_star)
    print(f"{name}: o* = {o_star}, Transversalen mit minTyp >= o*: {ntr} von 1030367 ({100 * ntr / 1030367:.2f} %), Einheiten {nein}, "
          f"Arbeit {cum[o_star]:.3g} = {cum[o_star] * NS_HI * 1e-9 / 3600:.3g} Thread-h, Knoten {sum(E[2][o]['n'] for o in os_ if o >= o_star):.3g}")
