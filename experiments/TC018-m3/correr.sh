#!/bin/bash
# TC018-m3: M3d en Lean (valor basura LFunction 1 1 para todo N), corrida registrada en la Mac mini.
# Registro previo: prereg/TC018-m3-caso-N-mayor-que-1.md
# Uso, desde la raíz del repo:  bash experiments/TC018-m3/correr.sh <carpeta de evidencia>
# Cada paso se sella línea por línea con experiments/B0/sellar.py (<paso>.tsv). No para en un paso que
# falla: el veredicto lo da resumen.py al final, con los códigos de salida de codigos.txt.
# Otro agente usa la Mac mini: Lean con 4 hilos como máximo.
set -u
OUT=$1
export PATH="$HOME/.elan/bin:$PATH"
export LEAN_NUM_THREADS=4
mkdir -p "$OUT"
: > "$OUT/codigos.txt"
paso() {  # paso <nombre> <comando...>
  local n=$1; shift
  echo; echo "=== $n: $* ($(date -u +%T) UTC)"
  python3 -u experiments/B0/sellar.py "$OUT/$n.tsv" -- "$@"
  local c=$?
  echo "=== $n: código de salida $c"
  echo "$n $c" >> "$OUT/codigos.txt"
}
echo "TC018-m3 · M3d en Lean: LFunction (1 : DirichletCharacter ℂ N) 1 ≠ 0 · $(hostname) · $(date -u +%FT%TZ)"
paso entorno bash -c 'date -u; uname -a; sysctl -n machdep.cpu.brand_string hw.ncpu hw.memsize; memory_pressure | tail -1; df -h . | tail -1; git rev-parse HEAD; git status --porcelain | head; echo LEAN_NUM_THREADS=$LEAN_NUM_THREADS; cd lean-alpoge && lean --version && lake --version && grep -A1 "\"name\": \"mathlib\"" -m1 lake-manifest.json; grep "\"rev\"" lake-manifest.json | head -1'
paso limpiar rm -rfv lean-alpoge/.lake/build
paso build bash -c 'cd lean-alpoge && lake build Statements QAGuard TC018'
paso m3n bash -c 'cd lean-alpoge && lake env lean TC018/M3N.lean'
paso resumen python3 -I experiments/TC018-m3/resumen.py "$OUT" lean-alpoge/TC018/M3N.lean
echo; echo "=== fin $(date -u +%T) UTC"
exit "$(awk '$1=="resumen"{print $2}' "$OUT/codigos.txt")"
