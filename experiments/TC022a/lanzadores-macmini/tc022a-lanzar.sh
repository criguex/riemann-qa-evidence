#!/bin/bash
# Lanzador de la corrida registrada de TC022a (fuera del repo; el comando queda en el recibo).
# Uso: bash ~/Projects/tc022a-lanzar.sh <id> <hilos o auto>
set -u
export PATH=/opt/homebrew/bin:$HOME/.elan/bin:$PATH
cd ~/Projects/riemann-qa-evidence-tc022a
C=${1:-TC022a}; HILOS=${2:-auto}; PRE=prereg/TC022a-cache-de-mathlib-contra-fuente.md
ENT="lean-tc022a/lakefile.toml lean-tc022a/lake-manifest.json lean-tc022a/lean-toolchain lean-tc022a/Statements.lean lean-tc022a/Axiomas.lean lean-tc022a/Huella.lean experiments/TC022a/correr.sh experiments/TC022a/preparar.sh experiments/TC022a/fuentes.py experiments/TC022a/fechas.py experiments/TC022a/comparar.py experiments/TC022a/control.py experiments/TC022a/resumen.py experiments/B0/sellar.py"
RES="evidence/$C/TC022a.json evidence/$C/comparacion.json evidence/$C/control.json evidence/$C/fechas_A.json evidence/$C/fechas_B.json evidence/$C/fuentes_A_antes.json evidence/$C/fuentes_B_antes.json evidence/$C/fuentes_A_despues.json evidence/$C/fuentes_B_despues.json evidence/$C/recursos.csv evidence/$C/inventario_A.tsv.gz evidence/$C/inventario_B.tsv.gz evidence/$C/huella_diff.tsv evidence/$C/video/$C.cast"
mkdir -p evidence/$C/video
A=(); for e in $ENT; do A+=(--entrada "$e"); done
R=(); for r in $RES; do R+=(--resultado "$r"); done
echo "=== $C $(date -u +%FT%TZ) hilos=$HILOS"
df -k ~ | tail -1
python3 tools/evidencia.py --id $C --salida evidence/$C --prereg $PRE "${A[@]}" "${R[@]}" -- \
  asciinema rec -q -f asciicast-v2 --headless --window-size 150x42 --return \
    -t "$C en la Mac mini (corrida registrada)" \
    -c "bash experiments/TC022a/correr.sh evidence/$C $HILOS" evidence/$C/video/$C.cast
echo "=== $C exit $? $(date -u +%FT%TZ)"
df -k ~ | tail -1
echo FIN
