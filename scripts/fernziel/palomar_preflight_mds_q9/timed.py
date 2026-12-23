import resource, subprocess, sys, time
t=time.time()
r=subprocess.run(sys.argv[1:])
w=time.time()-t
u=resource.getrusage(resource.RUSAGE_CHILDREN)
print(f"TIMED exit={r.returncode} wall_s={w:.1f} user_s={u.ru_utime:.1f} sys_s={u.ru_stime:.1f} maxrss_MiB={u.ru_maxrss/1024:.0f}", flush=True)
sys.exit(r.returncode)
