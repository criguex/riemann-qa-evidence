#!/bin/bash
# TC025 en guerra. Registro previo: prereg/TC025-guardian-de-candados.md
# Uso (desde la raíz del repo):  bash experiments/TC025/correr.sh <carpeta de evidencia> [opciones de tc025.py]
# Variable: PY (python del venv con flint y gmpy2; el de TC024).
set -u
OUT=$1; shift
PY=${PY:-$HOME/tc024/venv/bin/python}
AQUI=experiments/TC025
mkdir -p "$OUT"

{ echo "fecha_utc $(date -u +%FT%TZ)"; uname -a; nproc; lscpu | grep -E 'Model name|^CPU\(s\)'; free -m
  "$PY" -c "import sys, flint, gmpy2; print('python', sys.version.split()[0]); print('python-flint', flint.__version__, 'FLINT', flint.__FLINT_VERSION__, 'hilos', flint.ctx.threads); print('gmpy2', gmpy2.version(), gmpy2.mp_version())"
  sha256sum "$AQUI"/* experiments/TC024/tc024.py evidence/TC024-b/h3.json; } > "$OUT/entorno.txt" 2>&1

# Recursos cada 15 s: epoch, RAM usada de WSL (kB), carga a 1 min, RSS sumado de los procesos de TC025 (kB)
echo "epoch,ram_usada_kb,carga1,rss_tc025_kb" > "$OUT/recursos.csv"
touch "$OUT/.corriendo"
( while [ -e "$OUT/.corriendo" ]; do
    m=$(awk '/MemTotal/{t=$2}/MemAvailable/{a=$2}END{print t-a}' /proc/meminfo)
    r=$(ps -eo rss=,args= | grep -E 'tc025.py' | grep -v grep | awk '{s+=$1}END{print s+0}')
    echo "$(date +%s),$m,$(cut -d' ' -f1 /proc/loadavg),$r" >> "$OUT/recursos.csv"
    sleep 15
  done ) &
MUESTREO=$!

FALLO=0
echo "=== TC025 ($(date -u +%T) UTC)"
"$PY" -u "$AQUI/tc025.py" "$OUT" "$@" || FALLO=1
rm -f "$OUT/.corriendo"; wait $MUESTREO
echo "=== fin ($(date -u +%T) UTC), fallo=$FALLO"
exit $FALLO
