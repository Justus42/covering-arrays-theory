#!/usr/bin/env python3
"""Treiber fuer rang_tq_core.c (Auftrag UEBERGANG-TQ, Aufgaben 2, 3, 4).

Aufruf (aus dem Repo-Wurzelverzeichnis):
  python3 scripts/fernziel/uebergang/rang_tq.py > docs/fernziel/uebergang/rang_tq.txt

Kompiliert den Kern mit `gcc -O2 -std=c99` in das Scratch-Verzeichnis SCRATCH (Umgebungsvariable
RANG_TQ_SCRATCH, Vorgabe <tempdir>/uebergang_tq; in der Ausgabe als $SCRATCH); Arraydateien fuer die Verifizierer landen ebenfalls dort.
T zufaellig: random.Random(seed), Spalten i=0..n-1, je P_i (Dim Eintraege) dann R_i (Dim Eintraege),
jeder Eintrag randrange(s).  Monte-Carlo-Woerter: splitmix64 im C-Kern, Startzustand = wseed,
Symbol per exakter Rueckweisung (rand_below).
"""
import hashlib
import math
import os
import subprocess
import sys
import time
from fractions import Fraction as F
from math import comb

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(HERE, "..", "..", ".."))
SCRATCH = os.environ.get("RANG_TQ_SCRATCH", os.path.join(__import__("tempfile").gettempdir(), "uebergang_tq"))


def rel(text):
    """Ausgabe rechnerunabhaengig: Scratch-Pfad als $SCRATCH, Zeitangabe der Verifizierer entfernt."""
    return __import__("re").sub(r" \[elapsed: [0-9.]+s\]", "", str(text).replace(SCRATCH, "$SCRATCH"))
CORE_SRC = os.path.join(HERE, "rang_tq_core.c")
CORE = os.path.join(SCRATCH, "rang_tq_core")
sys.path.insert(0, HERE)
from formeln_tq import pi, expect, holes, fmt  # noqa: E402

CMD = "python3 scripts/fernziel/uebergang/rang_tq.py > docs/fernziel/uebergang/rang_tq.txt"


def compile_core():
    os.makedirs(SCRATCH, exist_ok=True)
    subprocess.run(["gcc", "-O2", "-std=c99", "-o", CORE, CORE_SRC], check=True)


def gen_T(s, n, seed):
    rng = __import__("random").Random(seed)
    dim = n + 1
    vals = []
    for i in range(n):
        vals += [rng.randrange(s) for _ in range(dim)]  # P_i
        vals += [rng.randrange(s) for _ in range(dim)]  # R_i
    return " ".join(map(str, vals)) + "\n"


def run_core(args, stdin_text=""):
    r = subprocess.run([CORE] + [str(a) for a in args], input=stdin_text, capture_output=True, text=True)
    if r.returncode != 0:
        raise RuntimeError(f"core {args} rc={r.returncode}: {r.stderr}")
    d = {"slices": []}
    for line in r.stdout.splitlines():
        k, _, v = line.partition("=")
        if k == "slice":
            c, a, sz, H, hr, ni, z = map(int, v.split(","))
            d["slices"].append(dict(c=c, a=a, sz=sz, H=H, h=hr, ni=ni, zero=z))
        elif k in ("mF_hist", "D_hist"):
            d[k] = [int(x) for x in v.split(",")]
        elif k == "uniq_row":
            d[k] = v
        else:
            d[k] = int(v)
    return d


def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        h.update(f.read())
    return h.hexdigest()


def maxD(d):
    """groesstes D mit Anzahl>0 (-1, falls es keine Aussenpunkte gibt)."""
    return max([k for k, v in enumerate(d["D_hist"]) if v], default=-1)


def binom_pmf(n, k, s):
    return comb(n, k) * F(1, s) ** k * (1 - F(1, s)) ** (n - k)


