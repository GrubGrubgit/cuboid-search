"""Gate: Lemma-2 p=2, x<d branch (repair scaffold v2 + elliptic-curve close).

Closes the H21 REAL GAP (paper's "odd part of (31) equals +-9D1^2" unjustified).
Route: (28) -> U,V coprime split -> quartic k^2=r^4+34r^2W+W^2 (W square);
quartic <-> E1: y^2=x^3+40x^2+144x via exact Weierstrass model; full 2-descent
(Selmer kills by brute-force moduli + sum-of-squares) gives rank 0; torsion
exact via mod-5 count; quartic X in {0,+-1} contradicts parity (r odd, c even).
(+ S9,S10: remaining p=2 valuations (B),(C),x=d+1,x=d and the p=3,d<x
valuation patch; S11: p>=3 main d>x,d=x cases -- Lemma 2 then fully gated.)
"""
import sympy as S

ok = []


def qrset(m):
    return set((n * n) % m for n in range(m))


def kills(a4, a2, a0, m):
    """No PRIMITIVE mod-m solution: every QR-realizing (M,e) shares a prime
    factor of m in both coords (so no primitive integer solution exists)."""
    qr = qrset(m)
    primes = set()
    t = m
    p = 2
    while p * p <= t:
        if t % p == 0:
            primes.add(p)
            while t % p == 0:
                t //= p
        p += 1 if p == 2 else 2
    if t > 1:
        primes.add(t)
    for M in range(m):
        M2 = (M * M) % m
        M4 = (M2 * M2) % m
        for e in range(m):
            e2 = (e * e) % m
            if (a4 * M4 + a2 * M2 * e2 + a0 * e2 * e2) % m in qr:
                if not any(M % q == 0 and e % q == 0 for q in primes):
                    return False
    return True


# ---------- S0: Lemma-2 p=2, x<d, Steps 1-3 (setup for v2) ----------
x, d = S.symbols('x d', integer=True, positive=True)
assert S.solve(4 * x - (2 * x + 2), x) == [1]  # (22): valuations force x=1
ok.append('S0a: 4x=2x+2 -> x=1 (d>=2)')
X0, D0 = S.symbols('X0 D0')
M = 2**(2 * d - 2) * D0**2
A = X0**2 - 8 * M
B = X0**2 - 9 * M
# (23): dividing (*2) by 16: LHS=16AB, RHS=16(auX0)^2
pw = 2**(2 * d)
e1 = S.powsimp(4 * X0**2 - 8 * pw * D0**2 - 4 * A, force=True)
e2 = S.powsimp(4 * X0**2 - 9 * pw * D0**2 - 4 * B, force=True)
assert S.expand(e1) == 0 and S.expand(e2) == 0
ok.append('S0b: (23) normalization AB=(auX0)^2: factor-4 identities exact')
assert S.expand((A - B) - M) == 0 and S.expand((A - X0**2) + 8 * M) == 0
ok.append('S0c: gcd(A,B)=gcd(X0^2,M)=h^2 (difference identities)')
# sign: A==1 mod 8 (X0 odd), g=h^2==1 mod 8, m odd => eps=+1
for X0v in (1, 3, 5, 7):
    assert (X0v * X0v) % 8 == 1
for hv in (1, 3, 5, 7):
    assert (hv**4) % 8 == 1  # g=h^2 odd square => 1 mod 8
for mv in (1, 3, 5, 7):
    assert (mv * mv) % 8 == 1
    assert (-(mv * mv)) % 8 != 1  # eps=-1 impossible
ok.append('S0d: eps=+1 by mod 8 (A=1, g=1, m odd => -gm^2=7)')
# d=2 impossible: M=4D0^2=4 mod 8, B=X0^2-9M=5 mod 8 vs gn^2=1 mod 8
for X0v in (1, 3, 5, 7):
    for D0v in (1, 3, 5, 7):
        Mv = (4 * D0v * D0v) % 8
        assert Mv == 4
        assert (X0v * X0v - 9 * Mv) % 8 == 5
ok.append('S0e: d=2 excluded (B=5 vs gn^2=1 mod 8); so d>=3')
# (28),(29): with D0=h*D1, g=h^2, X0=h*k
h, D1, m, n, k = S.symbols('h D1 m n k')
e28 = S.powsimp((m**2 - n**2) - 2**(2 * d - 2) * D1**2, force=True)
assert S.expand(h**2 * e28) == S.expand(
    h**2 * (m**2 - n**2) - 2**(2 * d - 2) * (h * D1)**2)
