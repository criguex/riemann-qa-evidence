#!/bin/bash
# Lanzador de la corrida registrada TC018-m3 (fuera del repo; el comando queda en el recibo).
set -u
export PATH=/opt/homebrew/bin:$HOME/.elan/bin:$PATH
cd ~/Projects/riemann-qa-evidence-tc018m3
C=TC018-m3; PRE=prereg/TC018-m3-caso-N-mayor-que-1.md
ENT="lean-alpoge/Statements.lean lean-alpoge/lean-toolchain lean-alpoge/lakefile.toml lean-alpoge/lake-manifest.json lean-alpoge/QAGuard/Guard.lean lean-alpoge/QAGuard/Alpoge.lean lean-alpoge/TC018/HardyZ.lean lean-alpoge/TC018/Puentes.lean $(ls lean-alpoge/TC018/Mutantes/*.lean | tr "\n" " ") lean-alpoge/TC018/M3N.lean experiments/TC018-m3/correr.sh experiments/TC018-m3/resumen.py experiments/B0/sellar.py"
RES="evidence/$C/TC018-m3.json evidence/$C/video/$C.cast"
mkdir -p evidence/$C/video
A=(); for e in $ENT; do A+=(--entrada "$e"); done
R=(); for r in $RES; do R+=(--resultado "$r"); done
echo "=== $C $(date -u +%FT%TZ)"; memory_pressure | tail -1
python3 tools/evidencia.py --id $C --salida evidence/$C --prereg $PRE "${A[@]}" "${R[@]}" -- \
  asciinema rec -q -f asciicast-v2 --headless --window-size 150x42 --return \
    -t "$C en la Mac mini (corrida registrada)" \
    -c "bash experiments/TC018-m3/correr.sh evidence/$C" evidence/$C/video/$C.cast
echo "=== $C exit $? $(date -u +%FT%TZ)"
echo FIN
