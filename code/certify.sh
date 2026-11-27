#!/bin/sh
# Check the shipped UNSAT certificates with drat-trim (DRAT) and lrat-check (LRAT). Run from the repository root:
#   sh code/certify.sh
# Uses $DRAT_TRIM and $LRAT_CHECK if both are set; otherwise clones drat-trim (MIT licence) at a pinned commit into
# build/drat-trim and compiles it (needs network access, git and a C compiler). Also needs python3 + networkx
# and xz. Writes outputs/certify.txt and exits non-zero unless every check below succeeds.
#
# Non-Hamiltonicity (certificates/G39-ham.*, G34-ham.*): code/check_hamcut_cnf.py shows that every clause of the
# CNF holds for every Hamiltonian cycle of the graph in data/; drat-trim checks the DRAT refutation of the CNF and
# writes an LRAT version, which lrat-check checks again. So the claim rests on check_hamcut_cnf.py and the proof
# checkers, not on hamcut.py or CaDiCaL.
# Toughness (certificates/tough/*): DRAT refutations of the 24 UNSAT formulas of check_toughness_sat.py, which are
# first compared with formulas regenerated from data/.
cd "$(dirname "$0")/.."
mkdir -p build outputs
NICE="nice -n 19"
COMMIT=2e3b2dc0ecf938addbd779d42877b6ed69d9a985
out=outputs/certify.txt
fails=0
bad() { echo "FAIL: $*" >> $out; fails=$((fails + 1)); }

if [ -n "$DRAT_TRIM" ] && [ -n "$LRAT_CHECK" ]; then
  src="user-supplied DRAT_TRIM=$DRAT_TRIM LRAT_CHECK=$LRAT_CHECK"
else
  if [ ! -f build/drat-trim/drat-trim.c ] || [ "$(git -C build/drat-trim rev-parse HEAD 2>/dev/null)" != $COMMIT ]; then
    rm -rf build/drat-trim
    git clone -q https://github.com/marijnheule/drat-trim.git build/drat-trim || exit 1
    git -C build/drat-trim checkout -q $COMMIT || exit 1
  fi
  $NICE cc -O2 -o build/drat-trim/drat-trim build/drat-trim/drat-trim.c || exit 1
  $NICE cc -O2 -o build/drat-trim/lrat-check build/drat-trim/lrat-check.c || exit 1
  DRAT_TRIM=build/drat-trim/drat-trim; LRAT_CHECK=build/drat-trim/lrat-check
  src="drat-trim/lrat-check built from github.com/marijnheule/drat-trim at commit $COMMIT"
fi
echo "# certify.sh, $(date -u '+%Y-%m-%d %H:%M UTC'); $src" > $out

# drat_ok CNF DRAT [LRAT_OUT]: drat-trim must exit 0 and print the line "s VERIFIED"
drat_ok() {
  if [ -n "$3" ]; then r=$($NICE $DRAT_TRIM "$1" "$2" -t 50000 -L "$3" 2>&1); st=$?
  else r=$($NICE $DRAT_TRIM "$1" "$2" -t 50000 2>&1); st=$?; fi
  echo "$r" | tr -d '\r' | grep -qx 's VERIFIED' && [ $st = 0 ]
}

for G in G34 G39; do
  echo "== $G non-Hamiltonian" >> $out
  python3 -c 'import hashlib, sys; [print(hashlib.sha256(open(f, "rb").read()).hexdigest(), f) for f in sys.argv[1:]]' \
    certificates/$G-ham.cnf certificates/$G-ham.drat.xz >> $out
  if $NICE python3 code/check_hamcut_cnf.py data/$G.g6 certificates/$G-ham.cnf >> $out 2>&1; then :
  else bad "$G-ham.cnf: clause check"; fi
  rm -f build/$G-ham.drat build/$G-ham.lrat
  xz -dkc certificates/$G-ham.drat.xz > build/$G-ham.drat || bad "$G: xz"
  if drat_ok certificates/$G-ham.cnf build/$G-ham.drat build/$G-ham.lrat; then echo "$G-ham.cnf: drat-trim s VERIFIED" >> $out
  else bad "$G-ham.cnf: drat-trim"; fi
  r=$($NICE $LRAT_CHECK certificates/$G-ham.cnf build/$G-ham.lrat 2>&1); st=$?
  if [ $st = 0 ] && echo "$r" | tr -d '\r' | grep -qx 'c VERIFIED'; then echo "$G-ham.cnf: lrat-check c VERIFIED" >> $out
  else bad "$G-ham.cnf: lrat-check"; fi
  rm -f build/$G-ham.drat build/$G-ham.lrat
done

# negative control: G34-ham.cnf plus the clause "edge 1 is used" (not a cut) must be rejected for that reason
n=$(grep -c ' 0$' certificates/G34-ham.cnf)
sed "s/^p cnf 186 $n\$/p cnf 186 $((n + 1))/" certificates/G34-ham.cnf > build/bad.cnf; echo "1 0" >> build/bad.cnf
r=$(python3 code/check_hamcut_cnf.py data/G34.g6 build/bad.cnf 2>&1)
if echo "$r" | grep -q "clause $((n + 1)): positive clause \[1\] is not an edge cut"; then
  echo "negative control: check_hamcut_cnf.py rejects G34-ham.cnf plus the non-cut clause '1 0' (ok)" >> $out
else bad "negative control not rejected as expected: $r"; fi
rm -f build/bad.cnf

echo "== toughness: 24 UNSAT formulas (G34 c = 2..12, G39 c = 2..14)" >> $out
rm -rf build/tough-cnf
$NICE python3 code/check_toughness_sat.py --write-cnfs build/tough-cnf || bad "regenerating toughness formulas"
for G in G34 G39; do
  if [ $G = G34 ]; then last=12; else last=14; fi
  c=2
  while [ $c -le $last ]; do
    f=$(printf '%s-tough-c%02d' $G $c)
    if cmp -s build/tough-cnf/$f.cnf certificates/tough/$f.cnf; then :; else bad "$f.cnf differs from the regenerated formula"; fi
    xz -dkc certificates/tough/$f.drat.xz > build/t.drat || bad "$f: xz"
    if drat_ok certificates/tough/$f.cnf build/t.drat; then echo "$f.cnf: equals regenerated formula; drat-trim s VERIFIED" >> $out
    else bad "$f.cnf: drat-trim"; fi
    c=$((c + 1))
  done
done
extra=$(ls certificates/tough/*.cnf | wc -l | tr -d ' ')
[ "$extra" = 24 ] || bad "expected 24 formulas in certificates/tough, found $extra"
rm -f build/t.drat

if [ $fails = 0 ]; then echo "RESULT: all checks passed (26 DRAT proofs, 2 LRAT proofs, 24 formulas regenerated, negative control)" >> $out
else echo "RESULT: $fails check(s) FAILED" >> $out; fi
cat $out
[ $fails = 0 ]
