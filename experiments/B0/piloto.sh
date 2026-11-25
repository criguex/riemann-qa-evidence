#!/bin/bash
# B0: piloto del build de la prueba de Alpöge en war. Registro previo: prereg/B0-piloto-build-alpoge-war.md
# Uso:  bash experiments/B0/piloto.sh <árbol con lean/> <copia de trabajo> <carpeta de evidencia> [segundos del build, 1800]
set -u
ARBOL=$1; TRABAJO=$2; OUT=$(realpath -m "$3"); DUR=${4:-1800}
AQUI=$(cd "$(dirname "$0")" && pwd)
export PATH="$HOME/.elan/bin:$PATH"
mkdir -p "$OUT"
rm -rf "$TRABAJO" && mkdir -p "$TRABAJO" && cp -a "$ARBOL/lean" "$TRABAJO/lean" || exit 2
cd "$TRABAJO/lean" || exit 2

{ echo "fecha_utc $(date -u +%FT%TZ)"; uname -a; nproc; head -3 /proc/meminfo; df -h /
  sha256sum lean-toolchain lakefile.toml lake-manifest.json
  lean --version; lake --version; } > "$OUT/entorno.txt" 2>&1
awk '/^oom_kill /{print $2}' /proc/vmstat > "$OUT/oom.txt"

# Recursos cada 15 s: epoch, RAM usada (kB), swap usada (kB), carga 1 min, disco usado en / (bytes), .olean del proyecto, RSS de lean (kB)
echo "epoch,ram_kb,swap_kb,carga1,disco_b,oleans,rss_lean_kb" > "$OUT/recursos.csv"
touch "$OUT/.corriendo"
( while [ -e "$OUT/.corriendo" ]; do
    m=$(awk '/MemTotal/{t=$2}/MemAvailable/{a=$2}/SwapTotal/{st=$2}/SwapFree/{sf=$2}END{print t-a","st-sf}' /proc/meminfo)
    o=$(find .lake/build -name '*.olean' 2>/dev/null | wc -l)
    r=$(ps -C lean -o rss= 2>/dev/null | awk '{s+=$1}END{print s+0}')
    echo "$(date +%s),$m,$(cut -d' ' -f1 /proc/loadavg),$(df -B1 --output=used / | tail -1 | tr -d ' '),$o,$r" >> "$OUT/recursos.csv"
    sleep 15
  done ) &
MUESTREO=$!

paso() {  # paso <nombre> <comando...>: graba la terminal con script y sella cada línea
  local n=$1; shift
  echo "=== $n: $* ($(date -u +%T) UTC)"
  script -q -e -T "$OUT/$n.timing" -c "python3 -u $AQUI/sellar.py $OUT/$n.tsv -- $*" "$OUT/$n.typescript" > /dev/null
  local c=$?
  echo "=== $n: código de salida $c"
  return $c
}

paso cache lake exe cache get
paso statements lake build Statements
paso build timeout -s INT "$DUR" lake build

rm -f "$OUT/.corriendo"; wait $MUESTREO
awk '/^oom_kill /{print $2}' /proc/vmstat >> "$OUT/oom.txt"
du -sb .lake/packages .lake/build 2>/dev/null > "$OUT/lake_du.txt"
python3 -I "$AQUI/resumen.py" "$OUT"
for f in cache statements build; do gzip -9f "$OUT/$f.tsv" "$OUT/$f.typescript" "$OUT/$f.timing" 2>/dev/null; done
exit 0
