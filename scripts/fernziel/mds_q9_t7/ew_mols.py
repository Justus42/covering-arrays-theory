"""Lädt die Spezies-Vertreter maximaler k-MOLS(9) von Egan–Wanless (users.monash.edu.au/~iwanless/data/MOLS/,
abgerufen 21.12.2026, Kopien unter data/) als Codes OA(81; 2, k+2, 9): Wort (r, c, L_1[r][c], ..., L_k[r][c]).
Prüft: lateinisch, paarweise orthogonal (Stärke 2), Anzahl wie in EW Tab. 5."""
import itertools

def load(path, k):
    lines = [l.strip() for l in open(path) if l.strip()]
    head = lines[0].split()
    n, nsq = int(head[0]), int(head[2])
    rows = lines[1:]
    assert len(rows) == nsq * n and nsq % k == 0
    squares = []
    for s in range(nsq):
        sq = [[ord(ch) - ord('a') for ch in rows[s * n + r]] for r in range(n)]
        assert all(sorted(row) == list(range(n)) for row in sq)
        assert all(sorted(sq[r][c] for r in range(n)) == list(range(n)) for c in range(n))
        squares.append(sq)
    sets = []
    for i in range(nsq // k):
        S = squares[i * k:(i + 1) * k]
        words = [tuple([r, c] + [L[r][c] for L in S]) for r in range(n) for c in range(n)]
        for a, b in itertools.combinations(range(k + 2), 2):
            assert len({(w[a], w[b]) for w in words}) == n * n, "nicht orthogonal"
        sets.append((f"EWmax{k}:{i}", words))
    return sets

if __name__ == "__main__":
    for k, f in ((5, "data/maxMOLS9.5.txt"), (4, "data/maxMOLS9.4.txt")):
        print(f, len(load(f, k)), "Mengen")
