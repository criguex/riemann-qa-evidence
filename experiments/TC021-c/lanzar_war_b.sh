#!/bin/bash
# TC021-c2 en war: copia de lanzar_war.sh (correr_b.sh, resumen_b.py, id TC021-c2). Lanzador (modelo: experiments/TC021/lanzar_war.sh). Registro previo: prereg/TC021-c2-con-leche-un-proceso.md
#   conhost.exe --headless wsl.exe -u nse -e bash -l /home/nse/riemann-qa-evidence/experiments/TC021-c/lanzar_war_b.sh <id>
ID=${1:-TC021-c2}
L=/home/nse/alpoge_build/lean; H=/home/nse/fase-build-herramientas; W=/home/nse/fase-build-trabajo
cd /home/nse/riemann-qa-evidence || exit 1
mkdir -p /home/nse/alpoge_piloto
exec >> "/home/nse/alpoge_piloto/$ID.lanzador.log" 2>&1
echo "inicio $(date -u +%FT%TZ) id=$ID commit=$(git rev-parse --short HEAD)"
for d in /sys/block/sd*; do echo "read_ahead_kb $d $(cat $d/queue/read_ahead_kb)"; done
V=/home/nse/alpoge_piloto/$ID.vigia.tsv
( echo -e "utc\twsl_disponible_gb\twsl_swap_usado_gb\tmayor_rss_gb\tmayor_rss_proceso\tc_libre_gb"
  while true; do echo -e "$(date -u +%FT%TZ)\t$(awk '/MemAvailable/{a=$2}/SwapTotal/{t=$2}/SwapFree/{f=$2}END{printf "%.2f\t%.2f", a/1048576, (t-f)/1048576}' /proc/meminfo)\t$(ps -eo rss=,comm= --sort=-rss | head -1 | awk '{printf "%.2f\t%s", $1/1048576, $2}')\t$(df -BG --output=avail /mnt/c | tail -1 | tr -dc 0-9)"; sleep 60; done ) >> "$V" &
VIGIA=$!
python3 tools/evidencia.py --id "$ID" --salida "evidence/$ID" --prereg prereg/TC021-c2-con-leche-un-proceso.md \
  --entrada experiments/TC021-c/correr_b.sh --entrada experiments/TC021-c/freno_c.py --entrada experiments/TC021-c/resumen_b.py \
  --entrada experiments/TC021-c/k1/K1Bueno.lean --entrada experiments/TC021-c/k1/K1Trampa.lean --entrada experiments/TC019/generar.py \
  --resultado "evidence/$ID/TC021-c2.json" -- \
  bash experiments/TC021-c/correr_b.sh $L "evidence/$ID" $H $W
S=$?
kill $VIGIA 2>/dev/null
echo "fin $(date -u +%FT%TZ) salida=$S"
