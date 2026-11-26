#!/bin/bash -l
# Lo que corre la tarea programada de Windows en guerra (WSL, usuario cris), para no depender del ssh desde la Mac.
# Tarea: conhost.exe --headless wsl.exe -u cris -e bash -l /home/cris/tc025/lanzar_guerra.sh <id> <rama> [<registro previo>]
# Espera el bundle en ~/tc025/<id>.bundle; clona en ~/tc025/repo-<id>, corre con recibo y deja ~/tc025/<id>.hecho.
set -u
ID=${1:-TC025}
RAMA=${2:-tc025-guardian}
PREREG=${3:-prereg/TC025-guardian-de-candados.md}
BASE=$HOME/tc025
cd "$BASE" || exit 2
exec > "$BASE/$ID.lanzador.log" 2>&1
echo "inicio $(date -u +%FT%TZ)"
rm -rf "repo-$ID"
git clone -q -b "$RAMA" "$BASE/$ID.bundle" "repo-$ID" || exit 3
cd "repo-$ID" || exit 4
git log -1 --oneline
python3 tools/evidencia.py --id "$ID" --salida "evidence/$ID" --prereg "$PREREG" \
  --entrada experiments/TC025/tc025.py --entrada experiments/TC025/correr.sh --entrada experiments/TC025/lanzar_guerra.sh \
  --entrada experiments/TC024/tc024.py --entrada experiments/B0/sellar.py --entrada evidence/TC024-b/h3.json \
  --resultado "evidence/$ID/entorno.txt" --resultado "evidence/$ID/recursos.csv" --resultado "evidence/$ID/$ID.log.tsv" \
  --resultado "evidence/$ID/g3.json" --resultado "evidence/$ID/buenas.tsv" --resultado "evidence/$ID/costos.json" \
  --resultado "evidence/$ID/veredictos.json" \
  -- python3 -u experiments/B0/sellar.py "evidence/$ID/$ID.log.tsv" -- bash experiments/TC025/correr.sh "evidence/$ID"
echo "codigo $? fin $(date -u +%FT%TZ)"
git status --porcelain
touch "$BASE/$ID.hecho"
