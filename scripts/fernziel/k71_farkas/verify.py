"""Unabhängige Prüfung (ohne cand2, ohne build.py, ohne Bahnen): reine Python-Arithmetik mit Fraction.
Liest die Spezies X (species4.json der bestehenden Kette) und ein Zertifikat certs/<i>.json.gz.
- Zulässigkeit ("feasible"): Liste (Wort, Zähler, Nenner). Geprüft: jedes Wort hat Übereinstimmung <= 2 mit jedem
  Wort von X (also Kandidat), Gewicht >= 0, und für jedes 3-Muster gilt: von X getroffen -> kein Wort trifft es;
  sonst Summe der Gewichte = 1. Damit ist das LP A x = 1, 0 <= x <= 1 zulässig.
(Ein Farkas-Zweig fehlt: keine der 96 Relaxationen ist unzulässig, siehe K71_FARKAS_OPUS.md.)
Aufruf: python3 verify.py Index [Index ...]."""
import gzip, itertools, json, os, sys
from fractions import Fraction
SRC = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "mds_q9_t7")
SUBS = list(itertools.combinations(range(6), 3))

def check(i, d="certs"):
    name, X = json.load(open(os.path.join(SRC, "species4.json")))[i]
    X = [tuple(w) for w in X]
    assert len(X) == 81 and all(len(w) == 6 for w in X)
    hit = {(S, tuple(w[j] for j in S)) for w in X for S in SUBS}
    cert = json.load(gzip.open(f"{d}/{i}.json.gz", "rt"))
    assert cert["species"] == name
    agree = lambda a, b: sum(x == y for x, y in zip(a, b))
    if cert["type"] == "feasible":
        tot = {}
        for w, a, b in cert["x"]:
            w = tuple(w); x = Fraction(a, b)
            assert len(w) == 6 and all(0 <= s < 9 for s in w) and x > 0
            assert all(agree(w, u) <= 2 for u in X), "kein Kandidat"
            for S in SUBS:
                p = (S, tuple(w[j] for j in S)); assert p not in hit
                tot[p] = tot.get(p, 0) + x
        assert len(tot) == 20 * 729 - len(hit) == 12960 and all(v == 1 for v in tot.values())
        return f"{i} {name}: LP zulässig bestätigt (Träger {len(cert['x'])} Kandidaten, exakt)"
    raise SystemExit(f"unbekannter Zertifikatstyp {cert['type']}")

if __name__ == "__main__":
    for i in map(int, sys.argv[1:]):
        print(check(i), flush=True)
