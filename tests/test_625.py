"""Lemma-625 gate: [0,0,1]-class mod 625 extends iff s==0 or (s+t)%625==0.
Exhaustive lift of all 36000 mod-125 class triples (125 lifts each).
Exits nonzero on any deviation. Runtime ~2-4 min on device."""
import sys
M = 625
m = 125
SQ = set((x * x) % M for x in range(M))
sq = set((x * x) % m for x in range(m))


def v5(x):
    if x == 0:
        return 9
    v = 0
    while x % 5 == 0 and v < 6:
        x //= 5
        v += 1
    return v


V = sorted(set((25 * (u * u % 25)) % M for u in range(1, M) if u % 5 != 0))
assert len(V) == 10, V
base = []
for a in range(m):
    a2 = (a * a) % m
    for b in range(m):
        if (a2 + b * b) % m not in sq:
            continue
        bb = (b * b) % m
        for c in range(m):
            if (bb + c * c) % m not in sq:
                continue
            if (a2 + c * c) % m not in sq:
                continue
            if sorted((v5(a), v5(b), v5(c))) != [0, 0, 1]:
                continue
            base.append((a, b, c))
assert len(base) == 36000, len(base)
status = {}
for (a0, b0, c0) in base:
    for i in range(5):
        a = a0 + 125 * i
        a2 = (a * a) % M
        for j in range(5):
            b = b0 + 125 * j
            if (a2 + b * b) % M not in SQ:
                continue
            bb = (b * b) % M
            for k in range(5):
                c = c0 + 125 * k
                if (bb + c * c) % M not in SQ:
                    continue
                if (a2 + c * c) % M not in SQ:
                    continue
                xs = (a, b, c)
                vv = (v5(a), v5(b), v5(c))
                assert sorted(vv) == [0, 0, 1], (xs, vv)
                i5 = 0 if vv[0] == 1 else (1 if vv[1] == 1 else 2)
                s = (xs[(i5 + 1) % 3] ** 2 + xs[(i5 + 2) % 3] ** 2) % M
                t = (xs[i5] * xs[i5]) % M
                assert s in [0] + V, s
                assert t in V, t
                st = 'ext' if (a2 + bb + c * c) % M in SQ else 'stuck'
                key = (s, t)
                if key in status:
                    assert status[key] == st, 'MIXED %s' % (key,)
                status[key] = st
bad = [k for k, st in status.items()
       if (('ext' if (k[0] == 0 or (k[0] + k[1]) % M == 0) else 'stuck') != st)]
print('keys=%d rule-mismatches=%d' % (len(status), len(bad)))
ok = (not bad) and len(status) == 110
print('PASS lemma-625' if ok else 'FAIL lemma-625')
sys.exit(0 if ok else 1)
