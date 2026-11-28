#!/bin/bash
# B1-b: retoma B1 con 48 GB y LEAN_NUM_THREADS (copia de build.sh). Registro previo: prereg/B1-b-build-completo-con-48gb.md
# Uso:  bash experiments/B1/build.sh <directorio lean/> <carpeta de evidencia> [freno en GB libres de C:, 30]
set -u
L=$1; OUT=$(realpath -m "$2"); FRENO_GB=${3:-30}
AQUI=$(cd "$(dirname "$0")" && pwd)
export PATH="$HOME/.elan/bin:$PATH"
export LEAN_NUM_THREADS=${HILOS:-6}
mkdir -p "$OUT"; cd "$L" || exit 2
contar() { find .lake/build -type f \( -name '*.olean' -o -name '*.setup.json' \) -printf '%f\n' 2>/dev/null | awk '/\.olean$/{o++} /\.setup\.json$/{s++} END{print o+0","s+0}'; }
{ echo "fecha_utc $(date -u +%FT%TZ)"; uname -a; nproc; head -3 /proc/meminfo; df -h / /mnt/c
  sha256sum lean-toolchain lakefile.toml lake-manifest.json; lean --version; lake --version
  echo "oleans,setup_json al empezar: $(contar)"; } > "$OUT/entorno.txt" 2>&1
awk '/^oom_kill /{print $2}' /proc/vmstat > "$OUT/oom.txt"
touch "$OUT/.corriendo"
echo "epoch,ram_kb,swap_kb,carga1,wsl_usado_b,c_libre_b,oleans,setup_json,disponible_kb,procs_lean" > "$OUT/recursos.csv"
echo "epoch,borrados,bytes,sin_olean" > "$OUT/barrendero.csv"
( while [ -e "$OUT/.corriendo" ]; do
    m=$(awk '/MemTotal/{t=$2}/MemAvailable/{a=$2}/SwapTotal/{st=$2}/SwapFree/{sf=$2}END{print t-a","st-sf}' /proc/meminfo)
    c=$(df -B1 --output=avail /mnt/c | tail -1 | tr -d ' ')
    disp=$(awk '/MemAvailable/{print $2}' /proc/meminfo); pl=$(pgrep -c -x lean || true)
    echo "$(date +%s),$m,$(cut -d' ' -f1 /proc/loadavg),$(df -B1 --output=used / | tail -1 | tr -d ' '),$c,$(contar),$disp,$pl" >> "$OUT/recursos.csv"
    if [ "$disp" -lt 2097152 ]; then echo "$(date -u +%FT%TZ) memoria disponible $disp kB < 2 GB, procesos lean $pl" >> "$OUT/memoria.txt"; fi
    if [ "$c" -lt $((FRENO_GB * 1024 * 1024 * 1024)) ] && [ ! -e "$OUT/freno.txt" ]; then
      echo "$(date -u +%FT%TZ) C: libre $c bytes < $FRENO_GB GB: SIGINT a lake" > "$OUT/freno.txt"; pkill -INT -x lake
    fi
    sleep 60
  done ) &
M1=$!
( while [ -e "$OUT/.corriendo" ]; do python3 -I "$AQUI/barrendero.py" "$L" "$OUT/barrendero.csv" 120; sleep 300; done ) &
M2=$!
echo "=== build: lake build ($(date -u +%T) UTC)"
script -q -e -T "$OUT/build.timing" -c "python3 -u $AQUI/../B0/sellar.py $OUT/build.tsv -- lake build" "$OUT/build.typescript" > /dev/null
C=$?
echo "=== build: código de salida $C"
rm -f "$OUT/.corriendo"; wait $M1 $M2
python3 -I "$AQUI/barrendero.py" "$L" "$OUT/barrendero.csv" 0
awk '/^oom_kill /{print $2}' /proc/vmstat >> "$OUT/oom.txt"
find .lake/build/lib/lean -name '*.olean' | wc -l > "$OUT/oleans_final.txt"
find src -name '*.lean' | wc -l >> "$OUT/oleans_final.txt"
du -sb .lake/build .lake/packages > "$OUT/lake_du.txt" 2>/dev/null
python3 -I "$AQUI/resumen.py" "$OUT"
gzip -9f "$OUT/build.tsv" "$OUT/build.typescript" "$OUT/build.timing"
exit $C
