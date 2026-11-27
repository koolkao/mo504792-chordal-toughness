# gemini (375 s)

### Verdict: **READY AFTER FIXES**

The mathematical proofs (Lemmas 3–5, (J1)–(J3), Corollary 2, Theorem 1, Remark 6, and Remark 8), the conservative novelty framing, the core SAT/CNF/profile verifier logic, and all numerical outputs are sound and mutually consistent. However, there is **one blocker** in `code/certify.sh` (LRAT verification failures silently exit 0) and several **should-fix** items in the shell harnesses, portability, and Remark 7's wording.

---

### Audit Summary by Area

1. **Claims vs. novelty & Remark 8:** Sound and appropriately conservative.
   - **Remark 8 check:** For $K_\ell \vee X_m$ ($\ell \ge 2, m \ge 1$), Lemma 5 and (J3) (extended to $k = 1$, valid since $X_m$ is non-complete) give $t = (\ell + 3m)/(2m + 1) > 3/2$ exactly, because $2t - 3 = (2\ell - 3)/(2m + 1) > 0$ implies $D_t(X_m) = (2m+1)t - 3m = \ell$, attained by $S_1 = \bigcup_i \{u_i, a_i, b_i\}$ with $2m + 1 \ge 3$ components. Any reduced fraction $a/b = (\ell + 3m)/(2m + 1)$ has $b \mid (2m + 1)$, so $b$ is odd. Conversely, for $t = a/b \in (3/2, 7/4)$ with $\gcd(a,b)=1$ and $b$ odd, $\ell = (2m+1)(a/b) - 3m$ is an integer iff $b \mid (2m + 1)$, i.e. $m \equiv (b-1)/2 \pmod b$. For every $m \ge 1$ in that class, $\ell = m(2t-3) + t > 3/2 \implies \ell \ge 2$; and $m \ge 2\ell + 1 \iff m(7 - 4t) \ge 2t + 1$, which holds for all sufficiently large $m$ since $7 - 4t > 0$. Claiming novelty only for $t = 3/2$ and even-denominator rationals in $(3/2, 7/4)$ is mathematically right.
   - The `NOTE.md` §7 citations, DOIs, unread-paper disclaimers, and BBV vertex correspondence ($(p,c,d,a,b,q) \mapsto (u,a,b,p,q,v)$) match `build/LITERATURE.md`.
2. **Mathematics:** Lemmas 3–5, (J1)–(J3), Corollary 2, Theorem 1, Remark 6, and Remark 8 are complete and error-free (including the algebraic step $\max(0, t-2, 2t-3) = \max(0, 2t-3)$ in Lemma 5, which holds for all $t \in \mathbb{R}$, and the $t = 13/8$ example $K_{29} \vee 8X_8$ on 413 vertices). Only Remark 7's final sentence has a flaw if read beyond $t = 3/2$ (Finding 2), plus a minor $k=1$ scope note in §4 (Finding 10).
3. **Verifier soundness:**
   - `check_toughness_sat.py`: Partition, edge-separation, nonemptiness, min-vertex symmetry breaking ($m_0 < \dots < m_{c-1} \implies m_j \ge j$ and $i \in P_j \implies m_{j-1} < i$), Sinz sequential counter ($K=0$, $K=1$, $2 \le K < n$, $K \ge n$), and $K = \lfloor (3c-1)/2 \rfloor$ are all sound.
   - `check_hamcut_cnf.py`: No soundness loophole. Empty clauses enter the `all(x < 0)` branch and fail `len(c) == 3`; out-of-range variables raise `KeyError` on `edge[±x]` or fail `s < inc[v]`; repeated literals and mixed clauses are rejected; edge bijection to `g.edges` is verified; and forms (a), (b), (c) each hold for every Hamiltonian cycle of a simple graph with $n \ge 3$.
   - `profile.c` and `check_profile.py`: Bitmask flood-fill in `profile.c` is exact and UB-free for $n \le 40$; the $T \subseteq S$ combination step in `check_profile.py` computes $\tau(G)$ exactly because $\text{maxc}_1[s_1]$ and $\text{maxc}_2[s_2]$ are simultaneously attainable on disjoint parts.
   - `hamcut.py`, `hampath_sat.py`, `dfs_path.py`, `bbv_values.py`: Core logic is sound, though the first three exit 0 on both SAT and UNSAT (Finding 3).
4. **Consistency:** All vertex/edge counts (G34: 34/186, G39: 39/195), graph6 headers/lengths (95 and 125 chars), $\alpha(G)$ values (12 and 14), exact clause breakdowns (G34: $21439 + 372 + 14 = 21825$; G39: $27888 + 390 + 20 = 28298$), path-cover values ($1,1,2,2,3$), BBV counts (47 odd, 22 even for $b \le 30$), and tool versions match across `README.md`, `NOTE.md`, `.zenodo.json`, and `outputs/*`.

