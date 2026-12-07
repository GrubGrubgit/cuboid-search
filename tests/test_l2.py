"""L2 gate: kill -9 resume + lane smokes. Exits nonzero on any failure."""
import sys, os, json, subprocess, time, shutil, math
fails = []
def check(name, cond, extra=""):
    print(("PASS " if cond else "FAIL ") + name + (" " + str(extra) if extra else ""))
    if not cond:
        fails.append(name)

work = "progress/testkill"
shutil.rmtree(work, ignore_errors=True)
os.makedirs(work)
jl = os.path.join(work, "k.jsonl")
p = subprocess.Popen([sys.executable, "src/sweep.py", "--amax", "14", "--outdir", work,
                      "--tag", "k", "--slow", "0.05"], stdout=subprocess.DEVNULL)
time.sleep(2)
p.kill()
p.wait()
check("kill-delivered", p.returncode == -9, p.returncode)
r = subprocess.run([sys.executable, "src/sweep.py", "--amax", "14", "--outdir", work,
                    "--tag", "k", "--slow", "0.0"], capture_output=True, text=True, timeout=120)
check("rerun-exit-0", r.returncode == 0, r.returncode)
rows = []
fh = open(jl)
for line in fh:
    rows.append(json.loads(line))
fh.close()
a_vals = sorted(x["a"] for x in rows)
check("exact-once-rows", a_vals == list(range(1, 15)), a_vals)
check("row-keys", all(set(x) >= set(["a", "tested", "irreducible", "undecided", "hits", "seconds"]) for x in rows))
sum_tested = sum(x["tested"] for x in rows)
expect = sum(1 for a in range(1, 15) for u in range(a + 1, 2 * a + 1) if math.gcd(a, u) == 1)
check("coverage-count", sum_tested == expect, (sum_tested, expect))
check("und-split", all(x["tested"] == x["irreducible"] + x["undecided"] + len(x["hits"]) for x in rows))
st = json.load(open(os.path.join(work, "k.state")))
check("state-next", st["next_a"] == 15, st)
shutil.rmtree(work, ignore_errors=True)

work2 = "progress/testkillQ"
shutil.rmtree(work2, ignore_errors=True)
os.makedirs(work2)
r = subprocess.run([sys.executable, "src/sweep.py", "--amax", "3", "--outdir", work2,
                    "--tag", "q", "--lane", "Q", "--primes", "2,3,5,7"],
                   capture_output=True, text=True, timeout=120)
check("laneQ-exit-0", r.returncode == 0, (r.returncode, r.stderr[-300:] if r.stderr else ""))
qrows = []
fh = open(os.path.join(work2, "q.jsonl"))
for line in fh:
    qrows.append(json.loads(line))
fh.close()
check("laneQ-rows", [x["a"] for x in qrows] == [1, 2, 3], [x["a"] for x in qrows])
check("laneQ-primes-field", all(x.get("primes") == 4 for x in qrows))
qexp = sum(1 for a in range(1, 4) for q in range(a + 1, 2 * a + 1) if math.gcd(a, q) == 1)
check("laneQ-coverage", sum(x["tested"] for x in qrows) == qexp, (sum(x["tested"] for x in qrows), qexp))
r2 = subprocess.run([sys.executable, "src/sweep.py", "--amax", "3", "--outdir", work2,
                     "--tag", "q", "--lane", "Q", "--primes", "2,3,5,7"],
                    capture_output=True, text=True, timeout=120)
n2 = sum(1 for _ in open(os.path.join(work2, "q.jsonl")))
check("laneQ-resume-no-dup", r2.returncode == 0 and n2 == 3, n2)
shutil.rmtree(work2, ignore_errors=True)

work3 = "progress/testkillT"
shutil.rmtree(work3, ignore_errors=True)
os.makedirs(work3)
r = subprocess.run([sys.executable, "src/sweep.py", "--amax", "4", "--outdir", work3,
                    "--tag", "t", "--lane", "T", "--primes", "2,3,5,7"],
                   capture_output=True, text=True, timeout=150)
check("laneT-exit-0", r.returncode == 0, (r.returncode, r.stderr[-300:] if r.stderr else ""))
trows = []
fh = open(os.path.join(work3, "t.jsonl"))
for line in fh:
    trows.append(json.loads(line))
fh.close()
check("laneT-rows", [x["a"] for x in trows] == [1, 2, 3, 4], [x["a"] for x in trows])
texp = 0
for a in range(1, 5):
    for b in range(a + 1, 2 * a + 1):
        for u in range(b + 1, 2 * a + 1):
            if math.gcd(math.gcd(a, b), u) != 1:
                continue
            if a == b or b == u or a == u or b * u == a * a or a * u == b * b:
                continue
            texp += 1
check("laneT-coverage", sum(x["tested"] for x in trows) == texp, (sum(x["tested"] for x in trows), texp))
shutil.rmtree(work3, ignore_errors=True)
print("FAILURES:", fails if fails else "none")
sys.exit(1 if fails else 0)
