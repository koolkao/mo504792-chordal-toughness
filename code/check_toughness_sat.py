"""tau(G) >= 3/2 for the examples, by SAT, directly from the graph (no use of the join lemma).

For c = 2..alpha(G), the formula TOUGH(G, c, K) says: there is a set S with |S| <= K and a partition of V(G) - S
into c nonempty classes with no edge between different classes. That holds iff some S with |S| <= K has
c(G - S) >= c (merge components into c classes). With K = floor((3c - 1)/2), i.e. |S| < 3c/2, UNSAT for every
c = 2..alpha(G) proves |S| >= (3/2) c(G - S) for every S with c(G - S) >= 2, i.e. tau(G) >= 3/2
(c(G - S) <= alpha(G) because one vertex from each component gives an independent set).
Together with S = T (|S| = 3, two components; check_basic.py) this gives tau(G) = 3/2.

Encoding (variables s_i "i in S", y_ij "i in class j"):
  each vertex is in S or in exactly one class, not both; each class is nonempty;
  edge ik: y_ij and not s_k imply y_kj;
  symmetry breaking (classes ordered by their least vertex): y_ij false for j > i; y_ij (j > 0) implies
  y_hj-1 for some h < i;
  |S| <= K by a sequential counter (Sinz 2005).
Controls: satisfiable instances whose model is decoded and checked by networkx.

usage: python3 check_toughness_sat.py [--proofs DIR]   (with --proofs: write each UNSAT formula and a DRAT proof)
       python3 check_toughness_sat.py --write-cnfs DIR (only write the 24 formulas, as certify.sh does to compare)
"""
import itertools, os, sys, tempfile
TMP = tempfile.TemporaryDirectory()   # removed at exit
import networkx as nx
from common import example, cadical, write_cnf, components
import graphs


def tough_cnf(g, c, K):
    V = sorted(g.nodes)
    n = len(V)
    idx = {v: i for i, v in enumerate(V)}
    nv = [0]

    def new():
        nv[0] += 1
        return nv[0]
    s = [new() for _ in range(n)]
    y = [[new() for _ in range(c)] for _ in range(n)]
    cl = []
    for i in range(n):
        cl.append([s[i]] + y[i])
        cl += [[-s[i], -y[i][j]] for j in range(c)]
        cl += [[-y[i][j], -y[i][k]] for j, k in itertools.combinations(range(c), 2)]
    for a, b in g.edges:
        i, k = idx[a], idx[b]
        for j in range(c):
            cl.append([-y[i][j], s[k], y[k][j]])
            cl.append([-y[k][j], s[i], y[i][j]])
    cl += [[y[i][j] for i in range(n)] for j in range(c)]
    for i in range(n):
        cl += [[-y[i][j]] for j in range(i + 1, c)]
        cl += [[-y[i][j]] + [y[h][j - 1] for h in range(i)] for j in range(1, c)]
    if K < n:
        if K == 0:
            cl += [[-s[i]] for i in range(n)]
        else:
            r = [[new() for _ in range(K)] for _ in range(n)]
            for i in range(n):
                cl.append([-s[i], r[i][0]])
                if i > 0:
                    cl += [[-r[i - 1][k], r[i][k]] for k in range(K)]
                    cl += [[-s[i], -r[i - 1][k - 1], r[i][k]] for k in range(1, K)]
                    cl.append([-s[i], -r[i - 1][K - 1]])
    return nv[0], cl, V, s


def solve(g, c, K, path, proof=None):
    nv, cl, V, s = tough_cnf(g, c, K)
    write_cnf(path, nv, cl, [f'TOUGH: exists S, |S| <= {K}, c(G - S) >= {c}'])
    res, true = cadical(path, proof)
    S = [V[i] for i in range(len(V)) if s[i] in true] if res == 'SAT' else None
    return res, S


if '--write-cnfs' in sys.argv:
    out = sys.argv[sys.argv.index('--write-cnfs') + 1]
    os.makedirs(out, exist_ok=True)
    for name in ['G39', 'G34']:
        g, _ = example(name)
        alpha = int(nx.max_weight_clique(nx.complement(g), weight=None)[1])
        for c in range(2, alpha + 1):
            K = (3 * c - 1) // 2
            nv, cl, _, _ = tough_cnf(g, c, K)
            write_cnf(os.path.join(out, f'{name}-tough-c{c:02d}.cnf'), nv, cl,
                      [f'TOUGH: exists S, |S| <= {K}, c(G - S) >= {c}'])
    sys.exit(0)

ok = True
proofs = sys.argv[sys.argv.index('--proofs') + 1] if '--proofs' in sys.argv else None
if proofs:
    os.makedirs(proofs, exist_ok=True)
tmp = TMP.name
for name in ['G39', 'G34']:
    g, names = example(name)
    alpha = int(nx.max_weight_clique(nx.complement(g), weight=None)[1])
    print(f'{name}: n={g.number_of_nodes()}, alpha={alpha}')
    for c in range(2, alpha + 1):
        K = (3 * c - 1) // 2
        if proofs:
            path = os.path.join(proofs, f'{name}-tough-c{c:02d}.cnf')
            res, _ = solve(g, c, K, path, path[:-4] + '.drat')
        else:
            res, _ = solve(g, c, K, os.path.join(tmp, 't.cnf'))
        print(f'  c={c:2d} |S|<={K:2d}: {res}')
        ok &= res == 'UNSAT'

# controls (satisfiable; the decoded S is checked independently)
print('controls')
X3 = nx.convert_node_labels_to_integers(graphs.X(3))
g39, _ = example('G39')
K2X = nx.convert_node_labels_to_integers(graphs.kX(2, 2, 3))   # tau = 1: must be caught
for label, g, c, K, want in [('G39', g39, 2, 3, 'SAT'), ('K_2 v 2X_3', K2X, 2, 2, 'SAT'), ('X_3', X3, 7, 10, 'SAT'), ('X_3', X3, 7, 9, 'SAT'),
                             ('X_3', X3, 7, 8, 'UNSAT'), ('X_3', X3, 8, 30, 'UNSAT')]:
    res, S = solve(g, c, K, os.path.join(tmp, 'c.cnf'))
    extra = ''
    if S is not None:
        cc = components(g, S)
        good = len(S) <= K and cc >= c
        extra = f' (model: |S|={len(S)}, c(G-S)={cc}, {"checked" if good else "BAD"})'
        ok &= good
    print(f'  {label} c={c} |S|<={K}: {res}, expected {want}{extra}')
    ok &= res == want
print('ALL OK' if ok else 'FAILURES')
sys.exit(0 if ok else 1)