---

### Findings

#### 1. `[blocker]` `code/certify.sh` (lines 34, 58–59): `lrat-check` failures silently exit 0
In POSIX `sh` (no `pipefail`), the pipeline on line 34:
```sh
$NICE $LRAT_CHECK certificates/$G-ham.cnf build/$G-ham.lrat | tr -d '\r' | grep -E 'VERIFIED|ERROR|WARNING' \
  | sed 's/^/lrat-check: /' >> $out
```
always exits 0 (the exit status of `sed`), even if `$LRAT_CHECK` fails, crashes, or outputs `NOT VERIFIED` / `ERROR`. Then line 58 prints `$(grep -c 'lrat-check: c VERIFIED' $out)` to stdout without storing it, and line 59 checks only:
```sh
[ "$n" = 26 ] && ! grep -q FAIL $out
```
where `$n` is the `drat-trim` count. Neither `ERROR` nor `NOT VERIFIED` contains `FAIL`, so `certify.sh` would exit **0** even if both LRAT checks failed.
- **Fix:** Capture `nlrat=$(grep -c 'lrat-check: c VERIFIED' "$out" || true)` and require `[ "$n" = 26 ] && [ "$nlrat" = 2 ] && ! grep -qE 'FAIL|ERROR' "$out"` (and append the summary line to `$out` if desired).

#### 2. `[should-fix]` `NOTE.md` §6 (Remark 7): "lower the toughness to $(\ell - 1)/k$" is false for $t > 3/2$
Remark 7 says:
> Keep $\ell = \sum D_t(Y_j)$ and take $k$ so large that $k(p(X_m) - D_t(X_m)) > 1$ (with $k D_t$ integral). ... For $t = 3/2$ and $X_3$ we need $k(2 - 3/2) > 1$, so $k = 4$ and $\ell = 6$, which gives $K_6 \vee 4X_3$ on 78 vertices. Removing a vertex of $T$ instead would lower the toughness to $(\ell - 1)/k$.

For $t = 3/2$, removing a vertex of $T$ from $K_\ell \vee kX_3$ indeed lowers $\tau$ to $(\ell - 1)/k$ (e.g. $2/2 = 1$ from $G39$, or $5/4$ from $K_6 \vee 4X_3$), because $(\ell - 1)/k < 3/2$ forces the worst cut to be $S = T'$. For $t \in (3/2, 7/4)$, however, $(\ell - 1)/k = t + m(2t - 3) - 1/k$ can be *greater* than $t$ (e.g. for $t = 13/8$ with $K_{29} \vee 8X_8$, $(\ell - 1)/k = 28/8 = 7/2$), whereas the actual toughness drops to $t - \frac{1}{k(2m+1)} = 55/34$.
- **Fix:** Specify that this refers to the $t = 3/2$ example (e.g., "Removing a vertex of $T$ from $G39$ instead would lower the toughness to $2/2 = 1$").

#### 3. `[should-fix]` `code/run_all.sh` (lines 34–52) & `hamcut.py` / `hampath_sat.py` / `dfs_path.py`: checks do not fail loudly on wrong outcomes
`hamcut.py`, `hampath_sat.py`, and `dfs_path.py` exit **0** for both `SAT` and `UNSAT`. Consequently, if `G39.g6` or `G34.g6` turned out to be Hamiltonian, `run_all.sh` would log `HAMILTONIAN`, write the last satisfiable CNF to `build/G*-ham.cnf`, pass `check_hamcut_cnf.py` (which still succeeds on a satisfiable CNF!), and exit **0**. The same applies to all controls (`K_4 v 2X_3`, `K_2 v 1X_3`, `K_1 v 1X_3`), `outputs/path_cover.txt`, and `outputs/hampath.txt`.
- **Fix:** Add an optional `--expect ham|noham` (or `path|nopath`) flag to these three scripts and pass it in `run_all.sh`, so a flipped answer causes a non-zero exit.

#### 4. `[should-fix]` `code/certify.sh` (lines 29, 47): Linux / POSIX portability issues
- **Line 29:** `shasum -a 256` is standard on macOS but absent on many minimal Linux systems (which provide `sha256sum`), and `shasum`/`perl` is not listed in `README.md`'s requirements. Use a `sha256sum` / `shasum -a 256` fallback (or `python3` `hashlib`).
- **Line 47:** `diff -r build/tough-cnf certificates/tough --exclude='*.xz'` places `--exclude` *after* the directory arguments. Strict POSIX / non-permuting `diff` implementations reject trailing options. Put `-x '*.xz'` before the paths: `diff -r -x '*.xz' build/tough-cnf certificates/tough`.

