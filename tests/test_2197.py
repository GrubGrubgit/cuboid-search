"""Gate for lemma-2197 (mod-2197 [0,0,1]-lift obstruction, p=13).

Harvest artifact: plift3d_13.json (full mod-2197 Euler-lift enumeration,
produced by screen_plift3d.py).
Usage: python3 tests/test_2197.py [path/to/plift3d_13.json]
"""
import json
import sys

P = 13
P2 = P * P
P3 = P2 * P
_squares = set((x * x) % P3 for x in range(P3))

PREDICTED = sorted([
    (1690, 169), (676, 169), (169, 169),
    (507, 676), (676, 676), (169, 676),
    (1690, 1521), (2028, 1521), (1521, 1521),
    (507, 507), (676, 507), (2028, 507),
    (507, 2028), (2028, 2028), (1521, 2028),
    (1690, 1690), (169, 1690), (1521, 1690),
])


def inv13(a):
    for i in range(1, 13):
        if (a * i) % 13 == 1:
            return i
    raise AssertionError(a)


def rule_stuck(s, t):
    """Predicted stuck predicate (lemma-2197)."""
    if s % 169 != 0 or t % 169 != 0:
        return False
    return ((s // 169) * inv13(t // 169)) % 13 in (1, 4, 10)


def main():
    fp = sys.argv[1] if len(sys.argv) > 1 else "plift3d_13.json"
    d = json.load(open(fp))
    assert d["base"] == 303264, d["base"]
    assert d["mixed"] == 0, d["mixed"]
    assert d["stuckkeys"] == 18, d["stuckkeys"]
    got = sorted((e["s"], e["t"]) for e in d["stuck"])
    assert got == PREDICTED, got
    for (s, t) in got:
        assert rule_stuck(s, t), (s, t)

    # Independent sample re-verification: re-enumerate every 503rd base
    # triple's lifts with compact in-test code; outcome must match the rule.
    sq2 = set((x * x) % P2 for x in range(P2))

    def vp(x):
        if x == 0:
            return 9
        v = 0
        while x % P == 0 and v < 6:
            x //= P
            v += 1
        return v

    base = []
    for a in range(P2):
        a2 = (a * a) % P2
        va = vp(a)
        for b in range(P2):
            if (a2 + b * b) % P2 not in sq2:
                continue
            bb = (b * b) % P2
            vb = vp(b)
            for c in range(P2):
                if (bb + c * c) % P2 not in sq2:
                    continue
                if (a2 + c * c) % P2 not in sq2:
                    continue
                vv = (va, vb, vp(c))
                if sorted(vv) != [0, 0, 1]:
                    continue
                j0 = 0 if vv[0] == 1 else (1 if vv[1] == 1 else 2)
                base.append((a, b, c, j0))
    assert len(base) == 303264, len(base)
    n = n_rule_ok = 0
    for bi in range(0, len(base), 503):
        a0, b0, c0, j0 = base[bi]
        i1 = (j0 + 1) % 3
        i2 = (j0 + 2) % 3
        for i in range(P):
            a = a0 + P2 * i
            a2 = (a * a) % P3
            for j in range(P):
                b = b0 + P2 * j
                if (a2 + b * b) % P3 not in _squares:
                    continue
                bb = (b * b) % P3
                for k in range(P):
                    c = c0 + P2 * k
                    if (bb + c * c) % P3 not in _squares:
                        continue
                    if (a2 + c * c) % P3 not in _squares:
                        continue
                    n += 1
                    q = (a, b, c)
                    t = (q[j0] * q[j0]) % P3
                    assert t % 169 == 0, t  # structural: v=1 coord
                    s = (q[i1] * q[i1] + q[i2] * q[i2]) % P3
                    g = (s + t) % P3
                    stuck = g not in _squares
                    assert stuck == rule_stuck(s, t), (bi, s, t, stuck)
                    n_rule_ok += 1
    print("OK base=303264 sample_lifts=%d rule_match=%d" % (n, n_rule_ok))


if __name__ == "__main__":
    main()
