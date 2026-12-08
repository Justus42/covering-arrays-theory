#!/usr/bin/env python3
"""KATALOG-BILLIG: Klassenzeilen (kanon_kat classify) -> CSV und Markdown-Tabellen.

Aufruf: summarize.py csv q klassen.txt > katalog_q.csv
        summarize.py md klassen_q4.txt klassen_q5.txt SCHWELLE_Q5   (z. B. 5/4)
"""
import sys
from fractions import Fraction as Fr
from collections import defaultdict, Counter

COLS = ['q', 'k', 'rho', 'rho_dez', 'Z', 'T', 'bahnlaenge', 'treffer_aufzaehlung',
        'n_singleton', 'n_zweier', 'n_pin', 'n_schwer', 'anteil_zweier', 'anteil_pin', 'anteil_schwer',
        'pins_mit_wand', 'muster', 'muster_reg', 'geradenlaengen', 'profil', 'vertreter']


def parse(line):
    d = {}
    for tok in line.split()[1:]:
        if '=' in tok:
            k, v = tok.split('=', 1)
            d[k] = v
    return d


def load(path):
    rows = [parse(l) for l in open(path) if l.startswith('K ')]
    for r in rows:
        r['k'] = int(r['k'])
        r['rhoF'] = Fr(r['rho'])
        for key in ('Z', 'T', 'sing', 'zw', 'pin', 'heavy', 'pinwand', 'muster', 'muster_reg', 'bahn', 'treffer'):
            r[key] = int(r[key])
        r['exsL'] = [int(x) for x in r['exs'].split('/')]
    rows.sort(key=lambda r: (r['rhoF'], r['k'], r['profil'], r['vertreter']))
    return rows


def frac(a, b):
    f = Fr(a, b)
    return f"{f.numerator}/{f.denominator}"


def csv_out(q, rows):
    print(','.join(COLS))
    for r in rows:
        k3 = 3 * r['k']
        vals = [q, r['k'], r['rho'], f"{float(r['rhoF']):.6f}", r['Z'], r['T'], r['bahn'], r['treffer'],
                r['sing'], r['zw'], r['pin'], r['heavy'],
                frac(r['exsL'][0], k3), frac(r['exsL'][1], k3), frac(r['exsL'][2], k3),
                r['pinwand'], r['muster'], r['muster_reg'], r['lines'], '"' + r['profil'] + '"', r['vertreter']]
        print(','.join(str(v) for v in vals))


def typfam(r):
    parts = []
    if r['zw']:
        parts.append('Z')
    if r['pin']:
        parts.append('P')
    if r['heavy']:
        parts.append('S')
    return '+'.join(parts) or '-'


