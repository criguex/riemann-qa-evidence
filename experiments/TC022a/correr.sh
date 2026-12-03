#!/bin/bash
# TC022a: corrida registrada (Mac mini). Registro previo: prereg/TC022a-cache-de-mathlib-contra-fuente.md
# Uso, desde la raíz del repo:  bash experiments/TC022a/correr.sh <carpeta de evidencia> <hilos de lean para B, o "auto">
# Copias (fuera del repo): ~/Projects/tc022a-lean/{A,B}. A = caché oficial (lake exe cache get con una caché vacía);
# B = Mathlib compilado desde la fuente (lake build --no-cache, sin ninguna caché). Las fuentes de las dos salen de los
# checkouts de git de ~/Projects/riemann-qa-evidence-tc018/lean-alpoge/.lake/packages, clonados con `cp -cR` y
# limpiados con `git clean -ffdxq` (se comprueba commit y estado limpio en el paso fuentes_*_antes).
# Cada paso se sella línea por línea con experiments/B0/sellar.py (<paso>.tsv). No para en un paso que falla.
set -u
mkdir -p "$1"; OUT=$(cd "$1" && pwd); HILOS=$2
REPO=$(pwd); E=$REPO/experiments/TC022a
W=$HOME/Projects/tc022a-lean; A=$W/A; B=$W/B; K=$W/K
FUENTE=$HOME/Projects/riemann-qa-evidence-tc018/lean-alpoge/.lake/packages
FRENO_KB=$((10 * 1024 * 1024))   # 10 GB libres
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
# Entorno de cada copia (se pasa con env -i para que no se cuele nada del shell)
BASE_ENV="HOME=$HOME PATH=$PATH LANG=en_US.UTF-8 USER=$USER"
ENV_A="$BASE_ENV XDG_CACHE_HOME=$W/xdg-A"
ENV_B="$BASE_ENV XDG_CACHE_HOME=$W/xdg-B MATHLIB_CACHE_DIR=$W/xdg-B/mathlib LAKE_CACHE_DIR= LAKE_NO_CACHE=1 LAKE_ARTIFACT_CACHE=false"
[ "$HILOS" != "auto" ] && ENV_B="$ENV_B LEAN_NUM_THREADS=$HILOS"
echo "TC022a · caché oficial de Mathlib frente a compilar desde la fuente · $(hostname) · $(date -u +%FT%TZ)"
echo "ENV_A: $ENV_A"; echo "ENV_B: $ENV_B"
paso entorno bash -c "date -u; uname -a; sw_vers; sysctl -n machdep.cpu.brand_string hw.ncpu hw.memsize; sysctl vm.swapusage; df -k $HOME; git rev-parse HEAD; git status --porcelain | head; lean --version; lake --version; echo; echo '~/.cache/mathlib (no se usa; se registra para ver que no cambie):'; ls $HOME/.cache/mathlib | wc -l; ls -t $HOME/.cache/mathlib | head -1"
paso preparar bash "$E/preparar.sh" "$W" "$FUENTE" "$REPO/lean-tc022a"
paso fuentes_A_antes python3 -I "$E/fuentes.py" "$A" --antes --json "$OUT/fuentes_A_antes.json"
paso fuentes_B_antes python3 -I "$E/fuentes.py" "$B" --antes --json "$OUT/fuentes_B_antes.json"
# --- Copia A: caché oficial
date +%s > "$OUT/inicio_cache_A.txt"
paso cache_A bash -c "cd $A && env -i $ENV_A lake exe cache get"
paso build_A bash -c "cd $A && env -i $ENV_A lake build Statements"
paso fechas_A python3 -I "$E/fechas.py" "$A" "$OUT/inicio_cache_A.txt" --json "$OUT/fechas_A.json"
paso control python3 -I "$E/control.py" "$A" "$K" --json "$OUT/control.json"
# --- Copia B: Mathlib desde la fuente, con muestreo de recursos y freno de disco
date +%s > "$OUT/inicio_build_B.txt"
echo "epoch,carga1,swap_usado_mb,mem_libre_pct,disco_libre_kb,oleans_B,procesos_lean,rss_lean_kb" > "$OUT/recursos.csv"
touch "$OUT/.corriendo"
( while [ -e "$OUT/.corriendo" ]; do
    d=$(df -k "$HOME" | tail -1 | awk '{print $4}')
    echo "$(date +%s),$(sysctl -n vm.loadavg | awk '{print $2}'),$(sysctl vm.swapusage | awk '{print $7}' | tr -d M),$(memory_pressure | awk '/free percentage/{print $5}' | tr -d %),$d,$(find $B/.lake -name '*.olean' 2>/dev/null | wc -l | tr -d ' '),$(pgrep -x lean | wc -l | tr -d ' '),$(ps -axo rss,comm | awk '$2 ~ /\/lean$|^lean$/{s+=$1} END{print s+0}')" >> "$OUT/recursos.csv"
    if [ "$d" -lt "$FRENO_KB" ] && [ ! -e "$OUT/freno.txt" ]; then
      echo "$(date -u +%FT%TZ) disco libre $d KB < 10 GB: SIGINT a lake" > "$OUT/freno.txt"; pkill -INT -f "lake build --no-cache Statements"
    fi
    sleep 30
  done ) &
