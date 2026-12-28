"""Gezielte Suche (anneal.c) nach K mit grossem, nicht kollinearem Kern und
unabhaengige Nachpruefung jedes Bestwerts in Python: Z projektiv (zset_proj)
gegen Graphchart (zset_graph), b(Z), |Z|, M0, Bogen-Eigenschaft und
R(Z) = min_l max_{z nicht auf l} rho(z) (Hypothese von Satz B: R(Z) <= p/4).
Heuristische Suche; Seeds fest. Aufruf: python3 pruefe_kandidaten.py <anneal> [steps] [runs]"""
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor
import kern


def main():
    exe = sys.argv[1]
    steps = sys.argv[2] if len(sys.argv) > 2 else "300000"
    runs = sys.argv[3] if len(sys.argv) > 3 else "6"
    jobs = [(p, s) for p in (11, 13, 17, 19) for s in (1, 2, 3, 4)]

    def run(job):
        p, s = job
        return subprocess.run([exe, str(p), str(s), steps, runs], capture_output=True,
                              text=True, check=True).stdout.strip()

    with ThreadPoolExecutor(max_workers=4) as ex:
        outs = list(ex.map(run, jobs))
    for (p, s), line in zip(jobs, outs):
        f = [int(x) for x in line.split("f=")[1].split(",")]
        b_c = int(line.split(" b=")[1].split()[0])
        Ls = kern.lines(p)
        K = kern.graph_K(f, p)
        Z = sorted(kern.zset_proj(K, p))
        assert Z == sorted(kern.zset_graph(f, p))
        b = kern.b_value(Z, p, Ls)
        assert b == b_c, (line, b)
        M0, _ = kern.max_line(K, p, Ls)
        occ = kern.line_occ(Z, p, Ls)
        R, _, _ = kern.rho_profile(Z, p, Ls)
        print(f"p={p} seed={s}: b={b} |Z|={len(Z)} M0={M0} Bogen={max(occ.values()) <= 2} "
              f"R={R} (p/4={p / 4}) f={f}")


if __name__ == "__main__":
    main()
