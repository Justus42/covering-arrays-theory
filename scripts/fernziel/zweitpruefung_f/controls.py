#!/usr/bin/env python3
"""Controls: (1) known witnesses forced as unit clauses into the own CNFs must be SAT;
(2) a perturbed witness must be rejected by the own checkers.
Usage: controls.py SCRATCHDIR KISSAT"""
import sys, subprocess, re
from itertools import product
sys.path.insert(0, '.')
import f3_check, f4a_check
D, K = sys.argv[1], sys.argv[2]

def with_units(cnf, units, out):
    txt = open(cnf).read().splitlines()
    hdr = [i for i, l in enumerate(txt) if l.startswith('p cnf')][0]
    nv, nc = map(int, txt[hdr].split()[2:])
    txt[hdr] = 'p cnf %d %d' % (nv, nc + len(units))
    open(out, 'w').write('\n'.join(txt + ['%d 0' % u for u in units]) + '\n')
    r = subprocess.run([K, '-q', out], capture_output=True, text=True)
    return r.returncode

doc = open('../../../docs/fernziel/R3_TQ_F3_KERN_CHATGPT.md').read()
blocks = re.findall(r'\*\*q=(\d), Minimalzeuge:\*\*\n\n```text\n(.*?)```', doc, re.S)
for q, txt in blocks:
    q = int(q); lines = f3_check.from_wordlists(txt)
    print('F3 ChatGPT witness q=%d check' % q, f3_check.check(q, lines))
    mp = {(int(b), tuple(map(int, f))): int(v) for v, b, f in (l.split() for l in open('%s/f3_q%d_cap%d.cnf.map' % (D, q, 6 if q == 3 else 24)))}
    chosen = set(lines)
    units = [mp[L] if L in chosen else -mp[L] for L in mp]
    rc = with_units('%s/f3_q%d_cap%d.cnf' % (D, q, 6 if q == 3 else 24), units, '%s/ctl_f3_q%d.cnf' % (D, q))
    print('  forced into own CNF (cap=H\'): kissat exit', rc, '(10=SAT expected)')
    bad = sorted(chosen)[1:]
    print('  negative: one line removed ->', f3_check.check(q, bad)[:2], '(Q1 False expected)')

P = f4a_check.P
for name in ('W1', 'W2'):
    S = set(tuple(map(int, w)) for w in open('data/f4a_%s_chatgpt.txt' % name).read().split())
    units = [k if p in S else -k for k, p in enumerate(P, 1)]
    rc = with_units('%s/f4a_N33_nosym.cnf' % D, units, '%s/ctl_f4a_%s.cnf' % (D, name))
    print('F4-A %s forced into own N=33 CNF (no symmetry unit): kissat exit' % name, rc, '(10 expected)')
    extra = next(p for p in P if p not in S)
    r = f4a_check.analyse(S | {extra})
    print('  negative: add point', extra, '-> in_class', r['in_class'], 'line_viol', r['line_viol'], 'cell_viol', r['cell_viol'])
    r = f4a_check.analyse(S - {sorted(S)[0]})
    print('  negative: drop point -> in_class', r['in_class'], 'holes', r['holes'])
# three-point face in a full set: put the 3-point face of the Fable negative control into W1
