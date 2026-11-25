#!/bin/bash
# TC024 en guerra. Registro previo: prereg/TC024-estres-de-candados.md
# Uso (desde la raíz del repo):  bash experiments/TC024/correr.sh <carpeta de evidencia>
# Variables: PY (python del venv con flint y gmpy2), NODE (node v22).
set -u
OUT=$1
PY=${PY:-$HOME/tc024/venv/bin/python}
NODE=${NODE:-$HOME/tc024/node/bin/node}
AQUI=experiments/TC024
mkdir -p "$OUT"

{ echo "fecha_utc $(date -u +%FT%TZ)"; uname -a; nproc; lscpu | grep -E 'Model name|^CPU\(s\)|Thread|Core|Socket'; free -m
  "$PY" -c "import sys, flint, gmpy2; print('python', sys.version.split()[0]); print('python-flint', flint.__version__, 'FLINT', flint.__FLINT_VERSION__, 'hilos', flint.ctx.threads); print('gmpy2', gmpy2.version(), gmpy2.mp_version())"
  "$NODE" --version; sha256sum site/candados.html "$AQUI"/*; } > "$OUT/entorno.txt" 2>&1

# Recursos cada 15 s: epoch, RAM usada de WSL (kB), carga a 1 min, RSS sumado de los procesos de TC024 (kB)
echo "epoch,ram_usada_kb,carga1,rss_tc024_kb" > "$OUT/recursos.csv"
touch "$OUT/.corriendo"
( while [ -e "$OUT/.corriendo" ]; do
    m=$(awk '/MemTotal/{t=$2}/MemAvailable/{a=$2}END{print t-a}' /proc/meminfo)
    r=$(ps -eo rss=,args= | grep -E 'tc024.py|pagina.mjs|oraculo_h4' | grep -v grep | awk '{s+=$1}END{print s+0}')
    echo "$(date +%s),$m,$(cut -d' ' -f1 /proc/loadavg),$r" >> "$OUT/recursos.csv"
    sleep 15
  done ) &
MUESTREO=$!

echo "=== H1 y C-VER ($(date -u +%T) UTC)"
"$PY" -u "$AQUI/tc024.py" h1 "$OUT"
"$PY" -u "$AQUI/tc024.py" cver "$OUT"

echo "=== H2 (tres métodos) y H3 en paralelo ($(date -u +%T) UTC)"
"$PY" -u "$AQUI/tc024.py" h2 tentativa "$OUT" & A=$!
"$PY" -u "$AQUI/tc024.py" h2 rho "$OUT" & B=$!
"$PY" -u "$AQUI/tc024.py" h2 flint "$OUT" & C=$!
"$PY" -u "$AQUI/tc024.py" h3 "$OUT" & D=$!
FALLO=0
for p in $A $B $C $D; do wait "$p" || FALLO=1; done

echo "=== H4: la página en Node ($(date -u +%T) UTC)"
"$PY" "$AQUI/oraculo_h4.py" "$OUT/h4_oraculo.json" || FALLO=1
"$NODE" "$AQUI/pagina.mjs" site/candados.html "$OUT/h4_oraculo.json" "$OUT/h4.json" || FALLO=1

echo "=== Análisis ($(date -u +%T) UTC)"
"$PY" -I "$AQUI/analizar.py" "$OUT" || FALLO=1

rm -f "$OUT/.corriendo"; wait $MUESTREO
echo "=== fin ($(date -u +%T) UTC), fallo=$FALLO"
exit $FALLO
