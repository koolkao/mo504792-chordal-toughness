# gemini (328 s)

### Verdict: **CORRECT**

The mathematical argument is sound: the construction, chordality, exact toughness computation, non-Hamiltonicity (and nontraceability variant), both explicit $t = 3/2$ examples, and all edge cases for $t \in (0, 7/4)$ check out without mathematical gaps. The file `work/reviews/ohA2/proof-clean.md` has two text-truncation/editing artifacts (lines 32 and 116) and a few minor implicit side-conditions that should be made explicit for a Lean 4 formalization.

---

### 1. Chordality: **(F1)** (lines 34–36) and **(J1)** (lines 73–74)
- **(F1) $X_m$ is chordal:** Valid. The neighbourhood of each vertex at elimination time is a clique:
  - $N(p_i) = \{u_i, a_i\}$ (edge $u_i a_i$);
  - $N(q_i) = \{u_i, b_i\}$ (edge $u_i b_i$);
  - $N(a_i) \setminus \{p_i\} = \{u_i, b_i, v_i\}$ (edges $u_i b_i$, $v_i b_i$, and $u_i v_i \in E(C)$);
  - $N(b_i) \setminus \{p_i, q_i, a_i\} = \{u_i, v_i\}$ (in $C$);
  - remaining vertices form the clique $C$.
  No edges exist among $\{p_i\}$, $\{q_i\}$, $\{a_i\}$, $\{b_i\}$ across distinct blocks, so eliminating layer by layer (or block by block) is a valid PEO.
- **(J1) $G = K_l \vee (Y_1 \cup \dots \cup Y_k)$ is chordal:** Valid. Any $w \in T = K_l$ is universal, so in any induced subgraph $H$ on $\ge 4$ vertices containing $w$, $\deg_H(w) = |V(H)| - 1 \ge 3$, ruling out induced cycles of length $\ge 4$ meeting $T$. Any induced cycle of length $\ge 4$ is connected and avoids $T$, hence lies in one $Y_j$. (For Lean, appending $T$ to the concatenation of PEOs of $Y_1, \dots, Y_k$ also works directly.)

---

### 2. Toughness computation: **(F3)** (lines 47–63) and **(J3)** (lines 81–84)

#### (F3) $D_t(X_m) = t + m \cdot \max(0, 2t - 3)$ for all real $t > 0$ (assuming $m \ge 1$)
- **Component decomposition:** Valid. Because $C$ is a clique, all vertices in $C \setminus S$ lie in a single component ($\varepsilon = 1$ if $C \setminus S \ne \emptyset$, else $\varepsilon = 0$). Since every edge between distinct blocks $B_i, B_j$ lies inside $C$, every component of $X_m - S$ disjoint from $C$ is contained in a single $B_i \setminus C = \{p_i, a_i, b_i, q_i\}$, which induces $P_4 = (p_i, a_i, b_i, q_i)$. Hence $c(X_m - S) = \varepsilon + \sum_{i=1}^m c_i$ and $|S| = \sum_{i=1}^m s_i$.
- **Per-block bounds (lines 53–58):** Valid.
  - $u_i \notin S \implies c_i = 0$ because $u_i$ is adjacent to all four of $p_i, a_i, b_i, q_i$.
  - $c_i \le 2$ always because $\alpha(P_4) = 2$, so no induced subgraph of $P_4$ has $\ge 3$ components.
  - $u_i \in S, v_i \notin S$: surviving $a_i, b_i$ join the $C$-component via $v_i$, and $p_i \sim a_i$, $q_i \sim b_i$, so the only possible private components are $\{p_i\}$ (requiring $a_i \in S$) and $\{q_i\}$ (requiring $b_i \in S$). Thus $c_i = 1 \implies s_i \ge 2$ and $c_i = 2 \implies s_i \ge 3$.
  - $u_i, v_i \in S$: already $s_i \ge 2$, and $P_4$ is connected, so $c_i = 2$ requires deleting at least one vertex of $P_4$ (in fact $a_i$ or $b_i$), giving $s_i \ge 3$.
