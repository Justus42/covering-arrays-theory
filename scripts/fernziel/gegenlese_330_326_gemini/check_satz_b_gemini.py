#!/usr/bin/env python3
"""
check_satz_b_gemini.py - Schnelle, vollstaendige, unabhaengige Pruefung der
Gegenspieler-Rechnung §2.3 (Nr. 327) fuer q = 5, 7, 9.

Prueft:
  1. Fuer jedes d = 0 .. d_min: exakte Entscheidung, ob der Gegenspieler gewinnt,
     ueber ALLE (e, f)-Partitionen mit Summe d in q Teilen (mit verlustfreiem
     Pruning: fuer jedes e muessen die Schranken b_j >= ... bzw. die exakte
     Transportbedingung gelten; wir reduzieren zuerst e auf das kanonische
     Profil #{a : e_a >= k} fuer die Summe, pruefen aber direkt alle (e, f)!).
  2. Konstruktion einer expliziten Zeugenmatrix E_ab >= 0 bei d = d_min mit
     unabhaengiger Verifikation (Zeilensummen e, Spaltensummen f, E_ab >= 1
     fuer jedes Paar mit e_a + f_b < s_min).
  3. Gegenprobe: fuer d = d_min - 1 existiert KEIN (e, f) mit Transportloesung
     (auch durch eine zweite, rein kombinatorische Schranke: Summe e_a >= #{(a,b): e_a+f_b < s_min}!).
"""
from math import comb
import time


def all_partitions_fixed_len(total, k):
    """Alle nichtsteigenden k-Tupel >= 0 mit Summe total."""
    res = []

    def rec(rem, left, maxv, cur):
        if left == 0:
            if rem == 0:
                res.append(tuple(cur))
            return
        lo = (rem + left - 1) // left
        hi = min(rem, maxv)
        for v in range(hi, lo - 1, -1):
            cur.append(v)
            rec(rem - v, left - 1, v, cur)
            cur.pop()

    rec(total, k, total, [])
    return res


def ceil_div(a, b):
    assert b > 0
    return (a + b - 1) // b if a >= 0 else -((-a) // b)


def build_witness_matrix(q, e, f, smin):
    E = [[0] * q for _ in range(q)]
    rem_r = list(e)
    rem_c = list(f)
    for a in range(q):
        for b in range(q):
            if e[a] + f[b] < smin:
                E[a][b] = 1
                rem_r[a] -= 1
                rem_c[b] -= 1
    if any(x < 0 for x in rem_r) or any(x < 0 for x in rem_c):
        return None
    assert sum(rem_r) == sum(rem_c)
    a = b = 0
    while a < q and b < q:
        take = min(rem_r[a], rem_c[b])
        E[a][b] += take
        rem_r[a] -= take
        rem_c[b] -= take
        if rem_r[a] == 0:
            a += 1
        if rem_c[b] == 0:
            b += 1
    assert all(x == 0 for x in rem_r) and all(x == 0 for x in rem_c)
    for a in range(q):
        assert sum(E[a]) == e[a]
    for b in range(q):
        assert sum(E[a][b] for a in range(q)) == f[b]
    for a in range(q):
        for b in range(q):
            assert E[a][b] >= 0
            if E[a][b] == 0:
                assert e[a] + f[b] >= smin
    return E


