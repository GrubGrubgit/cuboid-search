"""H17 gate: lane-T F-complete mapping. Exits nonzero on any failure."""
import sys, os, math, shutil, subprocess, json
fails = []


def check(name, cond, extra=""):
    print(("PASS " if cond else "FAIL ") + name + (" " + str(extra) if extra else ""))
    if not cond:
        fails.append(name)


ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "src", "kernel"))
sys.path.insert(0, os.path.join(ROOT, "src"))
import poly
import sweep

# 1. domain guards: pairwise-distinct + geometric exclusions enforced
check("reject-a-eq-b", sweep.lane_instance("T", (2, 2, 3)) is None)
check("reject-geom", sweep.lane_instance("T", (2, 4, 8)) is None)  # a*u == b*b
check("reject-gcd", sweep.lane_instance("T", (2, 4, 6)) is None)
okv = sweep.lane_instance("T", (2, 3, 5))
check("accept-valid", okv is not None and okv[0] == "P_abu(2,3,5)")

# 2. lift math: interleave/de-interleave round-trips on synthetic even factors
import random
rng = random.Random(1234)
for trial in range(20):
    g = [rng.randint(-3, 3) for _ in range(rng.randint(1, 3))] + [1]
    h = [rng.randint(-3, 3) for _ in range(rng.randint(1, 3))] + [1]
    G2 = [0] * (2 * len(g) - 1)
    H2 = [0] * (2 * len(h) - 1)
    for i, c in enumerate(g):
        G2[2 * i] = c
    for i, c in enumerate(h):
        H2[2 * i] = c
    f = poly.pmul(G2, H2)
    if any(f[i] != 0 for i in range(1, len(f), 2)):
        continue  # only even products exercise the path
    fh = f[0::2]
    check("lift-roundtrip-%d" % trial, poly.pmul(g, h) == poly.strip(fh))

# 3. agreement on small lane-T sample: no F/P decisive contradiction
primes = (2, 3, 5, 7, 11, 13)
n_checked = 0
for a in range(2, 5):
    for key in sweep.lane_pairs("T", a, 2):
        inst = sweep.lane_instance("T", key)
        if inst is None:
            continue
        name, f = inst
        fh = f[0::2]
        rF = poly.classify(fh, primes=primes, max_subsets=6)
        rP = poly.classify(f, primes=primes, max_subsets=6)
        n_checked += 1
        contra = ((rF["verdict"] == "irreducible" and rP["verdict"] == "reducible")
                  or (rF["verdict"] == "reducible" and rP["verdict"] == "irreducible"))
        check("agree-%s" % name, not contra, (rF["verdict"], rP["verdict"]))
check("sample-nonempty", n_checked > 5, n_checked)

# 4. smoke: scan_row runs end-to-end on lane T with the new code path
work = os.path.join(ROOT, "progress", "testfcomplete")
shutil.rmtree(work, ignore_errors=True)
os.makedirs(work)
r = subprocess.run([sys.executable, os.path.join(ROOT, "src", "sweep.py"), "--amax", "3",
                    "--outdir", work, "--tag", "t", "--lane", "T",
                    "--primes", "2,3,5,7", "--max-subsets", "6"],
                   capture_output=True, text=True, timeout=150)
check("smoke-exit-0", r.returncode == 0, (r.returncode, r.stderr[-300:] if r.stderr else ""))
rows = [json.loads(line) for line in open(os.path.join(work, "t.jsonl"))]
check("smoke-rows", [x["a"] for x in rows] == [1, 2, 3], [x["a"] for x in rows])
check("smoke-split", all(x["tested"] == x["irreducible"] + x["undecided"] + len(x["hits"])
                         for x in rows))
shutil.rmtree(work, ignore_errors=True)
print("FAILURES:", fails if fails else "none")
sys.exit(1 if fails else 0)
