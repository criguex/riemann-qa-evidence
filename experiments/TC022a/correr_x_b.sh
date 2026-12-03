#!/bin/bash
# TC022a-x-b: repetición de TC022a-x, igual salvo el paso entorno (lean --version se corre dentro de lean-tc022a, donde elan encuentra el toolchain).
# TC022a-x (exploratoria): ¿las diferencias de TC022a son de la caché o del build? Registro: prereg/TC022a-x-reelaborar-modulos.md
# Uso, desde la raíz del repo:  bash experiments/TC022a/correr_x_b.sh <carpeta de evidencia>
set -u
mkdir -p "$1"; OUT=$(cd "$1" && pwd)
E=$(pwd)/experiments/TC022a; W=$HOME/Projects/tc022a-lean
export PATH="$HOME/.elan/bin:$PATH"
: > "$OUT/codigos.txt"
paso() { local n=$1; shift; echo; echo "=== $n: $* ($(date -u +%T) UTC)"; python3 -u experiments/B0/sellar.py "$OUT/$n.tsv" -- "$@"; local c=$?; echo "=== $n: código de salida $c"; echo "$n $c" >> "$OUT/codigos.txt"; }
echo "TC022a-x · volver a elaborar módulos · $(hostname) · $(date -u +%FT%TZ)"
DIST="Mathlib/Algebra/Homology/BifunctorHomotopy Mathlib/Algebra/MvPolynomial/Rename Mathlib/Analysis/Calculus/ContDiff/FaaDiBruno Mathlib/Analysis/Calculus/IteratedDeriv/FaaDiBruno Mathlib/Analysis/Normed/Module/Alternating/Basic Mathlib/CategoryTheory/GuitartExact/VerticalComposition Mathlib/Computability/PartrecCode Mathlib/Data/WSeq/Basic Mathlib/Data/WSeq/Relation Mathlib/RingTheory/MvPolynomial/MonomialOrder Mathlib/Tactic/NormNum/Ineq"
CTRL="Mathlib/NumberTheory/LSeries/RiemannZeta Mathlib/Data/Nat/Prime/Infinite Mathlib/Analysis/Real/Pi/Bounds Mathlib/Algebra/Homology/Bifunctor"
MD=(); for m in $DIST; do MD+=(--modulo "$m"); done
MC=(); for m in $CTRL; do MC+=(--modulo "$m"); done
paso entorno bash -c "date -u; uname -a; sysctl -n hw.ncpu; df -k $HOME; git rev-parse HEAD; cd lean-tc022a && lean --version"
paso distintos python3 -I "$E/reelaborar.py" "$W/A" "$W/B" "$W/x-tmp" --json "$OUT/distintos.json" --reps 3 "${MD[@]}"
paso controles python3 -I "$E/reelaborar.py" "$W/A" "$W/B" "$W/x-tmp" --json "$OUT/controles.json" --reps 3 "${MC[@]}"
rm -rf "$W/x-tmp"
echo; echo "=== fin $(date -u +%T) UTC"
exit $(( $(awk '{s+=$2} END{print s+0}' "$OUT/codigos.txt") > 0 ))