def derived(d, q, n):
    """Abgeleitete Groessen + Pruefungen aus einer Kern-Ausgabe."""
    J = comb(n, 2)
    out = {}
    out["J"] = J
    out["L_chk"] = q * J * d["d"] - d["C"]
    assert out["L_chk"] == d["L"]
    out["openL"] = F(d["open"], d["L"]) if d["L"] else None
    out["k3d"] = d["open"] <= 120 * (n - 2) * d["L"]
    out["Cagree"] = d["C"] == d["Cface"]
    out["covered"] = d["uncovered_faces"] == 0
    # slices
    B1 = q ** (n - 3)
    sl = d["slices"]
    es, Hs, rat, nis, hs = [], [], [], [], []
    bound_ok = True
    worst = F(0)
    for x in sl:
        e = x["sz"] - B1
        x["e"] = e
        es.append(e)
        Hs.append(x["H"])
        if e > 0:
            rat.append(F(x["H"], e))
        nis.append(x["ni"])
        hs.append(x["h"])
        lim = (n - 1) * d["d"]
        if x["ni"] > lim:
            bound_ok = False
        if lim > 0:
            worst = max(worst, F(x["ni"], lim))
    out["e_mean"] = F(sum(es), len(es))
    out["H_mean"] = F(sum(Hs), len(Hs))
    out["He_mean"] = F(sum(rat), len(rat)) if rat else None
    out["n_epos"] = len(rat)
    out["h_sum"] = sum(hs)
    out["ni_sum"] = sum(nis)
    out["theta"] = F(sum(nis), d["N"] * n * (q - 1))
    out["ni_bound_ok"] = bound_ok
    out["ni_worst"] = worst
    out["zero_slices"] = sum(1 for x in sl if x["zero"] == 1)
    out["e_min"] = min(es)
    return out


def f6(x):
    return "-" if x is None else fmt(x)


