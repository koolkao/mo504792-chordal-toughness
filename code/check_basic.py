"""Basic properties of the two t = 3/2 examples, read from data/*.g6.

For G in {G39, G34} it checks, and exits non-zero on any failure:
  1. data/G.g6 is exactly the graph built by graphs.py (same labelled graph, same vertex order);
  2. order and size; connected; not complete;
  3. chordal, twice: networkx.is_chordal, and the explicit perfect elimination ordering of NOTE.md
     (all p, then all q, then all a, then all b, then the clique C of each copy and z, then T);
  4. the independence number alpha(G) (bounds the number of components of G - S; used by check_toughness_sat.py):
     networkx finds an independent set of that size, and an explicit cover of V(G) by alpha(G) cliques
     (T u C of the first copy, C of the second copy, the edges p_i a_i and b_i q_i, and {z}) proves alpha <= that;
  5. the cut S = T leaves exactly 2 components (ratio 3/2, so tau(G) <= 3/2);
  6. an explicit Hamiltonian path (both examples are traceable; this is a sanity check, not part of the claim).
"""
import itertools, sys
import networkx as nx
from common import example, components
import graphs

EXPECT = {'G39': (39, 195, 14), 'G34': (34, 186, 12)}   # order, size, independence number
ok = True


def check(cond, msg):
    global ok
    print(('  ok   ' if cond else '  FAIL ') + msg)
    ok &= bool(cond)


def letter(name):
    if name.startswith('t'):
        return 't'
    if name == 'z':
        return 'z'
    return name.split('_')[1][0]


def is_peo(g, order):
    pos = {v: i for i, v in enumerate(order)}
    for v in order:
        later = [w for w in g[v] if pos[w] > pos[v]]
        if any(not g.has_edge(x, y) for x, y in itertools.combinations(later, 2)):
            return False
    return True


def block_path(names_inv, tag, i):
    return [names_inv[f'{tag}{s}{i}'] for s in 'pavbqu']   # p a v b q u, a spanning path of block i


for name in ['G39', 'G34']:
    print(name)
    g, names = example(name)
    inv = {s: i for i, s in names.items()}
    h = graphs.EXAMPLES[name]()
    built = nx.relabel_nodes(h, inv)
    check(list(h.nodes) == [names[i] for i in range(len(names))] and set(map(frozenset, built.edges)) ==
          set(map(frozenset, g.edges)), 'data file equals the construction in graphs.py (labelled)')
    n, e = g.number_of_nodes(), g.number_of_edges()
    print(f'  n = {n}, edges = {e}')
    check((n, e) == EXPECT[name][:2], f'order and size {EXPECT[name][:2]}')
    check(nx.is_connected(g), 'connected')
    check(e < n * (n - 1) // 2, 'not complete')
    check(nx.is_chordal(g), 'chordal (networkx.is_chordal)')
    rank = {'p': 0, 'q': 1, 'a': 2, 'b': 3, 'u': 4, 'v': 4, 'z': 4, 't': 5}
    order = sorted(g.nodes, key=lambda v: (rank[letter(names[v])], v))
    check(is_peo(g, order), 'chordal (explicit perfect elimination ordering p, q, a, b, C, T)')
    alpha = int(nx.max_weight_clique(nx.complement(g), weight=None)[1])
    check(alpha == EXPECT[name][2], f'alpha(G) = {alpha} (expected {EXPECT[name][2]})')
    T = [inv[f't{i}'] for i in range(3)]
    cover = []
    for j in sorted({names[v].split('_')[0] for v in g.nodes if names[v].startswith('x')}):
        Cj = [v for v in g.nodes if names[v].startswith(j + '_') and letter(names[v]) in 'uv']
        cover.append(Cj + (T if not cover else []))
        mj = len(Cj) // 2
        for i in range(1, mj + 1):
            cover += [[inv[f'{j}_p{i}'], inv[f'{j}_a{i}']], [inv[f'{j}_b{i}'], inv[f'{j}_q{i}']]]
    if 'z' in inv:
        cover.append([inv['z']])
    is_cover = sorted(v for K in cover for v in K) == sorted(g.nodes) and \
        all(g.has_edge(x, y) for K in cover for x, y in itertools.combinations(K, 2))
    check(is_cover and len(cover) == alpha, f'explicit cover by {len(cover)} cliques: alpha <= {len(cover)}')
    c = components(g, T)
    check(c == 2, f'c(G - T) = {c}, |T| = 3: ratio 3/2')
    # explicit Hamiltonian path: four paths covering G - T, linked by t0, t1, t2. Two block paths are joined at their
    # u-ends (u_i u_j is an edge of the clique C).
    if name == 'G39':
        P = [block_path(inv, 'x0_', 1) + block_path(inv, 'x0_', 2)[::-1], block_path(inv, 'x0_', 3),
             block_path(inv, 'x1_', 1) + block_path(inv, 'x1_', 2)[::-1], block_path(inv, 'x1_', 3)]
    else:
        P = [block_path(inv, 'x0_', 1) + block_path(inv, 'x0_', 2)[::-1],
             block_path(inv, 'x0_', 3) + block_path(inv, 'x0_', 4)[::-1], block_path(inv, 'x0_', 5), [inv['z']]]
    walk = P[0] + [T[0]] + P[1] + [T[1]] + P[2] + [T[2]] + P[3]
    check(sorted(walk) == sorted(g.nodes) and all(g.has_edge(x, y) for x, y in zip(walk, walk[1:])),
          'explicit Hamiltonian path (traceable)')

print('ALL OK' if ok else 'FAILURES')
sys.exit(0 if ok else 1)
