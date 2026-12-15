"""Build the control arrays: +3 random new rows (seed 575, exercises R > 0) and -1 row (negative)."""
import random, sys, os
src, outdir = sys.argv[1], sys.argv[2]
L = open(src).read().splitlines()
A = set(L); rnd = random.Random(575); extra = []
while len(extra) < 3:
    x = ' '.join(str(rnd.randrange(5)) for _ in range(7))
    if x not in A and x not in extra:
        extra.append(x)
os.makedirs(outdir, exist_ok=True)
open(os.path.join(outdir, 'CA_4253_plus3.txt'), 'w').write('\n'.join(L + extra) + '\n')
open(os.path.join(outdir, 'CA_4249_minus1.txt'), 'w').write('\n'.join(L[:-1]) + '\n')
print('extra rows:', extra)