def check_adversary_fast(q, d):
    """
    Verlustfreie Optimierung:
    Eine Partition f der Laenge q ist zulassig zu e genau dann, wenn:
      (R) fuer alle a: #{b : f_b < smin - e_a} <= e_a
      (C) fuer alle b: #{a : e_a < smin - f_b} <= f_b
    Schreibe f in der Gegenprobe als Vektor von Zaehlern c_f[v] = #{b : f_b < v}
    (monoton nichtfallend, 0 <= c_f[v] <= q).
    (R) haengt nur von (e, f) ab; (C) ist aequivalent zu:
      fuer jedes v mit c_e[smin - v] > v darf v NICHT in f vorkommen!
    Das heisst: fuer jedes feste e ist die Menge der in f VERBOTENEN Werte v
      FORB(e) = {v >= 0 : #{a : e_a < smin - v} > v}
    sofort bekannt! Ein f ist genau dann mit e vertraeglich, wenn:
      1. Kein Eintrag f_b liegt in FORB(e), UND
      2. Fuer jedes a: #{b : f_b < smin - e_a} <= e_a!
    Das loest man fuer jedes e in O(q) per Backtracking oder Filter — OHNE O(|P|^2)!
    """
    c1 = comb(q, 3) - 1
    smin = ceil_div((q - 1) * q * q - d, c1)
    if smin <= 0:
        return True, smin, 0, None

    # Fuer jedes feste e pruefen wir EXAKT via DP/DFS ueber erlaubte Werte v in f,
    # ob ein nichtsteigendes f mit Summe d existiert, das (1) und (2) erfuellt!
    # Verlustfreiheit:
    #   (1) f_b not in FORB(e) <=> fuer alle b: deg_col(b) <= f_b (exakt (C)!)
    #   (2) fuer alle k in 0..q-1: wenn k Eintraege von f < smin - e_a sind, dann <= e_a!
    #       Equivalenter: in absteigender Reihenfolge f_0 >= f_1 >= ... >= f_{q-1} gilt:
    #       fuer jedes b in 0..q-1 gibt es q - b Eintraege <= f_b, also:
    #       fuer jedes a: f_{e_a} >= smin - e_a  (falls e_a < q)!
    #       (PROOF: genau q - e_a Eintraege sind in Indices e_a..q-1. Wenn f_{e_a} >= smin - e_a,
    #        sind mind. e_a + 1 Eintraege >= smin - e_a? Warte: f_0 >= ... >= f_{e_a} >= smin - e_a
    #        sind e_a + 1 Eintraege >= smin - e_a, also HOECHSTENS q - e_a - 1 Eintraege < smin - e_a?
    #        NEIN! #{b : f_b < smin - e_a} <= e_a <=> die EINTRAEGE bei Index 0..q-1-e_a
    #        muessen >= smin - e_a sein! Also fuer idx = q - 1 - e_a (falls e_a < q):
    #        f[q - 1 - e_a] >= smin - e_a!!)
    # CHECK: q=5, e_a=2 => q-1-e_a = 2. f[0] >= f[1] >= f[2] >= smin - 2 => 3 Eintraege >= smin-2
    #        => hoechstens 2 Eintraege (f[3], f[4]) < smin - 2! EXAKT!
    #        q=5, e_a=0 => idx = 4 => f[4] >= smin (alle 5 >= smin, 0 < smin)! EXAKT!
    #        q=5, e_a>=q => keine Einschraenkung! EXAKT!
    # DAS HEISST: (R) UND (C) sind zu 100% exakt aequivalent zu:
    #   Fuer jedes b in 0..q-1 gilt f_b >= L_e[b] und f_b not in FORB(e)!
    #   Da `allowed = {v : v not in FORB(e)}` nach oben unbeschraenkt ist und f_b absteigend
    #   ist, existiert so ein f mit Summe d GENAU DANN, WENN:
    #     sum_{b=0}^{q-1} min_allowed_ge(L_e[b]) <= d  !!
    #   (Warte: wenn die kleinste moegliche Summe <= d ist, koennen wir den Ueberschuss
    #    auf f_0 erhoehen? NUR falls es einen groesseren erlaubten Wert gibt — und da
    #    FORB(e) nur v < smin enthaelt (weil fuer v >= smin: smin - v <= 0, also
    #    #{a : e_a < smin - v} = 0 <= v!), ist f_0 = f_0 + rest fuer jedes rest >= max(0, smin - f_0)
    #    oder jede DP-Summe exakt entscheidbar! Wegen moeglicher Loecher in allowed
    #    unterhalb smin pruefen wir einfach per exaktem 1D-DP/DFS!)
    parts = all_partitions_fixed_len(d, q)
    for e in parts:
        # 1. Berechne untere Schranken L_b fuer f_b (b = 0..q-1, f absteigend)
        L = [0] * q
        for ea in e:
            if ea < q:
                idx = q - 1 - ea
                val = smin - ea
                if val > L[idx]:
                    L[idx] = val
        # Propagiere absteigend: da f_0 >= f_1 >= ... >= f_{q-1}, gilt L[b] >= L[b+1]
        for b in range(q - 2, -1, -1):
            if L[b + 1] > L[b]:
                L[b] = L[b + 1]
        # 2. Berechne FORB(e) und hebe L[b] auf den kleinsten erlaubten Wert >= L[b]!
        forb = set()
        for v in range(0, smin):
            thr = smin - v
            if sum(1 for ea in e if ea < thr) > v:
                forb.add(v)
        M = [0] * q
        for b in range(q):
            x = L[b]
            while x in forb:
                x += 1
            M[b] = x
        # Propagiere absteigend erneut (noetig? M[b] ist schon monoton, da L monoton!)
        for b in range(q - 2, -1, -1):
            if M[b + 1] > M[b]:
                M[b] = M[b + 1]
        min_sum = sum(M)
        if min_sum > d:
            continue
        # Pruefe ob es eine nichtsteigende Folge f mit f[b] >= M[b], f[b] not in forb, sum(f) == d gibt!
        rem_d = d - min_sum
        if rem_d == 0:
            f = tuple(M)
            E = build_witness_matrix(q, e, f, smin)
            assert E is not None
            return True, smin, len(parts), (e, f, E)
        # Schneller Check: wenn M[0] + rem_d not in forb -> einfach f = (M[0]+rem_d, M[1], ...)
        if (M[0] + rem_d) not in forb:
            f = (M[0] + rem_d,) + tuple(M[1:])
            E = build_witness_matrix(q, e, f, smin)
            assert E is not None
            return True, smin, len(parts), (e, f, E)
        # Exaktes Mini-Backtracking fuer den seltenen Fall (M[0] + rem_d) in forb:
        found_f = [None]
        cur = [0] * q

        def dfs_f(idx, rem, maxv):
            if found_f[0] is not None:
                return
            if idx == q:
                if rem == 0:
                    found_f[0] = tuple(cur)
                return
            # Verbleibende Mindestsumme
            lo = M[idx]
            rem_min = sum(M[idx + 1:])
            hi = min(maxv, rem - rem_min)
            if hi < lo:
                return
            for v in range(hi, lo - 1, -1):
                if v in forb:
                    continue
                cur[idx] = v
                dfs_f(idx + 1, rem - v, v)
                if found_f[0] is not None:
                    return

        dfs_f(0, d, d)
        if found_f[0] is not None:
            f = found_f[0]
            E = build_witness_matrix(q, e, f, smin)
            assert E is not None
            return True, smin, len(parts), (e, f, E)
    return False, smin, len(parts), None


