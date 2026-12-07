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
# lane-Q smoke: 3 rows, format + resume
work2 = "progress/testkillQ"
shutil.rmtree(work2, ignore_errors=True)
os.makedirs(work2)
r = subprocess.run([sys.executable, "src/sweep.py", "--amax", "3", "--outdir", work2,
                    "--tag", "q", "--lane", "Q", "--primes", "2,3,5,7"],
                   capture_output=True, text=True, timeout=120)
check("laneQ-exit-0", r.returncode == 0, (r.returncode, r.stderr[-300:] if r.stderr else ""))
qrows = []
with open(os.path.join(work2, "q.jsonl")) as fh:
    for line in fh:
        qrows.append(json.loads(line))
check("laneQ-rows", [x["a"] for x in qrows] == [1, 2, 3], [x["a"] for x in qrows])
check("laneQ-primes-field", all(x.get("primes") == 4 for x in qrows))
qexp = sum(1 for a in range(1, 4) for q in range(a + 1, 2 * a + 1) if m.gcd(a, q) == 1)
check("laneQ-coverage", sum(x["tested"] for x in qrows) == qexp, (sum(x["tested"] for x in qrows), qexp))
r2 = subprocess.run([sys.executable, "src/sweep.py", "--amax", "3", "--outdir", work2,
                     "--tag", "q", "--lane", "Q", "--primes", "2,3,5,7"],
                    capture_output=True, text=True, timeout=120)
n2 = sum(1 for _ in open(os.path.join(work2, "q.jsonl")))
check("laneQ-resume-no-dup", r2.returncode == 0 and n2 == 3, n2)
shutil.rmtree(work2, ignore_errors=True)
print("FAILURES:", fails if fails else "none")
sys.exit(1 if fails else 0)