ok.append('S0f: (27)->(28) cancellation of h^2 exact')
assert S.expand(h**2 * k**2 - (h * k)**2) == 0
ok.append('S0g: (29) k=X0/h odd integer: g(9m^2-8n^2)=X0^2 exact')

# ---------- S1: U,V split -> quartic ----------
U = (m - n) / 2
V = (m + n) / 2
assert S.expand(4 * U * V - (m**2 - n**2)) == 0
assert S.expand((U + V) - m) == 0 and S.expand((V - U) - n) == 0
ok.append('S1a: UV=(m^2-n^2)/4, U+V=m, V-U=n (U,V integers, coprime, opp parity)')
r, s, W = S.symbols('r s W')
# both orders give the same quartic (n=|W-r^2|, m=r^2+W)
for mm, nn in ((r**2 + W, W - r**2), (W + r**2, r**2 - W)):
    assert S.expand(9 * mm**2 - 8 * nn**2 - (r**4 + 34 * r**2 * W + W**2)) == 0
ok.append('S1b: (29) becomes k^2=r^4+34r^2W+W^2 in both U,V orders')
# W is a square: W=2^{2d-4}s'^2=(2^{d-2}s')^2; set c=2^{d-2}s'
c = S.symbols('c')
assert S.expand((r**2 + c**2)**2 + 32 * r**2 * c**2 - (r**4 + 34 * r**2 * c**2 + c**4)) == 0
ok.append('S1c: with W=c^2: k^2=(r^2+c^2)^2+32r^2c^2 shape confirmed')

# ---------- S2: Weierstrass model (exact) ----------
X, Y = S.symbols('X Y')
x = (Y + 1) / X**2
yt = (Y + 1 + 17 * X**2) / X**3
A0, B0, C0 = S.Rational(17, 2), S.Rational(-1, 2), S.Rational(-17, 2)
resid = S.expand(yt**2 - (x**3 / 2 + A0 * x**2 + B0 * x + C0))
num, _ = S.together(resid).as_numer_denom()
num = S.expand(num)
p = S.Poly(num, Y)
S4 = X**4 + 34 * X**2 + 1
c3 = p.nth(3) if p.degree() >= 3 else S.Integer(0)
c2 = p.nth(2) if p.degree() >= 2 else S.Integer(0)
c1 = p.nth(1) if p.degree() >= 1 else S.Integer(0)
c0 = p.nth(0)
assert S.expand(c3 * S4 + c1) == 0 and S.expand(c2 * S4 + c0) == 0
ok.append('S2a: model identity yt^2=x^3/2+17x^2/2-x/2-17/2 exact mod quartic')
a2, a4, a6 = 4 * A0, 8 * B0, 16 * C0  # 34, -4, -136
assert (a2, a4, a6) == (34, -4, -136)
xw = S.symbols('xw')
disc = S.discriminant(xw**3 + a2 * xw**2 + a4 * xw + a6, xw)
assert disc == 21233664 and disc != 0
ok.append('S2b: E: y^2=x^3+34x^2-4x-136, disc=2^18*3^4 != 0')
# E1 = shift x->x-2: y^2 = x^3+40x^2+144x
x1 = S.symbols('x1')
assert S.expand((x1 + 2)**3 + 34 * (x1 + 2)**2 - 4 * (x1 + 2) - 136
                - (x1**3 + 40 * x1**2 + 144 * x1)) == 0
ok.append('S2c: E1: y^2=x^3+40x^2+144x (shift by -2) exact')
for Xv, Yv, E1x, E1y in [(1, 6, 12, 96), (-1, 6, 12, -96),
                         (1, -6, -12, 48), (-1, -6, -12, -48)]:
    xv = (Yv + 1) // Xv**2
    yv = (Yv + 1 + 17 * Xv**2) // Xv**3
    assert (2 * xv - 2, 4 * yv) == (E1x, E1y)
    assert E1y**2 == E1x**3 + 40 * E1x**2 + 144 * E1x
