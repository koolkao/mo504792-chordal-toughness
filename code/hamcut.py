"""Hamiltonian cycle search by SAT with lazy subtour cuts (needs CaDiCaL on PATH, or CADICAL=...).

One Boolean variable per edge. Base clauses: every vertex has exactly two chosen edges
  (at most 2: no three edges at a vertex together; at least 2: for each edge e at v, some other edge at v).
Then repeat: solve; if the chosen edges form several cycles, add for each cycle's vertex set U the clause
"some edge leaving U is chosen"; stop when UNSAT (no Hamiltonian cycle) or when one cycle covers all vertices.
Every clause is satisfied by every Hamiltonian cycle (for n >= 3), so UNSAT proves non-Hamiltonicity;
code/check_hamcut_cnf.py re-checks that claim clause by clause, independently of this program.

usage: python3 hamcut.py GRAPH.g6 [--cnf OUT.cnf] [--expect ham|nonham]
       python3 hamcut.py --build l k m [--expect ham|nonham]   # K_l v (k copies of X_m), from graphs.py
With --expect, the exit status is 1 if the answer differs from the expected one.
With --cnf, the final formula (the UNSAT one, or the last satisfiable one) is written to OUT.cnf with a
"c edge <var> <i> <j>" comment for every variable, for certification.
"""
import itertools, os, sys, tempfile
TMP = tempfile.TemporaryDirectory()   # removed at exit
import networkx as nx
from common import read_g6, write_cnf, cadical

args = sys.argv[1:]
cnf_out = args[args.index('--cnf') + 1] if '--cnf' in args else None
expect = args[args.index('--expect') + 1] if '--expect' in args else None
assert expect in (None, 'ham', 'nonham')


def finish(answer):
    if expect is not None and answer != expect:
        print(f'UNEXPECTED: expected {expect}, got {answer}')
        sys.exit(1)
    sys.exit(0)
if args[0] == '--build':
    import graphs
    l, k, m = map(int, args[1:4])
    g = nx.convert_node_labels_to_integers(graphs.kX(l, k, m))
    label = f'K_{l} v {k}X_{m}' if l else f'{k}X_{m}'
else:
    g = read_g6(args[0])
    label = os.path.basename(args[0])

V = sorted(g.nodes)
if len(V) < 3 or min(d for _, d in g.degree) < 2:
    print(f'{label}: n={len(V)}: NO Hamiltonian cycle (fewer than 3 vertices or a vertex of degree < 2)')
    finish('nonham')
E = sorted(tuple(sorted(e)) for e in g.edges)
var = {e: i + 1 for i, e in enumerate(E)}
inc = {v: [var[e] for e in E if v in e] for v in V}
base = []
for v in V:
    L = inc[v]
    base += [[-a, -b, -c] for a, b, c in itertools.combinations(L, 3)]
    base += [[x for x in L if x != a] for a in L]
cuts = []
tmp = TMP.name
path = cnf_out or os.path.join(tmp, 'hc.cnf')
comments = [f'Hamiltonian cycle of {label}: edge variables, degree 2, subtour cuts'] + \
           [f'edge {var[e]} {e[0]} {e[1]}' for e in E]
rounds = 0
while True:
    rounds += 1
    write_cnf(path, len(E), base + cuts, comments)
    res, true = cadical(path)
    if res == 'UNSAT':
        print(f'{label}: n={len(V)} edges={len(E)}: NO Hamiltonian cycle (UNSAT after {rounds} rounds, '
              f'{len(cuts)} cuts, {len(base) + len(cuts)} clauses)')
        finish('nonham')
    h = nx.Graph()
    h.add_nodes_from(V)
    h.add_edges_from(e for e in E if var[e] in true)
    comps = list(nx.connected_components(h))
    if len(comps) == 1:
        # independent check of the cycle: 2-regular, connected, spanning, uses only edges of g
        cyc = list(nx.find_cycle(h))
        assert all(d == 2 for _, d in h.degree) and len(cyc) == len(V) and all(g.has_edge(*e) for e in h.edges)
        print(f'{label}: n={len(V)} edges={len(E)}: HAMILTONIAN (cycle found after {rounds} rounds, '
              f'checked: 2-regular, connected, spanning)')
        finish('ham')
    for U in comps:
        cuts.append([var[e] for e in E if (e[0] in U) != (e[1] in U)])
