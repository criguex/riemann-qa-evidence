#!/bin/bash
# Lanzador de la repetición TC018-b (fuera del repo; el comando queda en el recibo).
set -u
export PATH=/opt/homebrew/bin:$HOME/.elan/bin:$PATH
cd ~/Projects/riemann-qa-evidence-tc018
PYF=$HOME/Projects/tc018-venv/bin/python
C=TC018-b; PRE=prereg/TC018-alpoge-mutantes-del-enunciado.md
ENT="lean-alpoge/Statements.lean lean-alpoge/lean-toolchain lean-alpoge/lakefile.toml lean-alpoge/lake-manifest.json lean-alpoge/QAGuard/Guard.lean lean-alpoge/QAGuard/Alpoge.lean lean-alpoge/TC018/HardyZ.lean lean-alpoge/TC018/Puentes.lean $(ls lean-alpoge/TC018/Mutantes/*.lean lean-alpoge/senuelos/*.lean | tr "\n" " ") experiments/TC018/correr_b.sh experiments/TC018/mutar.py experiments/TC018/verificar_entradas.py experiments/TC018/premisa_flint.py experiments/TC018/resumen_b.py experiments/B0/sellar.py"
RES="evidence/$C/TC018.json evidence/$C/entradas.json evidence/$C/premisa_flint.json evidence/$C/video/$C.cast"
mkdir -p evidence/$C/video
A=(); for e in $ENT; do A+=(--entrada "$e"); done
R=(); for r in $RES; do R+=(--resultado "$r"); done
echo "=== $C $(date -u +%FT%TZ)"
python3 tools/evidencia.py --id $C --salida evidence/$C --prereg $PRE "${A[@]}" "${R[@]}" -- \
  asciinema rec -q -f asciicast-v2 --headless --window-size 150x42 --return \
    -t "$C en la Mac mini (repetición registrada)" \
    -c "bash experiments/TC018/correr_b.sh evidence/$C $PYF" evidence/$C/video/$C.cast
echo "=== $C exit $? $(date -u +%FT%TZ)"
df -k . | tail -1 > ~/Projects/tc018-disco-despues-b.txt
echo FIN
