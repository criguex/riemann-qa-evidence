#!/bin/bash
# TC024-c en guerra: H4 otra vez con pagina_c.mjs (raíz sin redondeo) y el análisis con todo.
# Registro: prereg/TC024-c-raiz-sin-redondeo.md
# Uso (desde la raíz del repo):  bash experiments/TC024/correr_c.sh evidence/TC024 evidence/TC024-b evidence/TC024-c
set -u
A=$1; B=$2; OUT=$3
PY=${PY:-$HOME/tc024/venv/bin/python}
NODE=${NODE:-$HOME/tc024/node/bin/node}
AQUI=experiments/TC024
mkdir -p "$OUT"
{ echo "fecha_utc $(date -u +%FT%TZ)"; uname -a; "$NODE" --version; sha256sum site/candados.html "$AQUI"/*; } > "$OUT/entorno.txt" 2>&1
FALLO=0
echo "=== H4 otra vez, con pagina_c.mjs y el oráculo de TC024 ($(date -u +%T) UTC)"
"$NODE" "$AQUI/pagina_c.mjs" site/candados.html "$A/h4_oraculo.json" "$OUT/h4.json" || FALLO=1
echo "=== Análisis: H1, H2 y C-VER de TC024, H3 de TC024-b, H4 de TC024-c ($(date -u +%T) UTC)"
"$PY" -I "$AQUI/analizar_c.py" "$A" "$B" "$OUT" || FALLO=1
echo "=== fin ($(date -u +%T) UTC), fallo=$FALLO"
exit $FALLO
