Do NOT use any tools or run any commands; answer purely from reasoning.

Context: we write machine-checked Lean 4 / Mathlib proofs and statements for Left to Solve (lefttosolve.com). Proofs
are checked by CI on Lean v4.33.1 / mathlib 0df444a; our local development uses Mathlib v4.36. Only the axioms
propext, Classical.choice and Quot.sound are allowed. Correctness and faithfulness to the mathematical source matter
more than speed.

PRE-PUBLICATION REFEREE REVIEW (rule: review before publishing). This package is NOT Lean: ignore the Lean/CI context
above. It is a public GitHub + Zenodo release answering MathOverflow 504792 (non-Hamiltonian chordal graphs with
toughness exactly 3/2), with a paper proof (NOTE.md), graph6 data, Python/C/SAT verifiers, and DRAT/LRAT
certificates. LITERATURE.md (our librarian's novelty check, not part of the package) is included so you can judge
whether the public claims stay within what it supports. Note: the package deliberately claims LESS than
LITERATURE.md for (3/2, 7/4): NOTE.md Remark 8 argues that BBV's own formula already realises every rational there
with odd denominator, so only even denominators (and t = 3/2) are claimed new. Check that argument.

Review, skeptically and specifically (cite file and line or section):
1. Claims vs novelty. Does every statement in README.md, NOTE.md, CITATION.cff and .zenodo.json stay within what the
   proofs, the machine checks and the literature search support? Over-claims, under-qualified "new" statements,
   misattributions, wrong citations or bibliographic details.
2. Mathematics. Lemmas 3-5, (J1)-(J3), Corollary 2, Theorem 1, Remarks 6-8: any gap or error, edge cases.
3. Verifier soundness. For each check: is the encoding / logic correct, and would it actually detect a failure (no
   vacuous check)? In particular: check_toughness_sat.py (partition encoding, symmetry breaking, sequential counter,
   range c = 2..alpha); check_hamcut_cnf.py (is "every clause holds for every Hamiltonian cycle" really established by
   its three clause forms? any loophole, e.g. variable map, duplicate edges, header counts); check_profile.py (the
   combination step via T subset of S; profile parsing); hamcut.py; check_basic.py; certify.sh (does it really check
   the shipped CNFs and proofs, compare regenerated toughness formulas, and fail loudly?).
4. Reproducibility from a clean checkout: dependencies, versions, paths, determinism, run times, anything missing.
5. Consistency: do README/NOTE numbers match the outputs/ logs?
Give a verdict READY / READY AFTER FIXES / NOT READY, then numbered findings, each tagged blocker / should-fix / nit.

Be specific and skeptical, and cite file and line where relevant. Skip generic advice.

===== FILE README.md =====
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

X_m is BBV's block: m copies of a 3-sun with one extra edge, glued along a clique (definition in
[NOTE.md](NOTE.md) §3). More generally (Theorem 1), for every rational t with 3/2 ≤ t < 7/4 there is a chordal
non-Hamiltonian graph whose toughness is exactly t: join K_ℓ to k ≥ 2 copies of X_m, with ℓ chosen to make the
cut balance exact.

## What is claimed, and how it is supported

| Claim | Paper proof (NOTE.md) | Computer check |
| --- | --- | --- |
| G34 and G39: chordal, τ = 3/2, non-Hamiltonian | Corollary 2 | Yes, directly on the graph6 data, by two methods for τ, with DRAT/LRAT certificates for every UNSAT result |
| Theorem 1: every rational t in [3/2, 7/4) | §6 | Only its ingredients, for small blocks: Lemma 5 exactly for m ≤ 5, path cover numbers for m ≤ 5 |
| Rationals in (0, 3/2) via the same construction (Remark 6) | yes | no; **not claimed as new** |
| Non-traceable variant K_6 ∨ 4X_3 (Remark 7) | yes | no |

**Novelty, as far as we searched** (NOTE.md §2 and §7):

- **t = 3/2.** No earlier example or existence statement found. It cannot be a split graph (Kratsch–Lehel–Müller).
- **(3/2, 7/4).** BBV's own family already realises every rational in this interval with **odd** denominator in
  lowest terms. That follows from their formula, though they do not say so (Remark 8, `code/bbv_values.py`). The new
  values are those with **even** denominator (13/8, 17/10, …).
- **Below 3/2.** Known in substance: Nikoghosyan's arXiv:1208.5463, Case 3, is a split graph and hence chordal, and
  t ≤ 1 is easy.
- **t ≥ 7/4.** Not addressed. Whether 7/4-tough chordal graphs are Hamiltonian is open (Kabela 2018).

Several relevant papers could not be read (listed in NOTE.md §7), so these novelty statements are bounded by that
search.

**No Lean.** This release has no Lean formalisation. The evidence is the paper proof plus the machine checks below.

## Machine checks

Everything below reads the published graph6 files in `data/`. `code/graphs.py` rebuilds them, and the build is
compared byte for byte.

1. **Basic properties** (`code/check_basic.py`). Order and size; connected; chordal, both by networkx and by the
   explicit perfect elimination ordering of Lemma 3; α(G); the cut S = T (|S| = 3, two components); an explicit
   Hamiltonian path.
2. **Toughness ≥ 3/2 by SAT, directly** (`code/check_toughness_sat.py`). For each c = 2..α(G), the formula "some S
   with |S| ≤ ⌊(3c − 1)/2⌋ leaves at least c components" is UNSAT. That is 13 formulas for G39 and 11 for G34. The
   encoding is documented in the file. Controls: satisfiable instances, including K_2 ∨ 2X_3, which has toughness 1;
   each model is decoded and checked with networkx.
3. **Toughness ≥ 3/2 without SAT** (`code/profile.c`, `code/check_profile.py`). All 2^18 subsets of X_3 and all
   2^30 subsets of X_5 are enumerated. Combined with the one-line fact that every disconnecting set contains T, this
   gives min |S|/c(G − S) = 3/2 exactly for both graphs. The same profiles confirm Lemma 5 exactly for m = 1..5.
4. **Non-Hamiltonicity** (`code/hamcut.py`). It uses one variable per edge, degree exactly 2, and lazy subtour cuts
   (G39: UNSAT after 4 rounds and 20 cuts; G34: 4 rounds, 14 cuts). The final formulas are shipped in
   `certificates/`. `code/check_hamcut_cnf.py`, independent of `hamcut.py`, checks that every clause holds for every
   Hamiltonian cycle of the graph. Each clause must be an at-most-2 clause, an at-least-2 clause, or an edge set
   whose removal disconnects G. So an UNSAT certificate for that formula proves non-Hamiltonicity.
5. **Certificates** (`code/certify.sh`). CaDiCaL wrote DRAT proofs for the 2 non-Hamiltonicity formulas and the 24
   toughness formulas. `certify.sh` checks all 26 with drat-trim, converts the 2 non-Hamiltonicity proofs to LRAT and
   checks them again with lrat-check. It also checks that the shipped toughness formulas equal the ones
   `check_toughness_sat.py` generates from `data/`, and it runs a negative control: a non-cut clause must be
   rejected. Output: `outputs/certify.txt` (26 of 26 VERIFIED, 2 of 2 LRAT VERIFIED).
6. **Lemma checks.** p(X_m) for m ≤ 5 uses the fact that K_r ∨ X_m is Hamiltonian iff p(X_m) ≤ r: the values are
   1, 1, 2, 2, 3 (`outputs/path_cover.txt`). X_3 has no Hamiltonian path, by SAT (`hampath_sat.py`) and by plain
   DFS (`dfs_path.py`); X_2 has one. Cycles found in the controls are checked.
7. **Remark 8** (`code/bbv_values.py`). Lists BBV parameters for every t in (3/2, 7/4) with odd denominator ≤ 30,
   and none for even denominators.

All outputs from our run are in `outputs/`.

## Reproducing

Requirements:

- Python ≥ 3.9 with networkx ≥ 3.0 (`pip install -r requirements.txt`; we used Python 3.13.2 and networkx 3.6.1);
- CaDiCaL on `PATH`, or `CADICAL=/path/to/cadical` (we used 3.1.0; the proofs are in binary DRAT);
- a C compiler, `xz`, and `git` (to fetch drat-trim, MIT licence, pinned commit `2e3b2dc`).

No pysat is needed: the scripts write DIMACS files and call the `cadical` binary.

    sh code/run_all.sh     # all checks -> outputs/  (~3 min, plus ~2 min for the 2^30 enumeration of X_5)
    sh code/certify.sh     # check the shipped certificates -> outputs/certify.txt (~2 min; G39's DRAT is the slow one)

`run_all.sh` regenerates the non-Hamiltonicity formulas in `build/`. The cuts CaDiCaL finds can differ between
versions or runs, so the formulas may differ from the shipped ones. They are checked by `check_hamcut_cnf.py` all the
same. `certify.sh` always checks the shipped formulas and proofs. The DFS node count for X_2 depends on Python's
hash seed.

## Files

- `NOTE.md`: statement, construction, proofs, explicit edge lists, prior work.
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
- **Method context:** Zh. G. Nikoghosyan, *Nonhamiltonian graphs with given toughness*, arXiv:1208.5463.
- **Tools:** CaDiCaL (A. Biere et al.), drat-trim and lrat-check (M. Heule et al.), networkx.
- **Author:** Ming-Chih Kao (Stanford University). Developed with Claude (Anthropic). The author reviewed the work and
  takes responsibility for it.

License: Apache-2.0 (code, text, data and certificates in this repository).

===== FILE NOTE.md =====
# Non-Hamiltonian chordal graphs with toughness exactly 3/2

Ming-Chih Kao (Stanford University), 27 November 2026. Version 1.0.

An answer to MathOverflow question 504792, "Is there a chordal graph whose toughness is exactly 3/2 and which is
non-Hamiltonian?" (Licheng Zhang, 9 December 2025, https://mathoverflow.net/questions/504792; only the title is
quoted). The answer is yes. The smallest graph we give has 34 vertices. The construction also gives every rational
toughness in [3/2, 7/4).

## 1. The question

Kratsch asked whether every 3/2-tough chordal graph is Hamiltonian. Bauer, Broersma and Veldman [BBV] answered no.
They built non-Hamiltonian chordal graphs that are (7/4 − ε)-tough for every ε > 0, and stated their toughness as
(ℓ + 3m)/(2m + 1), with ℓ ≥ 2 (p. 321). The MathOverflow question notes that this value is never 3/2: equality
would force ℓ = 3/2. The question asks whether a non-Hamiltonian chordal graph with toughness exactly 3/2 exists. The
asker's computer search found none on at most 13 vertices.

**Conventions.** Graphs are finite and simple. c(H) is the number of components of H, so c of the empty graph is 0.
A graph G that is not complete has toughness τ(G) = min |S| / c(G − S), over all S ⊆ V(G) with c(G − S) ≥ 2. The
path cover number p(H) is the least number of vertex-disjoint paths that cover V(H). A one-vertex path counts as a
path. K_ℓ ∨ H is the join: a clique T on ℓ new vertices, each joined to every vertex of H. For a graph Y and a real
t > 0 we define the *deficit*

  D_t(Y) = max over S ⊆ V(Y) of ( t · c(Y − S) − |S| ).

