"""Which rationals in (3/2, 7/4) are already toughness values of Bauer-Broersma-Veldman's chordal graphs?

BBV (2000, p. 321) state that their chordal graph K_l v X_m (in our notation) has toughness (l + 3m)/(2m + 1) for
l >= 2, and is non-Hamiltonian for m >= 2l + 1 (their Remark 1). In lowest terms such a value has an odd
denominator (it divides 2m + 1). Conversely, for t = a/b in lowest terms with b odd and 3/2 < t < 7/4, the
equation l = m(2t - 3) + t has integer solutions m in an arithmetic progression (2a - 3b is invertible mod b), and
m >= 2l + 1 holds once m(7 - 4t) >= 2t + 1. This script finds and prints the least such (l, m) for every a/b with b <= B and
reports that none is found when b is even. (None can exist for even b: the reduced denominator of (l+3m)/(2m+1)
divides 2m + 1, which is odd. The search for even b is only a consistency check.)
So the rationals in (3/2, 7/4) that are new here are exactly those with even denominator; t = 3/2 is the
boundary case (l = 3/2 is not an integer).
usage: python3 bbv_values.py [B]   (default 30)
"""
import sys
from fractions import Fraction as F
from math import gcd

B = int(sys.argv[1]) if len(sys.argv) > 1 else 30
lo, hi = F(3, 2), F(7, 4)
ok = True
rows = []
for b in range(1, B + 1):
    for a in range(1, 2 * b):
        t = F(a, b)
        if gcd(a, b) != 1 or not lo < t < hi:
            continue
        mmax = int((2 * t + 1) / (7 - 4 * t)) + 2 * b + 2   # covers a full residue period beyond the threshold
        sol = None
        for m in range(1, mmax + 1):
            l = m * (2 * t - 3) + t
            if l.denominator == 1 and l >= 2 and m >= 2 * l + 1:
                assert F(int(l) + 3 * m, 2 * m + 1) == t
                sol = (int(l), m)
                break
        if (sol is not None) != (b % 2 == 1):
            ok = False
        rows.append((b, t, sol))
odd = [r for r in rows if r[0] % 2]
even = [r for r in rows if r[0] % 2 == 0]
print(f'rationals a/b in (3/2, 7/4), lowest terms, b <= {B}: {len(rows)}')
print(f'  odd b : {len(odd)}, BBV parameters found for {sum(r[2] is not None for r in odd)}')
print(f'  even b: {len(even)}, BBV parameters found for {sum(r[2] is not None for r in even)}')
for b, t, sol in sorted(rows, key=lambda r: r[1]):
    print(f'    t = {t}: ' + (f'BBV K_{sol[0]} v X_{sol[1]}' if sol else 'not a BBV value (even denominator)'))
print('ALL OK' if ok else 'FAILURES')
sys.exit(0 if ok else 1)
