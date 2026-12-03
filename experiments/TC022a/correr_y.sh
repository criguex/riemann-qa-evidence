#!/bin/bash
# TC022a-y (exploratoria): ¿el número de hilos de lean cambia los .olean.private? Registro: prereg/TC022a-y-hilos.md
# Uso, desde la raíz del repo:  bash experiments/TC022a/correr_y.sh <carpeta de evidencia>
set -u
mkdir -p "$1"; OUT=$(cd "$1" && pwd)
E=$(pwd)/experiments/TC022a; W=$HOME/Projects/tc022a-lean
export PATH="$HOME/.elan/bin:$PATH"
: > "$OUT/codigos.txt"
paso() { local n=$1; shift; echo; echo "=== $n: $* ($(date -u +%T) UTC)"; python3 -u experiments/B0/sellar.py "$OUT/$n.tsv" -- "$@"; local c=$?; echo "=== $n: código de salida $c"; echo "$n $c" >> "$OUT/codigos.txt"; }
echo "TC022a-y · hilos de lean · $(hostname) · $(date -u +%FT%TZ)"
DIST="Mathlib/Algebra/Homology/BifunctorHomotopy Mathlib/Algebra/MvPolynomial/Rename Mathlib/Analysis/Calculus/ContDiff/FaaDiBruno Mathlib/Analysis/Calculus/IteratedDeriv/FaaDiBruno Mathlib/Analysis/Normed/Module/Alternating/Basic Mathlib/CategoryTheory/GuitartExact/VerticalComposition Mathlib/Computability/PartrecCode Mathlib/Data/WSeq/Basic Mathlib/Data/WSeq/Relation Mathlib/RingTheory/MvPolynomial/MonomialOrder Mathlib/Tactic/NormNum/Ineq"
MD=(); for m in $DIST; do MD+=(--modulo "$m"); done
paso entorno bash -c "date -u; uname -a; sysctl -n hw.ncpu; df -k $HOME; git rev-parse HEAD; cd lean-tc022a && lean --version"
for h in 1 2 4 16 64; do
  paso "hilos_$h" python3 -I "$E/reelaborar_hilos.py" "$W/A" "$W/B" "$W/y-tmp" --json "$OUT/hilos_$h.json" --reps 1 --hilos $h "${MD[@]}"
done
rm -rf "$W/y-tmp"
echo; echo "=== fin $(date -u +%T) UTC"
exit $(( $(awk '{s+=$2} END{print s+0}' "$OUT/codigos.txt") > 0 ))