def section_enum(P, results):
    P("=" * 100)
    P("AUFGABE 2a: volle Aufzaehlung von Q^n, q in {3,4,5,6} (s=2,3,4,5), n=q+2, Seeds 1..5")
    P("=" * 100)
    P("Spalten: q seed | N d d/q^(q-1) | unbedeckte 2-Flaechen | C(aussen) C(Flaechen) gleich | Ttot open L open/L (open/L)/(q/2) | "
      "K3D-1 open<=120(n-2)L | Lemma geprueft/Verletzungen | volle Linien | Linien ausserhalb mit >=2 A-Punkten | Zeit")
    for q in (3, 4, 5, 6):
        s = q - 1
        n = q + 2
        rows = results[q]
        for seed, d, x, dt in rows:
            P(f"q={q} seed={seed} | N={d['N']} d={d['d']} d/q^(q-1)={fmt(F(d['d'], q ** (q - 1)))} | unbedeckt={d['uncovered_faces']} | "
              f"C={d['C']} Cface={d['Cface']} {'gleich' if x['Cagree'] else 'UNGLEICH'} | Ttot={d['Ttot']} open={d['open']} L={d['L']} "
              f"open/L={f6(x['openL'])} (open/L)/(q/2)={f6(x['openL'] / F(q, 2) if x['openL'] is not None else None)} | "
              f"K3D-1 {'ok' if x['k3d'] else 'VERLETZT'} | Lemma {d['lemma_checked']}/{d['lemma_violations']} | "
              f"volle Linien={d['full_lines']} | >=2-Linien={d['lines_outside_with_ge2_Apoints']}")
        P("")
    P("m_F-Histogramme (Wert:Anzahl, nur Werte mit Anzahl>0):")
    for q in (3, 4, 5, 6):
        for seed, d, x, dt in results[q]:
            h = d["mF_hist"]
            P(f"  q={q} seed={seed}: " + " ".join(f"{k}:{v}" for k, v in enumerate(h) if v))
    P("")
    P("D-Histogramme der Aussenpunkte, aufsummiert ueber die Seeds, gegen V*Binomial(n,1/s) (V = Summe der Aussenpunkte):")
    for q in (3, 4, 5, 6):
        s = q - 1
        n = q + 2
        tot = [0] * (n + 1)
        V = 0
        for seed, d, x, dt in results[q]:
            for k, v in enumerate(d["D_hist"]):
                tot[k] += v
            V += d["V"]
        P(f"  q={q} (V={V}):")
        P("    k:      " + " ".join(f"{k:>11}" for k in range(n + 1)))
        P("    beob.:  " + " ".join(f"{v:>11}" for v in tot))
        P("    erw.:   " + " ".join(f"{float(V * binom_pmf(n, k, s)):>11.1f}" for k in range(n + 1)))
        P("    beob/erw: " + " ".join(f"{(tot[k] / float(V * binom_pmf(n, k, s))):>9.4f}" for k in range(n + 1)))
        P("    D-Histogramme je Seed: " + " | ".join(",".join(map(str, d["D_hist"])) for _, d, _, _ in results[q]))
        P("    je Seed: beobachtetes max D / Dmax_struct (= max #Spalten b, deren Ebenen T_b(K^2) in einer gemeinsamen Hyperebene liegen;"
          " deterministisch D(w) <= Dmax_struct): " + " | ".join(
              f"{maxD(d)}/{d['Dmax_struct']}" for _, d, _, _ in results[q]))
    P("")
    P("AUFGABE 2b: Symbolschnitte (Spalte c, Symbol alpha; S_alpha in Q^(n-1); e=|S|-q^(n-3); H=#Woerter mit Abstand>=2 zu S;")
    P("  realisierte Loecher h = #{w in A: w_c != alpha, Einschraenkung ist Loch}; nichtisoliert ni = #{w in A: w_c != alpha, Abstand <= 1};")
    P("  B2-Ladeschranke ni <= (n-1) d; theta = Summe ni / (N n (q-1)); 'T_c u_alpha=0' = Schnitte mit Nullbild (dann S = ganz Q^(n-1)).")
    for q in (3, 4, 5, 6):
        n = q + 2
        for seed, d, x, dt in results[q]:
            P(f"  q={q} seed={seed}: mean e={fmt(x['e_mean'])} min e={x['e_min']} mean H={fmt(x['H_mean'])} "
              f"mean(H/e) [e>0: {x['n_epos']}/{n * q}]={f6(x['He_mean'])} mean(H/e)/q^3={f6(x['He_mean'] / q ** 3 if x['He_mean'] is not None else None)} "
              f"Summe h={x['h_sum']} theta={fmt(x['theta'])} ni<=(n-1)d {'ok' if x['ni_bound_ok'] else 'VERLETZT'} "
              f"(max ni/((n-1)d)={fmt(x['ni_worst'])}) Nullbild-Schnitte={x['zero_slices']}")
    P("")
    P("AUFGABE 2c: Stichprobenmittel (Seeds 1..5) gegen exakte Erwartungswerte (Aufgabe 1); Schnitte: m=n-1=q+1 Spalten.")
    P("  Spalten: Groesse: Mittel / Erwartung = Verhaeltnis")
    for q in (3, 4, 5, 6):
        s = q - 1
        n = q + 2
        E = expect(s, n)
        EH, Ee = holes(s, n - 1)
        R = results[q]
        k = len(R)

        def mean(key):
            return F(sum(d[key] for _, d, _, _ in R), k)
        allsl = [sl for _, d, _, _ in R for sl in d["slices"]]
        mH = F(sum(sl["H"] for sl in allsl), len(allsl))
        me = F(sum(sl["e"] for sl in allsl), len(allsl))
        mHe_ratio = mH / me if me else None
        rhoE = EH / Ee
        parts = []
        for name, key, ev in (("N", "N", E["EN"]), ("d", "d", E["Ed"]), ("V", "V", E["EV"]), ("Ttot", "Ttot", E["ET"]),
                              ("C", "C", E["EC"]), ("open", "open", E["Eopen"]), ("L", "L", E["EL"])):
            m = mean(key)
            parts.append(f"{name}: {fmt(m, 2)} / {fmt(ev, 2)} = {fmt(m / ev, 4)}")
        P(f"  q={q} (s={s}, n={n}, {k} Seeds): " + "; ".join(parts))
        P(f"        Schnitte ({len(allsl)}): H: {fmt(mH, 2)} / {fmt(EH, 2)} = {fmt(mH / EH, 4)}; e: {fmt(me, 2)} / {fmt(Ee, 2)} = {fmt(me / Ee, 4)}; "
          f"mean H / mean e = {f6(mHe_ratio)} vs rho*(m=n-1)=E[H]/E[e] = {fmt(rhoE)}; (mean H/mean e)/q^3 = {f6(mHe_ratio / q ** 3 if mHe_ratio else None)} "
          f"vs 1/(3e)=0.122626; open/L aus Mitteln = {fmt(mean('open') / mean('L'))} vs E[open]/E[L] = {fmt(E['Eopen'] / E['EL'])}")
    P("")