def md(rows4, rows5, thr5):
    thr5 = Fr(thr5)
    out = []
    for q, rows in ((4, rows4), (5, rows5)):
        out.append(f"### `q = {q}`: Histogramm von `ρ`\n")
        out.append("| `ρ` | dezimal | Klassen | `k` | markierte Mengen (Summe der Bahnlängen) | davon ohne Zweier/Pin |")
        out.append("|---|---:|---:|---|---:|---:|")
        byr = defaultdict(list)
        for r in rows:
            byr[r['rhoF']].append(r)
        for v in sorted(byr):
            L = byr[v]
            ks = sorted({r['k'] for r in L})
            out.append(f"| `{v}` | {float(v):.4f} | {len(L)} | {', '.join(map(str, ks))} | {sum(r['bahn'] for r in L)} | {sum(1 for r in L if r['zw'] == 0 and r['pin'] == 0)} |")
        out.append(f"| Summe | | {len(rows)} | | {sum(r['bahn'] for r in rows)} | {sum(1 for r in rows if r['zw'] == 0 and r['pin'] == 0)} |\n")

        out.append(f"### `q = {q}`: Typ-Familien (welche Flächentypen außer Singletons vorkommen)\n")
        out.append("| Typen | Klassen | `k` | kleinstes `ρ` | größtes `ρ` | mit Pin-Wand | mit Muster | mit Muster_reg |")
        out.append("|---|---:|---|---|---|---:|---:|---:|")
        byf = defaultdict(list)
        for r in rows:
            byf[typfam(r)].append(r)
        for f in sorted(byf, key=lambda f: (-len(byf[f]), f)):
            L = byf[f]
            out.append(f"| {f} | {len(L)} | {', '.join(map(str, sorted({r['k'] for r in L})))} | `{min(r['rhoF'] for r in L)}` | `{max(r['rhoF'] for r in L)}` | {sum(1 for r in L if r['pinwand'])} | {sum(r['muster'] for r in L)} | {sum(r['muster_reg'] for r in L)} |")
        out.append("")

        out.append(f"### `q = {q}`: Profil-Familien\n")
        out.append("Profil: je Ebenenklasse die Nicht-Singleton-Ebenen als `m/a/b` (`a ≥ b`), Klassen sortiert.\n")
        out.append("| Profil | Klassen | `k` | `ρ` (Werte) |")
        out.append("|---|---:|---|---|")
        byp = defaultdict(list)
        for r in rows:
            byp[r['profil']].append(r)
        for p in sorted(byp, key=lambda p: (min(r['rhoF'] for r in byp[p]), p)):
            L = byp[p]
            vals = sorted({r['rhoF'] for r in L})
            out.append(f"| `{p}` | {len(L)} | {', '.join(map(str, sorted({r['k'] for r in L})))} | {', '.join(f'`{v}`' for v in vals)} |")
        out.append("")

        out.append(f"### `q = {q}`: Kernfrage, Klassen ohne Zweierflächen und ohne Pins\n")
        core = [r for r in rows if r['zw'] == 0 and r['pin'] == 0]
        if not core:
            out.append("Keine.\n")
        else:
            out.append(f"{len(core)} Klassen, kleinstes `ρ` = `{min(r['rhoF'] for r in core)}`.\n")
            out.append("| `k` | `ρ` | `Z` | `T` | schwer | Profil | Geraden | Vertreter |")
            out.append("|---:|---|---:|---:|---:|---|---|---|")
            for r in core:
                out.append(f"| {r['k']} | `{r['rho']}` | {r['Z']} | {r['T']} | {r['heavy']} | `{r['profil']}` | `{r['lines']}` | `{r['vertreter']}` |")
            out.append("")

    out.append(f"### Vergleich `q = 4` mit `q = 5` (beide bei `ρ < {thr5}`)\n")
    r4 = [r for r in rows4 if r['rhoF'] < thr5]
    c4, c5 = Counter(typfam(r) for r in r4), Counter(typfam(r) for r in rows5)
    out.append("| Typen | Klassen `q = 4` | Klassen `q = 5` |")
    out.append("|---|---:|---:|")
    for f in sorted(set(c4) | set(c5)):
        out.append(f"| {f} | {c4.get(f, 0)} | {c5.get(f, 0)} |")
    p4, p5 = Counter(r['profil'] for r in r4), Counter(r['profil'] for r in rows5)
    out.append("")
    out.append(f"Profile (ohne Singletons): `q = 4` {len(p4)}, `q = 5` {len(p5)}, gemeinsam {len(set(p4) & set(p5))}.")
    out.append("")
    out.append("| Profil | `q = 4` | `q = 5` |")
    out.append("|---|---:|---:|")
    for p in sorted(set(p4) | set(p5)):
        out.append(f"| `{p}` | {p4.get(p, 0)} | {p5.get(p, 0)} |")
    print('\n'.join(out))


if __name__ == '__main__':
    if sys.argv[1] == 'csv':
        csv_out(int(sys.argv[2]), load(sys.argv[3]))
    else:
        md(load(sys.argv[2]), load(sys.argv[3]), sys.argv[4])
