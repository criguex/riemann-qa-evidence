#!/bin/bash -l
# TC022a-L: lo que corre la tarea programada de Windows en guerra (WSL, usuario cris), para no depender del ssh.
# Tarea: conhost.exe --headless wsl.exe -u cris -e bash -l /home/cris/tc022al/lanzar_guerra.sh <id> <rama>
# Espera el bundle en ~/tc022al/<id>.bundle; clona en ~/tc022al/repo-<id>, corre con recibo y grabación de la
# terminal (`script -T`, como B0; en guerra no hay asciinema) y deja ~/tc022al/<id>.hecho.
set -u
ID=${1:-TC022a-L}
RAMA=${2:-tc022a-linux}
PREREG=prereg/TC022a-L-linux.md
BASE=$HOME/tc022al
export PATH="$HOME/.elan/bin:/usr/local/bin:/usr/bin:/bin"
cd "$BASE" || exit 2
exec > "$BASE/$ID.lanzador.log" 2>&1
echo "inicio $(date -u +%FT%TZ)"
rm -rf "repo-$ID"
git clone -q -b "$RAMA" "$BASE/$ID.bundle" "repo-$ID" || exit 3
cd "repo-$ID" || exit 4
git log -1 --oneline
X=experiments/TC022a-L
mkdir -p "evidence/$ID/video"
python3 tools/evidencia.py --id "$ID" --salida "evidence/$ID" --prereg "$PREREG" \
  --entrada $X/correr.sh --entrada $X/preparar.py --entrada $X/cierre.py --entrada $X/reelaborar_l.py \
  --entrada $X/comparar_l.py --entrada $X/lanzar_guerra.sh --entrada experiments/B0/sellar.py \
  --entrada lean-tc022a/lakefile.toml --entrada lean-tc022a/lake-manifest.json --entrada lean-tc022a/lean-toolchain \
  --entrada evidence/TC022a-x-b/distintos.json --entrada evidence/TC022a-x-b/controles.json \
  --resultado "evidence/$ID/reelaborar.json" --resultado "evidence/$ID/veredictos.json" --resultado "evidence/$ID/tabla.tsv" \
  --resultado "evidence/$ID/cierre.json" --resultado "evidence/$ID/hashes_copias.sha256" --resultado "evidence/$ID/recursos.csv" \
  --resultado "evidence/$ID/codigos.txt" \
  --resultado "evidence/$ID/video/$ID.typescript" --resultado "evidence/$ID/video/$ID.timing" \
  -- script -q -e -T "evidence/$ID/video/$ID.timing" -c "bash $X/correr.sh evidence/$ID" "evidence/$ID/video/$ID.typescript"
echo "codigo $? fin $(date -u +%FT%TZ)"
git status --porcelain | head
touch "$BASE/$ID.hecho"
