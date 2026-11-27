# Non-Hamiltonian chordal graphs with prescribed toughness (answer to MathOverflow 504792)


## Question (MO 504792, Dec 2025, 0 answers)

Is there a non-Hamiltonian chordal graph whose toughness is exactly 3/2? (Kratsch asked whether every 3/2-tough
chordal graph is Hamiltonian; Bauer, Broersma and Veldman (BBV, Discrete Appl. Math. 99 (2000) 317-321) gave
(7/4 - eps)-tough non-Hamiltonian chordal graphs, but their toughness values ((l+3m)/(2m+1) for l >= 2; 4/3 for l = 1) never equal 3/2. The
asker's computer search found no example on at most 13 vertices.)

## Answer

Yes. More generally:

**Theorem.** For every rational t with 0 < t < 7/4 there is a chordal graph G with toughness exactly t that is
non-Hamiltonian. (Nontraceable too, with exactly the same toughness, if one takes more copies: keep
l = Σ D_t(Y_j) and choose k with k·p(X_m) > l + 1, e.g. k >= 3 in the case t <= 3/2; for t = 3/2 this gives
K_6 ∨ 4·X_3. Removing a clique vertex instead would lower the toughness. The 39-vertex example below is traceable.)

An explicit example for t = 3/2 has 39 vertices: G = K_3 ∨ (X_3 ∪ X_3), with X_3 defined below. A 34-vertex
example is K_3 ∨ (X_5 ∪ K_1).

Toughness convention: for a non-complete graph G, tau(G) = min |S| / c(G - S) over all S with c(G - S) >= 2.

## The block X_m

X_m has the 6m vertices u_i, v_i, a_i, b_i, p_i, q_i (1 <= i <= m) and these edges:

- for each i, a triangle u_i a_i b_i, plus p_i ~ u_i, a_i, plus q_i ~ u_i, b_i, plus v_i ~ a_i, b_i;
- the set C = {u_1, v_1, ..., u_m, v_m} is a clique.

(The six vertices u, a, b, p, q, v form a 3-sun, with u v made an edge. BBV's chordal graphs are, in this notation,

**(F1) X_m is chordal.** Eliminate p_i (neighbourhood {u_i, a_i}), q_i ({u_i, b_i}), then a_i ({u_i, b_i, v_i},
a clique since u_i, v_i ∈ C), then b_i ({u_i, v_i}); what remains is the clique C. This is a perfect elimination
ordering.

**(F2) p(X_m) >= ⌈m/2⌉**, where p is the path cover number (minimum number of vertex-disjoint paths covering all
vertices). Take a path cover with r paths and call a vertex an *end* if it has degree at most 1 in the path system.
Each path has at most 2 ends. Claim: every block B_i = {u_i, v_i, a_i, b_i, p_i, q_i} contains an end. If not, all six
have degree 2. Since N(p_i) = {u_i, a_i}, both edges p_i u_i and p_i a_i are used; likewise q_i u_i and q_i b_i.
Then u_i is saturated, so the second edge at a_i goes to b_i or v_i (N(a_i) = {u_i, b_i, p_i, v_i}), and the
second edge at b_i goes to a_i or v_i. If a_i b_i is used, the system contains the cycle u_i p_i a_i b_i q_i u_i;
otherwise it contains a_i v_i and b_i v_i, so the cycle u_i p_i a_i v_i b_i q_i u_i. A path system has no cycle,
a contradiction. The blocks are disjoint, so m <= (number of ends) <= 2r.

**(F3) For every real t > 0, D_t(X_m) := max over S ⊆ V(X_m) of ( t·c(X_m - S) - |S| ) = t + m·max(0, 2t - 3).**
(Here c(·) counts components; S = V gives c = 0.) Fix S, write s_i = |S ∩ B_i|. Every component of X_m - S that
contains a vertex of C contains all surviving C-vertices (C is a clique); let eps ∈ {0, 1} say whether there is
such a component, and let c_i be the number of components of X_m - S inside B_i - C = {p_i, a_i, b_i, q_i}
(these induce the path p_i a_i b_i q_i). Then c(X_m - S) = eps + Σ c_i and:

- if u_i ∉ S then c_i = 0 (u_i is adjacent to p_i, a_i, b_i, q_i);
- c_i <= 2 always; c_i = 1 forces s_i >= 2 and c_i = 2 forces s_i >= 3. Indeed, let u_i ∈ S. If v_i ∉ S, then
  surviving a_i, b_i join the C-component, so the only possible private components are {p_i} (needs a_i ∈ S) and
  {q_i} (needs b_i ∈ S): c_i = 1 needs {u_i, a_i} or {u_i, b_i} ⊆ S, c_i = 2 needs {u_i, a_i, b_i} ⊆ S. If v_i ∈ S
  as well, then s_i >= 2 and the private part is the path p_i a_i b_i q_i minus S, which has two components only if
  a_i or b_i is also removed (s_i >= 3).

Hence each block contributes t·c_i - s_i <= max(0, t - 2, 2t - 3) = max(0, 2t - 3) (for t < 2; for t >= 2 the bound
is 2t - 3 as well), and eps contributes at most t; so D_t <= t + m·max(0, 2t - 3). Equality: S = ∅ gives t;
S = ∪{u_i, a_i, b_i} gives c = 2m + 1, |S| = 3m, value t + m(2t - 3). (When eps = 0 the total is at most
m·max(0, 2t - 3) < D_t, so it never matters.)

Computer check: brute force over all 2^(6m) subsets, m <= 4, all t = j/20 in (0, 2): formula exact
(`verify/profile.c`, `prof_*.txt`).

## The join lemma

Let T = K_l (l >= 1) and Y_1, ..., Y_k (k >= 2) connected graphs; let G = K_l ∨ (Y_1 ∪ ... ∪ Y_k) (every T-vertex
adjacent to every other vertex).

**(J1) Chordality.** If every Y_j is chordal then G is chordal: a vertex adjacent to all other vertices lies on no
induced cycle of length >= 4, so such a cycle lies in one Y_j.

**(J2) Hamiltonicity.** If G has a Hamiltonian cycle H then H - T is a set of at most l paths covering
Y_1 ∪ ... ∪ Y_k, and each path lies inside one Y_j (no edges between different Y_j). Hence
Σ_j p(Y_j) <= l. So **if Σ_j p(Y_j) > l then G is non-Hamiltonian.** (Likewise, a Hamiltonian path gives at
most l + 1 paths, so Σ p(Y_j) > l + 1 makes G nontraceable.)

**(J3) Toughness.** G is not complete (k >= 2). If c(G - S) >= 2 then T ⊆ S (a surviving T-vertex would be adjacent
to all survivors). Writing S = T ∪ S_1 ∪ ... ∪ S_k with S_j ⊆ V(Y_j), we get c(G - S) = Σ c(Y_j - S_j), and
|S| / c(G - S) >= t  ⟺  l >= Σ_j ( t·c(Y_j - S_j) - |S_j| ). Therefore **if l = Σ_j D_t(Y_j) then tau(G) >= t**, and
tau(G) = t as soon as the maximisers S_j can be chosen with Σ_j c(Y_j - S_j) >= 2.

## Proof of the theorem

Let t = a/b > 0 be rational, t < 7/4.

- Case t <= 3/2. Take Y_1 = ... = Y_k = X_3 with k >= 2 chosen so that l := k·t is an integer (k = 2b works).
  By (F3), D_t(X_3) = t, so l = Σ D_t(Y_j) and the maximisers are S_j = ∅ (each c_j = 1, total k >= 2):
  tau(G) = t by (J3). By (F2), p(X_3) >= 2 > t, so Σ p(Y_j) >= 2k > tk = l and G is non-Hamiltonian by (J2).
  G is chordal by (F1), (J1).
- Case 3/2 < t < 7/4. Take m even with m(7/2 - 2t) > t (possible since t < 7/4). By (F3),
  D := D_t(X_m) = t + m(2t - 3), and by (F2) p(X_m) >= m/2 > D. Take k >= 2 copies of X_m with l := k·D an integer.
  The maximisers S_j = ∪{u_i, a_i, b_i} give c_j = 2m + 1, so tau(G) = t by (J3); Σ p = k·p(X_m) > kD = l gives
  non-Hamiltonicity by (J2); chordality as before.

For t = 3/2: k = 2, l = 3, G = K_3 ∨ (X_3 ∪ X_3), 39 vertices, 195 edges. The cutset T itself gives 3/2.
Alternatively K_3 ∨ (X_5 ∪ K_1) (34 vertices): D_{3/2}(K_1) = 3/2, p(X_5) >= 3, so Σ p >= 4 > 3.

## Computer verification (directory `verify/`)

- `build.py`: builds the graphs; networkx `is_chordal`: G_3_2_3 (39 vertices) chordal.
- Non-traceability of X_3: SAT (cadical, position encoding) UNSAT, and an independent plain DFS: no Hamiltonian
  path (2.5M nodes); control X_2 traceable by both.
- Path cover numbers via "K_r ∨ X_m Hamiltonian iff p(X_m) <= r": p(X_1) = p(X_2) = 1, p(X_3) = p(X_4) = 2,
  p(X_5) = 3 (K_2 ∨ X_5 non-Hamiltonian by SAT, K_3 ∨ X_5 Hamiltonian).
- D_t formula: exhaustive over all subsets for m <= 4 (above).
- Toughness of the 39-vertex G directly (no use of the lemma): SAT "exists S with c(G - S) >= c and
  |S| <= floor((3c-1)/2)" UNSAT for every c = 2..16 (alpha(G) = 14 bounds c); controls: c = 2, |S| <= 3 SAT (S = T);
  X_3 with c = 7, |S| <= 10 SAT and |S| <= 8 UNSAT (min |S| for 7 components is 9).
- Non-Hamiltonicity of both examples directly (no use of the lemma): edge-variable SAT with exact degree 2 and lazy
  subtour cuts (`hamcut.py`): K_3 ∨ 2X_3 UNSAT after 5 rounds (21 cuts), K_3 ∨ (X_5 ∪ K_1) UNSAT after 7 rounds;
  controls K_4 ∨ 2X_3 and K_2 ∨ X_3 Hamiltonian (cycle found), K_1 ∨ X_3 UNSAT.
  the nontraceable parenthetical and the tau(X_3) label (both fixed above).
