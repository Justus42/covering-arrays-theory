"""Negativkontrollen für verify.py: drei verfälschte Zertifikate (Spezies 95) müssen abgelehnt werden.
(a) ein Gewicht verdoppelt, (b) ein Eintrag gestrichen, (c) ein Wort durch ein Wort aus X ersetzt (kein Kandidat)."""
import gzip, json, os, shutil, tempfile
from fractions import Fraction
import verify
i = 95
cert = json.load(gzip.open(f"certs/{i}.json.gz", "rt"))
X = json.load(open(os.path.join(verify.SRC, "species4.json")))[i][1]
def bad(name, c):
    d = tempfile.mkdtemp()
    json.dump(c, gzip.open(f"{d}/{i}.json.gz", "wt"))
    try:
        verify.check(i, d); print(f"{name}: NICHT abgelehnt (Fehler)")
    except (AssertionError, SystemExit) as e:
        print(f"{name}: abgelehnt ({type(e).__name__}: {str(e)[:40]})")
    shutil.rmtree(d)
c = json.loads(json.dumps(cert)); c["x"][0][1] *= 2; bad("(a) Gewicht verdoppelt", c)
c = json.loads(json.dumps(cert)); del c["x"][17]; bad("(b) Eintrag gestrichen", c)
c = json.loads(json.dumps(cert)); c["x"][5][0] = X[0]; bad("(c) Wort aus X statt Kandidat", c)
print("Positiv:", verify.check(i))