- **Algebraic maximization (lines 60–61):** Valid for all $t > 0$. Each block contributes
  $$t c_i - s_i \le \max(0, t - 2, 2t - 3) = \max(0, 2t - 3),$$
  since $t - 2 \le 0$ for $t \le 2$ and $t - 2 < 2t - 3$ for $t > 2$ (in fact $t - 2 < \max(0, 2t - 3)$ for all $t \in \mathbb{R}$). Since $t > 0$ and $\varepsilon \le 1$, $t\varepsilon \le t$, giving the upper bound $D_t(X_m) \le t + m\max(0, 2t - 3)$. (When $\varepsilon = 0$, the total is $\le m\max(0, 2t-3) < D_t(X_m)$, as noted on lines 62–63.)
- **Equality witnesses (lines 61–62):** Valid for $m \ge 1$.
  - $S = \emptyset$ gives $c = 1, |S| = 0$, value $t$ (tight for $0 < t \le 3/2$).
  - $S = \bigcup_{i=1}^m \{u_i, a_i, b_i\}$ has $|S| = 3m$ and leaves the nonempty clique $\{v_1, \dots, v_m\}$ (1 component) plus the $2m$ isolated vertices $p_i, q_i$, so $c = 2m + 1$ and value $t(2m + 1) - 3m = t + m(2t - 3)$ (tight for $t \ge 3/2$).

#### (J3) Exact toughness of $G = K_l \vee (Y_1 \cup \dots \cup Y_k)$
- **Non-completeness and $T \subseteq S$ (lines 81–82):** Valid. With $k \ge 2$ and each $Y_j$ connected (hence nonempty), picking one vertex from $Y_1$ and one from $Y_2$ shows $G$ is non-complete. If any $w \in T \setminus S$ survives, $w$ is adjacent to all surviving vertices, so $c(G - S) \le 1$; hence $c(G - S) \ge 2 \implies T \subseteq S$.
- **Both inequalities and role of $D_t$ (lines 82–84):** Valid. Writing $S = T \cup \bigsqcup_{j=1}^k S_j$ with $S_j \subseteq V(Y_j)$, we have $|S| = l + \sum_j |S_j|$ and $c(G - S) = \sum_j c(Y_j - S_j)$ — including the edge case $S_j = V(Y_j)$ for some $j$, where $c(Y_j - V(Y_j)) = 0$ and $t \cdot 0 - |V(Y_j)| = -|V(Y_j)| \le D_t(Y_j)$. Since $c(G - S) \ge 2 > 0$,
  $$\frac{|S|}{c(G - S)} \ge t \iff l \ge \sum_{j=1}^k \big(t \cdot c(Y_j - S_j) - |S_j|\big),$$
  with equality iff equality holds on the right. Thus $l = \sum_j D_t(Y_j)$ yields:
  1. **Lower bound ($\tau(G) \ge t$):** every cutset $S$ has $\sum_j (t c(Y_j - S_j) - |S_j|) \le \sum_j D_t(Y_j) = l$, so $|S|/c(G - S) \ge t$.
  2. **Upper bound ($\tau(G) \le t$):** choosing maximisers $S_j^*$ with $\sum_j c(Y_j - S_j^*) \ge 2$ makes $S^* = T \cup \bigcup_j S_j^*$ a valid cutset achieving $|S^*|/c(G - S^*) = t$.

---

