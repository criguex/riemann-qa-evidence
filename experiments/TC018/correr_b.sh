#!/bin/bash
# TC018-b: repetición de la corrida registrada (Mac mini). Igual a correr.sh salvo que usa resumen_b.py
# (la corrida TC018 se cayó en resumen.py por un error del script; ver experiments/TC018/RESULTADOS.md).
# Registro previo: prereg/TC018-alpoge-mutantes-del-enunciado.md
# Uso, desde la raíz del repo:  bash experiments/TC018/correr_b.sh <carpeta de evidencia> <python con python-flint>
# Cada paso se sella línea por línea con experiments/B0/sellar.py (<paso>.tsv). No para en un paso que
# falla: el veredicto lo da resumen.py al final, con los códigos de salida de codigos.txt.
set -u
OUT=$1; PYF=$2
export PATH="$HOME/.elan/bin:$PATH"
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
echo "TC018-b · Mutantes del enunciado de la prueba de Alpöge · $(hostname) · $(date -u +%FT%TZ)"
paso entorno bash -c 'date -u; uname -a; sw_vers; sysctl -n machdep.cpu.brand_string hw.ncpu hw.memsize; df -h .; git rev-parse HEAD; git status --porcelain | head; cd lean-alpoge && lean --version && lake --version'
paso entradas python3 -I experiments/TC018/verificar_entradas.py --json "$OUT/entradas.json"
paso mutantes python3 -I experiments/TC018/mutar.py --comprobar --diffs "$OUT/diffs"
paso limpiar rm -rfv lean-alpoge/.lake/build
paso build bash -c 'cd lean-alpoge && lake build Statements QAGuard Senuelo TC018'
paso puentes bash -c 'cd lean-alpoge && lake env lean TC018/Puentes.lean'
for f in C2a_nombre C2b_otro_namespace C2c_modulo_ajeno C2d_guarda_original C2e_control_pasa; do
  paso "senuelo_$f" bash -c "cd lean-alpoge && lake env lean senuelos/$f.lean"
done
paso premisa "$PYF" -I experiments/TC018/premisa_flint.py --json "$OUT/premisa_flint.json"
paso resumen python3 -I experiments/TC018/resumen_b.py "$OUT"
echo; echo "=== fin $(date -u +%T) UTC"
exit "$(awk '$1=="resumen"{print $2}' "$OUT/codigos.txt")"
