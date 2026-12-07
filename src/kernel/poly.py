"""Univariate integer polys + irreducibility sieve. See module docstring at end."""
import math
import random
from fractions import Fraction
from itertools import combinations

def strip(p):
    p = list(p)
    while len(p) > 1 and p[-1] == 0:
        p.pop()
    return p

def is_zero(p):
    return all(c == 0 for c in p)

def deg(p):
    p = strip(p)
    if is_zero(p):
        return -1
    return len(p) - 1

def padd(a, b):
    n = max(len(a), len(b))
    return strip([(a[i] if i < len(a) else 0) + (b[i] if i < len(b) else 0) for i in range(n)])

def psub(a, b):
    return padd(a, [-x for x in b])

def pmul(a, b):
    if is_zero(a) or is_zero(b):
        return [0]
    r = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            r[i + j] += x * y
    return strip(r)

def pmul_list(fs):
    r = [1]
    for f in fs:
        r = pmul(r, f)
    return r

def pdivmod_frac(a, b):
    a = [Fraction(x) for x in strip(a)]
    b = [Fraction(x) for x in strip(b)]
    if is_zero(b):
        raise ZeroDivisionError
    q = [Fraction(0)] * max(0, len(a) - len(b) + 1)
    r = list(a)
    while len(r) >= len(b) and not all(x == 0 for x in r):
        t = r[-1] / b[-1]
        k = len(r) - len(b)
        q[k] = t
        for i in range(len(b)):
            r[k + i] -= t * b[i]
        while r and r[-1] == 0:
            r.pop()
    return (q or [Fraction(0)], r or [Fraction(0)])

def pdivides_int(g, f):
    q, r = pdivmod_frac(f, g)
    if not all(x == 0 for x in r):
        return (False, None)
    if any(x.denominator != 1 for x in q):
        return (False, None)
    return (True, strip([int(x) for x in q]))

def peval(p, x):
    r = 0
    for c in reversed(strip(p)):
        r = r * x + c
    return r

def pderivative(p):
    p = strip(p)
    if len(p) <= 1:
        return [0]
    return strip([i * p[i] for i in range(1, len(p))])

