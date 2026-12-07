
# Lemma-169-coprime: G == 0 mod 13; extends iff G == 0 mod 169 (2026-12-07, residue-PROVEN, novelty UNVERIFIED)
Every mod-169 Euler residue with all edges coprime to 13 has g^2 == 0 mod 13,
and extends iff g^2 == 0 mod 169 (i.e. valuation >= 2; v(g^2)=1 never occurs here).
Evidence: tests/test_169_coprime.py EXIT 0 (mod-13 cube: all Euler have total 0;
169 cube: 210912 Euler, all G==0 mod 13, 16224 extend exactly the G==0 mod 169 ones).
Human proof of the mod-13 combinatorial fact is OPEN (residue proof by 216-case
exhaustion stands). The extend<=G==0 direction is valuation-triviality.
Status: proven at residue level. Novelty unchecked.
