"""Gegenprobe Symmetriereduktion: für die Spezies, die auch ohne Symmetrie vollständig gerechnet wurden
(work_q9_m4/L3), markierte Zahl und Klassenmenge (Traces-Hash) mit L3s vergleichen."""
import json, os, glob
ok = True; n = 0
for f in sorted(glob.glob("work_q9_m4/L3/*.json")):
    g = f.replace("/L3/", "/L3s/")
    if not os.path.exists(g): continue
    A, B = json.load(open(f)), json.load(open(g)); n += 1
    same = A["labelled"] == B["labelled"] and {h for h, _ in A["classes"]} == {h for h, _ in B["classes"]}
    ok &= same
    print(f"{A['name']}: ohne Symmetrie L={A['labelled']} Klassen {len(A['classes'])} ({A['info']['dlx']}); "
          f"mit: L={B['labelled']} Klassen {len(B['classes'])} ({B['info']['dlx']}); gleich {same}")
print(f"Symmetrie-Gegenprobe: {n} Spezies,", "BESTANDEN" if ok else "NICHT BESTANDEN")
