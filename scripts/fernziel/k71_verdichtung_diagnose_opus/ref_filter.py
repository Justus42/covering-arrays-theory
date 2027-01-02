"""Referenz ohne Zeiten: behält aus output.txt von run_all.sh nur die zeitunabhängigen Angaben
(Annahme durch die Kernel, Knoten- und Lösungszahlen, Nullungen, Zeugenprüfung, Record-Prüfsummen, Hashes).
Aufruf: ref_filter.py output.txt > referenz.txt"""
import re, sys
skip_sec = False
for line in open(sys.argv[1]):
    l = line.rstrip("\n")
    if l.startswith("== Messung 4"): print(l); skip_sec = True; continue
    if skip_sec:
        if l.startswith("== (3)"): print(re.sub(r"Faktor [\d.]+", "Faktor …", l))
        continue
    if l.startswith("CPU:") or "type checking" in l or "elaboration" in l or l.startswith("Build completed"): continue
    if "TIMED" in l:
        l = re.sub(r" wall_s=\S+ user_s=\S+ sys_s=\S+ maxrss_MiB=\S+", "", l)
    l = re.sub(r" time=[\d.]+s", "", l)
    l = re.sub(r", \d+ s$", "", l)
    if "lean-kernel:" in l: l = re.sub(r"lean-kernel: .*", "lean-kernel: …", l)
    if re.search(r"(Kernel \(Profiler|^n06k2-\d+: N=\d+ candidates)", l):
        l = re.sub(r"[\d.]+s$", "…", l)
    print(l)
