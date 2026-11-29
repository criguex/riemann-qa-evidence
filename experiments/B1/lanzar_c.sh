#!/bin/bash
# B1-c (copia de lanzar_b.sh, con HILOS=9). Lo llama la tarea programada de Windows: wsl.exe -u nse -e bash -l /home/nse/riemann-qa-evidence/experiments/B1/lanzar_c.sh <id>
# Corre build.sh dentro de tools/evidencia.py para dejar el recibo. Si se corta, se relanza con otro id (B1-b, …).
ID=${1:-B1-c}
export HILOS=9
cd /home/nse/riemann-qa-evidence || exit 1
exec >> "/home/nse/alpoge_piloto/$ID.lanzador.log" 2>&1
echo "inicio $(date -u +%FT%TZ) id=$ID commit=$(git rev-parse --short HEAD)"
python3 -I tools/evidencia.py --id "$ID" --salida "evidence/B1/$ID" --prereg prereg/B1-c-build-con-40gb-y-9-hilos.md \
  --entrada experiments/B1/build_b.sh --entrada experiments/B1/barrendero.py --entrada experiments/B1/resumen.py --entrada experiments/B0/sellar.py \
  --resultado "evidence/B1/$ID/resumen.json" --resultado "evidence/B1/$ID/recursos.csv" --resultado "evidence/B1/$ID/barrendero.csv" \
  --resultado "evidence/B1/$ID/entorno.txt" --resultado "evidence/B1/$ID/oom.txt" --resultado "evidence/B1/$ID/oleans_final.txt" \
  --resultado "evidence/B1/$ID/lake_du.txt" --resultado "evidence/B1/$ID/build.tsv.gz" --resultado "evidence/B1/$ID/build.typescript.gz" \
  --resultado "evidence/B1/$ID/build.timing.gz" \
  -- bash experiments/B1/build_b.sh /home/nse/alpoge_build/lean "evidence/B1/$ID" 30
echo "fin $(date -u +%FT%TZ) salida=$?"