### 3. Non-Hamiltonicity (and Nontraceability): **(F2)** (lines 38–45) and **(J2)** (lines 76–79)
- **(F2) $p(X_m) \ge \lceil m/2 \rceil$:** Valid. In a spanning forest of $r$ vertex-disjoint paths, a 1-vertex path has 1 vertex of degree $\le 1$ and a $(\ge 2)$-vertex path has 2, so there are at most $2r$ ends. In each block $B_i$, $N_{X_m}(p_i) = \{u_i, a_i\}$, $N_{X_m}(q_i) = \{u_i, b_i\}$, $N_{X_m}(a_i) = \{u_i, b_i, p_i, v_i\}$, and $N_{X_m}(b_i) = \{u_i, a_i, q_i, v_i\}$ (no edges out of $B_i$ from $p_i, q_i, a_i, b_i$). If none of $B_i$ is an end (in fact even if only $p_i, q_i, a_i, b_i$ have degree 2), then $p_i u_i, p_i a_i, q_i u_i, q_i b_i$ are forced, saturating $u_i$ so $u_i a_i, u_i b_i$ cannot be used; the remaining edge at $a_i$ and $b_i$ must either be $a_i b_i$ (closing the 5-cycle $u_i p_i a_i b_i q_i u_i$) or both $a_i v_i$ and $b_i v_i$ (closing the 6-cycle $u_i p_i a_i v_i b_i q_i u_i$). Disjointness of $B_1, \dots, B_m$ gives $m \le 2r$, hence $p(X_m) \ge \lceil m/2 \rceil$.
- **(J2) $\sum_j p(Y_j) > l \implies$ non-Hamiltonian:** Valid. Removing the nonempty set $T$ ($l \ge 1$) from a Hamiltonian cycle $H$ (on $N$ vertices and $N$ edges) leaves a spanning forest of paths on $V(G) \setminus T$ with $N - l$ vertices and at least $N - 2l$ edges (each vertex of $T$ destroys at most 2 edges of $H$), hence at most $(N - l) - (N - 2l) = l$ path components. Since there are no edges between distinct $Y_j$, each path lies in a single $Y_j$, so $\sum_j p(Y_j) \le c(H - T) \le l$. Similarly, a Hamiltonian path has $N - 1$ edges, leaving at most $l + 1$ paths, so $\sum_j p(Y_j) > l + 1$ gives nontraceability.
- **Nontraceable parenthetical (lines 16–18):** Valid. Taking $k$ copies of $X_m$ with $l = k D_t(X_m) \in \mathbb{Z}$ and $k(p(X_m) - D_t(X_m)) > 1$ works in both regimes (since $p(X_m) > D_t(X_m)$ strictly). For $t \le 3/2$ and $X_3$, $2 - t \ge 1/2$, so any $k \ge 3$ with $kt \in \mathbb{Z}$ suffices (e.g., $k = 4, l = 6$ gives $K_6 \vee 4 X_3$ at $t = 3/2$, with $\sum p = 8 > 7$). The 39-vertex $K_3 \vee 2 X_3$ is indeed traceable ($p(X_3) = 2$ gives 4 paths stitched by the 3 vertices of $K_3$).

---

### 4. Explicit $t = 3/2$ Examples and the Single-Vertex Variant (lines 20–21, 99–100)
- **39-vertex $K_3 \vee (X_3 \cup X_3)$:** $|V| = 3 + 2 \cdot 18 = 39$; $|E| = \binom{3}{2} + 3 \cdot 36 + 2(\binom{6}{2} + 3 \cdot 9) = 3 + 108 + 84 = 195$ (matches line 99). $D_{3/2}(X_3) = 3/2$, $l = 3$, $S = K_3$ gives $3/2$, $\sum p \ge 4 > 3$. Valid.
- **34-vertex $K_3 \vee (X_5 \cup K_1)$:** $|V| = 3 + 30 + 1 = 34$. $K_1$ is connected and chordal, $D_{3/2}(K_1) = \max(3/2 \cdot 1 - 0, 3/2 \cdot 0 - 1) = 3/2$ (attained at $S_2 = \emptyset$ with $c_2 = 1$), $D_{3/2}(X_5) = 3/2$ (attained at $S_1 = \emptyset$ with $c_1 = 1$), so $l = 3/2 + 3/2 = 3$ and $c_1 + c_2 = 2 \ge 2$ gives $\tau = 3/2$ by (J3). By (F2), $p(X_5) \ge \lceil 5/2 \rceil = 3$ and $p(K_1) = 1$, so $\sum p \ge 4 > 3$, giving non-Hamiltonicity by (J2). Valid. (Deleting the $K_1$ vertex inside a cutset $S$ only lowers $t c(K_1 - S_2) - |S_2|$ from $3/2$ to $-1$, so it never breaks $\tau \ge 3/2$.)

---

