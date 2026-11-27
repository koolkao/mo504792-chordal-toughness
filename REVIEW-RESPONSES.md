# Reviews and responses (27 November 2026)

## Earlier reviews of the proof

`reviews/proof-r1/` holds the referee reports on the proof drafts. Fable 5.2 and Gemini 4 Neon read the first draft,
then Astra 6.2 and Gemini 4 Neon read the corrected draft `proof-reviewed.md`. The final verdicts are CORRECT
(Astra, Gemini). The two errors found in the first draft were fixed before the second round: a wrong
non-traceability remark, and a wrong label "τ(X_3) = 9/7". Gemini's editorial points from the second round are
handled in NOTE.md: m ≥ 1, D_t defined for every graph, the parts nonempty and connected, an explicit choice of k,
and the truncated parenthesis.

## Pre-publication review

Astra 6.2 and Gemini 4 Neon reviewed the draft package separately, with `tools/triad_review.py --only astra,gemini`.
Neither could use tools. Both got the same brief (`reviews/prepub/brief.md`) and the full text of the README,
NOTE.md, metadata, all code and all logs, plus our internal literature check (`LITERATURE.md`, not part of the
package). The prompt is `reviews/prepub/prompt.md`, and the reports, unredacted, are `reviews/prepub/astra.md`
and `reviews/prepub/gemini.md`.

**Verdicts.** Astra: READY AFTER FIXES. Gemini: READY AFTER FIXES. Both found the mathematics correct: Lemmas 3–5,
(J1)–(J3), Corollary 2, Theorem 1 and Remarks 6 and 8. Both judged the toughness encoding, the clause checker
and the profile combination sound. Both confirmed the narrowing of novelty in Remark 8: odd denominators in
(3/2, 7/4) are BBV values, even ones are not. Both found the same blocker, in `certify.sh`.

