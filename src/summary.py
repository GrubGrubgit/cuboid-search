"""Aggregate progress/*.jsonl + *.state into progress/summary.json."""
import os, json, time
base = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "progress")
out = {"generated_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()), "lanes": {}, "hits": []}
for tag in ("laneA", "laneQ", "laneT"):
    jl = os.path.join(base, tag + ".jsonl")
    st = os.path.join(base, tag + ".state")
    tested = irr = und = 0
    rows = 0
    maxa = 0
    if os.path.exists(jl):
        fh = open(jl)
        for line in fh:
            try:
                r = json.loads(line)
            except ValueError:
                continue
            rows += 1
            maxa = max(maxa, r.get("a", 0))
            tested += r.get("tested", 0)
            irr += r.get("irreducible", 0)
            und += r.get("undecided", 0)
            for h in r.get("hits", []):
                out["hits"].append({"lane": tag, "key": h.get("key"), "factors": h.get("evidence", {}).get("factors")})
        fh.close()
    amax = None
    if os.path.exists(st):
        try:
            s = json.load(open(st))
            amax = s.get("amax")
        except ValueError:
            pass
    out["lanes"][tag] = {"rows": rows, "max_a": maxa, "amax": amax, "tested": tested,
                          "irreducible": irr, "undecided": und}
out["lemma125"] = {"statement": "mod-125 (0,0,1): extends iff s==0 or G==0", "status": "computationally proven, novelty unverified"}
out["lemma625"] = {"statement": "mod-625 (0,0,1): extends iff s==0 or G==0", "status": "computationally proven (3.3M lifts), novelty unverified"}
out["lemma2197"] = {"statement": "mod-2197 (0,0,1): stuck iff 169|s and (s/169)(t/169)^-1 mod 13 in {1,4,10}", "status": "computationally proven (654.9M lifts, 18 keys), novelty unverified"}
path = os.path.join(base, "summary.json")
tmp = path + ".tmp"
fh = open(tmp, "w")
json.dump(out, fh)
fh.close()
os.replace(tmp, path)
print(open(path).read()[:600])
