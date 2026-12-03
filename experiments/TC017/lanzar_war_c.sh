#!/bin/bash
# TC017-c en war: copia de lanzar_war_b.sh para la segunda repetición (prereg/TC017-c-war-nombres-de-modulo.md).
# Cambian el registro previo, el script (correr_c.sh), la fuente de la herramienta que se hashea
# (axiomas-entorno-c) y una entrada más (guardian_b.py) y un resultado más (a3b_guardian.json). Lo llama la tarea programada de Windows:
#   conhost.exe --headless wsl.exe -u nse -e bash -l /home/nse/riemann-qa-evidence/experiments/TC017/lanzar_war_c.sh <id>
# Corre el comando de docs/PLAN-fase-build.md §2.2 dentro de tools/evidencia.py, sin cambios, con una sola diferencia
# de argumento: el log de B1 que lee el paso «copiadas» es evidence/B1/B1-b/build.tsv.gz (el plan decía
# evidence/B1/build.tsv.gz, que no existe: la evidencia de B1 quedó en evidence/B1/B1/ y evidence/B1/B1-b/, y el build
# completo es B1-b). Si se corta, se relanza con otro id (TC017-b, …) y se anota en experiments/G2/corridas-repetidas.tsv.
# Al lado corre un vigía de memoria (cada 60 s: RAM disponible y swap de WSL, RAM libre de Windows) que escribe fuera del
# repo (/home/nse/alpoge_piloto/<id>.vigia.tsv): no es parte del recibo. No para nada: solo mide.
ID=${1:-TC017-c}
L=/home/nse/alpoge_build/lean
H=/home/nse/fase-build-herramientas
cd /home/nse/riemann-qa-evidence || exit 1
mkdir -p /home/nse/alpoge_piloto
exec >> "/home/nse/alpoge_piloto/$ID.lanzador.log" 2>&1
echo "inicio $(date -u +%FT%TZ) id=$ID commit=$(git rev-parse --short HEAD)"
PS=/mnt/c/Windows/System32/WindowsPowerShell/v1.0/powershell.exe
V=/home/nse/alpoge_piloto/$ID.vigia.tsv
( echo -e "utc\twsl_disponible_gb\twsl_swap_usado_gb\twindows_libre_gb"
  while true; do
    w=$(awk '/MemAvailable/{a=$2}/SwapTotal/{t=$2}/SwapFree/{f=$2}END{printf "%.2f\t%.2f", a/1048576, (t-f)/1048576}' /proc/meminfo)
    win=$(timeout 30 "$PS" -NoProfile -Command '[math]::Round((Get-CimInstance Win32_OperatingSystem).FreePhysicalMemory/1MB,2)' < /dev/null 2>/dev/null | tr -d '\r' | tr ',' '.')
    echo -e "$(date -u +%FT%TZ)\t$w\t${win:-NA}"
    sleep 60
  done ) >> "$V" &
VIGIA=$!
python3 tools/evidencia.py --id "$ID" --salida "evidence/$ID" --prereg prereg/TC017-c-war-nombres-de-modulo.md \
  --entrada experiments/TC017/correr_c.sh --entrada experiments/TC017/resumen.py --entrada experiments/TC017/Axiomas5.lean \
  --entrada experiments/TC017/axiomas-entorno-c/AxiomasEntorno.lean --entrada experiments/TC011-lean/guardian.py --entrada experiments/TC017/guardian_b.py \
  --resultado "evidence/$ID/TC017.json" --resultado "evidence/$ID/a2.json" --resultado "evidence/$ID/a3b_guardian.json" -- \
  bash experiments/TC017/correr_c.sh $L "evidence/$ID" $H evidence/B1/B1-b/build.tsv.gz
S=$?
kill $VIGIA 2>/dev/null
echo "fin $(date -u +%FT%TZ) salida=$S"
