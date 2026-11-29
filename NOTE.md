# Non-Hamiltonian chordal graphs with toughness exactly 3/2

Ming-Chih Kao, 27 November 2026. Version 1.0.1 (29 November 2026: corrected novelty claims, see Remark 9 and §7).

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

- *t = 3/2.* We know of no earlier explicit chordal non-Hamiltonian graph with toughness exactly 3/2, and no
  publication that states that one exists. Existence, however, follows in a few lines from [BBV, Theorem 6]
  (= [Br02, Theorem 3.6]) by a join argument (Remark 9), as GitHub user 555tery pointed out after v1.0.0. Such a
  graph cannot be a split graph, since 3/2-tough split graphs are Hamiltonian [KLM, Theorem 3.3].
- *3/2 < t < 7/4.* BBV's family already realises every rational in this interval whose denominator in lowest
  terms is **odd** (Remark 8; this is a short computation from BBV's stated formula, which they do not draw). Their
  values (ℓ + 3m)/(2m + 1) always have odd denominators. So the values in (3/2, 7/4) that BBV's family misses are
  the rationals with **even** denominator, such as 13/8, 17/10 and 19/12. To reach them explicitly we join K_ℓ to
  several copies of one block (Section 6). Remark 9 also gives them, so they are not new in substance.
- *0 < t < 3/2.* The same construction works here too (Remark 6), but we claim nothing new. Exact toughness values
  in this range are known in substance. Nikoghosyan's construction for 1 < t < 3/2 [N, Case 3] produces a split
  graph, so it is chordal, though the paper does not say so. Split graphs also cover t ≤ 1 easily.
- *t ≥ 7/4* is untouched. Kabela [K18, §4.3] asked in 2018 whether every 7/4-tough chordal graph is Hamiltonian,
  and our search found no answer to that question. BBV's examples approach 7/4 from below.

The block X_m is BBV's, and the arguments in Sections 3 to 5 are elementary. The contribution is two small explicit
examples (34 and 39 vertices) with complete proofs and SAT certificates, and the explicit block analysis (Lemma 5).
The existence of chordal non-Hamiltonian, indeed non-traceable, graphs of every rational toughness t ∈ (0, 7/4)
follows from BBV's Theorem 6 by a short join argument (Remark 9). This was pointed out after v1.0.0 by GitHub user
555tery, to whom we are grateful.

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

(J1) and (J2) also hold for k = 1. So does the inequality in (J3), provided Y_1 is not complete; the equality part
then needs maximisers with c(Y_1 − S_1) ≥ 2.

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
k(2 − 3/2) > 1, so k = 4 and ℓ = 6, which gives K_6 ∨ 4X_3 on 78 vertices. We add copies rather than shrink T: deleting
one vertex of T from this 78-vertex example would lower its toughness to 5/4. This remark has no machine check.

**Remark 8 (BBV's values).** In our notation BBV's chordal graphs are K_ℓ ∨ X_m. Their toughness value agrees with
Lemma 5 and (J3) for k = 1. (J3) applies because X_m is not complete, and the maximiser ∪_i {u_i, a_i, b_i}
leaves 2m + 1 ≥ 2 components: ℓ = D_t(X_m) = t + m(2t − 3) is the same as t = (ℓ + 3m)/(2m + 1). In lowest terms,
the denominator of (ℓ + 3m)/(2m + 1) divides 2m + 1, so it is odd. Conversely, let t = a/b with b odd and
3/2 < t < 7/4. Since gcd(2a − 3b, b) = gcd(2a, b) = 1, the integers m with ℓ = m(2t − 3) + t integral form a residue
class mod b. For large m in that class, ℓ ≥ 2 and m ≥ 2ℓ + 1 (equivalently m(7 − 4t) ≥ 2t + 1), which is BBV's
non-Hamiltonicity range (their Remark 1). `code/bbv_values.py` finds and prints the least such pair for every such t
with b ≤ 30. For example, 8/5 is the toughness of K_3 ∨ X_7. With k = 1 an even denominator is impossible. It is the
k ≥ 2 copies that reach it.

**Remark 9 (existence from BBV's Theorem 6; due to 555tery).** This argument was pointed out by GitHub user 555tery
in lefttosolve2/open-math-agents PR #103942 (29 November 2026); we checked each step. [BBV, Theorem 6] (restated as
[Br02, Theorem 3.6]) gives, for every ε > 0, a (7/4 − ε)-tough chordal nontraceable graph. For instance
H = G(M, p, q, 2, 7) = K_2 ∨ X_7 has 44 vertices, τ(H) = 23/15 ≥ 3/2, and is nontraceable since m = 7 = 2ℓ + 3; this
agrees with Lemma 5, D_{23/15}(X_7) = 23/15 + 7/15 = 2 = ℓ. Let G = K_3 ∨ (H ⊔ H), with clique T. Then G is chordal
by (J1), and S = T leaves 2 components, so τ(G) ≤ 3/2. If c(G − S) ≥ 2 then T ⊆ S; write S_i = S ∩ V(H_i). Since
τ(H) ≥ 3/2, c(H_i − S_i) ≤ max(1, 2|S_i|/3) ≤ 1 + 2|S_i|/3, so c(G − S) ≤ 2 + 2(|S| − 3)/3 = 2|S|/3, and τ(G) = 3/2.
Since p(H) ≥ 2, Σ p = 4 > 3, so G is non-Hamiltonian by (J2). This gives a 91-vertex example.

More generally, let t = a/b with 0 < t < 7/4, b ≥ 2, and scale (a, b) so that 2b > a + 1. Take a chordal nontraceable
H with τ(H) ≥ t (from BBV's Theorem 6) and G = K_a ∨ (b copies of H). The same count gives
c(G − S) ≤ b + (|S| − a)·b/a = |S|·b/a, with equality at S = T, so τ(G) = t; and Σ p ≥ 2b > a + 1, so G is
non-traceable by (J2). Hence every rational in (0, 7/4) is the toughness of a chordal non-traceable graph.

G39 = K_3 ∨ (X_3 ⊔ X_3) has the same shape. X_3 is nontraceable but has toughness only 1; it satisfies the weaker
inequality c(X_3 − S) ≤ 1 + 2|S|/3 for every S (Lemma 5 at t = 3/2), which is all the argument uses. That is why our
examples are smaller (34 and 39 vertices, against 91). Theorem 1 and Corollary 2 are thus explicit, certified
instances of this argument rather than new existence results.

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
- [Br02] H. J. Broersma, On some intriguing problems in hamiltonian graph theory—a survey, *Discrete Math.* 251
  (2002) 47–69, doi:10.1016/S0012-365X(01)00325-9. Theorem 3.6 (p. 57) restates BBV's Theorem 6. Cited for this
  purpose by 555tery (Remark 9).
- [BKKV] D. Bauer, G. Y. Katona, D. Kratsch, H. J. Veldman, Chordality and 2-factors in tough graphs, *Discrete
  Appl. Math.* 99 (2000) 323–329. Theorem 1.7 restates BBV's Theorem 6.
- [BBS] D. Bauer, H. Broersma, E. Schmeichel, Toughness in graphs — a survey, *Graphs Combin.* 22 (2006) 1–35,
  doi:10.1007/s00373-006-0649-0. Kratsch's question; the split and chordal results (Theorems 45, 76–80).
- [KLM] D. Kratsch, J. Lehel, H. Müller, Toughness, hamiltonicity and split graphs, *Discrete Math.* 150 (1996)
  231–245. Theorem 3.3: every 3/2-tough split graph is Hamiltonian.
- [Br] H. Broersma, How tough is toughness?, *Bull. EATCS* 117 (2015) 28–52. Asks whether 2-tough chordal graphs are
  Hamiltonian.
- [KK] A. Kabela, T. Kaiser, 10-tough chordal graphs are Hamiltonian, *J. Combin. Theory Ser. B* 122 (2017)
  417–427, doi:10.1016/j.jctb.2016.07.002.
- [K18] A. Kabela, Toughness and Hamiltonicity of graphs, PhD thesis, University of West Bohemia, 2018. §4.3 asks
  whether 7/4-tough chordal graphs are Hamiltonian.

**Search.** On 27 November 2026 we read the full texts of BBV, Nikoghosyan, BBS, Broersma 2015, Kabela–Kaiser,
Kabela 2018 (thesis and Discrete Math. 342 (2019) 55–63), S. Shan (arXiv:2609.05414, arXiv:2611.12519) and Zhang et
al. (arXiv:2404.15663). None of them states a chordal non-Hamiltonian graph with toughness exactly 3/2. None gives
exact chordal values in [3/2, 7/4) other than those of BBV's formula. We also searched the MathOverflow thread (no answers or comments as of that
date), Zenodo, GitHub and arXiv. On 29 November 2026, for v1.0.1, we also read Broersma 2002, Kratsch–Lehel–Müller
(1996), Bauer–Katona–Kratsch–Veldman (2000), Chen–Jacobson–Kézdy–Lehel (Networks 31 (1998) 29–38) and
Böhme–Harant–Tkáč (J. Graph Theory 32 (1999) 405–410); none contains a chordal non-Hamiltonian graph with toughness
exactly 3/2. We have not checked Broersma–Xiong–Yoshimoto (Discrete Math. 307 (2007) 832–838) or Chvátal (Discrete
Math. 5 (1973) 215–228, known to us only through the surveys). As Remark 9 shows, the absence of an explicit
statement does not make the existence results new: they follow from BBV's Theorem 6.

## 8. Machine checks

The proofs above do not rely on a computer. For the two t = 3/2 examples, every property in Corollary 2 is also
checked directly from the graph6 data, without using the lemmas. The general theorem is checked only through its
ingredients, for small m. See README.md for commands and the outputs/ folder for logs.

| Claim | Check | Code |
| --- | --- | --- |
| G34, G39 chordal | networkx `is_chordal`, and the explicit elimination order of Lemma 3 | `check_basic.py` |
| τ(G34) = τ(G39) = 3/2 | S = T gives 3/2. SAT: for each c = 2..α(G), no S with c(G − S) ≥ c and \|S\| < 3c/2 (24 UNSAT formulas, each with a DRAT proof checked by drat-trim). α(G) = 12, 14 is found by networkx and bounded above by an explicit cover with α(G) cliques | `check_basic.py`, `check_toughness_sat.py`, `certify.sh` |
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
