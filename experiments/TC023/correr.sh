#!/bin/bash
# TC023: corrida registrada (Mac mini). Registro previo: prereg/TC023-alpoge-es-la-zeta.md
# Uso, desde la raíz del repo:  bash experiments/TC023/correr.sh <carpeta de evidencia> <python con python-flint>
# Cada paso se sella con experiments/B0/sellar.py. El veredicto lo da resumen.py al final.
set -u
OUT=$1; PYF=$2
export PATH="$HOME/.elan/bin:$PATH"
mkdir -p "$OUT"
: > "$OUT/codigos.txt"
paso() {
  local n=$1; shift
  echo; echo "=== $n: $* ($(date -u +%T) UTC)"
  python3 -u experiments/B0/sellar.py "$OUT/$n.tsv" -- "$@"
  local c=$?
  echo "=== $n: código de salida $c"
  echo "$n $c" >> "$OUT/codigos.txt"
}
echo "TC023 · ¿Es la zeta de verdad? · $(hostname) · $(date -u +%FT%TZ)"
paso entorno bash -c 'date -u; uname -a; sw_vers; sysctl -n machdep.cpu.brand_string hw.ncpu hw.memsize; df -h .; git rev-parse HEAD; git status --porcelain | head; cd lean-alpoge && lean --version && lake --version'
paso limpiar rm -rfv lean-alpoge/.lake/build
paso build bash -c 'cd lean-alpoge && lake build QAGuard TC023'
paso lean bash -c 'cd lean-alpoge && lake env lean TC023/Zeta.lean'
paso numeros "$PYF" -I experiments/TC023/numeros.py --tabla evidence/A/zeros1.gz --sha evidence/A/zeros1.gz.sha256 --json "$OUT/numeros.json"
paso resumen python3 -I experiments/TC023/resumen.py "$OUT"
echo; echo "=== fin $(date -u +%T) UTC"
exit "$(awk '$1=="resumen"{print $2}' "$OUT/codigos.txt")"
