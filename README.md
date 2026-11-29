# Non-Hamiltonian chordal graphs with toughness exactly 3/2 (MathOverflow 504792)

**Question** (Licheng Zhang, MathOverflow 504792, 9 December 2025: "Is there a chordal graph whose toughness is
exactly 3/2 and which is non-Hamiltonian?"). Bauer, Broersma and Veldman (2000) built (7/4 − ε)-tough
non-Hamiltonian chordal graphs. Their toughness values (ℓ + 3m)/(2m + 1) are never 3/2. As of 27 November 2026 the
question had no answers.

**Answer: yes.** Both of these graphs are chordal and non-Hamiltonian, with toughness exactly 3/2:

| Graph | Vertices | Edges | graph6 |
| --- | --- | --- | --- |
| G34 = K_3 ∨ (X_5 ∪ K_1) | 34 | 186 | [`data/G34.g6`](data/G34.g6) |
| G39 = K_3 ∨ (X_3 ∪ X_3) | 39 | 195 | [`data/G39.g6`](data/G39.g6) |

X_m is BBV's block: m vertex-disjoint 6-vertex blocks (a 3-sun with one extra edge u_i v_i), with all the u_i, v_i
made into one clique (definition in
[NOTE.md](NOTE.md) §3). More generally (Theorem 1), for every rational t with 3/2 ≤ t < 7/4 there is a chordal
non-Hamiltonian graph whose toughness is exactly t: join K_ℓ to k ≥ 2 copies of X_m, with ℓ chosen to make the
cut balance exact.

## What is claimed, and how it is supported

| Claim | Paper proof (NOTE.md) | Computer check |
| --- | --- | --- |
| G34 and G39: chordal, τ = 3/2, non-Hamiltonian | Corollary 2 | Yes, on the graph6 data, by two methods for τ. DRAT proofs are shipped for the 24 toughness formulas and the 2 non-Hamiltonicity formulas; certification also derives and checks LRAT proofs for the latter 2 |
| Theorem 1: every rational t in [3/2, 7/4) | §6 | Only its ingredients, for small blocks: Lemma 5 for m ≤ 5 (all subsets, exact rational comparison at t = j/20, 1 ≤ j ≤ 80; the paper proves it for all real t), path cover numbers for m ≤ 5 |
| Rationals in (0, 3/2) via the same construction (Remark 6) | yes | no; **not claimed as new** |
| Non-traceable variant K_6 ∨ 4X_3 (Remark 7) | yes | no |

**Novelty, as far as we searched** (NOTE.md §2 and §7):

- **t = 3/2.** We found no earlier explicit example. However, existence follows in a few lines from BBV's Theorem 6
  (restated as Theorem 3.6 of Broersma's 2002 survey, Discrete Math. 251, p. 57). If H is a chordal nontraceable
  graph with τ(H) ≥ 3/2, for instance BBV's G(M, p, q, 2, 7) with τ = 23/15 on 44 vertices, then K_3 ∨ (H ⊔ H) is
  chordal and non-Hamiltonian with τ exactly 3/2 (NOTE.md Remark 9). We are grateful to GitHub user **555tery**, who
  pointed out this argument in lefttosolve2/open-math-agents PR #103942 (29 November 2026). G39 has the same shape,
  with blocks X_3 that satisfy only the weaker bound c(X_3 − S) ≤ 1 + 2|S|/3; this is why our examples are smaller
  (34 and 39 vertices, against 91). Our contribution here is these explicit small examples, with complete proofs and
  SAT certificates, not the existence statement. Such a graph cannot be a split graph (Kratsch–Lehel–Müller).
- **(3/2, 7/4).** BBV's own family already realises every rational in this interval with **odd** denominator in
  lowest terms. That follows from their formula, though they do not say so (Remark 8, `code/bbv_values.py`). The values
  BBV's family misses are those with **even** denominator (13/8, 17/10, …). The same argument with K_a joined to b
  copies of such an H gives every rational in (0, 7/4) as the toughness of a chordal non-traceable graph (555tery,
  ibid.; NOTE.md Remark 9). So the even-denominator values are not new in substance either. What is new is the
  explicit block analysis (Lemma 5) and the certified small examples.
- **Below 3/2.** Known in substance: Nikoghosyan's arXiv:1208.5463, Case 3, is a split graph and hence chordal, and
  t ≤ 1 is easy.
- **t ≥ 7/4.** Not addressed. Kabela (2018) asked whether 7/4-tough chordal graphs are Hamiltonian; our search
  found no answer.

These statements are bounded by our search (NOTE.md §7). Version 1.0.1 corrects the novelty claims of v1.0.0; see
[CHANGELOG.md](CHANGELOG.md).

**No Lean.** This release has no Lean formalisation. The evidence is the paper proof plus the machine checks below.

## Machine checks

Checks 1, 2, 4 and 5 read the published graph6 files in `data/`. Checks 3 and 6 use blocks built by
`code/graphs.py`; they concern the published graphs because `run_all.sh` rebuilds `data/G*.{g6,labels,edges}` with
`graphs.py` and compares them byte for byte, and `check_basic.py` checks that the graph6 data equal the
construction. Check 7 is arithmetic. Every step checks its expected answer, and `run_all.sh` and `certify.sh` exit
non-zero on any unexpected result.

1. **Basic properties** (`code/check_basic.py`). Order and size; connected; chordal, both by networkx and by the
   explicit perfect elimination ordering of Lemma 3; α(G), found by networkx and bounded above by an
   explicit cover with α(G) cliques; the cut S = T (|S| = 3, two components); an explicit
   Hamiltonian path.
2. **Toughness ≥ 3/2 by SAT, directly** (`code/check_toughness_sat.py`). For each c = 2..α(G), the formula "some S
   with |S| ≤ ⌊(3c − 1)/2⌋ leaves at least c components" is UNSAT. That is 13 formulas for G39 and 11 for G34. The
   encoding is documented in the file. Controls: satisfiable instances, including K_2 ∨ 2X_3, which has toughness 1;
   each model is decoded and checked with networkx.
3. **Toughness ≥ 3/2 without SAT** (`code/profile.c`, `code/check_profile.py`). All 2^18 subsets of X_3 and all
   2^30 subsets of X_5 are enumerated. Combined with the one-line fact that every disconnecting set contains T, this
   gives min |S|/c(G − S) = 3/2 exactly for both graphs. The same profiles confirm Lemma 5 for m = 1..5
   (exact rational comparison at t = j/20, 1 ≤ j ≤ 80).
4. **Non-Hamiltonicity** (`code/hamcut.py`). It uses one variable per edge, degree exactly 2, and lazy subtour cuts
   (G39: UNSAT after 4 rounds and 20 cuts; G34: 4 rounds, 14 cuts). The final formulas are shipped in
   `certificates/`. `code/check_hamcut_cnf.py`, independent of `hamcut.py`, checks that every clause holds for every
   Hamiltonian cycle of the graph. Each clause must be an at-most-2 clause, an at-least-2 clause, or an edge set
   whose removal disconnects G. So an UNSAT certificate for that formula proves non-Hamiltonicity.
5. **Certificates** (`code/certify.sh`). CaDiCaL wrote DRAT proofs for the 2 non-Hamiltonicity formulas and the 24
   toughness formulas. `certify.sh` checks all 26 with drat-trim, converts the 2 non-Hamiltonicity proofs to LRAT and
   checks them again with lrat-check. It also checks that the shipped toughness formulas equal the ones
   `check_toughness_sat.py` generates from `data/`, and it runs a negative control: a non-cut clause must be
   rejected with the expected diagnostic. Each named file must pass, and checker exit codes are tested. Output:
   `outputs/certify.txt`. `outputs/certify-negative-lrat-false.txt` shows the script failing, as it should, when
   `LRAT_CHECK=/bin/false`.
6. **Lemma checks.** p(X_m) for m ≤ 5 uses the fact that K_r ∨ X_m is Hamiltonian iff p(X_m) ≤ r: the values are
   1, 1, 2, 2, 3 (`outputs/path_cover.txt`). X_3 has no Hamiltonian path, by SAT (`hampath_sat.py`) and by plain
   DFS (`dfs_path.py`); X_2 has one. Cycles found in the controls are checked.
7. **Remark 8** (`code/bbv_values.py`). Finds and prints BBV parameters for every t in (3/2, 7/4) with odd
   denominator ≤ 30, and finds none for even denominators.

All outputs from our run are in `outputs/`.

## Reproducing

Requirements:

- Python ≥ 3.9 with networkx ≥ 3.0 (`pip install -r requirements.txt`; we used Python 3.13.2 and networkx 3.6.1);
- CaDiCaL on `PATH`, or `CADICAL=/path/to/cadical` (we used 3.1.0; the proofs are in binary DRAT);
- a C compiler with the GCC/Clang builtins `__builtin_ctzll` and `__builtin_popcountll` (cc, gcc or clang), `xz`,
  `nice` and `cmp`;
- for `certify.sh`: `git` and network access, to fetch and build drat-trim and lrat-check (MIT licence, pinned
  commit `2e3b2dc`), unless you pass your own binaries as `DRAT_TRIM=… LRAT_CHECK=…`. The log records which
  binaries were used.

No pysat is needed: the scripts write DIMACS files and call the `cadical` binary.

    sh code/run_all.sh     # all checks -> outputs/  (~3 min, plus ~2 min for the 2^30 enumeration of X_5)
    sh code/certify.sh     # check the shipped certificates -> outputs/certify.txt (~2 min; G39's DRAT is the slow one)

`run_all.sh` regenerates the non-Hamiltonicity formulas in `build/`. The cuts CaDiCaL finds can differ between
versions or runs, so the formulas may differ from the shipped ones. They are checked by `check_hamcut_cnf.py` all the
same. `certify.sh` always checks the shipped formulas and proofs. To regenerate the toughness proofs, run
`python3 code/check_toughness_sat.py --proofs DIR` (binary DRAT, uncompressed). The DFS node count for X_2 depends on Python's
hash seed.

## Files

- `NOTE.md`: statement, construction, proofs, explicit edge lists, prior work.
- `CHANGELOG.md`: what changed between releases.
- `data/G34.*`, `data/G39.*`: graph6 (`.g6`), labelled edge lists (`.edges`), vertex order (`.labels`).
- `code/`: the checks listed above, plus `run_all.sh` and `certify.sh`.
- `certificates/`: the shipped CNF formulas (DIMACS) with xz-compressed binary DRAT proofs, for non-Hamiltonicity
  (`G*-ham.*`) and toughness (`tough/G*-tough-cNN.*`). The G39 proof is 66 MB uncompressed.
- `outputs/`: logs of our run, including `versions.txt`.
- `reviews/`, `REVIEW-RESPONSES.md`: automated referee reports (Astra 6.2, Gemini 4 Neon, Fable 5.2) and our answers.
  These are not human peer review.

## Credit

- **Question:** Licheng Zhang (MathOverflow 504792).
- **Block and the (7/4 − ε) examples:** D. Bauer, H. J. Broersma, H. J. Veldman, *Discrete Appl. Math.* 99 (2000)
  317–321, doi:10.1016/S0166-218X(99)00141-9.
- **Existence of t = 3/2 and of every rational in (0, 7/4) from BBV's Theorem 6 (Remark 9):** pointed out by GitHub
  user 555tery (lefttosolve2/open-math-agents PR #103942), with thanks.
- **Method context:** Zh. G. Nikoghosyan, *Nonhamiltonian graphs with given toughness*, arXiv:1208.5463.
- **Tools:** CaDiCaL (A. Biere et al.), drat-trim and lrat-check (M. Heule et al.), networkx.
- **Author:** Ming-Chih Kao. Developed with Claude (Anthropic). The author reviewed the work and
  takes responsibility for it.

License: Apache-2.0 (code, text, data and certificates in this repository).
