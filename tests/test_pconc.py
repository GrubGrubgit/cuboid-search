"""Gate: prime-modulus Euler/G inventory (H22). Exact tallies for 10 prime
moduli; runtime trivial (sum m^3 ~ 100k). Exits nonzero on any deviation."""
import math

MODS = [3, 5, 7, 11, 13, 17, 19, 29, 31, 37]

# (euler_total, coprime_euler, extend_total, concentration, never_extend)
EXPECTED = {
    3: (7, 6, 7, [0, 1], []),
    5: (37, 36, 37, [0, 1, 4], []),
    7: (79, 78, 55, [0, 1, 2, 4], [3, 5, 6]),
    11: (151, 150, 151, [0, 1, 3, 4, 5, 9], []),
    13: (349, 348, 349, [0, 1, 3, 4, 9, 10, 12], []),
    17: (1073, 1072, 817, [0, 1, 2, 4, 8, 9, 13, 15, 16], [3, 5, 6, 7, 10, 11, 12, 14]),
    19: (919, 918, 487, [0, 1, 4, 5, 6, 7, 9, 11, 16, 17], [2, 3, 8, 10, 12, 13, 14, 15, 18]),
    29: (3949, 3948, 3277, [0, 1, 4, 5, 6, 7, 9, 13, 16, 20, 22, 23, 24, 25, 28],
         [2, 3, 8, 10, 11, 12, 14, 15, 17, 18, 19, 21, 26, 27]),
    31: (4351, 4350, 2431, [0, 1, 2, 4, 5, 7, 8, 9, 10, 14, 16, 18, 19, 20, 25, 28],
         [3, 6, 11, 12, 13, 15, 17, 21, 22, 23, 24, 26, 27, 29, 30]),
    37: (7525, 7524, 4933, [0, 1, 3, 4, 7, 9, 10, 11, 12, 16, 21, 25, 26, 27, 28, 30, 33, 34, 36],
         [2, 5, 6, 8, 13, 14, 15, 17, 18, 19, 20, 22, 23, 24, 29, 31, 32, 35]),
}


def screen(m):
    sq = set((x * x) % m for x in range(m))
    euler = {}
    extend = {}
    euler_total = 0
    coprime_euler = 0
    for a in range(m):
        a2 = (a * a) % m
        for b in range(m):
            if (a2 + b * b) % m not in sq:
                continue
            b2 = (b * b) % m
            for c in range(m):
                if (b2 + c * c) % m not in sq:
                    continue
                if (a2 + c * c) % m not in sq:
                    continue
                g = (a2 + b2 + c * c) % m
                euler[g] = euler.get(g, 0) + 1
                euler_total += 1
                if math.gcd(math.gcd(a, b), math.gcd(c, m)) == 1:
                    coprime_euler += 1
                if g in sq:
                    extend[g] = extend.get(g, 0) + 1
    return euler_total, coprime_euler, sum(extend.values()), sorted(extend), sorted(set(euler) - set(extend))


ok = []
for m in MODS:
    got = screen(m)
    assert got == EXPECTED[m], (m, got)
    ok.append(m)
print("PASS p-inventory exact tallies for moduli %s" % ok)
print("PCONC-CHECK: ALL GREEN (%d/%d)" % (len(ok), len(MODS)))
