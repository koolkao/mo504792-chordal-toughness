"""Independent check that a CNF written by hamcut.py is satisfied by every Hamiltonian cycle of the graph.

Together with a checked DRAT/LRAT refutation of the CNF this proves the graph non-Hamiltonian, without trusting
hamcut.py or the SAT solver. The check does not use hamcut.py. It reads the graph from its graph6 file and
the variable map from the "c edge <var> <i> <j>" comments, and checks:
  - the file has exactly one header "p cnf N M", M clauses after it, and each variable 1..N declared exactly once;
  - the map is a bijection between the variables 1..N and the edges of the graph;
  - every clause has one of three forms, each satisfied by the edge set H of any Hamiltonian cycle (n >= 3):
      (a) -e -f -g with e, f, g three distinct edges at one vertex       (H has at most 2 edges at a vertex);
      (b) all edges at a vertex v except one, all positive               (H has at least 2 edges at v);
      (c) a set F of edges, all positive, such that G - F is disconnected (H is connected and spanning, so it
          uses an edge of every edge cut).
Failures raise SystemExit with a message (no assert statements, so python -O does not disable them).
usage: python3 check_hamcut_cnf.py GRAPH.g6 FORMULA.cnf
"""
import sys
import networkx as nx
from common import read_g6


def fail(msg):
    sys.exit(f'REJECTED {sys.argv[2]}: {msg}')


g = read_g6(sys.argv[1])
n = g.number_of_nodes()
if n < 3:
    fail('graph has fewer than 3 vertices')
edge = {}
clauses = []
header = None
cur = []
for lineno, line in enumerate(open(sys.argv[2]), 1):
    f = line.split()
    if not f:
        continue
    if f[0] == 'c':
        if len(f) >= 2 and f[1] == 'edge':
            if header is not None or len(f) != 5:
                fail(f'line {lineno}: malformed or misplaced edge declaration')
            v, i, j = map(int, f[2:])
            if v in edge:
                fail(f'line {lineno}: variable {v} declared twice')
            edge[v] = frozenset((i, j))
        continue
    if f[0] == 'p':
        if header is not None or len(f) != 4 or f[1] != 'cnf':
            fail(f'line {lineno}: second or malformed header')
        header = (int(f[2]), int(f[3]))
        continue
    if header is None:
        fail(f'line {lineno}: clause before header')
    for x in map(int, f):
        if x == 0:
            clauses.append(cur)
            cur = []
        else:
            if abs(x) > header[0]:
                fail(f'line {lineno}: literal {x} out of range')
            cur.append(x)
if cur or header is None:
    fail('unterminated clause or no header')
nvars, ncl = header
if ncl != len(clauses):
    fail(f'header says {ncl} clauses, file has {len(clauses)}')
if sorted(edge) != list(range(1, nvars + 1)):
    fail('declared variables are not exactly 1..N')
if len(set(edge.values())) != nvars:
    fail('two variables share an edge')
if set(edge.values()) != {frozenset(e) for e in g.edges}:
    fail('variables do not match the edges of the graph')
inc = {v: {x for x, e in edge.items() if v in e} for v in g.nodes}
kinds = {'a': 0, 'b': 0, 'c': 0}
for k, c in enumerate(clauses, 1):
    s = set(c)
    if len(s) != len(c) or not c:
        fail(f'clause {k}: empty or repeated literal')
    if all(x < 0 for x in c):
        es = [edge[-x] for x in c]
        if len(c) != 3 or not frozenset.intersection(*es):
            fail(f'clause {k}: negative clause {c} is not three edges at one vertex')
        kinds['a'] += 1
        continue
    if any(x < 0 for x in c):
        fail(f'clause {k}: mixed clause {c}')
    if any(s < inc[v] and len(inc[v] - s) == 1 for v in g.nodes):
        kinds['b'] += 1
        continue
    h = g.copy()
    h.remove_edges_from(tuple(edge[x]) for x in c)
    if nx.is_connected(h):
        fail(f'clause {k}: positive clause {c} is not an edge cut')
    kinds['c'] += 1
print(f'{sys.argv[2]}: {len(clauses)} clauses valid for every Hamiltonian cycle '
      f'(at-most-2: {kinds["a"]}, at-least-2: {kinds["b"]}, cut: {kinds["c"]}); variables = the {nvars} edges')
