#!/bin/bash
# Lanzador de las corridas registradas de TC018 y TC023 (fuera del repo; el comando queda en cada recibo).
set -u
export PATH=/opt/homebrew/bin:$HOME/.elan/bin:$PATH
cd ~/Projects/riemann-qa-evidence-tc018
PYF=$HOME/Projects/tc018-venv/bin/python
df -k . | tail -1 > ~/Projects/tc018-disco-antes-corridas.txt; du -sk lean-alpoge/.lake ~/.elan/toolchains/leanprover--lean4---v4.33.1 ~/Projects/tc018-venv >> ~/Projects/tc018-disco-antes-corridas.txt
for C in TC018 TC023; do
  case $C in
    TC018) PRE=prereg/TC018-alpoge-mutantes-del-enunciado.md
           ENT="lean-alpoge/Statements.lean lean-alpoge/lean-toolchain lean-alpoge/lakefile.toml lean-alpoge/lake-manifest.json lean-alpoge/QAGuard/Guard.lean lean-alpoge/QAGuard/Alpoge.lean lean-alpoge/TC018/HardyZ.lean lean-alpoge/TC018/Puentes.lean $(ls lean-alpoge/TC018/Mutantes/*.lean lean-alpoge/senuelos/*.lean | tr "\n" " ") experiments/TC018/correr.sh experiments/TC018/mutar.py experiments/TC018/verificar_entradas.py experiments/TC018/premisa_flint.py experiments/TC018/resumen.py experiments/B0/sellar.py"
           RES="evidence/TC018/TC018.json evidence/TC018/entradas.json evidence/TC018/premisa_flint.json evidence/TC018/video/TC018.cast";;
    TC023) PRE=prereg/TC023-alpoge-es-la-zeta.md
           ENT="lean-alpoge/lean-toolchain lean-alpoge/lakefile.toml lean-alpoge/lake-manifest.json lean-alpoge/QAGuard/Guard.lean lean-alpoge/QAGuard/Alpoge.lean lean-alpoge/TC023/Zeta.lean evidence/A/zeros1.gz experiments/TC023/correr.sh experiments/TC023/numeros.py experiments/TC023/resumen.py experiments/B0/sellar.py"
           RES="evidence/TC023/TC023.json evidence/TC023/numeros.json evidence/TC023/video/TC023.cast";;
  esac
  mkdir -p evidence/$C/video
  A=(); for e in $ENT; do A+=(--entrada "$e"); done
  R=(); for r in $RES; do R+=(--resultado "$r"); done
  echo "=== $C $(date -u +%FT%TZ)"
  python3 tools/evidencia.py --id $C --salida evidence/$C --prereg $PRE "${A[@]}" "${R[@]}" -- \
    asciinema rec -q -f asciicast-v2 --headless --window-size 150x42 --return \
      -t "$C en la Mac mini (corrida registrada)" \
      -c "bash experiments/$C/correr.sh evidence/$C $PYF" evidence/$C/video/$C.cast
  echo "=== $C exit $? $(date -u +%FT%TZ)"
done
df -k . | tail -1 > ~/Projects/tc018-disco-despues-corridas.txt
echo FIN