#### 5. `[should-fix]` `code/run_all.sh` (line 17): `data/*.edges` are never verified
`run_all.sh` compares only `data/G39.g6` and `data/G34.g6` against `build/`, and `check_basic.py` reads `.g6` and `.labels`. Neither script checks `data/G34.edges` or `data/G39.edges`, so stale or corrupted shipped `.edges` files would go undetected.
- **Fix:** Compare all three extensions: `for f in G39 G34; do for ext in g6 labels edges; do cmp build/$f.$ext data/$f.$ext; done; done`.

#### 6. `[should-fix]` `code/certify.sh` (lines 40–44): negative control swallows failure reason
`if python3 code/check_hamcut_cnf.py data/G34.g6 build/bad.cnf > /dev/null 2>&1` treats *any* non-zero exit (including a header-count mismatch, missing file, or syntax error) as a passing negative control.
- **Fix:** Capture stderr and verify it contains `is not an edge cut` (and that the exit status is non-zero).

#### 7. `[should-fix]` `code/check_basic.py` (line 15): G34 edge count left as `None`
`EXPECT = {'G39': (39, 195), 'G34': (34, None)}` skips checking `e == 186` in the `'order and size'` check on line 45 (making that assertion partially vacuous for G34). Also, docstring line 6 refers to `check_toughness.py` instead of `check_toughness_sat.py`.
- **Fix:** Set `'G34': (34, 186)` and update the docstring filename.

#### 8. `[nit]` Trust boundary of the SAT-only toughness certificates (`code/check_toughness_sat.py`, `NOTE.md` §8)
The 24 DRAT proofs in `certificates/tough/` cover $c = 2 \dots \alpha(G)$, relying on `networkx.max_weight_clique` for the upper bound $c(G - S) \le \alpha(G)$. (This is not a soundness error, and `check_profile.py` independently establishes $\tau = 3/2$ without $\alpha(G)$.) If you want the DRAT chain alone to be self-contained without trusting `networkx.max_weight_clique`, adding two quick UNSAT proofs for $c = \alpha(G) + 1$ with $K = n - c$ (i.e., no independent set of size $\alpha + 1$) would close that dependency—or note explicitly in `NOTE.md` §8 that $\alpha(G)$ comes from `networkx`.

#### 9. `[nit]` `.zenodo.json` (`description`) and `README.md` ("Machine checks"): minor precision nits
- `.zenodo.json` says `"Exact values below 3/2 are known in substance (Nikoghosyan, arXiv:1208.5463, Case 3, gives split, hence chordal, graphs)"`. Nikoghosyan Case 3 covers $1 < t < 3/2$; $t \le 1$ is handled by trivial split graphs (as `NOTE.md` §2 and `README.md` state accurately). Align `.zenodo.json` with `README.md`.
- `README.md` ("Machine checks") states `"Everything below reads the published graph6 files in data/"`, whereas items 3 (`profile.c`/`check_profile.py`), 6 (`hamcut.py --build`, `hampath_sat.py`, `dfs_path.py`), and 7 (`bbv_values.py`) run on `graphs.py`-generated blocks rather than `data/*.g6` directly.
- `CITATION.cff` (`references[2]`, BBS 2006) omits `start: 1` and `end: 35`, which are present in `NOTE.md` §7 and in `references[0]`.

#### 10. `[nit]` `NOTE.md` §4 vs. Remark 8: $k = 1$ scope
Section 4 states (J1)–(J3) under the assumption $k \ge 2$, while Remark 8 invokes "(J3) for $k = 1$" (and `outputs/path_cover.txt` uses (J2) for $k = 1$). Add a sentence in §4 noting that (J1)–(J3) also hold for $k = 1$ whenever $Y_1$ is non-complete.

#### 11. `[nit]` Minor code-hygiene issues
- `code/check_hamcut_cnf.py` (line 30): Enforce that `p cnf` appears once, before any clauses, with `parts[:2] == ['p', 'cnf']` and `len(parts) == 4`.
- `code/hamcut.py` (line 60): When `len(comps) == 2`, both components define the same cut, so the identical clause is appended twice (harmless to soundness, slightly inflates reported cut counts).
- `code/check_toughness_sat.py` (line 80): `--proofs DIR` does not call `os.makedirs(proofs, exist_ok=True)` (unlike `--write-cnfs`).
- `code/check_toughness_sat.py`, `code/hamcut.py`, `code/hampath_sat.py`: `tempfile.mkdtemp()` leaks temp directories; use `tempfile.TemporaryDirectory()`.
- `code/certify.sh` (lines 16, 25): Check `[ ! -x build/drat-trim/drat-trim ] || [ ! -x build/drat-trim/lrat-check ]` rather than only `drat-trim`, and avoid logging `drat-trim commit $COMMIT` when user-supplied `$DRAT_TRIM`/`$LRAT_CHECK` binaries are used.
- `code/common.py` (line 45): Checking `r.returncode == 20` on UNSAT and `10` on SAT alongside `'s UNSATISFIABLE'` / `'s SATISFIABLE'` would harden CaDiCaL output parsing.

