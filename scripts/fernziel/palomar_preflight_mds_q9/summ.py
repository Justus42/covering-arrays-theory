import json, sys
r = json.load(open(sys.argv[1]))
print("status", r.get("status"), "stage", r.get("stage"), "checked_at", r.get("checked_at"))
rows = []
for e in r.get("resource_usage", []):
    ph = e.get("phase", "?")
    if ph.endswith(":cgroup"):
        if rows and rows[-1][0] == ph[:-7]:
            rows[-1][5] = e.get("memory_peak_bytes", 0) / 2**30
            rows[-1][6] = e.get("memory_events")
            rows[-1][7] = e.get("supervisor_timeout")
        continue
    rows.append([ph, e.get("elapsed_seconds", 0), e.get("user_cpu_seconds", 0), e.get("system_cpu_seconds", 0),
                 e.get("max_rss_kib", 0) / 2**20, None, None, None, e.get("returncode")])
agg = {}
for ph, el, u, s, rss, cg, ev, to, rc in rows:
    a = agg.setdefault(ph, [0, 0.0, 0.0, 0.0, 0.0, 0.0, set()])
    a[0] += 1; a[1] += el; a[2] += u; a[3] += s; a[4] = max(a[4], rss); a[5] = max(a[5], cg or 0); a[6].add(rc)
print(f"{'phase':32} {'n':>3} {'wall_s':>9} {'user_s':>9} {'sys_s':>8} {'rss_GiB':>8} {'cg_GiB':>7} rc")
tot = 0
for ph, a in agg.items():
    tot += a[1]
    if a[1] < 1 and a[4] < 0.5: continue
    print(f"{ph:32} {a[0]:3} {a[1]:9.1f} {a[2]:9.1f} {a[3]:8.1f} {a[4]:8.2f} {a[5]:7.2f} {sorted(a[6])}")
print("sum of phase wall seconds:", round(tot, 1))
for k in r.get("kernel_attempts", []):
    print("kernel", k["name"], k["status"], k["reason"], "budget", k.get("budget_seconds"), "|", (k.get("detail") or "")[:300].replace("\n", " "))
print("warnings", r.get("warnings")); print("errors", r.get("errors"))
