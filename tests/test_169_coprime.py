"""Lemma-169-coprime gate: every mod-169 (0,0,0)-Euler residue has g^2 == 0 mod 13,
and extends iff g^2 == 0 mod 169. Reduction leg: mod-13 nonzero-square-cube Euler
implies total == 0. Exhaustive; nonzero exit on deviation."""
import sys
M = 169
SQM = set((x * x) % M for x in range(M))
SQ13 = set((x * x) % 13 for x in range(13))
NSQ = sorted(set((x * x) % 13 for x in range(1, 13)))
e = bad = 0
for A in NSQ:
    for B in NSQ:
        if (A + B) % 13 not in SQ13:
            continue
        for Cc in NSQ:
            if (A + Cc) % 13 not in SQ13 or (B + Cc) % 13 not in SQ13:
                continue
            e += 1
            if (A + B + Cc) % 13 != 0:
                bad += 1
print("mod-13 squares-cube euler=%d nonzero-total=%d" % (e, bad))
units = [x for x in range(M) if x % 13 != 0]
sq = [(x * x) % M for x in range(M)]
P2 = [(aa, bb) for a in units for b in units for aa in [sq[a]] for bb in [sq[b]] if (aa + bb) % M in SQM]
n = ne = ng0 = ne0 = 0
for aa, bb in P2:
    for c in units:
        cc = sq[c]
        if (bb + cc) % M not in SQM:
            continue
        if (aa + cc) % M not in SQM:
            continue
        G = (aa + bb + cc) % M
        n += 1
        ext = G in SQM
        ne += ext
        if G % 13 == 0:
            ng0 += 1
            ne0 += ext
print("169-coprime euler=%d extend=%d G0mod13=%d G0-extend=%d" % (n, ne, ng0, ne0))
ok = (bad == 0 and ng0 == n and ne == ne0 and n == 210912 and ne == 16224)
print("PASS lemma-169-coprime" if ok else "FAIL lemma-169-coprime")
sys.exit(0 if ok else 1)
