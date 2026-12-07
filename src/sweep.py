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

def scan_row(a, ufactor, primes, slow):
    tested = irr = und = 0
    hits = []
    t0 = time.time()
    for u in range(a + 1, ufactor * a + 1):
        if stop:
            return None
        if math.gcd(a, u) != 1:
            continue
        tested += 1
        r = poly.classify(poly.P_au(a, u), primes=primes)
        if r["verdict"] == "reducible":
            hits.append({"a": a, "u": u, "evidence": r["evidence"]})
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
    ap.add_argument("--tag", default="laneA")
    ap.add_argument("--slow", type=float, default=0.0)
    ap.add_argument("--primes", default=",".join(map(str, poly.PRIMES)))
    args = ap.parse_args()
    os.makedirs(args.outdir, exist_ok=True)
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
        row = scan_row(a, args.ufactor, primes, args.slow)
        if row is None:
            break
        out.write(json.dumps(row) + "\n")
        out.flush()
        os.fsync(out.fileno())
        done.add(a)
        total += row["tested"]
        with open(st, "w") as fh:
            fh.write(json.dumps({"next_a": a + 1, "amax": args.amax, "tested": total,
                                 "elapsed": round(time.time() - t_all, 1)}) + "\n")
        print("row a=%d tested=%d irr=%d und=%d hits=%d %.1fs" % (
            a, row["tested"], row["irreducible"], row["undecided"],
            len(row["hits"]), row["seconds"]), flush=True)
        for h in row["hits"]:
            print("HIT reducible P_au(%d,%d) factors=%s" % (h["a"], h["u"], h["evidence"]["factors"]), flush=True)
    out.close()
    print("sweep done-or-stopped tested=%d elapsed=%.1fs" % (total, time.time() - t_all), flush=True)

if __name__ == "__main__":
    main()
