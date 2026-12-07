"""L1 acceptance gate: fails (nonzero exit) if the kernel is broken."""
import sys, time
sys.path.insert(0, "src/kernel")
import cuboid, poly

fails = []
def check(name, cond, extra=""):
    print(("PASS " if cond else "FAIL ") + name + (" " + str(extra) if extra else ""))
    if not cond:
        fails.append(name)

# --- cuboid ---
check("euler-240-252-275", cuboid.is_euler_brick(240, 252, 275))
check("not-perfect-240-252-275", not cuboid.is_perfect_cuboid(240, 252, 275))
check("not-euler-1-2-3", not cuboid.is_euler_brick(1, 2, 3))
ok, rule = cuboid.edge_rules(240, 252, 275)
check("euler-brick-fails-div19", (not ok) and rule == "one-edge-div19", rule)
ok, _ = cuboid.edge_rules(3*5*7*11*19, 4*9*3, 16*3)
check("crafted-triple-passes-edge-rules", ok)

# --- poly basics ---
f = [6, 1, 1]
check("integer-roots", poly.integer_roots([-6, 1, 1]) == [-3, 2])
ok, q = poly.pdivides_int([-2, 1], [-6, 1, 1])
check("exact-division", ok and poly.pmul([-2, 1], q) == [-6, 1, 1])

# --- classify: certain cases ---
r = poly.classify([-6, 1, 1])
check("reducible-by-root", r["verdict"] == "reducible" and r["evidence"]["check"])
r = poly.classify([2, 0, 3, 0, 1])
ok = r["verdict"] == "reducible" and r["evidence"]["check"]
if r["verdict"] != "reducible" or not r["evidence"]["check"]:
    check("reducible-by-hensel-detail", False, r)
r = poly.classify([1, 0, 0, 0, 1])
check("x4+1-honest-undecided", r["verdict"] == "undecided", r["verdict"])

# --- conjecture generators: hand-verified coefficients ---
check("P_au-shape", poly.P_au(1, 2) == [16, 0, -72, 0, 1, 0, 18, 0, 1], poly.P_au(1, 2))
check("Q_pq-shape", poly.Q_pq(1, 2) == [-1024, 0, 1920, 0, 2140, 0, 905, 0, 90, 0, 1], poly.Q_pq(1, 2))
p3 = poly.P_abu(1, 2, 3)
check("P_abu-shape", len(p3) == 13 and p3[-1] == 1 and p3[0] == 1296, (len(p3), p3[0]))

# --- conjecture instances: must never silently claim reducible ---
t0 = time.time()
for name, f, pr in (("P_au(1,2)", poly.P_au(1, 2), None),
                    ("Q_pq(1,2)", poly.Q_pq(1, 2), (2, 3, 5, 7)),
                    ("P_abu(1,2,3)", poly.P_abu(1, 2, 3), (2, 3, 5, 7))):
    r = poly.classify(f, primes=pr) if pr else poly.classify(f)
    check("sweep-" + name, r["verdict"] in ("irreducible", "undecided"), r["verdict"])
print("instance-ms", round((time.time()-t0)*1000))

# --- throughput smoke: 15 small P_au instances ---
t0 = time.time()
tally = {}
for a in range(1, 6):
    for u in range(a + 1, 7):
        v = poly.classify(poly.P_au(a, u), primes=(2, 3, 5, 7))["verdict"]
        tally[v] = tally.get(v, 0) + 1
dt = time.time() - t0
print("smoke15", tally, round(dt, 2), "s", round(15/dt, 1), "/s")
check("smoke15-no-reducible-claim", "reducible" not in tally, tally)

print("FAILURES:", fails if fails else "none")
sys.exit(1 if fails else 0)
