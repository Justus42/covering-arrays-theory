"""Baut die Ebenendateien fuer bogen.c und eine Auftragsliste (Ebene, Paarindex).
Aufruf: python3 bauen.py ZIELORDNER"""
import sys
from gf import GF
from ebene import regulaer_komp, andre_komp, subreg_komp, pruefe_spreizung, kollineationen, paarbahnen, schreibe

EBENEN = [
    ((5, 2), "q25_regulaer", lambda F: regulaer_komp(F), "nur Paar 0"),
    ((5, 2), "q25_hall", lambda F: andre_komp(F, {1}), "alle"),
    ((5, 2), "q25_andre12", lambda F: andre_komp(F, {1, 2}), "alle"),
    ((5, 2), "q25_andre14", lambda F: andre_komp(F, {1, 4}), "alle"),
    ((5, 2), "q25_subreg3", lambda F: subreg_komp(F, [(0, 1, 1, 0), (1, 5, 5, 3), (1, 5, 6, 8)]), "alle"),
    ((3, 3), "q27_regulaer", lambda F: regulaer_komp(F), "nur Paar 0"),
    ((3, 3), "q27_andre1", lambda F: andre_komp(F, {1}, e=3), "alle"),
]


def main():
    ziel = sys.argv[1]
    auftraege = []
    for (p, h), name, bau, umfang in EBENEN:
        F = GF(p, h)
        kom = bau(F)
        pruefe_spreizung(F, kom)
        pb = paarbahnen(len(kom), kollineationen(F, kom))
        assert sum(n for _, n in pb) == len(kom) * (len(kom) - 1) // 2
        schreibe(F, kom, f"{ziel}/{name}.txt", pb)
        idx = [0] if umfang == "nur Paar 0" else list(range(len(pb)))
        for i in idx:
            auftraege.append(f"{name} {i}")
        print(f"{name}: {len(pb)} Paarbahnen, gerechnet {len(idx)}")
    with open(f"{ziel}/auftraege", "w") as f:
        f.write("\n".join(auftraege) + "\n")


if __name__ == "__main__":
    main()