M=$!
paso build_B bash -c "cd $B && env -i $ENV_B lake build --no-cache Statements"
rm -f "$OUT/.corriendo"; wait $M
paso fechas_B python3 -I "$E/fechas.py" "$B" "$OUT/inicio_build_B.txt" --json "$OUT/fechas_B.json"
paso caches bash -c "echo 'xdg-B (tiene que seguir vacía):'; find $W/xdg-B | sed 's|^$W/||'; echo 'xdg-A:'; find $W/xdg-A -maxdepth 2 | sed 's|^$W/||'; du -sk $W/xdg-A; echo 'B/.lake/cache (con LAKE_CACHE_DIR vacía, Lake la pone ahí; tiene que no existir o estar vacía):'; find $B/.lake/cache 2>&1 | head -20; echo 'A/.lake/cache:'; find $A/.lake/cache 2>&1 | head -5; echo '~/.cache/mathlib:'; ls $HOME/.cache/mathlib | wc -l; ls -t $HOME/.cache/mathlib | head -1; test \$(find $W/xdg-B | wc -l) -eq 1 && { [ ! -e $B/.lake/cache ] || [ \$(find $B/.lake/cache -type f | wc -l) -eq 0 ]; }"
paso fuentes_A_despues python3 -I "$E/fuentes.py" "$A" --json "$OUT/fuentes_A_despues.json"
paso fuentes_B_despues python3 -I "$E/fuentes.py" "$B" --json "$OUT/fuentes_B_despues.json"
# --- Comparaciones
paso comparar python3 -I "$E/comparar.py" "$A" "$B" --json "$OUT/comparacion.json" --inventario-a "$OUT/inventario_A.tsv" --inventario-b "$OUT/inventario_B.tsv"
paso axiomas_A bash -c "cd $A && env -i $ENV_A lake env lean Axiomas.lean"
paso axiomas_B bash -c "cd $B && env -i $ENV_B lake env lean Axiomas.lean"
paso huella_A bash -c "cd $A && env -i $ENV_A lake env lean --run Huella.lean $W/huella_A.tsv && LC_ALL=C sort $W/huella_A.tsv > $W/huella_A.sorted && wc -l < $W/huella_A.sorted && shasum -a 256 $W/huella_A.sorted | awk '{print \"huella_sha256 \" \$1}'"
paso huella_B bash -c "cd $B && env -i $ENV_B lake env lean --run Huella.lean $W/huella_B.tsv && LC_ALL=C sort $W/huella_B.tsv > $W/huella_B.sorted && wc -l < $W/huella_B.sorted && shasum -a 256 $W/huella_B.sorted | awk '{print \"huella_sha256 \" \$1}'"
paso huella_diff bash -c "LC_ALL=C comm -3 $W/huella_A.sorted $W/huella_B.sorted > $W/huella_diff.tsv; wc -l < $W/huella_diff.tsv; head -2000 $W/huella_diff.tsv > $OUT/huella_diff.tsv"
paso disco bash -c "df -k $HOME; du -sk $A/.lake/packages/*/.lake $A/.lake/build $B/.lake/packages/*/.lake $B/.lake/build $W/xdg-A 2>/dev/null; du -sk $A $B"
gzip -9f "$OUT/inventario_A.tsv" "$OUT/inventario_B.tsv"
paso resumen python3 -I "$E/resumen.py" "$OUT"
echo; echo "=== fin $(date -u +%T) UTC"
exit "$(awk '$1=="resumen"{print $2}' "$OUT/codigos.txt")"