def divisors(n):
    n = abs(n)
    if n == 0:
        return [0]
    ds = set()
    r = int(n ** 0.5)
    for i in range(1, r + 1):
        if n % i == 0:
            ds.add(i); ds.add(n // i)
    return sorted(ds)

def integer_roots(f):
    f = strip(f)
    if f[0] == 0:
        return [0]
    roots = []
    for p in divisors(f[0]):
        for q in divisors(f[-1]):
            if p % q != 0:
                continue
            for r in (p // q, -(p // q)):
                if peval(f, r) == 0 and r not in roots:
                    roots.append(r)
    return sorted(roots)
# ---------- polynomials over Fp (p prime) ----------
def fp_norm(p, mod):
    return strip([c % mod for c in p]) or [0]

def fp_add(a, b, mod):
    n = max(len(a), len(b))
    return fp_norm([(a[i] if i < len(a) else 0) + (b[i] if i < len(b) else 0) for i in range(n)], mod)

def fp_neg(a, mod):
    return [(-c) % mod for c in a]

def fp_mul(a, b, mod):
    return fp_norm(pmul(a, b), mod)

def fp_divmod(a, b, mod):
    a = fp_norm(a, mod)
    b = fp_norm(b, mod)
    if is_zero(b):
        raise ZeroDivisionError
    inv = pow(b[-1], -1, mod)
    q = [0] * max(0, len(a) - len(b) + 1)
    r = list(a)
    while len(r) >= len(b) and not is_zero(r):
        t = (r[-1] * inv) % mod
        k = len(r) - len(b)
        q[k] = t
        for i in range(len(b)):
            r[k + i] = (r[k + i] - t * b[i]) % mod
        while r and r[-1] == 0:
            r.pop()
    return (fp_norm(q, mod), fp_norm(r or [0], mod))

def fp_monic(a, mod):
    a = fp_norm(a, mod)
    if is_zero(a):
        return [0]
    inv = pow(a[-1], -1, mod)
    return fp_norm([c * inv % mod for c in a], mod)

def fp_gcd(a, b, mod):
    a = fp_norm(a, mod)
    b = fp_norm(b, mod)
    while not is_zero(b):
        _, r = fp_divmod(a, b, mod)
        a, b = b, r
    return fp_monic(a, mod)

def fp_xgcd(a, b, mod):
    ro, r = fp_norm(a, mod), fp_norm(b, mod)
    so, s = [1], [0]
    to, t = [0], [1]
    while not is_zero(r):
        q, rr = fp_divmod(ro, r, mod)
        ro, r = r, rr
        so, s = s, fp_add(so, fp_neg(fp_mul(q, s, mod), mod), mod)
        to, t = t, fp_add(to, fp_neg(fp_mul(q, t, mod), mod), mod)
    inv = pow(ro[-1], -1, mod)
    return (fp_norm([c * inv % mod for c in ro], mod),
            fp_norm([c * inv % mod for c in so], mod),
            fp_norm([c * inv % mod for c in to], mod))

def fp_powmod(a, e, m, mod):
    r = [1]
    base = fp_norm(a, mod)
    while e > 0:
        if e & 1:
            _, r = fp_divmod(fp_mul(r, base, mod), m, mod)
        _, base = fp_divmod(fp_mul(base, base, mod), m, mod)
        e >>= 1
    return r

def fp_squarefree_ok(f, mod):
    d = fp_norm(pderivative(f), mod)
    if is_zero(d):
        return False
    return deg(fp_gcd(f, d, mod)) == 0

def fp_ddf_irreducible(f, mod):
    x = [0, 1]
    h = list(x)
    d = deg(f)
    rem = list(f)
    for _ in range(1, d // 2 + 1):
        h = fp_powmod(h, mod, rem, mod)
        g = fp_gcd(psub(h, x), rem, mod)
        if deg(g) > 0:
            return False
    return True

def fp_split_equal_degree(h, d, mod, rng):
    if deg(h) == d:
        return [h]
    dh = deg(h)
    while True:
        a = [rng.randrange(mod) for _ in range(dh)] or [0]
        if is_zero(a):
            continue
        g = fp_gcd(a, h, mod)
        if 0 < deg(g) < dh:
            q, _ = fp_divmod(h, g, mod)
            return fp_split_equal_degree(g, d, mod, rng) + fp_split_equal_degree(q, d, mod, rng)
        pw = fp_powmod(a, (pow(mod, d) - 1) // 2, h, mod)
        w = fp_norm(psub(pw, [1]), mod)
        g = fp_gcd(w, h, mod)
        if 0 < deg(g) < dh:
            q, _ = fp_divmod(h, g, mod)
            return fp_split_equal_degree(g, d, mod, rng) + fp_split_equal_degree(q, d, mod, rng)

def factor_mod_prime(f, p, seed=7919):
    f = fp_norm(f, p)
    if f[-1] % p == 0:
        raise ValueError("prime divides leading coefficient")
    lc = f[-1]
    f = fp_norm([c * pow(lc, -1, p) % p for c in f], p)
    if not fp_squarefree_ok(f, p):
        raise ValueError("not squarefree mod p")
    if deg(f) <= 0:
        return []
    if fp_ddf_irreducible(f, p):
        return [f]
    rng = random.Random(seed + p)
    x = [0, 1]
    h = list(x)
    out = []
    rem = list(f)
    i = 1
    while deg(rem) > 0:
        h = fp_powmod(h, p, rem, p)
        g = fp_gcd(psub(h, x), rem, p)
        if deg(g) > 0:
            parts = fp_split_equal_degree(g, i, p, rng)
            out.extend(parts)
            rem, rr = fp_divmod(rem, pmul_list(parts), p)
            assert is_zero(rr)
        i += 1
        assert i < 100, "ddf loop runaway"
    return out
# ---------- Hensel lift (two factors) + classification ----------

def hensel_lift_two(f, G0, H0, p, lift_to):
    g, s, t = fp_xgcd(G0, H0, p)
    if deg(g) != 0:
        return None
    G = [int(c) for c in G0]
    H = [int(c) for c in H0]
    fz = [int(c) for c in strip(f)]
    Gm = [c % p for c in G]
    Hm = [c % p for c in H]
    sm = [c % p for c in s]
    tm = [c % p for c in t]
    mod = p
    while mod < lift_to:
        GH = pmul(G, H)
        n = max(len(fz), len(GH))
        E = []
        for i in range(n):
            fv = fz[i] if i < len(fz) else 0
            gv = GH[i] if i < len(GH) else 0
            if (fv - gv) % mod != 0:
                return None
            E.append(((fv - gv) // mod) % p)
        E = strip(E)
        _, S = fp_divmod(fp_mul(sm, E, p), Hm, p)
        _, T = fp_divmod(fp_mul(tm, E, p), Gm, p)
        if not is_zero(psub(E, fp_add(fp_mul(S, Gm, p), fp_mul(T, Hm, p), p))):
            return None
        nG = max(len(G), len(T))
        G = strip([(G[i] if i < len(G) else 0) + mod * (T[i] if i < len(T) else 0) for i in range(nG)])
        nH = max(len(H), len(S))
        H = strip([(H[i] if i < len(H) else 0) + mod * (S[i] if i < len(S) else 0) for i in range(nH)])
        mod *= p
    return (G, H)

def symmetric_mod(G, m):
    return strip([((c + m // 2) % m) - m // 2 for c in G])

def mignotte_lift_bound(f):
    f = strip(f)
    d = deg(f)
    H = max(abs(c) for c in f)
    return (2 ** d) * H

PRIMES = (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37)

def classify(f, primes=PRIMES, max_subsets=None):
    f = strip([int(c) for c in f])
    assert f[-1] == 1, "kernel handles monic polys"
    d = deg(f)
    if d <= 0:
        return {"verdict": "constant", "evidence": {}}
    roots = integer_roots(f)
    if roots:
        r = roots[0]
        lin = [-r, 1]
        ok, q = pdivides_int(lin, f)
        assert ok
        assert pmul(lin, q) == f, "self-certification failed"
        return {"verdict": "reducible",
                "evidence": {"via": "integer-root", "root": r, "factors": [lin, q], "check": True}}
    B = mignotte_lift_bound(f)
    tried = []
    for p in primes:
        try:
            facs = factor_mod_prime(f, p)
        except ValueError:
            continue
        tried.append({"p": p, "degrees": sorted(deg(g) for g in facs)})
        if len(facs) == 1:
            return {"verdict": "irreducible",
                    "evidence": {"via": "irreducible-mod-prime", "p": p}}
        r = len(facs)
        idx = list(range(r))
        cands = []
        for k in range(1, r):
            for S in combinations(idx, k):
                ds = sum(deg(facs[i]) for i in S)
                if ds > d // 2:
                    continue
                cands.append((ds, len(S), S))
        cands.sort(key=lambda t: (t[0], t[1]))
        if max_subsets:
            cands = cands[:max_subsets]
        for _ds, _n, S in cands:
                G0 = fp_norm(pmul_list([facs[i] for i in S]), p)
                H0, rem = fp_divmod(fp_norm(f, p), G0, p)
                if not is_zero(rem):
                    continue
                lift_to = p
                while lift_to <= 2 * B:
                    lift_to *= p
                lh = hensel_lift_two(f, G0, H0, p, lift_to)
                if lh is None:
                    continue
                G, _H = lh
                Gcand = symmetric_mod(G, lift_to)
                if deg(Gcand) <= 0 or deg(Gcand) >= d:
                    continue
                ok, _q = pdivides_int(Gcand, f)
                if ok:
                    assert pmul(Gcand, _q) == f, "self-certification failed"
                    return {"verdict": "reducible",
                            "evidence": {"via": "hensel-subset", "p": p, "subset": list(S),
                                       "factors": [Gcand, _q], "check": True}}
    return {"verdict": "undecided", "evidence": {"primes": tried, "subset_cap": max_subsets}}

# ---------- cuboid-conjecture instance generators (ascending coeffs) ----------
def P_au(a, u):
    a2, u2 = a * a, u * u
    return [u2*u2*a2*a2, 0, -6*a2*u2*(u2-a2), 0, a2*a2-4*a2*u2+u2*u2, 0, 6*(u2-a2), 0, 1]

def Q_pq(p, q):
    p2, q2 = p * p, q * q
    return [-q2**5 * p2**5 if False else -(q**10)*(p**10), 0,
            -(p**6)*(q**6)*(q2+2*p2)*(3*p2-2*q2), 0,
            -(p2)*(q2)*(q**8-14*p2*q**6+4*(p**4)*(q**4)+10*(p**6)*q2+p**8), 0,
            (q**8+10*p2*q**6+4*(p**4)*(q**4)-14*(p**6)*q2+p**8), 0,
            (2*q2+p2)*(3*q2-2*p2), 0, 1]

def P_abu(a, b, u):
    a2, b2, u2 = a*a, b*b, u*u
    c10 = 6*u2-2*a2-2*b2
    c8 = u2*u2+b2*b2+a2*a2+4*a2*u2+4*b2*u2-12*b2*a2
    c6 = 6*a2*a2*u2+6*u2*b2*b2-8*a2*b2*u2-2*u2*u2*a2-2*u2*u2*b2-2*a2*a2*b2-2*b2*b2*a2
    c4 = 4*u2*b2*b2*a2+4*a2*a2*u2*b2-12*u2*u2*a2*b2+u2*u2*a2*a2+u2*u2*b2*b2+a2*a2*b2*b2
    c2 = 6*a2*a2*u2*b2*b2-2*u2*u2*a2*a2*b2-2*u2*u2*a2*b2*b2
    c0 = u2*u2*a2*a2*b2*b2
    return [c0, 0, c2, 0, c4, 0, c6, 0, c8, 0, c10, 0, 1]

"""
Contract (honest by design):
  verdict "reducible"  => factors MULTIPLY OUT to f over Z (proof object).
  verdict "irreducible" => CERTAIN, witnessed by one prime p whose reduction
    is irreducible mod p (a reducible poly always factors mod p).
  verdict "undecided"  => factors mod every tried prime, but no lifted factor
    divides f over Z. NOT a claim either way; the sweep treats it as
    pass-through (revisit with more primes / larger bounds).
Single-prime Zassenhaus can miss a factor when p divides a resultant; the
multi-prime loop is the mitigation, and "undecided" is the honest output when
all primes miss. No verdict is ever asserted beyond its evidence.
Deterministic: all randomness seeded (seed + p).
"""
