#!/bin/bash
# Lanzador de TC022a-x (exploratoria; fuera del repo, el comando queda en el recibo).
set -u
export PATH=/opt/homebrew/bin:$HOME/.elan/bin:$PATH
cd ~/Projects/riemann-qa-evidence-tc022a
C=TC022a-x-b; PRE=prereg/TC022a-x-reelaborar-modulos.md
mkdir -p evidence/$C/video
echo "=== $C $(date -u +%FT%TZ)"
python3 tools/evidencia.py --id $C --salida evidence/$C --prereg $PRE \
  --entrada experiments/TC022a/correr_x_b.sh --entrada experiments/TC022a/reelaborar.py --entrada experiments/B0/sellar.py \
  --resultado evidence/$C/distintos.json --resultado evidence/$C/controles.json --resultado evidence/$C/video/$C.cast -- \
  asciinema rec -q -f asciicast-v2 --headless --window-size 150x42 --return \
    -t "$C en la Mac mini (exploratoria, repetición)" \
    -c "bash experiments/TC022a/correr_x_b.sh evidence/$C" evidence/$C/video/$C.cast
echo "=== $C exit $? $(date -u +%FT%TZ)"
echo FIN
