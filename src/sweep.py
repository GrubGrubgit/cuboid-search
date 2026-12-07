"""L2 sweep lane A: scan coprime (a,u), a < u <= ufactor*a, for reducible P_au.
Resume-safe: completed rows are reloaded from the jsonl itself; a row is
never recorded twice (single small write + fsync per row). State file is
progress display only. Kill -9 at any moment is safe.
Usage: nohup python3 src/sweep.py --amax 5000 > logs/laneA.log 2>&1 &
"""
import sys, os, json, time, math, argparse, signal
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "kernel"))
import poly

stop = False
def on_term(signum, frame):
    global stop
    stop = True
signal.signal(signal.SIGTERM, on_term)
signal.signal(signal.SIGINT, on_term)

def load_done(path):
    done = set()
    try:
        with open(path) as fh:
            for line in fh:
                try:
                    done.add(json.loads(line)["a"])
                except (ValueError, KeyError):
                    continue
    except FileNotFoundError:
        pass
    return done


def lane_pairs(lane, a, ufactor):
    if lane in ("A", "Q"):
        for u in range(a + 1, ufactor * a + 1):
            yield (a, u)
    else:
        for b in range(a + 1, ufactor * a + 1):
            for u in range(b + 1, ufactor * a + 1):
                yield (a, b, u)

def lane_instance(lane, key):
    if lane == "A":
        a, u = key
        if math.gcd(a, u) != 1:
            return None
        return ("P_au(%d,%d)" % (a, u), poly.P_au(a, u))
    if lane == "Q":
        p, q = key
        if math.gcd(p, q) != 1:
            return None
        return ("Q_pq(%d,%d)" % (p, q), poly.Q_pq(p, q))
    a, b, u = key
    if math.gcd(math.gcd(a, b), u) != 1:
        return None
    if a == b or b == u or a == u or b * u == a * a or a * u == b * b:
        return None
    return ("P_abu(%d,%d,%d)" % (a, b, u), poly.P_abu(a, b, u))

def scan_row(lane, a, ufactor, primes, slow, max_subsets=None):
    tested = irr = und = 0
    hits = []
    t0 = time.time()
    for key in lane_pairs(lane, a, ufactor):
        if stop:
            return None
        inst = lane_instance(lane, key)
        if inst is None:
            continue
        name, f = inst
        tested += 1
        # Half-degree prefilter (elementary, unconditional): P(t) = F(t^2), so any
        # factor of the half-degree F lifts to a factor of P by x -> t^2. Only the
        # reducible verdict propagates (x^4+4 trap: F irred. says nothing about P).
        r = None
        fh = f[0::2]
        if len(fh) > 1 and fh[-1] == 1:
            rh = poly.classify(fh, primes=primes, max_subsets=max_subsets)
            if rh["verdict"] == "reducible":
                ev = rh["evidence"]
                facs = ev.get("factors")
                if facs and len(facs) == 2:
                    G2 = [0] * (2 * len(facs[0]) - 1)
                    H2 = [0] * (2 * len(facs[1]) - 1)
                    for i, c in enumerate(facs[0]):
                        G2[2 * i] = c
                    for i, c in enumerate(facs[1]):
                        H2[2 * i] = c
                    if poly.pmul(G2, H2) == poly.strip(f):
                        r = {"verdict": "reducible",
                             "evidence": {"via": "half-degree",
                                          "half_via": ev.get("via"),
                                          "factors": [G2, H2], "check": True}}
            elif lane == "T" and rh["verdict"] == "irreducible":
                # H17 F-complete (lane T only): the audited P_abu normal form
                # gives P reducible => F reducible, so F irreducible => P
                # irreducible. Lanes A/Q keep the fallback (no such theorem).
                r = {"verdict": "irreducible",
                     "evidence": {"via": "half-degree-irreducible",
                                  "half_via": rh["evidence"].get("via"),
                                  "half_p": rh["evidence"].get("p")}}
        if r is None:
            r = poly.classify(f, primes=primes, max_subsets=max_subsets)
        if r["verdict"] == "reducible":
            hits.append({"key": name, "evidence": r["evidence"]})
        elif r["verdict"] == "irreducible":
            irr += 1
        else:
            und += 1
        if slow:
            time.sleep(slow)
    return {"a": a, "tested": tested, "irreducible": irr, "undecided": und,
            "hits": hits, "seconds": round(time.time() - t0, 2)}

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--amax", type=int, default=500)
    ap.add_argument("--ufactor", type=int, default=2)
    ap.add_argument("--outdir", default="progress")
    ap.add_argument("--tag", default=None)
    ap.add_argument("--lane", default="A", choices=["A", "Q", "T"])
    ap.add_argument("--slow", type=float, default=0.0)
    ap.add_argument("--primes", default=",".join(map(str, poly.PRIMES)))
    ap.add_argument("--max-subsets", type=int, default=None)
    args = ap.parse_args()
    os.makedirs(args.outdir, exist_ok=True)
    if args.tag is None:
        args.tag = "lane" + args.lane
    jl = os.path.join(args.outdir, args.tag + ".jsonl")
    st = os.path.join(args.outdir, args.tag + ".state")
    primes = tuple(int(x) for x in args.primes.split(",") if x)
    done = load_done(jl)
    out = open(jl, "a")
    total = 0
    t_all = time.time()
    for a in range(1, args.amax + 1):
        if stop:
            break
        if a in done:
            continue
        row = scan_row(args.lane, a, args.ufactor, primes, args.slow, args.max_subsets)
        if row is None:
            break
        row[chr(112)+chr(114)+chr(105)+chr(109)+chr(101)+chr(115)] = len(primes)
        row["subset_cap"] = args.max_subsets
        out.write(json.dumps(row) + "\n")
        out.flush()
        os.fsync(out.fileno())
        done.add(a)
        total += row["tested"]
        with open(st, "w") as fh:
            fh.write(json.dumps({"next_a": a + 1, "amax": args.amax, "tested": total,
                                 "elapsed": round(time.time() - t_all, 1)}) + "\n")
        print("row %s a=%d tested=%d irr=%d und=%d hits=%d %.1fs" % (args.lane,
            a, row["tested"], row["irreducible"], row["undecided"],
            len(row["hits"]), row["seconds"]), flush=True)
        for h in row["hits"]:
            print("HIT reducible %s factors=%s" % (h["key"], h["evidence"]["factors"]), flush=True)
    out.close()
    print("sweep done-or-stopped tested=%d elapsed=%.1fs" % (total, time.time() - t_all), flush=True)

if __name__ == "__main__":
    main()
