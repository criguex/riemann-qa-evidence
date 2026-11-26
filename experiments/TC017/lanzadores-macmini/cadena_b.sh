#!/bin/bash
# Cadena b de la Mac mini (después de parar TC017-macmini, ver prereg/TC017-b-macmini-nombres-de-archivo.md): TC017-macmini-b y después TC019-a, de a una, con el vigía de memoria al lado.
# Se lanza con nohup para que no dependa de la sesión de ssh ni de la MacBook:
#   nohup bash ~/Projects/riemann-qa-evidence-macmini/experiments/TC017/lanzadores-macmini/cadena_b.sh \
#     > ~/Projects/macmini-tc017-tc019a/cadena_b.log 2>&1 < /dev/null &
# Argumentos opcionales: ids de las dos corridas (por defecto TC017-macmini-b y TC019-a); "-" salta esa corrida.
set -u
L=$HOME/Projects/macmini-tc017-tc019a; mkdir -p "$L"
R=$HOME/Projects/riemann-qa-evidence-macmini/experiments
I17=${1:-TC017-macmini-b}; I19=${2:-TC019-a}
bash "$R/TC017/lanzadores-macmini/vigia.sh" $$ "$L/vigia-$I17-$I19.csv" &
echo "=== cadena $(date -u +%FT%TZ) pid $$ vigía $!"
[ "$I17" != "-" ] && bash "$R/TC017/lanzadores-macmini/tc017-macmini-b-lanzar.sh" "$I17" > "$L/$I17-lanzar.log" 2>&1
[ "$I19" != "-" ] && bash "$R/TC019/lanzadores-macmini/tc019-a-lanzar.sh" "$I19" > "$L/$I19-lanzar.log" 2>&1
echo "=== cadena FIN $(date -u +%FT%TZ)"