def mc_stats(d, q, n, s):
    """Schaetzer mit Standardfehlern aus den Summen des MC-Kerns."""
    M = d["samples"]
    QN = q ** n
    J = comb(n, 2)
    pa = d["inA"] / M
    mc2 = d["sum_c2"] / M
    mop = d["sum_op"] / M
    var_a = pa * (1 - pa)
    var_c = d["sum_c2sq"] / M - mc2 ** 2
    var_o = d["sum_opsq"] / M - mop ** 2
    cov_ac = -pa * mc2
    cov_oa = -pa * mop
    cov_oc = d["sum_opc2"] / M - mop * mc2
    Nn = QN * pa
    se_N = QN * math.sqrt(var_a / M)
    dd = Nn - q ** (n - 2)
    C = QN * mc2
    se_C = QN * math.sqrt(var_c / M)
    op = QN * mop
    se_op = QN * math.sqrt(var_o / M)
    # l_i = QN (qJ a_i - c_i) - qJ q^(n-2)
    var_l = QN ** 2 * ((q * J) ** 2 * var_a + var_c - 2 * q * J * cov_ac)
    L = q * J * dd - C
    se_L = math.sqrt(var_l / M)
    cov_ol = QN ** 2 * (q * J * cov_oa - cov_oc)
    R = op / L
    var_R = (var_o * QN ** 2 - 2 * R * cov_ol + R ** 2 * var_l) / (L ** 2) / M
    return dict(pA=pa, se_pA=math.sqrt(var_a / M), N=Nn, se_N=se_N, d=dd, C=C, se_C=se_C, open=op, se_open=se_op,
                L=L, se_L=se_L, R=R, se_R=math.sqrt(max(var_R, 0.0)))


def section_mc(P, mcres):
    P("=" * 100)
    P("AUFGABE 2d: Monte Carlo q=8 (s=7, n=10) und q=9 (s=8, n=11), T-Seeds 1..2, je 10^6 gleichverteilte Woerter")
    P("  (mit Zuruecklegen; C-PRNG splitmix64, Startzustand wseed = 1000+seed; Symbol per Rueckweisung).")
    P("  D(w) fuer w nicht in A: fuer jede Richtung b alle q-1 anderen Symbole geprueft: T_b u in span(x_j, j!=b) ueber Koordinaten")
    P("  bzgl. der Basis (x_1..x_n, e_f) [ehrlicher Abhaengigkeitstest, nicht das Lemma]; zusaetzlich fuer ALLE Stichproben-Aussenpunkte")
    P("  direkter Rangtest der n Vektoren je Linienpunkt (direct_check) -- Abweichungen werden gezaehlt.")
    P("  Lemma: Anzahl A-Punkte auf Linie b == [y_b in X] (X = span(x_1..x_n)); Verletzungen gezaehlt.")
    for q, s, n, seed, d, dt in mcres:
        st = mc_stats(d, q, n, s)
        E = expect(s, n)
        P(f"q={q} seed={seed}: samples={d['samples']} inA={d['inA']} out={d['out']}")
        P(f"   P(w in A) = {st['pA']:.6f} +- {st['se_pA']:.6f}  (exakt 1-pi_n = {float(1 - pi(s, n)):.6f})")
        P(f"   N  = {st['N']:.6g} +- {st['se_N']:.3g}   E[N] = {float(E['EN']):.6g}   ratio {st['N'] / float(E['EN']):.4f}")
        P(f"   d  = {st['d']:.6g} +- {st['se_N']:.3g}   E[d] = {float(E['Ed']):.6g}   d/q^(q-1) = {st['d'] / q ** (q - 1):.4f} (exakt E: {float(E['Ed'] / q ** (q - 1)):.4f})")
        P(f"   C  = {st['C']:.6g} +- {st['se_C']:.3g}   E[C] = {float(E['EC']):.6g}   ratio {st['C'] / float(E['EC']):.4f}")
        P(f"   open = {st['open']:.6g} +- {st['se_open']:.3g}   E[open] = {float(E['Eopen']):.6g}   ratio {st['open'] / float(E['Eopen']):.4f}")
        P(f"   L  = {st['L']:.6g} +- {st['se_L']:.3g}   E[L] = {float(E['EL']):.6g}   ratio {st['L'] / float(E['EL']):.4f}")
        P(f"   open/L = {st['R']:.5f} +- {st['se_R']:.5f} (Delta-Methode)   E[open]/E[L] = {float(E['Eopen'] / E['EL']):.5f}   (open/L)/(q/2) = {st['R'] / (q / 2):.4f}")
        out = d["out"]
        P("   D-Hist beob.: " + ",".join(map(str, d["D_hist"])))
        P("   D-Hist erw.:  " + ",".join(f"{float(out * binom_pmf(n, k, s)):.1f}" for k in range(n + 1)))
        P(f"   max D beobachtet {maxD(d)}, Dmax_struct {d['Dmax_struct']}")
        P(f"   Lemma: geprueft {d['lemma_checked']} (Punkt,Richtung)-Paare, Verletzungen {d['lemma_violations']}; "
          f"Linien mit >=2 A-Punkten {d['lines_outside_with_ge2_Apoints']}; direkter Rangtest: {d['direct_check_points']} Punkte, "
          f"Abweichungen {d['direct_check_mismatch']}")
    P("")


