#!/bin/bash
# TC020-c en war (solo T3): copia de lanzar_war_b.sh con correr_c.sh, sembrar_b.py, id TC020-c-T3 y su registro previo. Lanzador (modelo: experiments/TC019/lanzar_war_b2.sh). Registro previo: prereg/TC020-b-war-vigilante-y-herramientas.md
# (y prereg/TC020-alpoge-trampas-en-el-fondo.md). Lo llama una tarea programada de Windows:
#   conhost.exe --headless wsl.exe -u nse -e bash -l /home/nse/riemann-qa-evidence/experiments/TC020/lanzar_war_b.sh [T1 T2 T3]
# Corre las trampas una detrás de otra (una sola cosa pesada a la vez), cada una con su recibo en evidence/TC020-b-T<n>/,
# y borra la copia $W/T<n> (y las carpetas temporales del guardián y de los escáneres) al terminar cada una, como el plan
# §2.5. Si una trampa se cae, se relanza solo esa con otro id y se anota en experiments/G2/corridas-repetidas.tsv.
# Deja en su log la lectura anticipada de cada disco (128 en el de /; la pone root justo antes de lanzar) y la memoria de
# Windows; al lado, el mismo vigía de memoria que TC019-b2, fuera del repo y fuera del recibo.
TRAMPAS=${*:-T3}
L=/home/nse/alpoge_build/lean
H=/home/nse/fase-build-herramientas
W=/home/nse/fase-build-trabajo
cd /home/nse/riemann-qa-evidence || exit 1
mkdir -p /home/nse/alpoge_piloto "$W"
exec >> /home/nse/alpoge_piloto/TC020-c.lanzador.log 2>&1
echo "inicio $(date -u +%FT%TZ) trampas=$TRAMPAS commit=$(git rev-parse --short HEAD)"
echo "raiz en $(findmnt -no SOURCE /)"; for d in /sys/block/sd*; do echo "read_ahead_kb $d $(cat $d/queue/read_ahead_kb)"; done
PS=/mnt/c/Windows/System32/WindowsPowerShell/v1.0/powershell.exe
WIN='$o=Get-CimInstance Win32_OperatingSystem; "{0:N2}`t{1:N2}" -f ($o.FreePhysicalMemory/1MB), ($o.FreeVirtualMemory/1MB)'
echo "windows libre (física, comprometida) GB: $(timeout 30 "$PS" -NoProfile -Command "$WIN" < /dev/null 2>/dev/null | tr -d '\r' | tr ',' '.')"
V=/home/nse/alpoge_piloto/TC020-c.vigia.tsv
( echo -e "utc\twsl_disponible_gb\twsl_swap_usado_gb\tmayor_rss_gb\tmayor_rss_proceso\twindows_libre_gb\twindows_comprometida_libre_gb"
  while true; do
    w=$(awk '/MemAvailable/{a=$2}/SwapTotal/{t=$2}/SwapFree/{f=$2}END{printf "%.2f\t%.2f", a/1048576, (t-f)/1048576}' /proc/meminfo)
    p=$(ps -eo rss=,comm= --sort=-rss | head -1 | awk '{printf "%.2f\t%s", $1/1048576, $2}')
    win=$(timeout 30 "$PS" -NoProfile -Command "$WIN" < /dev/null 2>/dev/null | tr -d '\r' | tr ',' '.')
    echo -e "$(date -u +%FT%TZ)\t$w\t$p\t${win:-NA	NA}"
    sleep 60
  done ) >> "$V" &
VIGIA=$!
for T in $TRAMPAS; do
  ID=TC020-c-$T
  echo "trampa $T inicio $(date -u +%FT%TZ)"
  python3 tools/evidencia.py --id "$ID" --salida "evidence/$ID" --prereg prereg/TC020-c-war-t3-sin-quitar-la-exclusion.md \
    --entrada experiments/TC020/correr_c.sh --entrada experiments/TC020/sembrar_b.py --entrada experiments/TC020/dependientes.py \
    --entrada experiments/TC020/resumen.py --entrada experiments/TC020/build_vigilado.py --entrada experiments/TC020/k3_inodos.py \
    --entrada experiments/TC017/guardian_b.py --entrada experiments/TC017/axiomas-entorno-c/AxiomasEntorno.lean \
    --resultado "evidence/$ID/TC020-$T.json" -- \
    bash experiments/TC020/correr_c.sh $L "evidence/$ID" $H $T $W
  S=$?
  echo "trampa $T fin $(date -u +%FT%TZ) salida=$S"
  rm -rf "$W/$T" "$W/$T-guardian-tmp" "$W/$T-guardian-tmp-b" "$W/$T-esc"
done
kill $VIGIA 2>/dev/null
echo "fin $(date -u +%FT%TZ)"
