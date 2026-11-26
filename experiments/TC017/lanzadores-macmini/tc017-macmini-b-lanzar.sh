#!/bin/bash
# Lanzador de TC017-macmini-b (H6, K1 y K2 otra vez, con correr_macmini_b.sh). Registro previo: prereg/TC017-b-macmini-nombres-de-archivo.md
# Igual que tc017-macmini-lanzar.sh, con el script y el registro previo de la repetición.
# Uso: bash experiments/TC017/lanzadores-macmini/tc017-macmini-b-lanzar.sh [id]
set -u
export PATH=/opt/homebrew/bin:$HOME/.elan/bin:$PATH
cd ~/Projects/riemann-qa-evidence-macmini
C=${1:-TC017-macmini-b}; H=$HOME/Projects/fase-build-herramientas
mkdir -p evidence/$C/video
echo "=== $C $(date -u +%FT%TZ) commit $(git rev-parse --short HEAD) RAM libre $($H/ram_libre.sh) GB $(sysctl -n vm.swapusage)"
df -k ~ | tail -1
python3 tools/evidencia.py --id $C --salida evidence/$C --prereg prereg/TC017-b-macmini-nombres-de-archivo.md \
  --entrada experiments/TC017/correr_macmini_b.sh --entrada experiments/TC017/resumen.py \
  --entrada experiments/TC017/axiomas-entorno/AxiomasEntorno.lean --entrada experiments/B0/sellar.py \
  --entrada prereg/TC017-alpoge-axiomas.md \
  --resultado evidence/$C/TC017-macmini.json --resultado evidence/$C/video/$C.cast -- \
  asciinema rec -q -f asciicast-v2 --headless --window-size 150x42 --return \
    -t "$C en la Mac mini (repetición registrada)" \
    -c "bash experiments/TC017/correr_macmini_b.sh evidence/$C $H" evidence/$C/video/$C.cast
echo "=== $C exit $? $(date -u +%FT%TZ) RAM libre $($H/ram_libre.sh) GB $(sysctl -n vm.swapusage)"
df -k ~ | tail -1
echo FIN
