"""timed.py CMD... : Wandzeit, user/sys-CPU und maxrss der Kindprozesse (wie palomar_preflight_mds_q9/timed.py, 3 Stellen)."""
import resource, subprocess, sys, time
t = time.time()
r = subprocess.run(sys.argv[1:])
w = time.time() - t
u = resource.getrusage(resource.RUSAGE_CHILDREN)
print(f"TIMED exit={r.returncode} wall_s={w:.3f} user_s={u.ru_utime:.3f} sys_s={u.ru_stime:.3f} maxrss_MiB={u.ru_maxrss/1024:.0f}", flush=True)
sys.exit(r.returncode)