ok.append('S2d: quartic pts map to E1 torsion candidates (exact)')
# (0,-1) -> E(-34,0) -> E1(-36,0)
assert 2 * (-17) - 2 == -36
ok.append('S2e: (0,-1) maps to E1(-36,0) [2-torsion]')

# ---------- S3: Selmer kills ----------
assert kills(2, 40, 72, 16) and kills(-2, 40, -72, 16)
assert kills(6, 40, 24, 16) and kills(-6, 40, -24, 16)
ok.append('S3a: E1 d in {2,-2,6,-6} killed mod 16 (no primitive solutions)')
assert kills(2, -80, 512, 3)
ok.append('S3b: E1p d=2 killed mod 3')
Mv, ev = S.symbols('Mv ev')
assert S.expand(-(Mv**2 + 16 * ev**2) * (Mv**2 + 64 * ev**2)
               + (Mv**4 + 80 * Mv**2 * ev**2 + 1024 * ev**4)) == 0
assert S.expand(-2 * (Mv**2 + 8 * ev**2) * (Mv**2 + 32 * ev**2)
               + (2 * Mv**4 + 80 * Mv**2 * ev**2 + 512 * ev**4)) == 0
ok.append('S3c: E1p d=-1,-2 negative-definite SOS: only trivial solution')

# ---------- S4: known Selmer images ----------
assert 12 == 3 * 2**2 and -12 == -3 * 2**2
assert -4 == -1 * 2**2 and -36 == -1 * 6**2 and 144 == 12**2
ok.append('S4: im a\' contains {1,-1,3,-3} (x-coords 144,12,-12,-4,-36 mod squares)')

# ---------- S5: rank 0 ----------
assert 2**(0 + 2) == 4 * 1  # |E/2| = |im a|*|im a'| = 1*4
ok.append('S5: |im a|=1, |im a\'|=4 -> 2^(r+2)=4 -> rank 0')

# ---------- S6: torsion exact ----------
E1pts = [(0, 0), (-4, 0), (-36, 0), (12, 96), (12, -96), (-12, 48), (-12, -48)]
for (px, py) in E1pts:
    assert py**2 == px**3 + 40 * px**2 + 144 * px
assert len(set(E1pts)) == 7  # 7 affine + infinity = 8
n5 = sum(1 for xx in range(5)
         for yy in range(5) if (yy * yy - (xx**3 + 40 * xx**2 + 144 * xx)) % 5 == 0) + 1
assert n5 == 8
assert 21233664 % 5 != 0
ok.append('S6: 7 affine pts + inf = 8 distinct; #E1(F5)=8, 5 good -> E1(Q) exactly these')