def run_verifiers(path, t, q, N, k):
    res = []
    for cmd in (["./verifiers/ca_verify", path, str(t), str(q)],
                ["python3", "verifiers/verify_independent.py", path, str(t), str(q), "-n", str(N), "-k", str(k)]):
        t0 = time.time()
        r = subprocess.run(cmd, cwd=REPO, capture_output=True, text=True)
        dt = time.time() - t0
        last = [ln for ln in (r.stdout + r.stderr).splitlines() if ln.strip()]
        res.append((" ".join(cmd), r.returncode, dt, last[-1] if last else ""))
    return res


def read_rows(path):
    with open(path) as f:
        return [tuple(map(int, ln.split())) for ln in f if ln.strip()]


def min_face_rows(rows, n):
    """Erste 2-Flaeche (lexikographisch nach (i,j,Rest)) mit minimaler Punktzahl; Rueckgabe (m, Zeilen)."""
    best = None
    for i in range(n):
        for j in range(i + 1, n):
            faces = {}
            for r in rows:
                key = tuple(r[c] for c in range(n) if c not in (i, j))
                faces.setdefault(key, []).append(r)
            for key in sorted(faces):
                m = len(faces[key])
                if best is None or m < best[0]:
                    best = (m, (i, j), key, faces[key])
    return best


def section_verify(P, verify_jobs):
    P("=" * 100)
    P("AUFGABE 3: echte Arrays A_T (seed 1) durch die Repo-Verifizierer (t = q = n-2); Negativkontrolle")
    P("=" * 100)
    for q, path, N, n in verify_jobs:
        t = q
        P(f"q={q}: Datei {rel(path)}  N={N} k={n} t={t} v={q}  SHA-256 {sha256(path)}")
        for cmd, rc, dt, last in run_verifiers(path, t, q, N, n):
            P(f"   $ {rel(cmd)}\n     exit={rc}  letzte Zeile: {rel(last)}")
        rows = read_rows(path)
        m, (i, j), key, frows = min_face_rows(rows, n)
        drop = set(frows)
        neg = [r for r in rows if r not in drop]
        negpath = path.replace(".txt", "_neg.txt")
        with open(negpath, "w") as f:
            for r in neg:
                f.write(" ".join(map(str, r)) + "\n")
        P(f"   Negativkontrolle: minimale 2-Flaeche (freie Spalten {i},{j}, Rest {key}) hat m_F={m}; "
          f"entfernt {len(drop)} Zeile(n) {sorted(drop)} -> {negpath} (N={len(neg)}, SHA-256 {sha256(negpath)})")
        if m > 1:
            P(f"   (Hinweis: keine 2-Flaeche mit m_F=1 vorhanden; daher alle {m} Zeilen der minimalen Flaeche entfernt.)")
        for cmd, rc, dt, last in run_verifiers(negpath, t, q, len(neg), n):
            P(f"   $ {rel(cmd)}\n     exit={rc}  letzte Zeile: {rel(last)}  -> {'abgelehnt (erwartet)' if rc != 0 else 'NICHT ABGELEHNT'}")
    P("")