### 5. Edge Cases
- **$0 < t \le 1$ (including arbitrarily small $t$):** Works cleanly in Case 1 (lines 90–93). For $t = a/b$ with $a, b \in \mathbb{Z}_{>0}$, $k = 2b \ge 2$ gives $l = 2a \ge 2 \ge 1$, $D_t(X_3) = t$, $S = K_l$ achieves $l / k = t$, and any vertex deleted inside $X_3$ has marginal cost $\ge 3/2 > t$, so $\tau(G) = t$. Non-Hamiltonicity holds by (J2) (and for $t < 1$ also directly from $\tau(G) < 1$).
- **$t = 3/2$:** Boundary between Cases 1 and 2; Case 1 applies directly since $2t - 3 = 0$, $p(X_3) \ge 2 > 3/2$, and $k = 2$ already makes $l = 3 \in \mathbb{Z}$.
- **$t$ near $7/4$ (lines 94–97):** Writing $t = 7/4 - \varepsilon$ ($\varepsilon > 0$), $7/2 - 2t = 2\varepsilon > 0$, so $m(7/2 - 2t) > t \iff m > t/(2\varepsilon)$ has even positive integer solutions (in fact $m \ge 2$). Then $D := t + m(2t - 3) > 3/2 > 0$ is rational and
  $$\frac{m}{2} - D = m\left(\frac{7}{2} - 2t\right) - t > 0,$$
  so $p(X_m) \ge \lceil m/2 \rceil = m/2 > D$. Taking $k \ge 2$ with $l = kD \in \mathbb{Z}$ (e.g., $k = 2b$ for $t = a/b$) forces $l > 3 \ge 1$, and the maximisers $S_j = \bigcup \{u_i, a_i, b_i\}$ give $\sum c_j = k(2m + 1) \ge 6 \ge 2$. No degradation as $t \to (7/4)^-$.
- **BBV toughness formula (line 8):** Checked independently: for $K_l \vee X_m$ ($k = 1$), $\tau = (l + 3m)/(2m + 1)$ for $l \ge 2$ and $4/3$ for $l = 1$; indeed $(l + 3m)/(2m + 1) = 3/2 \iff 2l = 3$, impossible for $l \in \mathbb{Z}$.

---

### 6. Defects in `proof-clean.md` and Lean Formalization Notes

1. **Corrupted/truncated prose (editorial fixes needed):**
   - **Line 32:** Ends mid-sentence with an unclosed parenthesis: `(The six vertices u, a, b, p, q, v form a 3-sun, with u v made an edge. BBV's chordal graphs are, in this notation,` (missing `K_l ∨ X_m.)` or similar).
   - **Line 116 (final line):** Dangling editing note: `  the nontraceable parenthetical and the tau(X_3) label (both fixed above).`
2. **Implicit hypotheses to make explicit in Lean 4:**
   - **$m \ge 1$** in the definition of $X_m$ (line 27) and **(F3)** (line 47): for $m = 0$, $X_0$ is empty, not connected, and $D_t(X_0) = 0 \ne t$.
   - **General definition of $D_t(Y)$:** Line 47 defines $D_t$ only for $X_m$, while **(J3)** (line 83) and line 100 apply $D_t(Y_j)$ to arbitrary finite connected graphs $Y_j$ (including $K_1$).
   - **Connectedness and nonemptiness:** Explicitly note $X_m$ is connected (for $m \ge 1$) and that "connected" in **(J2)–(J3)** includes nonemptiness (needed for $G$ non-complete, $c(Y_j - \emptyset) = 1$, and $p(K_1) = 1$).
   - **Explicit $k$ and $l \ge 1$ in Case 2 (line 95):** Justify existence of $k \ge 2$ with $l = kD \in \mathbb{Z}_{\ge 1}$ (e.g., $k = 2b$ for $t = a/b$, giving $l = 2(a + m(2a - 3b)) > 3$).

---

### 7. Is this known?
- **Known ingredients (sure references):**
  - **Bauer, Broersma, and Veldman (2000)**, *"Not every 2-tough graph is Hamiltonian"*, *Discrete Applied Mathematics* 99 (2000), 317–321: introduces this chordal block construction (3-suns with a central clique, giving non-Hamiltonian chordal graphs of toughness approaching $7/4$ from below; also disproves Chvátal's 2-tough conjecture for general graphs with toughness approaching $9/4$).
  - **Chen, Jacobson, Kézdy, and Lehel (1998)**, *"Tough enough chordal graphs are Hamiltonian"*, *Networks* 31 (1998), 29–38 (every $18$-tough chordal graph is Hamiltonian), later improved by **Kabela and Kaiser (2017)**, *"10-tough chordal graphs are Hamiltonian"*, *J. Combin. Theory Ser. B* 122 (2017), 417–427.
- **This exact theorem / MO 504792:** Joining $K_l$ to $k \ge 2$ disjoint copies of the BBV block $X_m$ to hit *every* rational toughness $t \in (0, 7/4)$ exactly (in particular $t = 3/2$) is a clean, elementary adaptation of BBV (2000). I am not sure of any published reference that explicitly states this exact-toughness spectrum theorem or records the 34- and 39-vertex $3/2$-tough chordal examples.

