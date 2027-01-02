"""Auswertung m3_sweep.sh: je Spezies K7.1-Knoten heute, einmal als dlx3-Zählung (mds_q9_t7/output.txt §4b),
einmal in Checker-Zählweise (ofix OF_MODE=today: gleiche Wurzelspalte und Vertreter wie sym.py, Teilbäume nach
der Regel von export.ec_np), gegen Orbital-Fixing an der Wurzel (ofix D = 1, dyn bzw. stable) und das Minimum je Spezies.
Aufruf: sweep_table.py sweep.tsv"""
import sys, re, csv, json
from pathlib import Path
repo = Path(__file__).resolve().parents[3]
name2id = {r['table_name']: r['id'] for r in csv.DictReader(open(repo / 'data/mds_q9/classes.csv')) if r['n'] == '6'}
aut = {c['id']: int(c['aut_traces']) for c in json.load(open(repo / 'data/mds_q9/classes.json')) if c['n'] == 6 and c['k'] == 2}
k71 = {}
for l in open(repo / 'scripts/fernziel/mds_q9_t7/output.txt'):
    m = re.match(r'\[\d+/96, \d+ s\] (\S+): Kandidaten (\d+),.*dlx3 Vertreter \d+, Knoten (\d+)', l)
    if m: k71[name2id[m.group(1)]] = int(m.group(3))
if sys.argv[1] == '--k71':
    for i in sorted(k71): print(i, k71[i])
    sys.exit(0)
of = {}
for l in open(sys.argv[1]):
    sid, sel, rest = l.rstrip('\n').split('\t')
    m = re.search(r'nodes=(\d+) solutions=(\d+) zeroed=(\d+)', rest)
    if m: of[(sid, sel)] = tuple(map(int, m.groups()))
    else:   # ABBRUCH nodes>CAP (dyn über der heutigen Knotenzahl): zählt als CAP + 1, Lösungen/Nullungen unbekannt
        cap = int(re.search(r'ABBRUCH nodes>(\d+)', rest).group(1)); of[(sid, sel)] = (cap + 1, 0, -1)
surv = ['n06k2-%02d' % i for i in (2, 3, 4, 5, 7, 8, 9)]
ids = sorted({s for s, _ in of})
excl = [i for i in ids if i not in surv]
assert len(excl) == 88 and len(ids) == 95, (len(excl), len(ids))
print('(OF_dyn = K71_sym + 1 heißt: abgebrochen bei der heutigen Knotenzahl)')
print('id\t|Aut|\tK71_sym(dlx3)\theute(Records)\tOF_dyn\tOF_stable\tLsg_dyn\tLsg_stable\tNullungen\tbest\tFaktor(heute/best)')
tot = {}
for grp, lst in (('88 Ausschlüsse', excl), ('7 Überlebende', surv)):
    S = {'sym': 0, 'today': 0, 'dyn': 0, 'stable': 0, 'best': 0, 'bestof': 0}
    for i in lst:
        d, st, td = of[(i, 'dyn')], of[(i, 'stable')], of[(i, 'today')]
        b = min(td[0], d[0], st[0]); bo = min(d[0], st[0])
        S['sym'] += k71[i]; S['today'] += td[0]; S['dyn'] += d[0]; S['stable'] += st[0]; S['best'] += b; S['bestof'] += bo
        if grp.startswith('88'): assert d[1] == 0 and st[1] == 0 and td[1] == 0, i
        print(f"{i}\t{aut[i]}\t{k71[i]}\t{td[0]}\t{d[0]}\t{st[0]}\t{d[1]}\t{st[1]}\t{d[2]}\t{b}\t{td[0] / b:.2f}")
    tot[grp] = S
for grp, S in tot.items():
    print(f"SUMME {grp}: K71_sym(dlx3) {S['sym']:,}; heute(Records) {S['today']:,}; OF dyn {S['dyn']:,}; OF stable {S['stable']:,}; "
          f"min(dyn, stable) {S['bestof']:,}; min(heute, dyn, stable) {S['best']:,}; Faktor heute/best {S['today'] / S['best']:.2f}; "
          f"Faktor heute/min(dyn, stable) {S['today'] / S['bestof']:.2f}")
# Faktor nach |Aut|-Klassen (88 Ausschlüsse)
for lo, hi in ((1, 12), (13, 72), (73, 300), (301, 10 ** 6)):
    xs = [i for i in excl if lo <= aut[i] <= hi]
    if xs:
        a = sum(of[(i, 'today')][0] for i in xs); b = sum(min(of[(i, s)][0] for s in ('today', 'dyn', 'stable')) for i in xs)
        print(f"|Aut| {lo}-{hi}: {len(xs)} Spezies, heute(Records) {a:,} -> best {b:,} (Faktor {a / b:.2f})")
