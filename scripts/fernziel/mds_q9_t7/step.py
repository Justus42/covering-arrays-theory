"""Schichtschritt mit den beschleunigten Programmen (cand2, dlx2 im Wortmodus, color2) und Prüfung per numpy.
layer_step2(X, q, k, t) liefert (codes, info) wie pipeline.layer_step(method="color")."""
import itertools, subprocess, resource

def _bigstack():
    # dlx2 rekursiert je gewählter Zeile (bis q^t - q^(t-1) tief); Standard-Stack (8 MB) reicht ab t = 6 nicht
    resource.setrlimit(resource.RLIMIT_STACK, (resource.RLIM_INFINITY, resource.RLIM_INFINITY))
import numpy as np

def _words(ws):
    return "\n".join(" ".join(map(str, w)) for w in ws) + "\n"

def run_cand2(X, q, k, T):
    r = subprocess.run(["./cand2"], input=f"{q} {k} {len(X)} {T}\n" + _words(X), capture_output=True, text=True, check=True)
    return [tuple(map(int, l.split())) for l in r.stdout.splitlines()], r.stderr.strip()

def run_dlx2(X, C, k, q, t, maxsol=0):
    r = subprocess.run(["./dlx2", str(maxsol)], input=f"W {k} {q} {t} {len(X)} {len(C)}\n" + _words(X) + _words(C),
                       capture_output=True, text=True, check=True, preexec_fn=_bigstack)
    return [list(map(int, l.split())) for l in r.stdout.splitlines()], r.stderr.strip()

def run_color2(W, q, t, L, prog="./color2"):
    k = len(W[0])
    r = subprocess.run([prog, "0"], input=f"{len(W)} {k} {q} {t-2} {L}\n" + _words(W), capture_output=True, text=True, check=True,
                       preexec_fn=_bigstack)
    return [list(map(int, l.split())) for l in r.stdout.splitlines()], r.stderr.strip()

def check_oa_np(code, q, t):
    A = np.asarray(code, dtype=np.int64); n, k = A.shape
    if n != q ** t: return False
    for S in itertools.combinations(range(k), t):
        idx = np.zeros(n, dtype=np.int64)
        for i in S: idx = idx * q + A[:, i]
        if np.unique(idx).size != n: return False
    return True

def layer_step2(X, q, k, t, log=print, color_prog="./color2"):
    need = q ** t - q ** (t - 1)
    cands, st = run_cand2(X, q, k, t - 1)
    log(f"  Kandidaten: {len(cands)} (benötigt {need}); {st}")
    info = {"cands": len(cands), "unions": 0, "partitions": []}
    if len(cands) < need:
        return [], info
    unions, st = run_dlx2(X, cands, k, q, t)
    info["unions"] = len(unions); info["dlx"] = st
    log(f"  Vereinigungen U: {len(unions)}; {st}")
    codes = []
    for U in unions:
        W = [cands[i] for i in U]
        assert len(W) == need
        cols, st = run_color2(W, q, t, q - 1, color_prog)
        info["partitions"].append(len(cols))
        log(f"  U: Partitionen: {len(cols)} ({st})")
        for colv in cols:
            codes.append([tuple(w) + (0,) for w in X] + [tuple(w) + (c + 1,) for w, c in zip(W, colv)])
    return codes, info

def layer_step_sym(X, q, k, t, log=print, procs=1, color_prog="./color2"):
    """Wie layer_step2, aber Wurzel-Symmetriereduktion unter Aut(X) (sym.py); Vertreter optional parallel.
    Liefert (codes, info, weights_of_codes): Codes aus Vertreter-Lösungen, markierte Zahl = Summe der Gewichte."""
    import os, tempfile
    from concurrent.futures import ThreadPoolExecutor
    from sym import root_reduction
    need = q ** t - q ** (t - 1)
    cands, st = run_cand2(X, q, k, t - 1)
    log(f"  Kandidaten: {len(cands)} (benötigt {need}); {st}")
    info = {"cands": len(cands), "unions": 0, "partitions": [], "labelled_weighted": 0}
    if len(cands) < need:
        return [], info
    rows, ncols, c0, reps, weights, sinfo = root_reduction(X, cands, q, k, t, log)
    info["sym"] = sinfo
    body = f"R {ncols} {len(rows)}\n" + "\n".join(f"{len(r)} " + " ".join(map(str, r)) for r in rows) + "\n"
    def run_one(r):
        fd, path = tempfile.mkstemp(); os.write(fd, f"{r}\n".encode()); os.close(fd)
        o = subprocess.run(["./dlx3", "0", "0", "0", str(c0), path], input=body, capture_output=True, text=True, check=True, preexec_fn=_bigstack)
        os.unlink(path)
        return r, [list(map(int, l.split())) for l in o.stdout.splitlines()], o.stderr.strip()
    with ThreadPoolExecutor(procs) as ex:
        res = list(ex.map(run_one, reps))
    nodes = sum(int(s.split("nodes=")[1]) for _, _, s in res)
    codes = []
    for r, unions, _ in res:
        for U in unions:
            assert r in U
            W = [cands[i] for i in U]
            cols, st2 = run_color2(W, q, t, q - 1, color_prog)
            info["unions"] += 1; info["partitions"].append(len(cols))
            info["labelled_weighted"] += weights[r] * len(cols)
            for colv in cols:
                codes.append([tuple(w) + (0,) for w in X] + [tuple(w) + (c + 1,) for w, c in zip(W, colv)])
    info["dlx"] = f"dlx3 Vertreter {len(reps)}, Knoten {nodes}"
    log(f"  Vertreter-Vereinigungen: {info['unions']}; markiert (gewichtet): {info['labelled_weighted']}; {info['dlx']}")
    return codes, info