S = V(Y) is allowed. S = ∅ shows D_t(Y) ≥ t when Y is connected and nonempty.

## 2. Results

**Theorem 1.** For every rational t with 3/2 ≤ t < 7/4 there is a chordal, non-Hamiltonian graph G with
τ(G) = t.

**Corollary 2 (t = 3/2).** Both of the following graphs are chordal and non-Hamiltonian, with toughness exactly 3/2:

- G34 = K_3 ∨ (X_5 ∪ K_1), with 34 vertices and 186 edges;
- G39 = K_3 ∨ (X_3 ∪ X_3), with 39 vertices and 195 edges.

X_m is the block defined in Section 3. Both graphs are traceable, that is, they have a Hamiltonian path
(`code/check_basic.py` gives one). K_6 ∨ (4 copies of X_3), on 78 vertices, also has toughness exactly 3/2 and is
not even traceable (Remark 7).

**What is new, and what is not.** See Section 7 for the sources.

- *t = 3/2.* We know of no earlier chordal non-Hamiltonian graph with toughness exactly 3/2, and no statement that
  one exists. Such a graph cannot be a split graph, since 3/2-tough split graphs are Hamiltonian [KLM, as cited in
  BBS].
- *3/2 < t < 7/4.* BBV's family already realises every rational in this interval whose denominator in lowest
  terms is **odd** (Remark 8; this is a short computation from BBV's stated formula, which they do not draw). Their
  values (ℓ + 3m)/(2m + 1) always have odd denominators. So the new values in (3/2, 7/4) are the rationals with
  **even** denominator, such as 13/8, 17/10 and 19/12. To reach these we join K_ℓ to several copies of one block
  (Section 6).
- *0 < t < 3/2.* The same construction works here too (Remark 6), but we claim nothing new. Exact toughness values
  in this range are known in substance. Nikoghosyan's construction for 1 < t < 3/2 [N, Case 3] produces a split
  graph, so it is chordal, though the paper does not say so. Split graphs also cover t ≤ 1 easily.
- *t ≥ 7/4* is untouched. Whether every 7/4-tough chordal graph is Hamiltonian is open [K18, §4.3]; BBV's examples
  approach 7/4 from below.

The block X_m is BBV's, and the arguments in Sections 3 to 5 are elementary. The contribution is the exact value
3/2, the even-denominator values, and complete proofs with machine checks of the two explicit examples.

## 3. The block X_m (BBV)

For m ≥ 1, X_m has the 6m vertices u_i, v_i, a_i, b_i, p_i, q_i (1 ≤ i ≤ m) and these edges:

- for each i: the triangle u_i a_i b_i, and p_i u_i, p_i a_i, q_i u_i, q_i b_i, v_i a_i, v_i b_i;
- C = {u_1, v_1, …, u_m, v_m} is a clique.

So B_i = {u_i, v_i, a_i, b_i, p_i, q_i} induces a 3-sun (central triangle u_i a_i b_i, ears p_i, q_i, v_i) with the
edge u_i v_i added. This is BBV's graph F_m built from their 3-sun M, with our u, v their p, q (BBV §3, Fig. 3).
X_m is connected. The only edges between different blocks lie inside C, and N(p_i) = {u_i, a_i},
N(q_i) = {u_i, b_i}, N(a_i) = {u_i, b_i, p_i, v_i}, N(b_i) = {u_i, a_i, q_i, v_i}.

**Lemma 3 (F1).** X_m is chordal.

*Proof.* We give a perfect elimination ordering. Eliminate every p_i (remaining neighbourhood {u_i, a_i}, an edge),
then every q_i ({u_i, b_i}), then every a_i ({u_i, b_i, v_i}: a triangle, since u_i v_i ∈ E), then every b_i
({u_i, v_i}). What is left is the clique C. ∎

**Lemma 4 (F2).** p(X_m) ≥ ⌈m/2⌉.

*Proof.* Take a cover of X_m by r disjoint paths. Call a vertex an *end* if it has degree at most 1 in the union of
the paths. Each path has at most two ends, so there are at most 2r ends. We claim that every block B_i contains an
end. Otherwise all six vertices of B_i have degree 2. Since p_i has only the neighbours u_i and a_i, the paths use
p_i u_i and p_i a_i. Likewise they use q_i u_i and q_i b_i. Then u_i already has degree 2, so the second edge at a_i
goes to b_i or v_i, and the second edge at b_i goes to a_i or v_i. If a_i b_i is used, the paths contain the cycle
u_i p_i a_i b_i q_i u_i. Otherwise they use a_i v_i and b_i v_i, and contain the cycle u_i p_i a_i v_i b_i q_i u_i.
Paths contain no cycle, which is a contradiction. The blocks are disjoint, so m ≤ 2r. ∎

**Lemma 5 (F3).** For every real t > 0, D_t(X_m) = t + m · max(0, 2t − 3).

*Proof.* Fix S and write s_i = |S ∩ B_i|. The surviving vertices of C lie in one component, since C is a clique. Let
ε = 1 if some vertex of C survives and ε = 0 otherwise. Any other component of X_m − S avoids C, so it lies inside
one set B_i − C = {p_i, a_i, b_i, q_i}, which induces the path p_i a_i b_i q_i. Let c_i be the number of such
components inside B_i − C. Then c(X_m − S) = ε + Σ c_i, and:

- if u_i ∉ S, then c_i = 0, because u_i is adjacent to p_i, a_i, b_i and q_i;
- c_i ≤ 2 always, since an induced subgraph of a path on 4 vertices has at most 2 components;
- c_i = 1 forces s_i ≥ 2, and c_i = 2 forces s_i ≥ 3. Suppose u_i ∈ S. If v_i ∉ S, any surviving a_i or b_i joins
  the component of v_i. The only possible components inside B_i − C are then {p_i} (which needs a_i ∈ S) and {q_i}
  (which needs b_i ∈ S). So c_i = 1 needs s_i ≥ 2, and c_i = 2 needs {u_i, a_i, b_i} ⊆ S. If v_i ∈ S as well, then
  s_i ≥ 2, and c_i = 2 needs a vertex of the connected path p_i a_i b_i q_i removed, so s_i ≥ 3.

Hence each block contributes t c_i − s_i ≤ max(0, t − 2, 2t − 3) = max(0, 2t − 3), and ε contributes t ε ≤ t, so
D_t(X_m) ≤ t + m max(0, 2t − 3). S = ∅ gives t. S = ∪_i {u_i, a_i, b_i} leaves the clique {v_1, …, v_m} and the 2m
isolated vertices p_i, q_i, which gives (2m + 1)t − 3m = t + m(2t − 3). ∎

## 4. Joins

Let ℓ ≥ 1, k ≥ 2, let Y_1, …, Y_k be nonempty connected graphs, and let G = K_ℓ ∨ (Y_1 ∪ … ∪ Y_k), with clique T.

**(J1) Chordality.** If every Y_j is chordal, so is G. A vertex of T is adjacent to all other vertices, so it lies on
no induced cycle of length at least 4, and such a cycle avoiding T lies in one Y_j.

**(J2) Hamiltonicity.** If G has a Hamiltonian cycle H, then H − T consists of at most ℓ paths that cover
Y_1 ∪ … ∪ Y_k. Each path stays inside one Y_j, since there are no edges between different Y_j. So
Σ_j p(Y_j) ≤ ℓ. **If Σ_j p(Y_j) > ℓ, then G is non-Hamiltonian.** In the same way, a Hamiltonian path leaves at
most ℓ + 1 paths, so Σ_j p(Y_j) > ℓ + 1 makes G non-traceable.

**(J3) Toughness.** G is not complete, because k ≥ 2. If c(G − S) ≥ 2, then T ⊆ S, since a surviving vertex of T
would be adjacent to every other survivor. Write S = T ∪ S_1 ∪ … ∪ S_k with S_j ⊆ V(Y_j). Then
c(G − S) = Σ_j c(Y_j − S_j), and for t > 0

  |S| − t · c(G − S) = ℓ − Σ_j ( t · c(Y_j − S_j) − |S_j| ) ≥ ℓ − Σ_j D_t(Y_j).

**So if ℓ = Σ_j D_t(Y_j), then τ(G) ≥ t.** Moreover τ(G) = t, as soon as maximisers S_j of the deficits can be
chosen with Σ_j c(Y_j − S_j) ≥ 2.

## 5. The example graphs

**Proof of Corollary 2.** For t = 3/2, Lemma 5 gives D_{3/2}(X_m) = 3/2 for every m ≥ 1, with maximiser S = ∅.
Also D_{3/2}(K_1) = max(3/2, −1) = 3/2.

- *G39 = K_3 ∨ (X_3 ∪ X_3).* ℓ = 3 = 3/2 + 3/2. With the maximisers S_1 = S_2 = ∅, S = T leaves 2 components, so
  τ = 3/2 by (J3). By Lemma 4, p(X_3) ≥ 2, so Σ p ≥ 4 > 3, and G39 is non-Hamiltonian by (J2).
- *G34 = K_3 ∨ (X_5 ∪ K_1).* ℓ = 3 = 3/2 + 3/2, and S = T again leaves 2 components, so τ = 3/2. Lemma 4 gives
  p(X_5) ≥ 3, and p(K_1) = 1, so Σ p ≥ 4 > 3, and G34 is non-Hamiltonian.

Both are chordal by Lemma 3 and (J1). ∎

**Explicit description.** The vertex names are those of Section 3, with the prefix x0_ or x1_ for the copy and
t0, t1, t2 for T. G34's K_1 vertex is z. The graph6 strings use the vertex order t0, t1, t2, then each copy in turn,
with block order u_1 v_1 a_1 b_1 p_1 q_1 u_2 …, then z. `data/*.labels` gives the order and `data/*.edges` gives
all edges with indices and names.

    G39:  f~~~~jq}Fo{BwFwD[AVoo}EF_?^??~??j_?Qw??F???{??Bw??Fw??D[??AV???ow??EF_???^????~????j_???Qw??EEF???oo{????Bw????Fw????D[????AO
    G34:  a~~~~jq}Fo{BwFwD[AVoo}EF_?^??~??j_?Q}EEFooo{??Bw??Fw??D[??AVoooo}EEEF_???^????~????j_???Qw?????

In both graphs t0, t1 and t2 are adjacent to every other vertex. That accounts for 3 + 3·36 = 111 edges in G39 and
3 + 3·31 = 96 in G34. The remaining edges are:

<details><summary>G39: the other 84 edges (two copies of X_3)</summary>

```
x0_u1-x0_v1 x0_u1-x0_a1 x0_u1-x0_b1 x0_u1-x0_p1 x0_u1-x0_q1 x0_u1-x0_u2 x0_u1-x0_v2 x0_u1-x0_u3 x0_u1-x0_v3 x0_v1-x0_a1
x0_v1-x0_b1 x0_v1-x0_u2 x0_v1-x0_v2 x0_v1-x0_u3 x0_v1-x0_v3 x0_a1-x0_b1 x0_a1-x0_p1 x0_b1-x0_q1 x0_u2-x0_v2 x0_u2-x0_a2
x0_u2-x0_b2 x0_u2-x0_p2 x0_u2-x0_q2 x0_u2-x0_u3 x0_u2-x0_v3 x0_v2-x0_a2 x0_v2-x0_b2 x0_v2-x0_u3 x0_v2-x0_v3 x0_a2-x0_b2
x0_a2-x0_p2 x0_b2-x0_q2 x0_u3-x0_v3 x0_u3-x0_a3 x0_u3-x0_b3 x0_u3-x0_p3 x0_u3-x0_q3 x0_v3-x0_a3 x0_v3-x0_b3 x0_a3-x0_b3
x0_a3-x0_p3 x0_b3-x0_q3 x1_u1-x1_v1 x1_u1-x1_a1 x1_u1-x1_b1 x1_u1-x1_p1 x1_u1-x1_q1 x1_u1-x1_u2 x1_u1-x1_v2 x1_u1-x1_u3
x1_u1-x1_v3 x1_v1-x1_a1 x1_v1-x1_b1 x1_v1-x1_u2 x1_v1-x1_v2 x1_v1-x1_u3 x1_v1-x1_v3 x1_a1-x1_b1 x1_a1-x1_p1 x1_b1-x1_q1
x1_u2-x1_v2 x1_u2-x1_a2 x1_u2-x1_b2 x1_u2-x1_p2 x1_u2-x1_q2 x1_u2-x1_u3 x1_u2-x1_v3 x1_v2-x1_a2 x1_v2-x1_b2 x1_v2-x1_u3
x1_v2-x1_v3 x1_a2-x1_b2 x1_a2-x1_p2 x1_b2-x1_q2 x1_u3-x1_v3 x1_u3-x1_a3 x1_u3-x1_b3 x1_u3-x1_p3 x1_u3-x1_q3 x1_v3-x1_a3
x1_v3-x1_b3 x1_a3-x1_b3 x1_a3-x1_p3 x1_b3-x1_q3
```
</details>

<details><summary>G34: the other 90 edges (X_5; z has no other neighbours)</summary>

```
x0_u1-x0_v1 x0_u1-x0_a1 x0_u1-x0_b1 x0_u1-x0_p1 x0_u1-x0_q1 x0_u1-x0_u2 x0_u1-x0_v2 x0_u1-x0_u3 x0_u1-x0_v3 x0_u1-x0_u4
x0_u1-x0_v4 x0_u1-x0_u5 x0_u1-x0_v5 x0_v1-x0_a1 x0_v1-x0_b1 x0_v1-x0_u2 x0_v1-x0_v2 x0_v1-x0_u3 x0_v1-x0_v3 x0_v1-x0_u4
x0_v1-x0_v4 x0_v1-x0_u5 x0_v1-x0_v5 x0_a1-x0_b1 x0_a1-x0_p1 x0_b1-x0_q1 x0_u2-x0_v2 x0_u2-x0_a2 x0_u2-x0_b2 x0_u2-x0_p2
x0_u2-x0_q2 x0_u2-x0_u3 x0_u2-x0_v3 x0_u2-x0_u4 x0_u2-x0_v4 x0_u2-x0_u5 x0_u2-x0_v5 x0_v2-x0_a2 x0_v2-x0_b2 x0_v2-x0_u3
x0_v2-x0_v3 x0_v2-x0_u4 x0_v2-x0_v4 x0_v2-x0_u5 x0_v2-x0_v5 x0_a2-x0_b2 x0_a2-x0_p2 x0_b2-x0_q2 x0_u3-x0_v3 x0_u3-x0_a3
x0_u3-x0_b3 x0_u3-x0_p3 x0_u3-x0_q3 x0_u3-x0_u4 x0_u3-x0_v4 x0_u3-x0_u5 x0_u3-x0_v5 x0_v3-x0_a3 x0_v3-x0_b3 x0_v3-x0_u4
x0_v3-x0_v4 x0_v3-x0_u5 x0_v3-x0_v5 x0_a3-x0_b3 x0_a3-x0_p3 x0_b3-x0_q3 x0_u4-x0_v4 x0_u4-x0_a4 x0_u4-x0_b4 x0_u4-x0_p4
x0_u4-x0_q4 x0_u4-x0_u5 x0_u4-x0_v5 x0_v4-x0_a4 x0_v4-x0_b4 x0_v4-x0_u5 x0_v4-x0_v5 x0_a4-x0_b4 x0_a4-x0_p4 x0_b4-x0_q4
x0_u5-x0_v5 x0_u5-x0_a5 x0_u5-x0_b5 x0_u5-x0_p5 x0_u5-x0_q5 x0_v5-x0_a5 x0_v5-x0_b5 x0_a5-x0_b5 x0_a5-x0_p5 x0_b5-x0_q5
```
</details>

## 6. Proof of Theorem 1

Let t = a/b in lowest terms, 3/2 ≤ t < 7/4.

- **t = 3/2.** This is Corollary 2.
- **3/2 < t < 7/4.** Since 7/2 − 2t > 0, we can choose an even m ≥ 2 with m(7/2 − 2t) > t. By Lemma 5,
  D := D_t(X_m) = t + m(2t − 3), a positive rational (D > 3/2). By Lemma 4, p(X_m) ≥ m/2, and
  m/2 − D = m(7/2 − 2t) − t > 0, so p(X_m) > D. Choose k ≥ 2 with ℓ := kD an integer (k = 2b works). Let
  G = K_ℓ ∨ (k copies of X_m). Then ℓ = Σ D_t(Y_j). The maximisers S_j = ∪_i {u_i, a_i, b_i} leave
  k(2m + 1) ≥ 2 components, so τ(G) = t by (J3). Also Σ p(Y_j) = k p(X_m) > kD = ℓ, so G is non-Hamiltonian by
  (J2). G is chordal by Lemma 3 and (J1). ∎

G has ℓ + 6km vertices. For example, t = 13/8 needs m(1/4) > 13/8, so m = 8. Then D = 13/8 + 8/4 = 29/8, k = 8
and ℓ = 29, which gives K_29 ∨ (8 copies of X_8) on 413 vertices. We have not tried to minimise the size.

**Remark 6 (t < 3/2).** The same proof covers every rational 0 < t < 3/2. Take k = 2b copies of X_3. Then
D_t(X_3) = t with maximiser ∅, so ℓ = kt = 2a, S = T leaves k ≥ 2 components, and Σ p ≥ 2k > kt = ℓ. As explained
in Section 2, we do not claim this range as new.

**Remark 7 (non-traceable examples).** Keep ℓ = Σ D_t(Y_j) and take k so large that k(p(X_m) − D_t(X_m)) > 1 (with
kD_t integral). Then Σ p > ℓ + 1, and (J2) makes G non-traceable at the same toughness. For t = 3/2 and X_3 we need
k(2 − 3/2) > 1, so k = 4 and ℓ = 6, which gives K_6 ∨ 4X_3 on 78 vertices. Removing a vertex of T instead would lower
the toughness to (ℓ − 1)/k. This remark has no machine check.

**Remark 8 (BBV's values).** In our notation BBV's chordal graphs are K_ℓ ∨ X_m. Their toughness value agrees with
Lemma 5 and (J3) for k = 1: ℓ = D_t(X_m) = t + m(2t − 3) is the same as t = (ℓ + 3m)/(2m + 1). In lowest terms,
the denominator of (ℓ + 3m)/(2m + 1) divides 2m + 1, so it is odd. Conversely, let t = a/b with b odd and
3/2 < t < 7/4. Since gcd(2a − 3b, b) = gcd(2a, b) = 1, the integers m with ℓ = m(2t − 3) + t integral form a residue
class mod b. For large m in that class, ℓ ≥ 2 and m ≥ 2ℓ + 1 (equivalently m(7 − 4t) ≥ 2t + 1), which is BBV's
non-Hamiltonicity range (their Remark 1). `code/bbv_values.py` lists the least such pair for every such t with
b ≤ 30. For example, 8/5 is the toughness of K_3 ∨ X_7. With k = 1 an even denominator is impossible. It is the
k ≥ 2 copies that reach it.

## 7. Prior work

- [BBV] D. Bauer, H. J. Broersma, H. J. Veldman, Not every 2-tough graph is Hamiltonian, *Discrete Appl. Math.* 99
  (2000) 317–321, doi:10.1016/S0166-218X(99)00141-9. The block, the (7/4 − ε)-tough chordal examples and the
  formula (ℓ + 3m)/(2m + 1) for ℓ ≥ 2, stated with a proof sketch.
- [N] Zh. G. Nikoghosyan, Nonhamiltonian graphs with given toughness, arXiv:1208.5463 (v4, 2012). Every rational
  0 < t < 9/4 is the toughness of a non-Hamiltonian graph. It deals with *general* graphs. Its examples for t = 3/2
  and t > 3/2 are not chordal: for instance, in G(L(2), x, y, ℓ, m) the vertices x_i w_2 w_4 y_i induce a C4. Its
  Case 3 (1 < t < 3/2) graph is a split graph (see Section 2). Nikoghosyan also reaches exact values by joining a
  clique to blocks, which is the same method in spirit as Section 4. There he mixes two block types, while we take
  several copies of one block.
- [BBS] D. Bauer, H. Broersma, E. Schmeichel, Toughness in graphs — a survey, *Graphs Combin.* 22 (2006) 1–35,
  doi:10.1007/s00373-006-0649-0. Kratsch's question; the split and chordal results (Theorems 45, 76–80).
- [KLM] D. Kratsch, J. Lehel, H. Müller, Toughness, hamiltonicity and split graphs, *Discrete Math.* 150 (1996)
  231–245. 3/2-tough split graphs are Hamiltonian. *We have not read this paper; we cite it as stated in [BBS].*
- [Br] H. Broersma, How tough is toughness?, *Bull. EATCS* 117 (2015) 28–52. Asks whether 2-tough chordal graphs are
  Hamiltonian.
- [KK] A. Kabela, T. Kaiser, 10-tough chordal graphs are Hamiltonian, *J. Combin. Theory Ser. B* 122 (2017)
  417–427, doi:10.1016/j.jctb.2016.07.002.
- [K18] A. Kabela, Toughness and Hamiltonicity of graphs, PhD thesis, University of West Bohemia, 2018. §4.3 asks
  whether 7/4-tough chordal graphs are Hamiltonian.

**Search.** On 27 November 2026 we read the full texts of BBV, Nikoghosyan, BBS, Broersma 2015, Kabela–Kaiser,
Kabela 2018 (thesis and Discrete Math. 342 (2019) 55–63), S. Shan (arXiv:2609.05414, arXiv:2611.12519) and Zhang et
al. (arXiv:2404.15663). None of them states a chordal non-Hamiltonian graph with toughness exactly 3/2, or exact
chordal values beyond BBV's formula. We also searched the MathOverflow thread (no answers or comments as of that
date), Zenodo, GitHub and arXiv. We could not read Kratsch–Lehel–Müller (1996), Bauer–Katona–Kratsch–Veldman
(Discrete Appl. Math. 99 (2000) 323–329), Chen–Jacobson–Kézdy–Lehel (Networks 31 (1998) 29–38),
Broersma–Xiong–Yoshimoto (Discrete Math. 307 (2007) 832–838) or Böhme–Harant–Tkáč (J. Graph Theory 32 (1999)
405–410). Any of them could contain relevant examples, so the novelty claims hold only as far as we searched.

## 8. Machine checks

The proofs above do not rely on a computer. For the two t = 3/2 examples, every property in Corollary 2 is also
checked directly from the graph6 data, without using the lemmas. The general theorem is checked only through its
ingredients, for small m. See README.md for commands and the outputs/ folder for logs.

| Claim | Check | Code |
| --- | --- | --- |
| G34, G39 chordal | networkx `is_chordal`, and the explicit elimination order of Lemma 3 | `check_basic.py` |
| τ(G34) = τ(G39) = 3/2 | S = T gives 3/2. SAT: for each c = 2..α(G), no S with c(G − S) ≥ c and \|S\| < 3c/2 (24 UNSAT formulas, each with a DRAT proof checked by drat-trim) | `check_basic.py`, `check_toughness_sat.py`, `certify.sh` |
| τ ≥ 3/2, second method | exhaustive enumeration of all 2^18 (X_3) and 2^30 (X_5) subsets, combined using only T ⊆ S | `profile.c`, `check_profile.py` |
| G34, G39 non-Hamiltonian | SAT on edge variables with subtour cuts. `check_hamcut_cnf.py` checks that every clause holds for every Hamiltonian cycle. drat-trim checks the DRAT refutation, and lrat-check checks its LRAT translation | `hamcut.py`, `check_hamcut_cnf.py`, `certify.sh` |
| Lemma 5 | exact, for m ≤ 5 and t = j/20, 0 < t ≤ 4, by enumerating all subsets | `profile.c`, `check_profile.py` |
| Lemma 4 | p(X_m) = 1, 1, 2, 2, 3 for m = 1..5, since K_r ∨ X_m is Hamiltonian iff p(X_m) ≤ r; X_3 has no Hamiltonian path (SAT and plain DFS) | `hamcut.py`, `hampath_sat.py`, `dfs_path.py` |
| Remark 8 | BBV parameters for every t in (3/2, 7/4) with odd denominator ≤ 30, none for even | `bbv_values.py` |

Controls: K_4 ∨ 2X_3 and K_2 ∨ X_3 are Hamiltonian, and the cycles found are checked. K_2 ∨ 2X_3 has a 2-element
cut with 2 components, which the toughness encoding finds. The minimum |S| with c(X_3 − S) ≥ 7 is 9. Adding a clause
that is not a cut makes `check_hamcut_cnf.py` fail. No Lean formalisation is part of this release.

## Acknowledgement

The construction, proofs and code were developed with Claude (Anthropic). Claude Fable 5.2 reconstructed BBV's block, which we then
confirmed against BBV's paper. The proof was refereed by Fable, Gemini 4 Neon and Astra 6.2 (automated reviews, not human peer
review; see `reviews/`). The author checked the work and takes responsibility for it.

===== FILE CITATION.cff =====
cff-version: 1.2.0
message: "If you use these graphs or this construction, please cite them as below."
title: "Non-Hamiltonian chordal graphs with toughness exactly 3/2 (an answer to MathOverflow 504792)"
authors:
  - family-names: Kao
    given-names: Ming-Chih
    affiliation: Stanford University
type: dataset
version: 1.0.0
date-released: 2026-11-27
license: Apache-2.0
repository-code: "https://github.com/koolkao/mo504792-chordal-toughness"
keywords: [chordal graphs, toughness, Hamiltonian cycles, SAT, DRAT, MathOverflow]
references:
  - type: article
    title: "Not every 2-tough graph is Hamiltonian"
    authors: [{family-names: Bauer, given-names: Douglas}, {family-names: Broersma, given-names: Hajo J.}, {family-names: Veldman, given-names: Henk Jan}]
    journal: "Discrete Applied Mathematics"
    volume: 99
    year: 2000
    start: 317
    end: 321
    doi: 10.1016/S0166-218X(99)00141-9
  - type: article
    title: "Nonhamiltonian graphs with given toughness"
    authors: [{family-names: Nikoghosyan, given-names: Zhora G.}]
    year: 2012
    identifiers: [{type: other, value: "arXiv:1208.5463"}]
  - type: article
    title: "Toughness in graphs -- a survey"
    authors: [{family-names: Bauer, given-names: Douglas}, {family-names: Broersma, given-names: Hajo}, {family-names: Schmeichel, given-names: Edward}]
    journal: "Graphs and Combinatorics"
    volume: 22
    year: 2006
    doi: 10.1007/s00373-006-0649-0

===== FILE .zenodo.json =====
{
  "title": "Non-Hamiltonian chordal graphs with toughness exactly 3/2 (an answer to MathOverflow 504792)",
  "upload_type": "dataset",
  "version": "1.0.0",
  "creators": [
    {
      "name": "Kao, Ming-Chih",
      "affiliation": "Stanford University"
    }
  ],
  "description": "MathOverflow question 504792 (Licheng Zhang, 2025) asks whether some chordal graph with toughness exactly 3/2 is non-Hamiltonian; the chordal family of Bauer, Broersma and Veldman (2000) has toughness values (l+3m)/(2m+1), never 3/2. We answer yes: K_3 joined to (X_5 plus K_1), on 34 vertices, and K_3 joined to two copies of X_3, on 39 vertices, are chordal, non-Hamiltonian and have toughness exactly 3/2, where X_m is the Bauer-Broersma-Veldman block. More generally, joining a clique to several copies of X_m gives a chordal non-Hamiltonian graph with toughness exactly t for every rational t in [3/2, 7/4). Bauer, Broersma and Veldman's own family already realises the rationals in (3/2, 7/4) with odd denominator (a consequence of their formula); the new values are t = 3/2 and the rationals in (3/2, 7/4) with even denominator, as far as we searched. Exact values below 3/2 are known in substance (Nikoghosyan, arXiv:1208.5463, Case 3, gives split, hence chordal, graphs) and are not claimed. The repository contains the note with full proofs, graph6 and edge-list data, and verification code: chordality, toughness (by SAT for every possible number of components, and independently by exhaustive enumeration of all 2^18 and 2^30 vertex subsets of the blocks), and non-Hamiltonicity (by SAT with subtour cuts). Every UNSAT result comes with a DRAT proof checked by drat-trim; the two non-Hamiltonicity proofs are also checked as LRAT by lrat-check, and an independent script checks that every clause of those formulas holds for every Hamiltonian cycle. There is no Lean formalisation in this release. Developed with Claude (Anthropic); automated referee reports are included.",
  "license": "Apache-2.0",
  "keywords": [
    "chordal graphs",
    "toughness",
    "Hamiltonian cycles",
    "SAT",
    "DRAT",
    "MathOverflow"
  ],
  "related_identifiers": [
    {
      "identifier": "https://mathoverflow.net/questions/504792",
      "relation": "isSupplementTo",
      "scheme": "url"
    },
    {
      "identifier": "10.1016/S0166-218X(99)00141-9",
      "relation": "references",
      "scheme": "doi"
    },
    {
      "identifier": "arXiv:1208.5463",
      "relation": "references",
      "scheme": "arxiv"
    },
    {
      "identifier": "10.1007/s00373-006-0649-0",
      "relation": "references",
      "scheme": "doi"
    }
  ]
}

===== FILE requirements.txt =====
networkx>=3.0

===== FILE code/graphs.py =====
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

===== FILE code/common.py =====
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
    if 's UNSATISFIABLE' in out:
        return 'UNSAT', None
    if 's SATISFIABLE' in out:
        true = {int(x) for line in out.splitlines() if line.startswith('v')
                for x in line.split()[1:] if int(x) > 0}
        return 'SAT', true
    raise RuntimeError(f'cadical gave no answer on {cnf}: rc={r.returncode}\n{out[-2000:]}\n{r.stderr[-2000:]}')

===== FILE code/check_basic.py =====
"""Basic properties of the two t = 3/2 examples, read from data/*.g6.

For G in {G39, G34} it checks, and exits non-zero on any failure:
  1. data/G.g6 is exactly the graph built by graphs.py (same labelled graph, same vertex order);
  2. order and size; connected; not complete;
  3. chordal, twice: networkx.is_chordal, and the explicit perfect elimination ordering of NOTE.md
     (all p, then all q, then all a, then all b, then the clique C of each copy and z, then T);
  4. the independence number alpha(G) (bounds the number of components of G - S; used by check_toughness.py);
  5. the cut S = T leaves exactly 2 components (ratio 3/2, so tau(G) <= 3/2);
  6. an explicit Hamiltonian path (both examples are traceable; this is a sanity check, not part of the claim).
"""
import itertools, sys
import networkx as nx
from common import example, components
import graphs

EXPECT = {'G39': (39, 195), 'G34': (34, None)}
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
    check(n == EXPECT[name][0] and (EXPECT[name][1] is None or e == EXPECT[name][1]), 'order and size')
    check(nx.is_connected(g), 'connected')
    check(e < n * (n - 1) // 2, 'not complete')
    check(nx.is_chordal(g), 'chordal (networkx.is_chordal)')
    rank = {'p': 0, 'q': 1, 'a': 2, 'b': 3, 'u': 4, 'v': 4, 'z': 4, 't': 5}
    order = sorted(g.nodes, key=lambda v: (rank[letter(names[v])], v))
    check(is_peo(g, order), 'chordal (explicit perfect elimination ordering p, q, a, b, C, T)')
    alpha = int(nx.max_weight_clique(nx.complement(g), weight=None)[1])
    print(f'  alpha(G) = {alpha}')
    T = [inv[f't{i}'] for i in range(3)]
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

===== FILE code/check_toughness_sat.py =====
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
tmp = tempfile.mkdtemp()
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

===== FILE code/check_profile.py =====
"""Checks that use the exhaustive component profiles written by profile.c (no SAT).

A profile of X_m lists maxc[s] = max c(X_m - S) over all S with |S| = s (all 2^(6m) subsets enumerated).
  1. (F3) D_t(X_m) = max_S (t c(X_m - S) - |S|) = t + m max(0, 2t - 3), exactly (rational arithmetic), for
     t = j/20, j = 1..80 (0 < t <= 4), for every X_m whose profile is given.
  2. tau >= 3/2 for G39 = K_3 v (X_3 u X_3) and G34 = K_3 v (X_5 u K_1), exhaustively. This uses one observation:
     a set S with c(G - S) >= 2 contains T = V(K_3), since a surviving vertex of T is adjacent to every other
     survivor. Then G - S is the disjoint union of the parts minus S, so c(G - S) <= maxc_1[s_1] + maxc_2[s_2]
     with equality attainable, and tau(G) >= 3/2 iff 3 + s_1 + s_2 >= (3/2)(maxc_1[s_1] + maxc_2[s_2]) for all
     s_1, s_2 with maxc_1[s_1] + maxc_2[s_2] >= 2. The minimum ratio found is printed (it is 3/2, at S = T).
usage: python3 check_profile.py PROFILE_DIR    (files prof_X<m>.txt; prof_X3.txt and prof_X5.txt needed for 2)
"""
import os, sys
from fractions import Fraction as F

d = sys.argv[1]
ok = True


def load(m):
    p = os.path.join(d, f'prof_X{m}.txt')
    if not os.path.exists(p):
        return None
    lines = open(p).read().split()
    assert lines[0] == f'n={6 * m}', p
    best = {}
    for tok in lines[1:]:
        if tok.startswith('s='):
            s = int(tok[2:])
        elif tok.startswith('maxc='):
            best[s] = int(tok[5:])
    assert sorted(best) == list(range(6 * m + 1)), p
    return best


profiles = {m: load(m) for m in range(1, 7) if load(m) is not None}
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

===== FILE code/profile.c =====
/* Component profile of a small graph, by exhaustive enumeration of all vertex subsets.
 * For every s = 0..n it prints maxc[s] = max { c(X - S) : |S| = s } (c = number of components; S = V gives 0).
 * Input: edge list "name1 name2" per line (written by `python3 graphs.py --edges X<m> FILE`). At most 40 vertices.
 * Build: cc -O2 -o profile profile.c      Usage: ./profile X3.edges
 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
static int n = 0;
static char names[64][32];
static unsigned long long adj[64];
static int id(const char *s) {
  for (int i = 0; i < n; i++) if (!strcmp(names[i], s)) return i;
  if (n == 40) { fprintf(stderr, "too many vertices\n"); exit(2); }
  strcpy(names[n], s); adj[n] = 0; return n++;
}
int main(int argc, char **argv) {
  if (argc != 2) { fprintf(stderr, "usage: %s EDGES\n", argv[0]); return 2; }
  FILE *f = fopen(argv[1], "r");
  if (!f) { perror(argv[1]); return 2; }
  char a[32], b[32];
  while (fscanf(f, "%31s %31s", a, b) == 2) {
    int i = id(a), j = id(b);
    if (i == j) { fprintf(stderr, "loop\n"); return 2; }
    adj[i] |= 1ULL << j; adj[j] |= 1ULL << i;
  }
  int best[65];
  for (int i = 0; i <= n; i++) best[i] = -1;
  unsigned long long full = (1ULL << n) - 1;
  for (unsigned long long S = 0;; S++) {
    unsigned long long R = full & ~S;   /* surviving vertices */
    int c = 0;
    while (R) {                         /* flood one component at a time */
      unsigned long long comp = R & (~R + 1), fr = comp;
      while (fr) {
        int v = __builtin_ctzll(fr); fr &= fr - 1;
        unsigned long long nb = adj[v] & R & ~comp;
        comp |= nb; fr |= nb;
      }
      R &= ~comp; c++;
    }
    int s = __builtin_popcountll(S);
    if (c > best[s]) best[s] = c;
    if (S == full) break;
  }
  printf("n=%d\n", n);
  for (int s = 0; s <= n; s++) printf("s=%d maxc=%d\n", s, best[s]);
  return 0;
}

===== FILE code/hamcut.py =====
"""Hamiltonian cycle search by SAT with lazy subtour cuts (needs CaDiCaL on PATH, or CADICAL=...).

One Boolean variable per edge. Base clauses: every vertex has exactly two chosen edges
  (at most 2: no three edges at a vertex together; at least 2: for each edge e at v, some other edge at v).
Then repeat: solve; if the chosen edges form several cycles, add for each cycle's vertex set U the clause
"some edge leaving U is chosen"; stop when UNSAT (no Hamiltonian cycle) or when one cycle covers all vertices.
Every clause is satisfied by every Hamiltonian cycle (for n >= 3), so UNSAT proves non-Hamiltonicity;
code/check_hamcut_cnf.py re-checks that claim clause by clause, independently of this program.

usage: python3 hamcut.py GRAPH.g6 [--cnf OUT.cnf]
       python3 hamcut.py --build l k m      # K_l v (k copies of X_m), built by graphs.py (controls, path covers)
With --cnf, the final formula (the UNSAT one, or the last satisfiable one) is written to OUT.cnf with a
"c edge <var> <i> <j>" comment for every variable, for certification.
"""
import itertools, os, sys, tempfile
import networkx as nx
from common import read_g6, write_cnf, cadical

args = sys.argv[1:]
cnf_out = args[args.index('--cnf') + 1] if '--cnf' in args else None
if args[0] == '--build':
    import graphs
    l, k, m = map(int, args[1:4])
    g = nx.convert_node_labels_to_integers(graphs.kX(l, k, m))
    label = f'K_{l} v {k}X_{m}' if l else f'{k}X_{m}'
else:
    g = read_g6(args[0])
    label = os.path.basename(args[0])

V = sorted(g.nodes)
E = sorted(tuple(sorted(e)) for e in g.edges)
var = {e: i + 1 for i, e in enumerate(E)}
inc = {v: [var[e] for e in E if v in e] for v in V}
base = []
for v in V:
    L = inc[v]
    base += [[-a, -b, -c] for a, b, c in itertools.combinations(L, 3)]
    base += [[x for x in L if x != a] for a in L]
cuts = []
tmp = tempfile.mkdtemp()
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
        break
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
        break
    for U in comps:
        cuts.append([var[e] for e in E if (e[0] in U) != (e[1] in U)])

===== FILE code/check_hamcut_cnf.py =====
"""Independent check that a CNF written by hamcut.py is satisfied by every Hamiltonian cycle of the graph.

Together with a checked DRAT/LRAT refutation of the CNF this proves the graph non-Hamiltonian, without trusting
hamcut.py or the SAT solver. The check does not use hamcut.py. It reads the graph from its graph6 file and
the variable map from the "c edge <var> <i> <j>" comments, and checks:
  - the map is a bijection between the variables 1..N of the header and the edges of the graph;
  - every clause has one of three forms, each satisfied by the edge set H of any Hamiltonian cycle (n >= 3):
      (a) -e -f -g with e, f, g three distinct edges at one vertex       (H has at most 2 edges at a vertex);
      (b) all edges at a vertex v except one, all positive               (H has at least 2 edges at v);
      (c) a set F of edges, all positive, such that G - F is disconnected (H is connected and spanning, so it
          uses an edge of every edge cut).
usage: python3 check_hamcut_cnf.py GRAPH.g6 FORMULA.cnf
"""
import sys
import networkx as nx
from common import read_g6

g = read_g6(sys.argv[1])
n = g.number_of_nodes()
assert n >= 3
edge = {}
clauses = []
header = None
cur = []
for line in open(sys.argv[2]):
    if line.startswith('c edge '):
        _, _, v, i, j = line.split()
        edge[int(v)] = frozenset((int(i), int(j)))
    elif line.startswith('c'):
        continue
    elif line.startswith('p'):
        header = tuple(map(int, line.split()[2:4]))
    else:
        for x in map(int, line.split()):
            if x == 0:
                clauses.append(cur)
                cur = []
            else:
                cur.append(x)
assert not cur and header is not None
nvars, ncl = header
assert ncl == len(clauses), 'clause count differs from header'
assert sorted(edge) == list(range(1, nvars + 1)), 'variables are not exactly 1..N'
assert len(set(edge.values())) == nvars, 'two variables share an edge'
assert set(edge.values()) == {frozenset(e) for e in g.edges}, 'variables do not match the edges of the graph'
inc = {v: {x for x, e in edge.items() if v in e} for v in g.nodes}
kinds = {'a': 0, 'b': 0, 'c': 0}
for c in clauses:
    s = set(c)
    assert len(s) == len(c), 'repeated literal'
    if all(x < 0 for x in c):
        es = [edge[-x] for x in c]
        assert len(c) == 3 and frozenset.intersection(*es), f'bad negative clause {c}'
        kinds['a'] += 1
        continue
    assert all(x > 0 for x in c), f'mixed clause {c}'
    if any(s < inc[v] and len(inc[v] - s) == 1 for v in g.nodes):
        kinds['b'] += 1
        continue
    h = g.copy()
    h.remove_edges_from(tuple(edge[x]) for x in c)
    assert not nx.is_connected(h), f'positive clause {c} is not an edge cut'
    kinds['c'] += 1
print(f'{sys.argv[2]}: {len(clauses)} clauses valid for every Hamiltonian cycle '
      f'(at-most-2: {kinds["a"]}, at-least-2: {kinds["b"]}, cut: {kinds["c"]}); variables = the {nvars} edges')

===== FILE code/hampath_sat.py =====
"""Hamiltonian path of a small graph by SAT (position encoding; needs CaDiCaL).

Variables x(i, p) "vertex i is at position p" (n x n). Each vertex has exactly one position, each position exactly
one vertex, and consecutive positions hold adjacent vertices. A model is decoded and checked.
usage: python3 hampath_sat.py EDGES      (plain "name name" edge list, e.g. from graphs.py --edges X3 FILE)
"""
import itertools, os, sys, tempfile
import networkx as nx
from common import cadical, write_cnf

g = nx.read_edgelist(sys.argv[1])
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
path = os.path.join(tempfile.mkdtemp(), 'hp.cnf')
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

===== FILE code/dfs_path.py =====
"""Hamiltonian path of a small graph by plain depth-first search (no SAT; independent of hampath_sat.py).

Tries every start vertex and every extension; reports the first Hamiltonian path found (checked), or that none
exists, with the number of search nodes.
usage: python3 dfs_path.py EDGES      (plain "name name" edge list)
"""
import os, sys
import networkx as nx

g = nx.read_edgelist(sys.argv[1])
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

===== FILE code/bbv_values.py =====
"""Which rationals in (3/2, 7/4) are already toughness values of Bauer-Broersma-Veldman's chordal graphs?

BBV (2000, p. 321) state that their chordal graph K_l v X_m (in our notation) has toughness (l + 3m)/(2m + 1) for
l >= 2, and is non-Hamiltonian for m >= 2l + 1 (their Remark 1). In lowest terms such a value has an odd
denominator (it divides 2m + 1). Conversely, for t = a/b in lowest terms with b odd and 3/2 < t < 7/4, the
equation l = m(2t - 3) + t has integer solutions m in an arithmetic progression (2a - 3b is invertible mod b), and
m >= 2l + 1 holds once m(7 - 4t) >= 2t + 1. This script finds the least such (l, m) for every a/b with b <= B and
reports that none is found when b is even. (None can exist for even b: the reduced denominator of (l+3m)/(2m+1)
divides 2m + 1, which is odd. The search for even b is only a consistency check.)
So the rationals in (3/2, 7/4) that are new here are exactly those with even denominator; t = 3/2 is the
boundary case (l = 3/2 is not an integer).
usage: python3 bbv_values.py [B]   (default 30)
"""
import sys
from fractions import Fraction as F
from math import gcd

B = int(sys.argv[1]) if len(sys.argv) > 1 else 30
lo, hi = F(3, 2), F(7, 4)
ok = True
rows = []
for b in range(1, B + 1):
    for a in range(1, 2 * b):
        t = F(a, b)
        if gcd(a, b) != 1 or not lo < t < hi:
            continue
        mmax = int((2 * t + 1) / (7 - 4 * t)) + 2 * b + 2   # covers a full residue period beyond the threshold
        sol = None
        for m in range(1, mmax + 1):
            l = m * (2 * t - 3) + t
            if l.denominator == 1 and l >= 2 and m >= 2 * l + 1:
                assert F(int(l) + 3 * m, 2 * m + 1) == t
                sol = (int(l), m)
                break
        if (sol is not None) != (b % 2 == 1):
            ok = False
        rows.append((b, t, sol))
odd = [r for r in rows if r[0] % 2]
even = [r for r in rows if r[0] % 2 == 0]
print(f'rationals a/b in (3/2, 7/4), lowest terms, b <= {B}: {len(rows)}')
print(f'  odd b : {len(odd)}, BBV parameters found for {sum(r[2] is not None for r in odd)}')
print(f'  even b: {len(even)}, BBV parameters found for {sum(r[2] is not None for r in even)}')
for b, t, sol in rows[:12]:
    print(f'    t = {t}: ' + (f'BBV K_{sol[0]} v X_{sol[1]}' if sol else 'not a BBV value (even denominator)'))
print('ALL OK' if ok else 'FAILURES')
sys.exit(0 if ok else 1)

===== FILE code/run_all.sh =====
#!/bin/sh
# Re-run every check and write the outputs to outputs/. Run from the repository root:  sh code/run_all.sh
# Needs: python3 with networkx, cadical on PATH (or CADICAL=/path/to/cadical), a C compiler (cc).
# The X_5 profile enumerates 2^30 subsets (minutes); set SKIP_X5=1 to reuse build/prof_X5.txt if present.
set -e
cd "$(dirname "$0")/.."
mkdir -p build outputs
NICE="nice -n 19"
PY="$NICE python3"
{
  echo "# run_all.sh, $(date -u '+%Y-%m-%d %H:%M UTC')"
  python3 -c 'import sys, networkx; print("python", sys.version.split()[0], "networkx", networkx.__version__)'
  echo "cadical $(${CADICAL:-cadical} --version)"
} > outputs/versions.txt

$PY code/graphs.py build/ > outputs/build.txt                     # rebuild the examples in build/ ...
for f in G39 G34; do cmp build/$f.g6 data/$f.g6; done             # ... and compare with data/
echo "rebuilt data/G39.g6 and data/G34.g6: identical" >> outputs/build.txt

$PY code/check_basic.py > outputs/check_basic.txt                 # order, size, chordality, alpha, S = T, traceable

for m in 1 2 3 4 5; do python3 code/graphs.py --edges X$m build/X$m.edges; done
$NICE cc -O2 -o build/profile code/profile.c
for m in 1 2 3 4; do $NICE build/profile build/X$m.edges > build/prof_X$m.txt; done
if [ -z "$SKIP_X5" ] || [ ! -s build/prof_X5.txt ]; then $NICE build/profile build/X5.edges > build/prof_X5.txt; fi
cp build/prof_X*.txt outputs/
$PY code/check_profile.py build > outputs/check_profile.txt       # (F3) exhaustively; tau >= 3/2 without SAT

$PY code/check_toughness_sat.py > outputs/check_toughness_sat.txt # tau >= 3/2 by SAT, directly; controls

{                                                                 # non-Hamiltonicity by SAT with subtour cuts
  $PY code/hamcut.py data/G39.g6 --cnf build/G39-ham.cnf
  $PY code/hamcut.py data/G34.g6 --cnf build/G34-ham.cnf
  $PY code/check_hamcut_cnf.py data/G39.g6 build/G39-ham.cnf
  $PY code/check_hamcut_cnf.py data/G34.g6 build/G34-ham.cnf
  echo "controls:"
  $PY code/hamcut.py --build 4 2 3      # K_4 v 2X_3: Hamiltonian (p(X_3) = 2, 2 + 2 <= 4)
  $PY code/hamcut.py --build 2 1 3      # K_2 v X_3: Hamiltonian
  $PY code/hamcut.py --build 1 1 3      # K_1 v X_3: not Hamiltonian
} > outputs/hamcut.txt

{                                                                 # path cover numbers: K_r v X_m Hamiltonian iff p(X_m) <= r
  echo "# K_r v X_m (1 <= r <= 6m) is Hamiltonian iff p(X_m) <= r"
  for m in 1 2 3 4 5; do for r in 1 2 3; do $PY code/hamcut.py --build $r 1 $m; done; done
} > outputs/path_cover.txt

{                                                                 # X_3 has no Hamiltonian path; X_2 has one
  for m in 2 3; do $PY code/hampath_sat.py build/X$m.edges; $PY code/dfs_path.py build/X$m.edges; done
} > outputs/hampath.txt
$PY code/bbv_values.py > outputs/bbv_values.txt                  # which rationals BBV already realize
echo "done; see outputs/"

===== FILE code/certify.sh =====
#!/bin/sh
# Check the shipped UNSAT certificates with drat-trim (DRAT) and lrat-check (LRAT). Run from the repository root:
#   sh code/certify.sh
# Uses $DRAT_TRIM and $LRAT_CHECK if set; otherwise clones drat-trim (MIT licence) at a pinned commit into build/
# and compiles it. Writes outputs/certify.txt. Needs xz, git (unless the two tools are given), a C compiler.
#
# Non-Hamiltonicity (certificates/G39-ham.*, G34-ham.*): code/check_hamcut_cnf.py shows that every clause of the
# CNF holds for every Hamiltonian cycle of the graph in data/; drat-trim checks the DRAT refutation of the CNF and
# writes an LRAT version, which lrat-check checks again. So the claim rests on check_hamcut_cnf.py and the proof
# checkers, not on hamcut.py or CaDiCaL.
# Toughness (certificates/tough/*): DRAT refutations of the 24 UNSAT formulas of check_toughness_sat.py.
set -e
cd "$(dirname "$0")/.."
mkdir -p build outputs
NICE="nice -n 19"
COMMIT=2e3b2dc0ecf938addbd779d42877b6ed69d9a985
if [ -z "$DRAT_TRIM" ] || [ -z "$LRAT_CHECK" ]; then
  if [ ! -x build/drat-trim/drat-trim ]; then
    rm -rf build/drat-trim
    git clone -q https://github.com/marijnheule/drat-trim.git build/drat-trim
    git -C build/drat-trim checkout -q $COMMIT
    $NICE cc -O2 -o build/drat-trim/drat-trim build/drat-trim/drat-trim.c
    $NICE cc -O2 -o build/drat-trim/lrat-check build/drat-trim/lrat-check.c
  fi
  DRAT_TRIM=build/drat-trim/drat-trim; LRAT_CHECK=build/drat-trim/lrat-check
fi
out=outputs/certify.txt
echo "# certify.sh, $(date -u '+%Y-%m-%d %H:%M UTC'); drat-trim commit $COMMIT" > $out
for G in G34 G39; do
  echo "== $G non-Hamiltonian" >> $out
  shasum -a 256 certificates/$G-ham.cnf certificates/$G-ham.drat.xz >> $out
  $NICE python3 code/check_hamcut_cnf.py data/$G.g6 certificates/$G-ham.cnf >> $out
  xz -dkc certificates/$G-ham.drat.xz > build/$G-ham.drat
  $NICE $DRAT_TRIM certificates/$G-ham.cnf build/$G-ham.drat -t 50000 -L build/$G-ham.lrat \
    | tr -d '\r' | grep -E '^s |^c verification time|ERROR' >> $out
  $NICE $LRAT_CHECK certificates/$G-ham.cnf build/$G-ham.lrat | tr -d '\r' | grep -E 'VERIFIED|ERROR|WARNING' \
    | sed 's/^/lrat-check: /' >> $out
  rm -f build/$G-ham.drat build/$G-ham.lrat
done
# negative control for check_hamcut_cnf.py: adding the clause "edge 1 is used" (not a cut) must be rejected
sed 's/^p cnf \([0-9]*\) \([0-9]*\)$/p cnf \1 XX/' certificates/G34-ham.cnf > build/bad.cnf
n=$(grep -c ' 0$' build/bad.cnf); sed -i.bak "s/^p cnf \([0-9]*\) XX$/p cnf \1 $((n + 1))/" build/bad.cnf; echo "1 0" >> build/bad.cnf
if python3 code/check_hamcut_cnf.py data/G34.g6 build/bad.cnf > /dev/null 2>&1; then
  echo "FAIL: negative control accepted" >> $out
else echo "negative control: check_hamcut_cnf.py rejects G34-ham.cnf plus the non-cut clause '1 0' (ok)" >> $out; fi
rm -f build/bad.cnf build/bad.cnf.bak
echo "== toughness (24 UNSAT formulas)" >> $out
rm -rf build/tough-cnf; $NICE python3 code/check_toughness_sat.py --write-cnfs build/tough-cnf
if diff -r build/tough-cnf certificates/tough --exclude='*.xz' > /dev/null; then
  echo "the 24 formulas equal those regenerated by check_toughness_sat.py from data/" >> $out
else echo "FAIL: shipped toughness formulas differ from regenerated ones" >> $out; fi
for f in certificates/tough/*.cnf; do
  p=${f%.cnf}.drat.xz
  xz -dkc $p > build/t.drat
  r=$($NICE $DRAT_TRIM $f build/t.drat -t 50000 | tr -d '\r' | grep -E '^s ' || true)
  echo "$(basename $f): drat-trim $r" >> $out
done
rm -f build/t.drat
cat $out
n=$(grep -c 's VERIFIED' $out); echo "drat-trim VERIFIED: $n of 26; lrat-check VERIFIED: $(grep -c 'lrat-check: c VERIFIED' $out) of 2"
[ "$n" = 26 ] && ! grep -q FAIL $out

===== FILE outputs/versions.txt =====
# run_all.sh, 2026-11-27 18:38 UTC
python 3.13.2 networkx 3.6.1
cadical 3.1.0

===== FILE outputs/build.txt =====
G39 39 vertices 195 edges
G34 34 vertices 186 edges
rebuilt data/G39.g6 and data/G34.g6: identical

===== FILE outputs/check_basic.txt =====
G39
  ok   data file equals the construction in graphs.py (labelled)
  n = 39, edges = 195
  ok   order and size
  ok   connected
  ok   not complete
  ok   chordal (networkx.is_chordal)
  ok   chordal (explicit perfect elimination ordering p, q, a, b, C, T)
  alpha(G) = 14
  ok   c(G - T) = 2, |T| = 3: ratio 3/2
  ok   explicit Hamiltonian path (traceable)
G34
  ok   data file equals the construction in graphs.py (labelled)
  n = 34, edges = 186
  ok   order and size
  ok   connected
  ok   not complete
  ok   chordal (networkx.is_chordal)
  ok   chordal (explicit perfect elimination ordering p, q, a, b, C, T)
  alpha(G) = 12
  ok   c(G - T) = 2, |T| = 3: ratio 3/2
  ok   explicit Hamiltonian path (traceable)
ALL OK

===== FILE outputs/check_profile.txt =====
1. D_t(X_m) = t + m max(0, 2t - 3) for t = j/20, j = 1..80
   X_1 (n = 6, all 2^6 subsets): ok
   X_2 (n = 12, all 2^12 subsets): ok
   X_3 (n = 18, all 2^18 subsets): ok
   X_4 (n = 24, all 2^24 subsets): ok
   X_5 (n = 30, all 2^30 subsets): ok
2. tau >= 3/2 by combining exhaustive profiles (S contains T)
   G39: min |S|/c(G - S) over all cutsets = 3/2 ok
   G34: min |S|/c(G - S) over all cutsets = 3/2 ok
ALL OK

===== FILE outputs/check_toughness_sat.txt =====
G39: n=39, alpha=14
  c= 2 |S|<= 2: UNSAT
  c= 3 |S|<= 4: UNSAT
  c= 4 |S|<= 5: UNSAT
  c= 5 |S|<= 7: UNSAT
  c= 6 |S|<= 8: UNSAT
  c= 7 |S|<=10: UNSAT
  c= 8 |S|<=11: UNSAT
  c= 9 |S|<=13: UNSAT
  c=10 |S|<=14: UNSAT
  c=11 |S|<=16: UNSAT
  c=12 |S|<=17: UNSAT
  c=13 |S|<=19: UNSAT
  c=14 |S|<=20: UNSAT
G34: n=34, alpha=12
  c= 2 |S|<= 2: UNSAT
  c= 3 |S|<= 4: UNSAT
  c= 4 |S|<= 5: UNSAT
  c= 5 |S|<= 7: UNSAT
  c= 6 |S|<= 8: UNSAT
  c= 7 |S|<=10: UNSAT
  c= 8 |S|<=11: UNSAT
  c= 9 |S|<=13: UNSAT
  c=10 |S|<=14: UNSAT
  c=11 |S|<=16: UNSAT
  c=12 |S|<=17: UNSAT
controls
  G39 c=2 |S|<=3: SAT, expected SAT (model: |S|=3, c(G-S)=2, checked)
  K_2 v 2X_3 c=2 |S|<=2: SAT, expected SAT (model: |S|=2, c(G-S)=2, checked)
  X_3 c=7 |S|<=10: SAT, expected SAT (model: |S|=9, c(G-S)=7, checked)
  X_3 c=7 |S|<=9: SAT, expected SAT (model: |S|=9, c(G-S)=7, checked)
  X_3 c=7 |S|<=8: UNSAT, expected UNSAT
  X_3 c=8 |S|<=30: UNSAT, expected UNSAT
ALL OK

===== FILE outputs/hamcut.txt =====
G39.g6: n=39 edges=195: NO Hamiltonian cycle (UNSAT after 4 rounds, 20 cuts, 28298 clauses)
G34.g6: n=34 edges=186: NO Hamiltonian cycle (UNSAT after 4 rounds, 14 cuts, 21825 clauses)
build/G39-ham.cnf: 28298 clauses valid for every Hamiltonian cycle (at-most-2: 27888, at-least-2: 390, cut: 20); variables = the 195 edges
build/G34-ham.cnf: 21825 clauses valid for every Hamiltonian cycle (at-most-2: 21439, at-least-2: 372, cut: 14); variables = the 186 edges
controls:
K_4 v 2X_3: n=40 edges=234: HAMILTONIAN (cycle found after 6 rounds, checked: 2-regular, connected, spanning)
K_2 v 1X_3: n=20 edges=79: HAMILTONIAN (cycle found after 5 rounds, checked: 2-regular, connected, spanning)
K_1 v 1X_3: n=19 edges=60: NO Hamiltonian cycle (UNSAT after 5 rounds, 11 cuts, 1541 clauses)

===== FILE outputs/path_cover.txt =====
# K_r v X_m (1 <= r <= 6m) is Hamiltonian iff p(X_m) <= r
K_1 v 1X_1: n=7 edges=16: HAMILTONIAN (cycle found after 1 rounds, checked: 2-regular, connected, spanning)
K_2 v 1X_1: n=8 edges=23: HAMILTONIAN (cycle found after 1 rounds, checked: 2-regular, connected, spanning)
K_3 v 1X_1: n=9 edges=31: HAMILTONIAN (cycle found after 2 rounds, checked: 2-regular, connected, spanning)
K_1 v 1X_2: n=13 edges=36: HAMILTONIAN (cycle found after 5 rounds, checked: 2-regular, connected, spanning)
K_2 v 1X_2: n=14 edges=49: HAMILTONIAN (cycle found after 5 rounds, checked: 2-regular, connected, spanning)
K_3 v 1X_2: n=15 edges=63: HAMILTONIAN (cycle found after 4 rounds, checked: 2-regular, connected, spanning)
K_1 v 1X_3: n=19 edges=60: NO Hamiltonian cycle (UNSAT after 5 rounds, 11 cuts, 1541 clauses)
K_2 v 1X_3: n=20 edges=79: HAMILTONIAN (cycle found after 5 rounds, checked: 2-regular, connected, spanning)
K_3 v 1X_3: n=21 edges=99: HAMILTONIAN (cycle found after 5 rounds, checked: 2-regular, connected, spanning)
K_1 v 1X_4: n=25 edges=88: NO Hamiltonian cycle (UNSAT after 3 rounds, 9 cuts, 3657 clauses)
K_2 v 1X_4: n=26 edges=113: HAMILTONIAN (cycle found after 4 rounds, checked: 2-regular, connected, spanning)
K_3 v 1X_4: n=27 edges=139: HAMILTONIAN (cycle found after 4 rounds, checked: 2-regular, connected, spanning)
K_1 v 1X_5: n=31 edges=120: NO Hamiltonian cycle (UNSAT after 3 rounds, 10 cuts, 7340 clauses)
K_2 v 1X_5: n=32 edges=151: NO Hamiltonian cycle (UNSAT after 5 rounds, 16 cuts, 13253 clauses)
K_3 v 1X_5: n=33 edges=183: HAMILTONIAN (cycle found after 5 rounds, checked: 2-regular, connected, spanning)

===== FILE outputs/hampath.txt =====
X2.edges: n=12: Hamiltonian path found and checked: a1 p1 u1 q1 b1 v1 u2 q2 b2 v2 a2 p2
X2.edges: n=12: Hamiltonian path found and checked (3509 search nodes)
X3.edges: n=18: NO Hamiltonian path (SAT, UNSAT)
X3.edges: n=18: NO Hamiltonian path (exhaustive DFS, 2500056 search nodes)

===== FILE outputs/bbv_values.txt =====
rationals a/b in (3/2, 7/4), lowest terms, b <= 30: 69
  odd b : 47, BBV parameters found for 47
  even b: 22, BBV parameters found for 0
    t = 5/3: BBV K_6 v X_13
    t = 8/5: BBV K_3 v X_7
    t = 11/7: BBV K_3 v X_10
    t = 12/7: BBV K_15 v X_31
    t = 13/8: not a BBV value (even denominator)
    t = 14/9: BBV K_3 v X_13
    t = 17/10: not a BBV value (even denominator)
    t = 17/11: BBV K_2 v X_5
    t = 18/11: BBV K_6 v X_16
    t = 19/11: BBV K_24 v X_49
    t = 19/12: not a BBV value (even denominator)
    t = 20/13: BBV K_2 v X_6
ALL OK

===== FILE outputs/certify.txt =====
# certify.sh, 2026-11-27 18:44 UTC; drat-trim commit 2e3b2dc0ecf938addbd779d42877b6ed69d9a985
== G34 non-Hamiltonian
1f12f327821314f5783fab84671c4319ed518880b488ac4472c0bc437fb69def  certificates/G34-ham.cnf
c6796e491ff6046d29f5651cc62660113cebd860277cb15a340984cf811d7b54  certificates/G34-ham.drat.xz
certificates/G34-ham.cnf: 21825 clauses valid for every Hamiltonian cycle (at-most-2: 21439, at-least-2: 372, cut: 14); variables = the 186 edges
s VERIFIED
c verification time: 0.072 seconds
lrat-check: c VERIFIED
== G39 non-Hamiltonian
6ff85f1104db423c182777f634e6d563ab1295eac51f29e24b75b3411d46a52e  certificates/G39-ham.cnf
5a3cda162d5e3e427b4c5538d451546a3088f7d8a8f807792b85b4dc27bf1de5  certificates/G39-ham.drat.xz
certificates/G39-ham.cnf: 28298 clauses valid for every Hamiltonian cycle (at-most-2: 27888, at-least-2: 390, cut: 20); variables = the 195 edges
s VERIFIED
c verification time: 57.772 seconds
lrat-check: c VERIFIED
negative control: check_hamcut_cnf.py rejects G34-ham.cnf plus the non-cut clause '1 0' (ok)
== toughness (24 UNSAT formulas)
the 24 formulas equal those regenerated by check_toughness_sat.py from data/
G34-tough-c02.cnf: drat-trim s VERIFIED
G34-tough-c03.cnf: drat-trim s VERIFIED
G34-tough-c04.cnf: drat-trim s VERIFIED
G34-tough-c05.cnf: drat-trim s VERIFIED
G34-tough-c06.cnf: drat-trim s VERIFIED
G34-tough-c07.cnf: drat-trim s VERIFIED
G34-tough-c08.cnf: drat-trim s VERIFIED
G34-tough-c09.cnf: drat-trim s VERIFIED
G34-tough-c10.cnf: drat-trim s VERIFIED
G34-tough-c11.cnf: drat-trim s VERIFIED
G34-tough-c12.cnf: drat-trim s VERIFIED
G39-tough-c02.cnf: drat-trim s VERIFIED
G39-tough-c03.cnf: drat-trim s VERIFIED
G39-tough-c04.cnf: drat-trim s VERIFIED
G39-tough-c05.cnf: drat-trim s VERIFIED
G39-tough-c06.cnf: drat-trim s VERIFIED
G39-tough-c07.cnf: drat-trim s VERIFIED
G39-tough-c08.cnf: drat-trim s VERIFIED
G39-tough-c09.cnf: drat-trim s VERIFIED
G39-tough-c10.cnf: drat-trim s VERIFIED
G39-tough-c11.cnf: drat-trim s VERIFIED
G39-tough-c12.cnf: drat-trim s VERIFIED
G39-tough-c13.cnf: drat-trim s VERIFIED
G39-tough-c14.cnf: drat-trim s VERIFIED

===== FILE outputs/prof_X3.txt =====
n=18
s=0 maxc=1
s=1 maxc=1
s=2 maxc=2
s=3 maxc=3
s=4 maxc=3
s=5 maxc=4
s=6 maxc=5
s=7 maxc=5
s=8 maxc=6
s=9 maxc=7
s=10 maxc=7
s=11 maxc=7
s=12 maxc=6
s=13 maxc=5
s=14 maxc=4
s=15 maxc=3
s=16 maxc=2
s=17 maxc=1
s=18 maxc=0

===== FILE build/LITERATURE.md =====
# Literature and novelty check: non-Hamiltonian chordal graphs with toughness exactly t (MO 504792)

Candidate: `tough/proof.md`. For every rational 0 < t < 7/4 there is a chordal non-Hamiltonian graph with toughness
exactly t; for t = 3/2, K_3 ∨ (X_3 ∪ X_3) (39 vertices) and K_3 ∨ (X_5 ∪ K_1) (34 vertices).

Checked 27 Nov 2026 by the librarian agent. Everything below comes from full texts read this session (filed in
`~/dev/anatomy-research/papers/graph-toughness/`), except where marked "not read".

## Verdict: PARTIALLY KNOWN (the main case, t = 3/2 and every rational in [3/2, 7/4), is new as far as searched)

- **New as far as searched:** a chordal non-Hamiltonian graph with toughness exactly 3/2, and exact toughness for
  every rational in (3/2, 7/4). No source states either. This is the question MO 504792 asks. The thread still has
  0 answers and 0 comments (StackExchange API, 27 Nov 2026). The only exact values known before are BBV's discrete
  family (l+3m)/(2m+1) with l ≥ 2 (see below), and none of those values is 3/2.
- **Already known in substance, though nobody states it for chordal graphs:** exact toughness for every rational
  0 < t < 3/2. Nikoghosyan (arXiv:1208.5463, Case 3) builds, for 1 < a/b < 3/2, a non-Hamiltonian graph H with
  τ(H) = a/b. H is a **split graph**, so it is chordal: V1 is universal, V3 is a clique, V2 is independent, and
  each y_i is joined to z_i. He never says "split" or "chordal" (the word chordal does not occur in the paper). We
  checked by brute force that H is chordal, non-Hamiltonian and has exactly the stated toughness for a/b = 6/5
  (12 vertices) and 9/7 (17 vertices). The same graph with a = b ≥ 3 gives t = 1 (checked for a = b = 3). For
  t < 1, the split graph K_a ∨ \bar{K_b} with b > a is trivial. **So the write-up should present the sub-3/2 range
  as easy or known, cite Nikoghosyan's Case 3, and claim novelty only for t = 3/2 and (3/2, 7/4).** For t = 3/2
  the example cannot be split, because 3/2-tough split graphs are Hamiltonian (Kratsch–Lehel–Müller 1996, as
  cited in both surveys).
- **Closest prior statements:**
  1. BBV 2000, §3 (p. 321): "By arguments as used in the proof of Theorem 4 its toughness is (ℓ+3m)/(2m+1) if
     ℓ ≥ 2", for the chordal G(M, p, q, ℓ, m). It is non-Hamiltonian for m ≥ 2ℓ+1 (their Remark 1) and
     nontraceable for m ≥ 2ℓ+3. This gives exact values in (3/2, 7/4), but only that discrete set.
  2. Nikoghosyan 2012, Theorem 1: every rational 0 < t < 9/4 is the toughness of some non-Hamiltonian graph. This
     is for general graphs. His t = 3/2 example (Petersen with triangles) and his blocks L(1), L(2) for t > 3/2
     are not chordal: in G(L(2), x, y, l, m), the vertices x_i w_2 w_4 y_i form an induced C4.
- **Open questions that the result does not touch.** Kabela's thesis (2018, §4.3) asks whether 7/4-tough chordal
  graphs are Hamiltonian. Broersma (2015) and the 2006 survey ask whether 2-tough chordal graphs are. The
  candidate stays below 7/4.

## Posting / priority search (27 Nov 2026)

| Where | Query | Result |
| --- | --- | --- |
| MathOverflow 504792 (SE API) | question, answers, comments, linked, related | asked 9 Dec 2025, last activity 26 May 2026; 0 answers, 0 comments, no linked questions; related list unrelated |
| Zenodo API | `504792`, `"mathoverflow.net/questions/504792"`, `"non-Hamiltonian chordal"`, `title:chordal AND title:Hamiltonian`, `"3/2-tough"`, `description:"2-tough"`, Jandhyala / Shmalo creator filters with chordal/tough/Hamiltonian, `title:toughness`, `title:chordal` (26 hits), `title:"non-Hamiltonian"` (15 hits) | nothing on this question. Only near hit: Kemp 2020 (Zenodo 3974274), master's-thesis code for a computer search on Chvátal's toughness conjecture in general graphs |
| GitHub (`gh search code/repos`) | `504792 toughness`, `chordal toughness Hamiltonian`, `"non-Hamiltonian chordal"`, `mathoverflow 504792` | nothing relevant |
| arXiv API | abs:chordal∧tough (12), abs:toughness∧Hamiltonian (48), abs:tough∧nonhamiltonian / non-Hamiltonian, ti:tough∧chordal | nothing claims exact toughness for chordal graphs; newest relevant: Shan 2611.12519, 2609.05414 (both read) |
| Web search (incl. proofatlas.ai) | "non-Hamiltonian chordal graph toughness exactly 3/2"; "proofatlas.ai chordal toughness Hamiltonian 504792" | no posting; proofatlas.ai not indexed for this |

## Sources read (full text)

1. D. Bauer, H.J. Broersma, H.J. Veldman, Not every 2-tough graph is Hamiltonian, Discrete Appl. Math. 99 (2000)
   317–321, doi:10.1016/S0166-218X(99)00141-9 (Crossref OK, no update notice). §3, Fig. 3: M is the 3-sun
   (central triangle p, c, d; ears a on pc, b on pd, q on cd), with p central and q an ear. This **confirms Fable's
   reconstruction**: our X_m is BBV's F_m built from M, with u = p, v = q. Toughness (ℓ+3m)/(2m+1) is stated for
   ℓ ≥ 2 only, with a proof sketch ("by arguments as used in the proof of Theorem 4"). The t = 3/2 sentence of the
   MO question is accurate.
2. Zh.G. Nikoghosyan, Nonhamiltonian graphs with given toughness, arXiv:1208.5463v4 (2012; preprint only, no
   journal version found on Crossref). See the verdict. The proof has cases: t < 1 (K_{a,b}, not chordal); t = 1
   (not chordal); 1 < t < 3/2 (split, chordal); t = 3/2 (Petersen with triangles); 3/2 < t < 7/4 (L(2), with L(3)
   added for even b; not chordal); 7/4 ≤ t < 9/4 (L(1) mixed with L(2)). Case 5 also gets exact values by mixing
   two block types under one join. Our "several copies, l = k·D_t" trick is a different mechanism with the same
   aim. Cite him for the method context.
3. D. Bauer, H. Broersma, E. Schmeichel, Toughness in graphs — a survey, Graphs Combin. 22 (2006) 1–35,
   doi:10.1007/s00373-006-0649-0 (Crossref OK). Chordal content: §3 (Kratsch's question, BBV's M, Theorem 45) and
   §6 (Theorems 76–80: split graphs, Hamiltonicity of 3/2-tough split graphs, 2-factors in 3/2-tough chordal graphs,
   the 18-tough bound). No exact-toughness statement for chordal graphs.
4. H. Broersma, How tough is toughness?, Bull. EATCS 117 (2015) 28–52 (no DOI). Repeats BBV's (7ℓ+9)/(4ℓ+7)
   family and Kratsch's question. Asks "are 2-tough chordal graphs hamiltonian?". Nothing on exact values.
5. A. Kabela, T. Kaiser, 10-tough chordal graphs are Hamiltonian, J. Combin. Theory Ser. B 122 (2017) 417–427,
   doi:10.1016/j.jctb.2016.07.002 (arXiv:1508.02568v3 held). Cites BBV's examples "arbitrarily close to 7/4". No
   exact-toughness constructions.
6. A. Kabela, Long paths and toughness of k-trees and chordal planar graphs, Discrete Math. 342 (2019) 55–63,
   doi:10.1016/j.disc.2018.08.017 (arXiv:1707.08026v4 held). 1-tough chordal planar constructions. Not relevant
   to 3/2.
7. A. Kabela, Toughness and Hamiltonicity of graphs, PhD thesis, Univ. of West Bohemia, 2018. §4.3 asks: "are
   7/4-tough chordal graphs Hamiltonian?". He notes the tight chordal bound may be below 2.
8. S. Shan, Non-Hamiltonian 3/2-tough plane triangulations, arXiv:2609.05414 (Sep 2026). Planar, not chordal
   (chordal planar graphs with τ > 1 are Hamiltonian). Background on "exactly 3/2" questions (Owens).
9. S. Shan, Chvátal's toughness conjecture for dense almost regular graphs, arXiv:2611.12519 (Nov 2026).
   Intro lists the chordal results; nothing on exact toughness.
10. L. Zhang, Y. Huang, S. Lv, F. Dong, 4-connected 1-planar chordal graphs are Hamiltonian-connected,
    arXiv:2404.15663 (J. Graph Theory 2025, doi:10.1002/jgt.23250). Gives non-Hamiltonian 3-connected 1-planar
    chordal examples. Not about exact 3/2 in general chordal graphs.

## Not read (bot checks; listed in PAPERS-REQUESTED.md and papers-wanted.html)

- Bauer, Katona, Kratsch, Veldman, Chordality and 2-factors in tough graphs, DAM 99 (2000) 323–329. It shows that
  3/2-tough chordal graphs have a 2-factor, so a t = 3/2 example must have one. Known from the surveys.
- Kratsch, Lehel, Müller, Toughness, hamiltonicity and split graphs, Discrete Math. 150 (1996) 231–245. The
  3/2-tough split theorem. It might contain exact-toughness split examples below 3/2, which would be an earlier
  source for the sub-3/2 range.
- Broersma, Xiong, Yoshimoto, Toughness and hamiltonicity in k-trees, Discrete Math. 307 (2007) 832–838.
- Chen, Jacobson, Kézdy, Lehel, Tough enough chordal graphs are Hamiltonian, Networks 31 (1998) 29–38. The 18-tough
  upper bound. No lower-bound constructions are attributed to it in either survey.
- Böhme, Harant, Tkáč, More than one tough chordal planar graphs are Hamiltonian, JGT 32 (1999) 405–410.
- Chvátal 1973 (the (3/2 − ε)-tough chordal graphs with no 2-factor), known only through the surveys.

## Recommended wording

"Bauer, Broersma and Veldman's chordal family has toughness (ℓ+3m)/(2m+1) with ℓ ≥ 2, which is never 3/2.
Exact rational toughness below 3/2 is easy with split graphs (e.g. Nikoghosyan's construction, arXiv:1208.5463,
Case 3, which is a split graph). We give chordal non-Hamiltonian graphs with toughness exactly t for every rational
t in [3/2, 7/4), in particular t = 3/2, which a split graph cannot achieve (Kratsch–Lehel–Müller)."

