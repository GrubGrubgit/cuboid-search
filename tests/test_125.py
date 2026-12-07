"""Lemma-125 gate: (0,0,1) residues extend mod 125 iff s != a2 (mod 125).
Stuck keys are exactly (25,25),(100,100) -> v5(g2)=1 -> non-square.
Exhaustive over 125^3; exits nonzero on any deviation."""
import sys
m = 125
sq = set((x * x) % m for x in range(m))
def v5(x):
    if x == 0:
        return 9
    v = 0
    while x % 5 == 0 and v < 4:
        x //= 5; v += 1
    return v
ext_keys = set(); stuck_keys = set()
n = 0
for a in range(m):
  a2 = (a*a) % m
  for b in range(m):
    if (a2 + b*b) % m not in sq: continue
    bb = (b*b) % m
    for c in range(m):
      if (bb+c*c) % m not in sq: continue
      if (a2+c*c) % m not in sq: continue
      if sorted((v5(a), v5(b), v5(c))) != [0,0,1]: continue
      n += 1
      xs = (a,b,c)
      i = 0 if v5(a)==1 else (1 if v5(b)==1 else 2)
      s = (xs[(i+1)%3]**2 + xs[(i+2)%3]**2) % m
      key = (s, (xs[i]*xs[i]) % m)
      if (a2+bb+c*c) % m in sq: ext_keys.add(key)
      else: stuck_keys.add(key)
mixed = ext_keys & stuck_keys
print("n", n, "ext-keys", len(ext_keys), "stuck-keys", sorted(stuck_keys), "mixed", len(mixed))
ok = (not mixed) and stuck_keys == {(25,25),(100,100)} and all(s != a for s,a in ext_keys)
print("PASS lemma-125-biconditional" if ok else "FAIL lemma-125-biconditional")
sys.exit(0 if ok else 1)
