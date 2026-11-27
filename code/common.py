"""Shared helpers: read the data files and call the SAT solver."""
import os, subprocess
import networkx as nx

HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(HERE, '..', 'data')
CADICAL = os.environ.get('CADICAL', 'cadical')


def read_g6(path):
    """Graph on 0..n-1 from a one-line graph6 file."""
    with open(path, 'rb') as f:
        return nx.from_graph6_bytes(f.read().strip())


def read_labels(path):
    names = {}
    for line in open(path):
        if line.startswith('#') or not line.strip():
            continue
        i, name = line.split()
        names[int(i)] = name
    return names


def example(name):
    """(graph on 0..n-1, {index: name}) for data/<name>.g6."""
    g = read_g6(os.path.join(DATA, name + '.g6'))
    return g, read_labels(os.path.join(DATA, name + '.labels'))


def components(g, S):
    return nx.number_connected_components(g.subgraph(set(g.nodes) - set(S)))


def write_cnf(path, nvars, clauses, comments=()):
    with open(path, 'w') as f:
        for c in comments:
            f.write(f'c {c}\n')
        f.write(f'p cnf {nvars} {len(clauses)}\n')
        for c in clauses:
            f.write(' '.join(map(str, c)) + ' 0\n')


def cadical(cnf, proof=None, extra=()):
    """Run CaDiCaL. Returns ('SAT', set of true variables) or ('UNSAT', None)."""
    cmd = [CADICAL, '-q', *extra, cnf] + ([proof] if proof else [])
    r = subprocess.run(cmd, capture_output=True, text=True)
    out = r.stdout
    if 's UNSATISFIABLE' in out and r.returncode == 20:
        return 'UNSAT', None
    if 's SATISFIABLE' in out and r.returncode == 10:
        true = {int(x) for line in out.splitlines() if line.startswith('v')
                for x in line.split()[1:] if int(x) > 0}
        return 'SAT', true
    raise RuntimeError(f'cadical gave no answer on {cnf}: rc={r.returncode}\n{out[-2000:]}\n{r.stderr[-2000:]}')