def section_table(P):
    path = os.path.join(REPO, "results/phase7/CA_4250_5_7_5.txt")
    q, n = 5, 7
    P("=" * 100)
    P("AUFGABE 4: Tabellen-Array results/phase7/CA_4250_5_7_5.txt (CA(4250;5,7,5), t=q=5, n=7)")
    P("=" * 100)
    t0 = time.time()
    d = run_core(["file", q, n, path])
    dt = time.time() - t0
    x = derived(d, q, n)
    P(f"SHA-256 {sha256(path)}; Zeilen gelesen {d['rows_read']}, Duplikate {d['duplicates']}, verschieden N={d['N']}")
    P(f"N={d['N']} B={d['B']} d={d['d']} d/q^(q-1)={fmt(F(d['d'], q ** (q - 1)))} unbedeckte 2-Flaechen={d['uncovered_faces']} "
      f"C={d['C']} Cface={d['Cface']} {'gleich' if x['Cagree'] else 'UNGLEICH'} Ttot={d['Ttot']} open={d['open']} L={d['L']} "
      f"open/L={f6(x['openL'])} (open/L)/(q/2)={f6(x['openL'] / F(q, 2) if x['openL'] is not None else None)} "
      f"K3D-1 {'ok' if x['k3d'] else 'VERLETZT'} volle Linien={d['full_lines']} Linien ausserhalb mit >=2 A-Punkten={d['lines_outside_with_ge2_Apoints']}")
    P("m_F-Histogramm: " + " ".join(f"{k}:{v}" for k, v in enumerate(d["mF_hist"]) if v))
    P("D-Histogramm (Aussenpunkte, k=0..n): " + ",".join(map(str, d["D_hist"])))
    P(f"Schnitte: mean e={fmt(x['e_mean'])} min e={x['e_min']} mean H={fmt(x['H_mean'])} mean(H/e) [e>0: {x['n_epos']}/{n * q}]={f6(x['He_mean'])} "
      f"mean(H/e)/q^3={f6(x['He_mean'] / q ** 3 if x['He_mean'] is not None else None)} Summe h={x['h_sum']} theta={fmt(x['theta'])} "
      f"ni<=(n-1)d {'ok' if x['ni_bound_ok'] else 'VERLETZT'} (max ni/((n-1)d)={fmt(x['ni_worst'])})")
    P("Schnitte einzeln (c,alpha: |S|, e, H, h, ni):")
    P("  " + "; ".join(f"{sl['c']},{sl['a']}: {sl['sz']},{sl['e']},{sl['H']},{sl['h']},{sl['ni']}" for sl in d["slices"]))
    P("")
    return d, x


EXT_SEEDS = {3: 2000, 4: 1000, 5: 200}


def section_ext(P):
    """Erweiterte Stichprobe nur zur Pruefung der exakten Erwartungswerte (Mittel +- Standardfehler)."""
    P("=" * 100)
    P("AUFGABE 2e (Zusatz): mehr Seeds fuer den Erwartungswert-Vergleich (q=3: Seeds 1..2000, q=4: 1..1000, q=5: 1..200).")
    P("  Je Groesse: Mittel +- Standardfehler | exakte Erwartung | z = (Mittel-E)/SE.  H, e: Mittel ueber alle n*q Schnitte je Seed.")
    P("  Ausserdem: Anteil Seeds mit allen Pruefungen bestanden; Verteilung von Dmax_struct.")
    P("=" * 100)
    ok_all = True
    for q, ns in EXT_SEEDS.items():
        s = q - 1
        n = q + 2
        E = expect(s, n)
        EH, Ee = holes(s, n - 1)
        vals = {k: [] for k in ("N", "C", "open", "L", "Ttot", "H", "e")}
        nok = 0
        dm = {}
        t0 = time.time()
        for seed in range(1, ns + 1):
            d = run_core(["enum", s, n], gen_T(s, n, seed))
            x = derived(d, q, n)
            ok = (x["covered"] and x["Cagree"] and x["k3d"] and d["lemma_violations"] == 0 and x["ni_bound_ok"]
                  and d["L"] >= 0 and maxD(d) <= d["Dmax_struct"])
            nok += ok
            dm[d["Dmax_struct"]] = dm.get(d["Dmax_struct"], 0) + 1
            for k in ("N", "C", "open", "L", "Ttot"):
                vals[k].append(d[k])
            vals["H"].append(F(sum(sl["H"] for sl in d["slices"]), len(d["slices"])))
            vals["e"].append(F(sum(sl["e"] for sl in d["slices"]), len(d["slices"])))
        ok_all &= nok == ns
        P(f"q={q} (s={s}, n={n}): {ns} Seeds; alle Pruefungen bestanden in {nok}/{ns} Seeds; "
          f"Dmax_struct-Verteilung {dict(sorted(dm.items()))}")
        for k, ev in (("N", E["EN"]), ("C", E["EC"]), ("open", E["Eopen"]), ("L", E["EL"]), ("Ttot", E["ET"]), ("H", EH), ("e", Ee)):
            xs = [float(v) for v in vals[k]]
            m = sum(xs) / ns
            var = sum((v - m) ** 2 for v in xs) / (ns - 1)
            se = math.sqrt(var / ns)
            P(f"   {k:>5}: {m:14.3f} +- {se:10.3f} | E = {float(ev):14.3f} | Verh. {m / float(ev):.4f} | z = {(m - float(ev)) / se if se else 0:+.2f}")
        mo = sum(float(v) for v in vals["open"]) / ns
        mL = sum(float(v) for v in vals["L"]) / ns
        P(f"   mean(open)/mean(L) = {mo / mL:.5f} vs E[open]/E[L] = {float(E['Eopen'] / E['EL']):.5f}")
    P("")
    return ok_all


