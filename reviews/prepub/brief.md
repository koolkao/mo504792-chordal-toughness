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
