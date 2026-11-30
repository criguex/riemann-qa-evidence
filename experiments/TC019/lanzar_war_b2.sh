#!/bin/bash
# TC019-b2 en war: copia de lanzar_war_b.sh con correr_b2.sh, id TC019-b2 y su registro previo
# (prereg/TC019-b2-war-path-de-systemd-run.md; complementa a prereg/TC019-alpoge-comparator.md). Modelo: experiments/TC017/lanzar_war_c.sh. Registro previo: prereg/TC019-alpoge-comparator.md
# (con su adenda del 30-nov). Lo llama una tarea programada de Windows:
#   conhost.exe --headless wsl.exe -u nse -e bash -l /home/nse/riemann-qa-evidence/experiments/TC019/lanzar_war_b.sh <id>
# Corre el comando de docs/PLAN-fase-build.md §2.4 dentro de tools/evidencia.py, sin cambios. Si se corta, se relanza con
# otro id (TC019-b2, …) y se anota en experiments/G2/corridas-repetidas.tsv.
# Antes de correr deja en su log la lectura anticipada de cada disco de WSL (debe ser 128 en el de /; la pone root justo
# antes de lanzar la tarea, porque se pierde cada vez que WSL se apaga) y la memoria de Windows.
# Al lado corre un vigía de memoria (cada 60 s: RAM disponible y swap de WSL, el proceso con más RSS, y la memoria física
# y la comprometida libres de Windows) que escribe fuera del repo (/home/nse/alpoge_piloto/<id>.vigia.tsv): no es parte del
# recibo. No para nada: solo mide.
ID=${1:-TC019-b2}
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
python3 tools/evidencia.py --id "$ID" --salida "evidence/$ID" --prereg prereg/TC019-b2-war-path-de-systemd-run.md \
  --entrada experiments/TC019/correr_b2.sh --entrada experiments/TC019/generar.py --entrada experiments/TC019/resumen.py \
  --resultado "evidence/$ID/TC019-b.json" -- \
  bash experiments/TC019/correr_b2.sh $L "evidence/$ID" $H
S=$?
kill $VIGIA 2>/dev/null
echo "fin $(date -u +%FT%TZ) salida=$S"
