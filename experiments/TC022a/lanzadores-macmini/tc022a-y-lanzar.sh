#!/bin/bash
# Lanzador de TC022a-x (exploratoria; fuera del repo, el comando queda en el recibo).
set -u
export PATH=/opt/homebrew/bin:$HOME/.elan/bin:$PATH
cd ~/Projects/riemann-qa-evidence-tc022a
C=TC022a-y; PRE=prereg/TC022a-y-hilos.md
mkdir -p evidence/$C/video
echo "=== $C $(date -u +%FT%TZ)"
python3 tools/evidencia.py --id $C --salida evidence/$C --prereg $PRE \
  --entrada experiments/TC022a/correr_y.sh --entrada experiments/TC022a/reelaborar_hilos.py --entrada experiments/B0/sellar.py \
  --resultado evidence/$C/hilos_1.json --resultado evidence/$C/hilos_2.json --resultado evidence/$C/hilos_4.json --resultado evidence/$C/hilos_16.json --resultado evidence/$C/hilos_64.json --resultado evidence/$C/video/$C.cast -- \
  asciinema rec -q -f asciicast-v2 --headless --window-size 150x42 --return \
    -t "$C en la Mac mini (exploratoria de hilos)" \
    -c "bash experiments/TC022a/correr_y.sh evidence/$C" evidence/$C/video/$C.cast
echo "=== $C exit $? $(date -u +%FT%TZ)"
echo FIN