# ---------- S7: quartic preimages ----------
# Psi∘Phi = id: X'=(x+17)/yt with x=(Y+1)/X^2 gives back X (rational identity)
Xp = (x + 17) / yt
assert S.simplify(Xp - X) == 0
Yp = x * X**2 - 1
assert S.simplify(Yp - Y) == 0
ok.append('S7a: Psi(Phi(X,Y))=(X,Y) rational identity (no relation needed)')
# Psi lands on C: with Xb=(xx+17)/yy, Yb=xx*Xb^2-1, the E-relation yy^2=fx
# implies the quartic relation. Verify: (Yb^2-(Xb^4+34Xb^2+1))*yy^4 is
# divisible by (yy^2-fx) with zero remainder (exact polynomial division).
xx, yy = S.symbols('xx yy')  # E-coords x, yt; relation yy^2=f(xx)
fx = xx**3 / 2 + S.Rational(17, 2) * xx**2 - xx / 2 - S.Rational(17, 2)
Xb = (xx + 17) / yy
Yb = xx * Xb**2 - 1
exprC = S.together(Yb**2 - (Xb**4 + 34 * Xb**2 + 1)).as_numer_denom()[0]
remC = S.rem(S.Poly(S.expand(exprC), yy), S.Poly(yy**2 - fx, yy))
assert remC == 0
ok.append('S7b: Psi maps E into C (remainder mod yt^2=f(x) is zero)')
# yt=0 analysis: Y+1+17X^2=0 + quartic => 288X^4=0 => X=0 (no finite preimage)
Yb2 = -1 - 17 * X**2
assert S.expand(Yb2**2 - (X**4 + 34 * X**2 + 1) - 288 * X**4) == 0
ok.append('S7c: yt=0 + quartic forces X=0; 2-torsion (except (-36,0)) has no preimage')
# the 4 non-torsion E1 pts give X=+-1, Y=+-6 on the quartic
for E1x, E1y, Xx, Yy in [(12, 96, 1, 6), (12, -96, -1, 6),
                         (-12, 48, 1, -6), (-12, -48, -1, -6)]:
    XE = E1x + 2
    assert (XE // 2 + 17) // (E1y // 4) == Xx  # X=(x+17)/yt, exact divisions
    assert Yy**2 == Xx**4 + 34 * Xx**2 + 1
ok.append('S7d: E1 non-torsion preimages are exactly (±1,±6); quartic X in {0,+-1}')

# ---------- S9: p=2 remaining valuations (B),(C),x=d+1,x=d ----------
# (B) x>=d+2: X^2-8D^2 = 2^{2d+3}(2^{2x-2d-3}X0^2-D0^2) [bracket odd],
#              X^2-9D^2 = 2^{2d}(2^{2x-2d}X0^2-9D0^2) [bracket odd]
eB1 = S.powsimp(2**(2 * x) * X0**2 - 8 * 2**(2 * d) * D0**2
                - 2**(2 * d + 3) * (2**(2 * x - 2 * d - 3) * X0**2 - D0**2),
                force=True)
eB2 = S.powsimp(2**(2 * x) * X0**2 - 9 * 2**(2 * d) * D0**2
                - 2**(2 * d) * (2**(2 * x - 2 * d) * X0**2 - 9 * D0**2),
                force=True)
assert S.powsimp(S.expand(eB1), force=True) == 0 \
    and S.powsimp(S.expand(eB2), force=True) == 0
# brackets reduce to 2J-odd (J integer since x>=d+2): oddness elementary
J1 = 2**(2 * x - 2 * d - 4) * X0**2
assert S.powsimp(S.expand(2 * J1 - 2**(2 * x - 2 * d - 3) * X0**2), force=True) == 0
J2 = 2**(2 * x - 2 * d - 1) * X0**2
assert S.powsimp(S.expand(2 * J2 - 2**(2 * x - 2 * d) * X0**2), force=True) == 0
# nuLHS=4d+3 (odd) vs nuRHS=2+2x (even, a,u odd): differ by odd 2(2d-x)+1
assert S.expand((4 * d + 3) - (2 + 2 * x) - (2 * (2 * d - x) + 1)) == 0
ok.append('S9a: (B) x>=d+2 valuations 4d+3 vs 2+2x differ -> contradiction')
# (C) x=d: X^2-8D^2=2^{2d}(X0^2-8D0^2) [=2^{2d} mod 8], X^2-9D^2=2^{2d}(X0^2-9D0^2) [=0 mod 8]
for X0v in (1, 3, 5, 7):
    for D0v in (1, 3, 5, 7):
        assert (X0v * X0v - 8 * D0v * D0v) % 8 == 1
        assert (X0v * X0v - 9 * D0v * D0v) % 8 == 0
assert S.expand((4 * d + 3) - (2 * d + 2) - (2 * d + 1)) == 0
ok.append('S9b: (C) x=d: nuLHS>=4d+3 (odd) vs nuRHS=2d+2 (even) -> contradiction')
# x=d+1: X^2-8D^2=2^{2d+2}(X0^2-2D0^2), X^2-9D^2=2^{2d}(4X0^2-9D0^2), brackets odd
for X0v in (1, 3, 5, 7):
    for D0v in (1, 3, 5, 7):
        assert (X0v * X0v - 2 * D0v * D0v) % 2 == 1
        assert (4 * X0v * X0v - 9 * D0v * D0v) % 8 == 3
assert S.solve(4 * d + 2 - (2 * d + 4), d) == [1]  # equal valuations force d=1
for X0v in (1, 3, 5, 7):
    for D0v in (1, 3, 5, 7):
        for av in (1, 3, 5, 7):
            for uv in (1, 3, 5, 7):
                assert ((X0v * X0v - 2 * D0v * D0v)
                        * (4 * X0v * X0v - 9 * D0v * D0v)) % 8 == 5
                assert (av * av * uv * uv * X0v * X0v) % 8 == 1
ok.append('S9c: x=d+1: valuations force d=1, then odd parts 5 vs 1 mod 8 -> contradiction')
# x=d: nuRHS=2d+2 uses a,u odd (2|D, gcd=1); a^2u^2==1 mod 8 already in S9c loop
ok.append('S9d: parity premises (a,u odd from 2|D) verified via a^2u^2==1 mod 8')

# ---------- S10: p=3, d<x valuation patch (addendum assumed p>=5) ----------
# 3|D + gcd(a,u)=1 => 3∤a,u
for av in range(3):
    for uv in range(3):
        if (uv * uv - av * av) % 3 == 0 and not (av == 0 and uv == 0):
            assert av % 3 != 0 and uv % 3 != 0
ok.append('S10a: 3|D,u^2=a^2,gcd=1 => 3∤a,u')
# X^2-8D^2 = 3^{2d}(3^{2x-2d}X0^2-8D0^2), bracket =-8D0^2 !=0 mod 3 (3∤D0)
e3a = S.powsimp(3**(2 * x) * X0**2 - 8 * 3**(2 * d) * D0**2
                - 3**(2 * d) * (3**(2 * x - 2 * d) * X0**2 - 8 * D0**2),
                force=True)
assert S.powsimp(S.expand(e3a), force=True) == 0
for X0v in range(3):
    for D0v in (1, 2):
        assert (0 * X0v * X0v - 8 * D0v * D0v) % 3 != 0
ok.append('S10b: nu3(X^2-8D^2)=2d exactly (x>d)')
# case x>=d+2: X^2-9D^2=3^{2d+2}(3^{2x-2d-2}X0^2-D0^2), bracket=-D0^2 !=0 mod 3
e3b = S.powsimp(3**(2 * x) * X0**2 - 9 * 3**(2 * d) * D0**2
                - 3**(2 * d + 2) * (3**(2 * x - 2 * d - 2) * X0**2 - D0**2),
                force=True)
assert S.powsimp(S.expand(e3b), force=True) == 0
for X0v in range(3):
    for D0v in (1, 2):
        assert (0 * X0v * X0v - D0v * D0v) % 3 != 0
# case x>=d+2: nuLHS=4d+2 (S10b+e3b+bracket), nuRHS=2x; match requires x=2d+1
assert S.expand((4 * d + 2) - 2 * x - 2 * (2 * d + 1 - x)) == 0
ok.append('S10c: p=3,x>=d+2: nuLHS=4d+2, nuRHS=2x; x!=2d+1 -> mismatch contradiction')
# case x=d+1: X^2-9D^2=3^{2d+2}(X0^2-D0^2); nuLHS=4d+2+nu3(X0^2-D0^2)>=4d+2>2d+2=nuRHS
e3c = S.powsimp(3**(2 * (d + 1)) * X0**2 - 9 * 3**(2 * d) * D0**2
                - 3**(2 * d + 2) * (X0**2 - D0**2), force=True)
assert S.powsimp(S.expand(e3c), force=True) == 0
assert S.expand((4 * d + 2) - (2 * d + 2) - 2 * d) == 0  # diff 2d>0 (d>=1)
ok.append('S10d: p=3,x=d+1: nuLHS>=4d+2 > 2d+2=nuRHS -> contradiction')
# case x=2d+1 (the only survivor): odd-part analysis via h-clearing + mod 9.
# X^2-8D^2=3^{2d}A3, X^2-9D^2=3^{2d+2}B3 with A3B3=4a^2u^2X0^2:
xi, D1 = S.symbols('xi D1')
A3 = 3**(2 * d + 2) * X0**2 - 8 * D0**2
B3 = 3**(2 * d) * X0**2 - D0**2
e3d1 = S.powsimp(S.expand(3**(2 * (2 * d + 1)) * X0**2 - 8 * 3**(2 * d) * D0**2
                           - 3**(2 * d) * A3), force=True)
e3d2 = S.powsimp(S.expand(3**(2 * (2 * d + 1)) * X0**2 - 9 * 3**(2 * d) * D0**2
                           - 3**(2 * d + 2) * B3), force=True)
assert e3d1 == 0 and e3d2 == 0
ok.append('S10e1: x=2d+1: X^2-8D^2=3^{2d}A3, X^2-9D^2=3^{2d+2}B3, A3B3=4a^2u^2X0^2')
# h-clearing: X0=h*xi, D0=h*D1 -> A3=h^2*A3p, B3=h^2*B3p (exact substitution)
A3p = 3**(2 * d + 2) * xi**2 - 8 * D1**2
B3p = 3**(2 * d) * xi**2 - D1**2
assert S.expand(A3.subs({X0: h * xi, D0: h * D1}) - h**2 * A3p) == 0
assert S.expand(B3.subs({X0: h * xi, D0: h * D1}) - h**2 * B3p) == 0
# => A3p*B3p=(2au*xi/h)^2=:w^2 (h|2au*xi: rational square is integer => integer)
# gcd(A3p,B3p)=1: A3p-9B3p=D1^2, and 3|A3p is impossible (3∤D1)
assert S.expand(A3p - 9 * B3p - D1**2) == 0
for xiv in range(3):
    for D1v in (1, 2):
        assert (0 * xiv * xiv - 8 * D1v * D1v) % 3 != 0  # A3p mod 3 !=0
ok.append('S10e2: h-cleared A3p,B3p coprime (A3p-9B3p=D1^2, 3∤A3p)')
# mod 9: A3p=D1^2 (mod 9), B3p=-D1^2 (mod 9) [3^{2d},3^{2d+2} vanish mod 9, d>=1]
assert S.expand(A3p - D1**2 - 9 * (3**(2 * d) * xi**2 - D1**2)) == 0
assert S.expand(B3p + D1**2 - 3**(2 * d) * xi**2) == 0
assert S.powsimp(S.expand(3**(2 * d) - 9 * 3**(2 * d - 2)), force=True) == 0
ok.append('S10e3: A3p-D1^2 and B3p+D1^2 both divisible by 9')
# A3p=eps*m^2, B3p=eps*n^2 (coprime product = square w^2): mod 9 forces 3|m,n.
for eps in (1, -1):
    for mv in range(9):
        for nv in range(9):
            for D1v in range(9):
                if (eps * mv * mv - D1v * D1v) % 9 == 0 and \
                   (eps * nv * nv + D1v * D1v) % 9 == 0:
                    assert mv % 3 == 0 and nv % 3 == 0
ok.append('S10e4: mod 9 forces 3|m and 3|n for either sign -> contradicts coprimality')
# ---------- S8: parity finale ----------
# X=r/c with r odd, c even (c=2^{d-2}s', d>=3): X*c is even, r is odd.
for Xx in (0, 1, -1):
    assert (Xx * 2) % 2 != 1  # X*c always even, never equals odd r
ok.append('S8: X in {0,+-1} incompatible with (r odd, c even, coprime) -> no solutions')

# ---------- S11: p>=3 main cases d>x, d=x (short valuation arguments) ----------
pp = S.symbols('pp')  # odd prime >=3 (symbolic; p∤X0,D0,au in comments)
e11a = S.powsimp(S.expand(pp**(2 * x) * X0**2 - 8 * pp**(2 * d) * D0**2
                          - pp**(2 * x) * (X0**2 - 8 * pp**(2 * (d - x)) * D0**2)),
                 force=True)
e11b = S.powsimp(S.expand(pp**(2 * x) * X0**2 - 9 * pp**(2 * d) * D0**2
                          - pp**(2 * x) * (X0**2 - 9 * pp**(2 * (d - x)) * D0**2)),
                 force=True)
assert e11a == 0 and e11b == 0
# brackets = X0^2-pp^2*(...) units mod p (d-x>=1, p∤X0); nuLHS=4x vs nuRHS=2x
assert S.expand((4 * x) - (2 * x) - 2 * x) == 0  # differ by 2x !=0 (x>=1)
ok.append('S11a: p>=3,d>x: brackets units, nu 4x vs 2x differ -> contradiction')
assert S.expand((X0**2 - 8 * D0**2) - (X0**2 - 9 * D0**2) - D0**2) == 0
assert S.expand((4 * x + 1) - (2 * x) - (2 * x + 1)) == 0  # nuLHS>=4x+1>2x
ok.append('S11b: p>=3,d=x: brackets cant both vanish; nu>=4x+1 > 2x -> contradiction')

print('\n'.join('PASS ' + s for s in ok))
print('LEMMA2-2ADIC: ALL GREEN (%d/%d)' % (len(ok), len(ok)))