| # | Finding (who) | Response |
|---|---|---|
| 1 | **Blocker.** `certify.sh` could exit 0 with no LRAT proof verified. The `lrat-check` pipeline took `sed`'s status, and only the DRAT count was tested (Astra 1, Gemini 1) | **Fixed.** `certify.sh` was rewritten. Each checker's exit status and its exact success line (`s VERIFIED`, `c VERIFIED`) are tested for each named formula, and every failure is logged as `FAIL` and counted. The script exits non-zero if any check fails. Regression test: with `LRAT_CHECK=/bin/false` it now reports two failures and exits 1 (`outputs/certify-negative-lrat-false.txt`). |
| 2 | The toughness proof loop discarded checker status and relied on a global count; the negative control accepted any failure; the summary was not written to the log (Astra 2, Gemini 6) | **Fixed.** Each of the 24 expected files (G34 c02–c12, G39 c02–c14) must be byte-identical to the formula regenerated from `data/`, and its DRAT proof must verify. The file count is checked too. The negative control now requires the specific diagnostic "clause N: positive clause [1] is not an edge cut". The result line is written to `outputs/certify.txt`. |
| 3 | `hamcut.py`, `hampath_sat.py` and `dfs_path.py` exit 0 for either answer, so `run_all.sh` would not catch a flipped result (Astra 3, Gemini 3) | **Fixed.** All three accept `--expect`, and exit 1 on a different answer. `run_all.sh` passes the expected answer for both examples, all controls, the 15 path-cover runs (thresholds from p = 1, 1, 2, 2, 3) and the X_2/X_3 path tests. |
| 4 | `.zenodo.json` said "every UNSAT result comes with a DRAT proof", which is not true of the controls and lemma checks. The README table could be read as promising LRAT for the toughness formulas (Astra 4) | **Fixed.** Both now say: DRAT proofs are shipped for the 24 toughness formulas and the 2 non-Hamiltonicity formulas, and certification derives and checks LRAT for the latter 2. |
| 5 | The last sentence of Remark 7, "(ℓ − 1)/k", is false in general. In the 13/8 example, deleting a vertex of T gives 55/34, not 28/8 (Astra 5, Gemini 2) | **Fixed.** The sentence is now restricted to the 78-vertex example, whose toughness drops to 5/4 (Astra's computation). |
| 6 | Qualify the "new values" sentence; say that Kabela posed the 7/4 question in 2018 and our search found no answer; restrict "exact chordal values beyond BBV's formula" to the interval; list Chvátal 1973 among the unread sources; CITATION.cff expanded author initials beyond what was verified (Astra 6) | **Fixed.** NOTE.md §2 and the README now say "the values BBV's family misses … for these we found no earlier chordal non-Hamiltonian example". The 7/4 sentence is reworded as asked. §7 now says "exact chordal values in [3/2, 7/4) other than those of BBV's formula", and adds Chvátal (Discrete Math. 5 (1973) 215–228) as known only through the surveys. CITATION.cff uses initials only. `bbv_values.py`'s docstring claim is about the BBV family, which it proves. |
| 7 | Remark 8 applies (J3) with k = 1, although (J3) is stated for k ≥ 2. `bbv_values.py` printed only 12 rows, while the text said it lists all (Astra 7, Gemini 10) | **Fixed.** §4 now says that (J1)–(J3) hold for k = 1 when Y_1 is not complete, with the equality part needing c(Y_1 − S_1) ≥ 2. Remark 8 says why that applies to X_m. `bbv_values.py` now prints all 69 rows. |
| 8 | The `check_profile.py` parser accepted malformed, duplicate or missing rows, and missing profiles. The README's "Lemma 5 exactly for m ≤ 5" overstated the scope (Astra 8) | **Fixed.** Strict parser: the header n = 6m, exactly the rows s = 0..6m in order, bounds 0 ≤ maxc ≤ 6m − s, and the endpoints maxc[0] = 1 and maxc[6m] = 0. `run_all.sh` passes `--require 1,2,3,4,5`. The README states the scope: all subsets, exact rational comparison at t = j/20 for 1 ≤ j ≤ 80, and the paper proof for all real t. |
| 9 | Harden `check_hamcut_cnf.py`: one canonical header, one declaration per variable, no `assert` (python -O), header field checks; `hamcut.py` has no degree-zero guard (Astra 9, Gemini 11) | **Fixed.** The checker now rejects a second or malformed header, clauses before the header, duplicate or misplaced variable declarations, out-of-range literals and empty clauses. It fails through explicit `SystemExit` messages. `hamcut.py` reports non-Hamiltonian directly when n < 3 or some vertex has degree < 2. The shipped formulas pass the stricter checker. |
| 10 | `check_basic.py` did not assert G34's 186 edges or the α values; α comes from networkx only (Astra 10, Gemini 7, 8) | **Fixed.** Order, size and α are asserted against (39, 195, 14) and (34, 186, 12). α ≤ these values is now proved by an explicit cover of V(G) with α(G) cliques: T ∪ C of one copy, C of the other, the edges p_i a_i and b_i q_i, and {z}. This is Astra's partition. So the range c = 2..α(G) of the SAT check no longer rests on networkx alone. |
| 11 | Provenance and reproduction: not every check reads `data/`. `.labels` and `.edges` were not compared. Document `shasum`, `nice`, the compiler builtins and network access. Record which checker binaries were used. `diff` option order. `--proofs` needs an existing directory. Check that lrat-check also exists in the reused build (Astra 11, Gemini 4, 5, 11) | **Fixed.** The README says which checks read `data/` and how the others are tied to it. `run_all.sh` compares the g6, labels and edges files byte for byte. The requirements list the compiler builtins, `nice`, `cmp`, `xz`, and `git` plus network access for `certify.sh`. Hashing uses Python's hashlib instead of `shasum`. `diff` is replaced by per-file `cmp`. The log records the binaries used: user-supplied, or built at the pinned commit. Both checkers are recompiled from the pinned checkout on every run. `--proofs` creates its directory. |
| 12 | The README's "glued along a clique" suggests vertices are identified (Astra 12) | **Fixed.** It now says the blocks are vertex-disjoint and all u_i, v_i are made into one clique. |
| 13 | `.zenodo.json` attributes all of t < 3/2 to Nikoghosyan's Case 3; the BBS pages are missing in CITATION.cff (Gemini 9) | **Fixed.** Case 3 covers 1 < t < 3/2, and split graphs give t ≤ 1. Pages 1–35 were added. |
| 14 | When there are two components, `hamcut.py` adds the same cut twice. Temporary directories leak. Check CaDiCaL's exit codes 10/20 (Gemini 11) | **Partly fixed.** Temporary directories are now removed at exit, and `common.cadical` requires exit code 20 for UNSAT and 10 for SAT together with the `s` line. The duplicate cut is harmless (a valid clause, listed twice), and we kept it, so the shipped formulas stay exactly what the shipped program writes. The README already says that cut counts are observations from one run. |

After the fixes both scripts were re-run from a fresh copy of the repository (without `build/`), including the
full 2^30 enumeration of X_5. Every check passed. The outputs in `outputs/` come from that run.
