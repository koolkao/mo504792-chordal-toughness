"""Checks that use the exhaustive component profiles written by profile.c (no SAT).

A profile of X_m lists maxc[s] = max c(X_m - S) over all S with |S| = s (all 2^(6m) subsets enumerated).
  1. (F3) D_t(X_m) = max_S (t c(X_m - S) - |S|) = t + m max(0, 2t - 3), exactly (rational arithmetic), for
     t = j/20, j = 1..80 (0 < t <= 4), for every X_m whose profile is given.
  2. tau >= 3/2 for G39 = K_3 v (X_3 u X_3) and G34 = K_3 v (X_5 u K_1), exhaustively. This uses one observation:
     a set S with c(G - S) >= 2 contains T = V(K_3), since a surviving vertex of T is adjacent to every other
     survivor. Then G - S is the disjoint union of the parts minus S, so c(G - S) <= maxc_1[s_1] + maxc_2[s_2]
     with equality attainable, and tau(G) >= 3/2 iff 3 + s_1 + s_2 >= (3/2)(maxc_1[s_1] + maxc_2[s_2]) for all
     s_1, s_2 with maxc_1[s_1] + maxc_2[s_2] >= 2. The minimum ratio found is printed (it is 3/2, at S = T).
The profiles are of graphs.X(m); check_basic.py checks that data/G39.g6 and data/G34.g6 are exactly the graphs
built from these blocks, so the two checks together concern the published graphs.
usage: python3 check_profile.py PROFILE_DIR [--require 1,2,3,4,5]   (files prof_X<m>.txt; X3 and X5 needed for 2)
"""
import os, sys
from fractions import Fraction as F

d = sys.argv[1]
ok = True


def load(m):
    """Strict parser: header n=6m, then exactly the rows s=0..6m in order, each with 0 <= maxc <= 6m - s."""
    p = os.path.join(d, f'prof_X{m}.txt')
    if not os.path.exists(p):
        return None
    lines = [l.split() for l in open(p) if l.strip()]
    if lines[0] != [f'n={6 * m}'] or len(lines) != 6 * m + 2:
        sys.exit(f'{p}: bad header or row count')
    best = {}
    for k, row in enumerate(lines[1:]):
        if len(row) != 2 or row[0] != f's={k}' or not row[1].startswith('maxc='):
            sys.exit(f'{p}: malformed row {row}')
        c = int(row[1][5:])
        if not 0 <= c <= 6 * m - k:
            sys.exit(f'{p}: impossible value {row}')
        best[k] = c
    if best[0] != 1 or best[6 * m] != 0:
        sys.exit(f'{p}: endpoints wrong (X_m is connected; S = V leaves nothing)')
    return best


profiles = {m: load(m) for m in range(1, 7) if load(m) is not None}
need = [int(x) for x in sys.argv[sys.argv.index('--require') + 1].split(',')] if '--require' in sys.argv else []
for m in need:
    if m not in profiles:
        print(f'missing required profile prof_X{m}.txt')
        ok = False
print('1. D_t(X_m) = t + m max(0, 2t - 3) for t = j/20, j = 1..80')
for m, best in profiles.items():
    bad = [j for j in range(1, 81)
           if max(F(j, 20) * c - s for s, c in best.items()) != F(j, 20) + m * max(F(0), 2 * F(j, 20) - 3)]
    print(f'   X_{m} (n = {6 * m}, all 2^{6 * m} subsets): {"ok" if not bad else "FAIL at j = " + str(bad)}')
    ok &= not bad

print('2. tau >= 3/2 by combining exhaustive profiles (S contains T)')
K1 = {0: 1, 1: 0}
for name, parts in [('G39', [3, 3]), ('G34', [5, 'K1'])]:
    P = [K1 if x == 'K1' else profiles.get(x) for x in parts]
    if any(p is None for p in P):
        print(f'   {name}: profile missing, skipped')
        ok = False
        continue
    worst = None
    for s1, c1 in P[0].items():
        for s2, c2 in P[1].items():
            if c1 + c2 >= 2:
                r = F(3 + s1 + s2, c1 + c2)
                worst = r if worst is None or r < worst else worst
    good = worst == F(3, 2)
    print(f'   {name}: min |S|/c(G - S) over all cutsets = {worst} {"ok" if good else "FAIL"}')
    ok &= good
print('ALL OK' if ok else 'FAILURES')
sys.exit(0 if ok else 1)
