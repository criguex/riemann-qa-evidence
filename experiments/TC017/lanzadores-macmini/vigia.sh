#!/bin/bash
# Vigía de memoria para las corridas de la Mac mini (TC017-macmini y TC019-a). No es parte de ningún recibo.
# Cada 10 s anota RAM libre (ram_libre.sh), swap usado y el RSS de los procesos de Lean, lake, axiomas-entorno,
# comparator, lean4export y nanoda. Si la RAM libre queda por debajo de 2 GB en 3 muestras seguidas, mata la cadena
# y su árbol de procesos (sin el vigía), escribe PARADA y sale: la regla de Cristian es parar y declarar.
# Uso: bash vigia.sh <pid de la cadena> <salida.csv>
set -u
PID=$1; CSV=$2; H=$HOME/Projects/fase-build-herramientas; bajas=0
descendientes() { local p; for p in $(pgrep -P "$1"); do [ "$p" = "$$" ] && continue; descendientes "$p"; echo "$p"; done; }
echo "utc,ram_libre_gb,swap_usado_mb,rss_herramientas_mb,rss_max_mb,proceso_max" > "$CSV"
while kill -0 "$PID" 2>/dev/null; do
  ram=$($H/ram_libre.sh)
  swap=$(sysctl -n vm.swapusage | sed -E 's/.*used = ([0-9.]+)M.*/\1/')
  read -r tot mx nom < <(ps -axo rss=,comm= | awk '$2 ~ /(lean|lake|axiomas-entorno|comparator|lean4export|nanoda_bin)$/ {
      n=split($2,a,"/"); t+=$1; if ($1>m) {m=$1; c=a[n]} } END {printf "%.0f %.0f %s\n", t/1024, m/1024, (c==""?"-":c)}')
  echo "$(date -u +%FT%TZ),$ram,$swap,$tot,$mx,$nom" >> "$CSV"
  if awk -v r="$ram" 'BEGIN{exit !(r < 2.0)}'; then bajas=$((bajas+1)); else bajas=0; fi
  if [ "$bajas" -ge 3 ]; then
    echo "PARADA $(date -u +%FT%TZ): RAM libre < 2 GB en 3 muestras seguidas; mato el árbol de $PID" >> "$CSV"
    lista=$(descendientes "$PID"); kill -TERM "$PID" 2>/dev/null
    for p in $lista; do kill -TERM "$p" 2>/dev/null; done
    exit 1
  fi
  sleep 10
done
