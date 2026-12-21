"""Gemeinsame Bausteine für Stufe B und C (und die Positivkontrollen q=7,8).
Schichtschritt: gegeben eine Schicht X (Code der Länge k, Stärke t-1, Index 1, also q^(t-1) Wörter, Abstand k-t+2),
finde alle Codes C der Länge k+1, Stärke t, Index 1, deren Verkürzung an Spalte k+1, Symbol 0, gleich X ist.
  1. Kandidaten: w mit Übereinstimmung <= t-1 mit jedem Wort von X (cand.c).
  2. Vereinigung U: exakte Überdeckung aller t-Muster, die X nicht trifft (dlx.c).
  3. Schichten: Teilmengen von U \\ X, die alle (t-1)-Muster genau einmal treffen (dlx.c), dann Partition in q-1 Schichten (dlx.c).
"""
import itertools, subprocess

def run_cand(X, q, k, T):
    inp = f"{q} {k} {len(X)} {T}\n" + "\n".join(" ".join(map(str, w)) for w in X) + "\n"
    r = subprocess.run(["./cand"], input=inp, capture_output=True, text=True, check=True)
    return [tuple(map(int, l.split())) for l in r.stdout.splitlines()], r.stderr.strip()

def run_dlx(ncols, rows, maxsol=0):
    inp = [f"{ncols} {len(rows)}"] + [f"{len(r)} " + " ".join(map(str, r)) for r in rows]
    r = subprocess.run(["./dlx", str(maxsol)], input="\n".join(inp) + "\n", capture_output=True, text=True, check=True)
    return [list(map(int, l.split())) for l in r.stdout.splitlines()], r.stderr.strip()

def pattern_cols(words, k, q, t):
    """Spaltenindex je (t-Teilmenge, Muster)."""
    subs = list(itertools.combinations(range(k), t))
    out = []
    for w in words:
        cols = []
        for si, S in enumerate(subs):
            v = 0
            for i in S:
                v = v * q + w[i]
            cols.append(si * q ** t + v)
        out.append(cols)
    return out, len(subs) * q ** t

def compress(rows, forbidden):
    """Spalten neu nummerieren (nur die nicht verbotenen)."""
    m = {}
    new = []
    for r in rows:
        nr = []
        for c in r:
            if c in forbidden:
                return None
            nr.append(m.setdefault(c, len(m)))
        new.append(nr)
    return new, len(m)

def run_color(W, q, t, L, maxsol=0):
    k = len(W[0])
    inp = f"{len(W)} {k} {q} {t-2} {L}\n" + "\n".join(" ".join(map(str, w)) for w in W) + "\n"
    r = subprocess.run(["./color", str(maxsol)], input=inp, capture_output=True, text=True, check=True)
    return [list(map(int, l.split())) for l in r.stdout.splitlines()], r.stderr.strip()

def layer_step(X, q, k, t, log=print, max_unions=0, method="dlx"):
    need = q ** t - q ** (t - 1)
    cands, st = run_cand(X, q, k, t - 1)
    log(f"  Kandidaten: {len(cands)} (benötigt {need}); {st}")
    if len(cands) < need:
        return [], {"cands": len(cands)}
    # 2. Vereinigung
    xcols, _ = pattern_cols(X, k, q, t)
    covered = set(c for r in xcols for c in r)
    ccols, ntot = pattern_cols(cands, k, q, t)
    # Kandidaten treffen per Konstruktion kein von X getroffenes t-Muster
    assert not any(c in covered for r in ccols for c in r)
    rows, ncols = compress(ccols, set())
    assert ncols <= ntot - len(covered)
    if ncols < ntot - len(covered):
        # ein t-Muster wird von keinem Kandidaten getroffen: keine exakte Überdeckung möglich
        unions, st = [], f"dlx übersprungen: {ntot - len(covered) - ncols} t-Muster ohne Kandidat"
    else:
        unions, st = run_dlx(ncols, rows, max_unions)
    log(f"  Vereinigungen U (exakte Überdeckungen): {len(unions)}; {st}")
    codes = []
    info = {"cands": len(cands), "unions": len(unions), "nets": [], "partitions": []}
    for U in unions:
        W = [cands[i] for i in U]
        assert len(W) == need
        if method == "color":
            # Schichten = Farbklassen: innerhalb einer Schicht Übereinstimmung <= t-2
            cols_list, st = run_color(W, q, t, q - 1)
            info["partitions"].append(len(cols_list))
            log(f"  U: Partitionen (Färbung): {len(cols_list)} ({st})")
            for colv in cols_list:
                code = [tuple(w) + (0,) for w in X] + [tuple(w) + (c + 1,) for w, c in zip(W, colv)]
                codes.append(code)
            continue
        pcols, _ = pattern_cols(W, k, q, t - 1)
        prow, pn = compress(pcols, set())
        nets, st = run_dlx(pn, prow)
        info["nets"].append(len(nets))
        # Partition der q^t - q^(t-1) Wörter in q-1 Schichten
        parts, st2 = run_dlx(len(W), nets)
        info["partitions"].append(len(parts))
        log(f"  U: {len(nets)} Teilschichten ({st}); Partitionen: {len(parts)} ({st2})")
        for P in parts:
            code = [tuple(w) + (0,) for w in X]
            for s, ni in enumerate(P, start=1):
                code += [tuple(W[i]) + (s,) for i in nets[ni]]
            codes.append(code)
    return codes, info

def check_oa(code, q, t):
    """Prüft Index-1-OA der Stärke t (direkt, unabhängig von dlx)."""
    k = len(code[0])
    assert len(code) == q ** t
    for S in itertools.combinations(range(k), t):
        if len({tuple(w[i] for i in S) for w in code}) != q ** t:
            return False
    return True
