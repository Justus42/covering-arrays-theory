"""Grenze der Methode Satz B_3 (kein Beweisbestandteil der Schranken): explizite Gegenspieler-Konfigurationen E auf
[9]^3, die alle von Satz B_3 benutzten Ungleichungen erfüllen. Dann kann Satz B_3 (mit diesen G_3, B_3) nichts über d
hinaus liefern. (a) E = 1 überall: d = 729, keine exakte Zelle. (b) E_abc = 1 genau für c in {a+b, a+b+3, a+b+6}
mod 9 (drei disjunkte lateinische Quadrate): jede Gerade hat Summe 3, d = 243, jede exakte Zelle hat L = 9.
Geprüft wird: für jede exakte Zelle L(alpha) >= s(d) = ceil((G - d)/B)."""
import itertools, json
def check(E, G, B):
    d = sum(E.values()); s = -(-(G - d) // B)
    for a in itertools.product(range(9), repeat=3):
        if E[a] == 0:
            L = sum(E[tuple(x if i != ax else y for i, x in enumerate(a))] for ax in range(3) for y in range(9))
            if L < s: return d, False
    return d, True
cube = list(itertools.product(range(9), repeat=3))
ones = {a: 1 for a in cube}
lat = {(a, b, c): int((c - a - b) % 3 == 0) for a, b, c in cube}
R = json.load(open("satzb.json"))
for t in ("5", "6", "7"):
    G, B = R[t]["j3"]["G"], R[t]["j3"]["B"]
    for name, E in (("überall 1", ones), ("drei lateinische Quadrate", lat)):
        d, ok = check(E, G, B)
        print(f"t={t}: G_3={G}, B_3={B}; Konfiguration {name}: d = {d}, erfüllt alle Ungleichungen: {ok}")
