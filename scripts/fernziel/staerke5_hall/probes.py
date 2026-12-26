r"""Proben mit dd (Lemma DD) auf Teilmengen der sichtbaren Klassen einer normierten Hall-Spreizmenge.
Aufrufe:
  probes.py FILE set i1,i2,...  LIM         -> dd auf der Teilmenge (Indizes = Zeilen der Datei, ab 0)
  probes.py FILE kern i1,i2,... LIM         -> Teilmenge und alle Teilmengen ohne je eine geerbte Klasse
  probes.py FILE dk d:k,d:k,... LIM REPS SEED -> zufaellige Teilmengen aus d abgeleiteten und k geerbten Klassen
  probes.py FILE typ d|h LIM                -> alle sichtbaren Klassen eines Typs
Ausgabe je Lauf: Teilmenge, Zeile 'sols=.. nodes=.. status=..' (mit TIME=1 zusaetzlich die Zeit)."""
import sys, subprocess, random, time, os
HERE = os.path.dirname(os.path.abspath(__file__))
f = sys.argv[1]; L = open(f).read().split('\n'); hdr = L[0]; rows = [l for l in L[1:] if l.strip()]
types = [r.split()[1] for r in rows]
D = [i for i, t in enumerate(types) if t == 'd']; H = [i for i, t in enumerate(types) if t == 'h']
def run(sub, lim):
    inp = hdr + '\n' + '\n'.join(rows) + '\n%d %s\n' % (len(sub), ' '.join(map(str, sub)))
    t = time.time(); o = subprocess.run([os.path.join(HERE, 'dd'), '1', str(lim)], input=inp,
                                        capture_output=True, text=True).stdout
    st = [l for l in o.split('\n') if l.startswith('sols')][0]
    return (st, round(time.time() - t, 1)) if os.environ.get('TIME') else (st,)
mode = sys.argv[2]
if mode == 'set':
    sub = list(map(int, sys.argv[3].split(','))); print('set', sub, *run(sub, int(sys.argv[4])), flush=True)
elif mode == 'kern':
    sub = list(map(int, sys.argv[3].split(','))); lim = int(sys.argv[4])
    print('kern', sub, ''.join(types[x] for x in sub), *run(sub, lim), flush=True)
    for e in sub:
        if types[e] != 'h': continue
        print('ohne', e, *run([x for x in sub if x != e], lim), flush=True)
elif mode == 'dk':
    lim = int(sys.argv[4]); reps = int(sys.argv[5]); random.seed(int(sys.argv[6]))
    for d, k in [tuple(map(int, x.split(':'))) for x in sys.argv[3].split(',')]:
        for _ in range(reps):
            sub = random.sample(H, k) + random.sample(D, d); random.shuffle(sub)
            print('d=%d k=%d' % (d, k), sub, *run(sub, lim), flush=True)
elif mode == 'typ':
    sub = D if sys.argv[3] == 'd' else H
    print('typ', sys.argv[3], len(sub), *run(sub, int(sys.argv[4])), flush=True)
