"""Integer cuboid checks + known necessary conditions (see docs/L0-recon.md)."""
import math

def is_square(n):
    if n < 0: return False
    r = math.isqrt(n)
    return r * r == n

def face_diags(a, b, c):
    return (a*a+b*b, b*b+c*c, a*a+c*c)

def is_euler_brick(a, b, c):
    return all(is_square(x) for x in face_diags(a, b, c))

def space_diag2(a, b, c):
    return a*a+b*b+c*c

def is_perfect_cuboid(a, b, c):
    return is_euler_brick(a, b, c) and is_square(space_diag2(a, b, c))

def edge_rules(a, b, c):
    e = (a, b, c)
    if sum(x % 2 for x in e) != 1: return (False, "parity-one-odd-edge")
    ev = [x for x in e if x % 2 == 0]
    if not any(x % 4 == 0 for x in ev): return (False, "parity-one-edge-div4")
    if not any(x % 16 == 0 for x in ev): return (False, "parity-one-edge-div16")
    if sum(x % 3 == 0 for x in e) < 2: return (False, "two-edges-div3")
    if not any(x % 9 == 0 for x in e): return (False, "one-edge-div9")
    for m in (5, 7, 11, 19):
        if not any(x % m == 0 for x in e): return (False, "one-edge-div%d" % m)
    return (True, "")

def full_rules(a, b, c):
    ok, rule = edge_rules(a, b, c)
    if not ok: return (ok, rule)
    d, e2, f = face_diags(a, b, c)
    if sum(x % 2 for x in (d, e2, f)) != 2: return (False, "parity-two-odd-facediags")
    if not any(x % 4 == 0 for x in (d, e2, f)): return (False, "parity-one-facediag-div4")
    g2 = space_diag2(a, b, c)
    g = math.isqrt(g2)
    if g * g != g2: return (False, "space-diagonal-irrational")
    pool = (a, b, c, d, e2, f, g)
    if not any(x % 13 == 0 for x in (a, b, c, g)): return (False, "13-edge-or-spacediag")
    for m in (17, 29, 37):
        if not any(x % m == 0 for x in pool): return (False, "%d-somewhere" % m)
    return (True, "")
