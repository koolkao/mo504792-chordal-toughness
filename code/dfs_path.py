"""Hamiltonian path of a small graph by plain depth-first search (no SAT; independent of hampath_sat.py).

Tries every start vertex and every extension; reports the first Hamiltonian path found (checked), or that none
exists, with the number of search nodes.
usage: python3 dfs_path.py EDGES      [--expect path|nopath]  (plain "name name" edge list)
"""
import os, sys
import networkx as nx

g = nx.read_edgelist(sys.argv[1])  # sys.argv[1] is the edge list
V = list(g.nodes)
n = len(V)
N = {v: set(g[v]) for v in V}
nodes = 0


def dfs(path, seen):
    global nodes
    nodes += 1
    if len(path) == n:
        return True
    for w in N[path[-1]] - seen:
        seen.add(w)
        path.append(w)
        if dfs(path, seen):
            return True
        seen.remove(w)
        path.pop()
    return False


sys.setrecursionlimit(10000)
found = None
for s in V:
    p = [s]
    if dfs(p, {s}):
        found = p
        break
name = os.path.basename(sys.argv[1])
if found:
    assert sorted(found) == sorted(V) and all(g.has_edge(a, b) for a, b in zip(found, found[1:]))
    print(f'{name}: n={n}: Hamiltonian path found and checked ({nodes} search nodes)')
else:
    print(f'{name}: n={n}: NO Hamiltonian path (exhaustive DFS, {nodes} search nodes)')

if '--expect' in sys.argv:
    want = sys.argv[sys.argv.index('--expect') + 1]
    got = 'path' if found else 'nopath'
    if got != want:
        print(f'UNEXPECTED: expected {want}, got {got}')
        sys.exit(1)
