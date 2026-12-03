#!/bin/bash
# TC021 en war: lanzador (modelo: experiments/TC019/lanzar_war_b2.sh). Registro previo: prereg/TC021-war-freno-de-memoria.md
# (y prereg/TC021-alpoge-kernel-independiente.md). Lo llama una tarea programada de Windows:
#   conhost.exe --headless wsl.exe -u nse -e bash -l /home/nse/riemann-qa-evidence/experiments/TC021/lanzar_war.sh <id>
# Corre el comando de docs/PLAN-fase-build.md §2.3 dentro de tools/evidencia.py, con correr_b.sh (freno de memoria) y
# resumen_b.py en vez de correr.sh y resumen.py. Si se corta, se relanza con otro id y se anota en
# experiments/G2/corridas-repetidas.tsv. Deja en su log read_ahead_kb y la memoria de Windows; al lado, un vigía de
# memoria fuera del repo y fuera del recibo.
ID=${1:-TC021}
W=/home/nse/fase-build-trabajo
L=/home/nse/alpoge_build/lean
H=/home/nse/fase-build-herramientas
cd /home/nse/riemann-qa-evidence || exit 1
mkdir -p /home/nse/alpoge_piloto
exec >> "/home/nse/alpoge_piloto/$ID.lanzador.log" 2>&1
echo "inicio $(date -u +%FT%TZ) id=$ID commit=$(git rev-parse --short HEAD)"
echo "raiz en $(findmnt -no SOURCE /)"; for d in /sys/block/sd*; do echo "read_ahead_kb $d $(cat $d/queue/read_ahead_kb)"; done
PS=/mnt/c/Windows/System32/WindowsPowerShell/v1.0/powershell.exe
WIN='$o=Get-CimInstance Win32_OperatingSystem; "{0:N2}`t{1:N2}" -f ($o.FreePhysicalMemory/1MB), ($o.FreeVirtualMemory/1MB)'
echo "windows libre (física, comprometida) GB: $(timeout 30 "$PS" -NoProfile -Command "$WIN" < /dev/null 2>/dev/null | tr -d '\r' | tr ',' '.')"
V=/home/nse/alpoge_piloto/$ID.vigia.tsv
( echo -e "utc\twsl_disponible_gb\twsl_swap_usado_gb\tmayor_rss_gb\tmayor_rss_proceso\twindows_libre_gb\twindows_comprometida_libre_gb"
  while true; do
    w=$(awk '/MemAvailable/{a=$2}/SwapTotal/{t=$2}/SwapFree/{f=$2}END{printf "%.2f\t%.2f", a/1048576, (t-f)/1048576}' /proc/meminfo)
    p=$(ps -eo rss=,comm= --sort=-rss | head -1 | awk '{printf "%.2f\t%s", $1/1048576, $2}')
    win=$(timeout 30 "$PS" -NoProfile -Command "$WIN" < /dev/null 2>/dev/null | tr -d '\r' | tr ',' '.')
    echo -e "$(date -u +%FT%TZ)\t$w\t$p\t${win:-NA	NA}"
    sleep 60
  done ) >> "$V" &
VIGIA=$!
python3 tools/evidencia.py --id "$ID" --salida "evidence/$ID" --prereg prereg/TC021-war-freno-de-memoria.md \
  --entrada experiments/TC021/correr_b.sh --entrada experiments/TC021/freno.py --entrada experiments/TC021/resumen_b.py \
  --entrada experiments/TC021/mutate_export.py --entrada experiments/TC021/mutar_export_flujo.py \
  --entrada experiments/TC021/ReplayExport.lean --entrada experiments/TC021/KernelFixture.lean \
  --resultado "evidence/$ID/TC021.json" -- \
  bash experiments/TC021/correr_b.sh $L "evidence/$ID" $H $W
S=$?
kill $VIGIA 2>/dev/null
echo "fin $(date -u +%FT%TZ) salida=$S"
