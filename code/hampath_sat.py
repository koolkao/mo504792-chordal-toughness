"""Hamiltonian path of a small graph by SAT (position encoding; needs CaDiCaL).

Variables x(i, p) "vertex i is at position p" (n x n). Each vertex has exactly one position, each position exactly
one vertex, and consecutive positions hold adjacent vertices. A model is decoded and checked.
usage: python3 hampath_sat.py EDGES      [--expect path|nopath]  (plain "name name" edge list, e.g. from graphs.py --edges X3 FILE)
"""
import itertools, os, sys, tempfile
TMP = tempfile.TemporaryDirectory()   # removed at exit
import networkx as nx
from common import cadical, write_cnf

g = nx.read_edgelist(sys.argv[1])  # sys.argv[1] is the edge list
V = sorted(g.nodes)
n = len(V)
x = lambda i, p: i * n + p + 1
cl = []
for i in range(n):
    cl.append([x(i, p) for p in range(n)])
    cl += [[-x(i, p), -x(i, q)] for p, q in itertools.combinations(range(n), 2)]
for p in range(n):
    cl.append([x(i, p) for i in range(n)])
    cl += [[-x(i, p), -x(j, p)] for i, j in itertools.combinations(range(n), 2)]
for p in range(n - 1):
    for i in range(n):
        for j in range(n):
            if i != j and not g.has_edge(V[i], V[j]):
                cl.append([-x(i, p), -x(j, p + 1)])
path = os.path.join(TMP.name, 'hp.cnf')
write_cnf(path, n * n, cl)
res, true = cadical(path)
name = os.path.basename(sys.argv[1])
if res == 'UNSAT':
    print(f'{name}: n={n}: NO Hamiltonian path (SAT, UNSAT)')
else:
    order = [None] * n
    for i in range(n):
        for p in range(n):
            if x(i, p) in true:
                order[p] = V[i]
    assert sorted(order) == V and all(g.has_edge(a, b) for a, b in zip(order, order[1:]))
    print(f'{name}: n={n}: Hamiltonian path found and checked: {" ".join(order)}')

if '--expect' in sys.argv:
    want = sys.argv[sys.argv.index('--expect') + 1]
    got = 'path' if res == 'SAT' else 'nopath'
    if got != want:
        print(f'UNEXPECTED: expected {want}, got {got}')
        sys.exit(1)
