# L0 recon (2026-12-07) — perfect cuboid search, phone feasibility
Source: en.wikipedia.org/wiki/Perfect_cuboid (fetched 2026-12-07, rev 1363084020).
Status: OPEN (as of Mar 2020: no example found, no nonexistence proof).
Exhaustive bounds (if one exists): odd edge > 2.5e13, smallest edge > 5e11,
space diagonal > 9e15. => Direct exhaustive edge-scanning is NOT a phone lane.
Known modular obstructions: parity pattern (odd: 1 edge + 2 face diags + space
diag; /4: 1 edge + 1 face diag; /16: 1 edge); divisibility by 3 (two edges, one
by 9), 5, 7, 11, 19 on edges; 13 on edge-or-spacediag; 17, 29, 37 on
edge-or-facediag-or-spacediag; space diagonal not prime power nor product of
two primes; its prime divisors all = 1 mod 4.
Three cuboid conjectures (degrees 8/10/12 in t, integer params): if all true,
no perfect cuboids. Each is a universal irreducibility claim => ONE reducible
instance disproves a conjecture (publishable). Lane A: scan small coprime
params for reducible instances. Lane B: parametric almost-perfect families,
test rationality of 7th length. Lane C: machine-search new modular obstructions.
Phone bench (this device, python3 3.14.8 stdlib, math.isqrt): 200k
face-diagonal checks in 0.17s (~1.2M/s single-thread). No sympy; pure stdlib.
Disk: 16G avail (above 6GB floor).