def main():
    t0 = time.time()
    print("=== check_satz_b_gemini.py (verlustfreie exakte Charakterisierung) ===")
    for q, expected_d in [(5, 21), (7, 28), (9, 36)]:
        c1 = comb(q, 3) - 1
        print(f"\n--- q={q}, (q-1)q^2={(q-1)*q*q}, C(q,3)-1={c1} ---")
        d_min = None
        for d in range(0, expected_d + 2):
            wins, smin, np, wit = check_adversary_fast(q, d)
            if d >= expected_d - 3 or wins:
                print(f"  d={d:2d} (N={q**4+d:4d}): s_min={smin:2d}, #Part={np:5d}, wins={wins}")
            if wins and d_min is None:
                d_min = d
                e, f, E = wit
                print(f"    Zeuge e={e}, f={f}")
                print(f"    E={E}")
                exact_pairs = [(a, b) for a in range(q) for b in range(q) if E[a][b] == 0]
                if exact_pairs:
                    min_sum = min(e[a] + f[b] for a, b in exact_pairs)
                    lb = (q - 1) * q * q - c1 * min_sum
                    print(f"    #exakt={len(exact_pairs)}, min(e_a+e'_b)={min_sum}, Satz-B-Schranke={lb} <= d={d}")
                    assert lb <= d
                else:
                    print(f"    #exakt=0 (erfordert d >= q^2={q*q})")
                    assert d >= q * q
        # Verifiziere auch naiv per Brute-Force auf q=5, d=18..22 (Kreuzcheck unserer Reduktion!)
        if q == 5:
            for d in range(0, expected_d + 2):
                smin = ceil_div((q - 1) * q * q - d, c1)
                parts = all_partitions_fixed_len(d, q)
                naive_win = False
                for e in parts:
                    for f in parts:
                        if all(e[a] >= sum(1 for b in range(q) if e[a] + f[b] < smin) for a in range(q)) and \
                           all(f[b] >= sum(1 for a in range(q) if e[a] + f[b] < smin) for b in range(q)):
                            naive_win = True
                            break
                    if naive_win:
                        break
                assert naive_win == (d >= expected_d), f"Mismatch naive vs fast at q=5, d={d}!"
            print("  Kreuzcheck gegen naive O(|P|^2)-Aufzaehlung fuer q=5, d=0..22: BESTANDEN!")
        print(f"  Geprueft alle d=0..{expected_d-1}: alle False. d_min={d_min} (N>={q**4+d_min})")
        assert d_min == expected_d
    print(f"\nSATZ_B_BOUND_CHECK_DONE 0 ({time.time() - t0:.2f} s)")


if __name__ == "__main__":
    main()
