#!/bin/bash
# TC024-b en guerra: H3 otra vez con h3_b.py, H4 otra vez con pagina_b.mjs y el análisis con todo. Registro: prereg/TC024-b-repeticion-h3-y-h4.md
# Uso (desde la raíz del repo):  bash experiments/TC024/correr_b.sh evidence/TC024 evidence/TC024-b
set -u
A=$1; OUT=$2
PY=${PY:-$HOME/tc024/venv/bin/python}
NODE=${NODE:-$HOME/tc024/node/bin/node}
AQUI=experiments/TC024
mkdir -p "$OUT"
{ echo "fecha_utc $(date -u +%FT%TZ)"; uname -a; free -m; sha256sum "$AQUI"/*; } > "$OUT/entorno.txt" 2>&1
echo "epoch,ram_usada_kb,carga1,rss_tc024_kb" > "$OUT/recursos.csv"
touch "$OUT/.corriendo"
( while [ -e "$OUT/.corriendo" ]; do
    m=$(awk '/MemTotal/{t=$2}/MemAvailable/{a=$2}END{print t-a}' /proc/meminfo)
    r=$(ps -eo rss=,args= | grep -E 'h3_b.py|tc024.py|pagina_b.mjs' | grep -v grep | awk '{s+=$1}END{print s+0}')
    echo "$(date +%s),$m,$(cut -d' ' -f1 /proc/loadavg),$r" >> "$OUT/recursos.csv"
    sleep 15
  done ) &
MUESTREO=$!
FALLO=0
echo "=== H3 otra vez ($(date -u +%T) UTC)"
"$PY" -u "$AQUI/h3_b.py" "$OUT" || FALLO=1
echo "=== H4 otra vez, con pagina_b.mjs y el oráculo de TC024 ($(date -u +%T) UTC)"
"$NODE" "$AQUI/pagina_b.mjs" site/candados.html "$A/h4_oraculo.json" "$OUT/h4.json" || FALLO=1
echo "=== Análisis con H1, H2 y C-VER de TC024 ($(date -u +%T) UTC)"
"$PY" -I "$AQUI/analizar_b.py" "$A" "$OUT" || FALLO=1
rm -f "$OUT/.corriendo"; wait $MUESTREO
echo "=== fin ($(date -u +%T) UTC), fallo=$FALLO"
exit $FALLO