def main():
    T0 = time.time()
    compile_core()
    out = []
    P = out.append
    P(CMD)
    P("")
    P(f"Kern: gcc -O2 -std=c99 -o {rel(CORE)} scripts/fernziel/uebergang/rang_tq_core.c  (Quelle SHA-256 {sha256(CORE_SRC)})")
    P("Feld: s prim -> mod s; s=4: GF(4) mit x^2+x+1; s=8: GF(8) mit x^3+x+1. u_a=(1,a) (a<s), u_s=(0,1); T_i u = P_i + a R_i bzw. R_i.")
    P("Wortindex: Spalte 0 hoechstwertig (aufsteigender Index = lexikographisch).")
    P("")
    # Aufgabe 2a
    results = {}
    verify_jobs = []
    for q in (3, 4, 5, 6):
        s = q - 1
        n = q + 2
        results[q] = []
        for seed in (1, 2, 3, 4, 5):
            T = gen_T(s, n, seed)
            args = ["enum", s, n]
            path = None
            if seed == 1 and q in (3, 4, 5):
                path = os.path.join(SCRATCH, f"rang_q{q}_s1.txt")
                args.append(path)
            t0 = time.time()
            d = run_core(args, T)
            dt = time.time() - t0
            x = derived(d, q, n)
            results[q].append((seed, d, x, dt))
            if path:
                verify_jobs.append((q, path, d["N"], n))
    section_enum(P, results)
    ext_ok = section_ext(P)
    # Aufgabe 2d
    mcres = []
    for q in (8, 9):
        s = q - 1
        n = q + 2
        for seed in (1, 2):
            T = gen_T(s, n, seed)
            t0 = time.time()
            d = run_core(["mc", s, n, 10 ** 6, 1000 + seed, 10 ** 6], T)
            mcres.append((q, s, n, seed, d, time.time() - t0))
    section_mc(P, mcres)
    # Aufgabe 3
    section_verify(P, verify_jobs)
    # Aufgabe 4
    section_table(P)
    # Gesamtpruefung
    allok = True
    for q in results:
        for seed, d, x, dt in results[q]:
            ok = maxD(d) <= d["Dmax_struct"]
            ok = ok and x["covered"] and x["Cagree"] and x["k3d"] and d["lemma_violations"] == 0 and x["ni_bound_ok"] and d["L"] >= 0
            allok &= ok
    for q, s, n, seed, d, dt in mcres:
        allok &= d["lemma_violations"] == 0 and d["direct_check_mismatch"] == 0
        allok &= maxD(d) <= d["Dmax_struct"]
    allok &= ext_ok
    P(f"GESAMT (Aufgabe 2, Aufzaehlung+MC): alle Pruefungen (Ueberdeckung, C beidseitig, L>=0, K3D-1, Lemma, ni<=(n-1)d, direkter Rangtest) "
      f"{'BESTANDEN' if allok else 'NICHT ALLE BESTANDEN'}")
    print(f"Laufzeit gesamt: {time.time() - T0:.1f}s", file=sys.stderr)
    sys.stdout.write("\n".join(rel(x) for x in out) + "\n")


if __name__ == "__main__":
    main()
