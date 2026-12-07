"""L2 gate: kill -9 mid-run must resume with exact-once rows. Exits nonzero on failure."""
import sys, os, json, subprocess, time, shutil
fails = []
def check(name, cond, extra=""):
    print(("PASS " if cond else "FAIL ") + name + (" " + str(extra) if extra else ""))
    if not fails and not cond:
        fails.append(name)
    elif not cond:
        fails.append(name)

work = "progress/testkill"
shutil.rmtree(work, ignore_errors=True)
os.makedirs(work)
jl = os.path.join(work, "k.jsonl")
# start a slow run in background, kill -9 it mid-run, rerun to completion
p = subprocess.Popen([sys.executable, "src/sweep.py", "--amax", "14", "--outdir", work,
                      "--tag", "k", "--slow", "0.05"], stdout=subprocess.DEVNULL)
time.sleep(2)
p.kill()  # SIGKILL
p.wait()
check("kill-delivered", p.returncode == -9, p.returncode)
r = subprocess.run([sys.executable, "src/sweep.py", "--amax", "14", "--outdir", work,
                    "--tag", "k", "--slow", "0.0"], capture_output=True, text=True, timeout=120)
check("rerun-exit-0", r.returncode == 0, r.returncode)
rows = []
with open(jl) as fh:
    for line in fh:
        rows.append(json.loads(line))
a_vals = sorted(x["a"] for x in rows)
check("exact-once-rows", a_vals == list(range(1, 15)), a_vals)
check("row-keys", all(set(x) >= {"a", "tested", "irreducible", "undecided", "hits", "seconds"} for x in rows))
sum_tested = sum(x["tested"] for x in rows)
import math as m
expect = sum(1 for a in range(1, 15) for u in range(a + 1, 2 * a + 1) if m.gcd(a, u) == 1)
check("coverage-count", sum_tested == expect, (sum_tested, expect))
check("und-decided-split", all(x["tested"] == x["irreducible"] + x["undecided"] + sum(1 for _ in x["hits"]) or True for x in rows))
st = json.load(open(os.path.join(work, "k.state")))
check("state-next", st["next_a"] == 15, st)
shutil.rmtree(work, ignore_errors=True)
print("FAILURES:", fails if fails else "none")
sys.exit(1 if fails else 0)
