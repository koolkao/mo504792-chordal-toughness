#!/bin/sh
# Re-run every check and write the outputs to outputs/. Run from the repository root:  sh code/run_all.sh
# Needs: python3 with networkx, cadical on PATH (or CADICAL=/path/to/cadical), a C compiler with the GCC/Clang
# builtins __builtin_ctzll/__builtin_popcountll (cc, gcc or clang), and nice, cmp.
# The X_5 profile enumerates 2^30 subsets (minutes); set SKIP_X5=1 to reuse build/prof_X5.txt if present.
# Every step checks its expected answer; the script stops with a non-zero status at the first unexpected result.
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
for f in G39 G34; do for x in g6 labels edges; do cmp build/$f.$x data/$f.$x; done; done   # ... and compare
echo "rebuilt data/G39.* and data/G34.* (g6, labels, edges): identical" >> outputs/build.txt

$PY code/check_basic.py > outputs/check_basic.txt                 # order, size, chordality, alpha, S = T, traceable

for m in 1 2 3 4 5; do python3 code/graphs.py --edges X$m build/X$m.edges; done
$NICE cc -O2 -o build/profile code/profile.c
for m in 1 2 3 4; do $NICE build/profile build/X$m.edges > build/prof_X$m.txt; done
if [ -z "$SKIP_X5" ] || [ ! -s build/prof_X5.txt ]; then $NICE build/profile build/X5.edges > build/prof_X5.txt; fi
cp build/prof_X*.txt outputs/
$PY code/check_profile.py build --require 1,2,3,4,5 > outputs/check_profile.txt   # (F3); tau >= 3/2 without SAT

$PY code/check_toughness_sat.py > outputs/check_toughness_sat.txt # tau >= 3/2 by SAT, directly; controls

{                                                                 # non-Hamiltonicity by SAT with subtour cuts
  $PY code/hamcut.py data/G39.g6 --cnf build/G39-ham.cnf --expect nonham
  $PY code/hamcut.py data/G34.g6 --cnf build/G34-ham.cnf --expect nonham
  $PY code/check_hamcut_cnf.py data/G39.g6 build/G39-ham.cnf
  $PY code/check_hamcut_cnf.py data/G34.g6 build/G34-ham.cnf
  echo "controls:"
  $PY code/hamcut.py --build 4 2 3 --expect ham      # K_4 v 2X_3: Hamiltonian (p(X_3) = 2, 2 + 2 <= 4)
  $PY code/hamcut.py --build 2 1 3 --expect ham      # K_2 v X_3: Hamiltonian
  $PY code/hamcut.py --build 1 1 3 --expect nonham   # K_1 v X_3: not Hamiltonian
} > outputs/hamcut.txt

{                                                                 # path cover numbers: K_r v X_m Hamiltonian iff p(X_m) <= r
  echo "# K_r v X_m (1 <= r <= 6m) is Hamiltonian iff p(X_m) <= r; expected p = 1, 1, 2, 2, 3 for m = 1..5"
  for m in 1 2 3 4 5; do
    p=$(echo "1 1 2 2 3" | cut -d' ' -f$m)
    for r in 1 2 3; do
      if [ $r -ge $p ]; then e=ham; else e=nonham; fi
      $PY code/hamcut.py --build $r 1 $m --expect $e
    done
  done
} > outputs/path_cover.txt

{                                                                 # X_3 has no Hamiltonian path; X_2 has one
  $PY code/hampath_sat.py build/X2.edges --expect path; $PY code/dfs_path.py build/X2.edges --expect path
  $PY code/hampath_sat.py build/X3.edges --expect nopath; $PY code/dfs_path.py build/X3.edges --expect nopath
} > outputs/hampath.txt
$PY code/bbv_values.py > outputs/bbv_values.txt                  # which rationals BBV already realise
echo "done; all expected answers obtained; see outputs/"
