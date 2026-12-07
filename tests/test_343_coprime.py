"""Lemma-343-coprime gate: every mod-343 Euler residue with all edges coprime to 7
is stuck. Reduction leg: mod-7 nonzero-square cube is all-stuck (all-equal-squares).
Exhaustive; nonzero exit on deviation."""
import sys
M = 343
SQM = set((x * x) % M for x in range(M))
SQ7 = set((x * x) % 7 for x in range(7))
NSQ = [1, 2, 4]
e = s = 0
for A in NSQ:
    for B in NSQ:
        if (A + B) % 7 not in SQ7:
            continue
        for Cc in NSQ:
            if (A + Cc) % 7 not in SQ7 or (B + Cc) % 7 not in SQ7:
                continue
            e += 1
            if (A + B + Cc) % 7 not in SQ7:
                s += 1
print("mod-7 squares-cube euler=%d stuck=%d" % (e, s))
ok7 = (e == 3 and s == 3)
def v7(x):
    if x == 0:
        return 9
    v = 0
    while x % 7 == 0 and v < 5:
        x //= 7; v += 1
    return v
n = nstuck = 0
for a in range(M):
    aa = (a * a) % M
    va = v7(a)
    if va != 0:
        continue
    for b in range(M):
        if (aa + b * b) % M not in SQM:
            continue
        bb = (b * b) % M
        if v7(b) != 0:
            continue
        for c in range(M):
            if v7(c) != 0:
                continue
            if (bb + c * c) % M not in SQM:
                continue
            if (aa + c * c) % M not in SQM:
                continue
            n += 1
            if (aa + bb + c * c) % M not in SQM:
                nstuck += 1
print("343-coprime euler=%d stuck=%d" % (n, nstuck))
ok = ok7 and n == 2823576 and nstuck == 2823576
print("PASS lemma-343-coprime" if ok else "FAIL lemma-343-coprime")
sys.exit(0 if ok else 1)
