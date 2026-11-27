"""Construction of the graphs in NOTE.md.

X_m   : the block of Bauer, Broersma and Veldman (2000). For i = 1..m it has vertices u_i, v_i, a_i, b_i, p_i, q_i,
        the triangle u_i a_i b_i, the edges p_i u_i, p_i a_i, q_i u_i, q_i b_i, v_i a_i, v_i b_i, and the clique
        C = {u_1, v_1, ..., u_m, v_m}.
join  : K_l joined to the disjoint union of the given graphs (every clique vertex adjacent to every other vertex).

Vertex order (this is the order used for the graph6 files in data/): clique vertices t0..t{l-1} first, then each
part in turn; inside a copy of X_m the order is u_1 v_1 a_1 b_1 p_1 q_1 u_2 ... ; the K_1 vertex is called z.

usage: python3 graphs.py                    # writes data/G39.*, data/G34.* (graph6, edge list, labels)
       python3 graphs.py --edges X5 FILE    # plain "name name" edge list of X_5 (input of profile.c)
"""
import itertools, os, sys
import networkx as nx


def X(m, tag=''):
    g = nx.Graph()
    C = []
    for i in range(1, m + 1):
        u, v, a, b, p, q = (f'{tag}{s}{i}' for s in 'uvabpq')
        g.add_nodes_from([u, v, a, b, p, q])
        g.add_edges_from([(u, a), (u, b), (a, b), (p, u), (p, a), (q, u), (q, b), (v, a), (v, b)])
        C += [u, v]
    g.add_edges_from(itertools.combinations(C, 2))
    return g


def K1(name='z'):
    g = nx.Graph()
    g.add_node(name)
    return g


def join(l, parts):
    g = nx.Graph()
    T = [f't{i}' for i in range(l)]
    g.add_nodes_from(T)
    for h in parts:
        g.add_nodes_from(h.nodes)
        g.add_edges_from(h.edges)
    g.add_edges_from(itertools.combinations(T, 2))
    g.add_edges_from((t, w) for t in T for w in g.nodes if w not in T)
    return g


def kX(l, k, m):
    """K_l join k disjoint copies of X_m (copy j has vertex names prefixed x{j}_)."""
    return join(l, [X(m, f'x{j}_') for j in range(k)])


EXAMPLES = {
    'G39': lambda: kX(3, 2, 3),                        # K_3 v (X_3 u X_3)
    'G34': lambda: join(3, [X(5, 'x0_'), K1('z')]),    # K_3 v (X_5 u K_1)
}


def write(g, stem):
    nodes = list(g.nodes)
    with open(stem + '.g6', 'wb') as f:
        f.write(nx.to_graph6_bytes(g, nodes=nodes, header=False))
    idx = {v: i for i, v in enumerate(nodes)}
    with open(stem + '.labels', 'w') as f:
        f.write('# index name (graph6 vertex i has this name)\n')
        for v in nodes:
            f.write(f'{idx[v]} {v}\n')
    with open(stem + '.edges', 'w') as f:
        f.write('# one edge per line, 0-based graph6 indices, then the vertex names\n')
        for a, b in sorted(tuple(sorted((idx[x], idx[y]))) for x, y in g.edges):
            f.write(f'{a} {b} {nodes[a]} {nodes[b]}\n')


if __name__ == '__main__' and sys.argv[1:2] == ['--edges']:
    h = X(int(sys.argv[2][1:]))
    with open(sys.argv[3], 'w') as f:
        f.writelines(f'{a} {b}\n' for a, b in h.edges)
elif __name__ == '__main__':
    out = sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(__file__), '..', 'data')
    os.makedirs(out, exist_ok=True)
    for name, f in EXAMPLES.items():
        g = f()
        write(g, os.path.join(out, name))
        print(name, g.number_of_nodes(), 'vertices', g.number_of_edges(), 'edges')
