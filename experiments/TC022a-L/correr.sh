#!/bin/bash
# TC022a-L: ¿los 11 módulos de TC022a, elaborados en Linux x86_64, salen iguales a la caché o a la Mac mini?
# Registro previo: prereg/TC022a-L-linux.md. Corre en guerra (WSL Ubuntu 24.04, usuario cris).
# Uso, desde la raíz del repo:  bash experiments/TC022a-L/correr.sh <carpeta de evidencia>
# Proyecto (fuera del repo): ~/tc022al/w/proy, con clones de profundidad 1 de los 9 paquetes del manifiesto de TC022a,
# la caché oficial de Mathlib solo para los 12 módulos y sus imports (lake exe cache get <módulos>), y XDG_CACHE_HOME
# en ~/tc022al/w/xdg. Cada paso se sella línea por línea con experiments/B0/sellar.py (<paso>.tsv). Si el disco C:
# baja de 4 GB libres, el vigía escribe freno.txt, interrumpe lake y lean, y no corre ningún paso más.
set -u
mkdir -p "$1"; OUT=$(cd "$1" && pwd)
REPO=$(pwd); E=$REPO/experiments/TC022a-L
W=$HOME/tc022al/w; P=$W/proy
export PATH="$HOME/.elan/bin:/usr/local/bin:/usr/bin:/bin"   # sin el PATH de Windows (tiene espacios)
FRENO_KB=$((4 * 1024 * 1024))
: > "$OUT/codigos.txt"
paso() {  # paso <nombre> <comando...>
  local n=$1; shift
  if [ -e "$OUT/freno.txt" ]; then echo "=== $n: no corre, saltó el freno de disco"; echo "$n freno" >> "$OUT/codigos.txt"; return; fi
  echo; echo "=== $n: $* ($(date -u +%T) UTC)"
  python3 -u experiments/B0/sellar.py "$OUT/$n.tsv" -- "$@"
  local c=$?
  echo "=== $n: código de salida $c"
  echo "$n $c" >> "$OUT/codigos.txt"
}
DIST="Mathlib/Algebra/Homology/BifunctorHomotopy Mathlib/Algebra/MvPolynomial/Rename Mathlib/Analysis/Calculus/ContDiff/FaaDiBruno Mathlib/Analysis/Calculus/IteratedDeriv/FaaDiBruno Mathlib/Analysis/Normed/Module/Alternating/Basic Mathlib/CategoryTheory/GuitartExact/VerticalComposition Mathlib/Computability/PartrecCode Mathlib/Data/WSeq/Basic Mathlib/Data/WSeq/Relation Mathlib/RingTheory/MvPolynomial/MonomialOrder Mathlib/Tactic/NormNum/Ineq"
CTRL="Mathlib/Algebra/Homology/Bifunctor"
DIEZ=$(echo $DIST | tr ' ' '\n' | grep -v NormNum/Ineq | paste -sd,)
MODS=(); NOMBRES=(); for m in $DIST $CTRL; do MODS+=(--modulo "$m"); NOMBRES+=("${m//\//.}"); done
ENV="HOME=$HOME PATH=$PATH LANG=C.UTF-8 USER=$USER XDG_CACHE_HOME=$W/xdg LEAN_NUM_THREADS=2 LAKE_ARTIFACT_CACHE=false"
echo "TC022a-L · los 11 módulos de TC022a elaborados en Linux x86_64 · $(hostname) · $(date -u +%FT%TZ)"
echo "ENV: $ENV"
# Vigía: recursos cada 15 s y freno de disco (C: visto en /mnt/c)
echo "epoch,c_libre_kb,raiz_usado_kb,mem_disponible_kb,carga1,procesos_lean,rss_lean_kb" > "$OUT/recursos.csv"
touch "$OUT/.corriendo"
( while [ -e "$OUT/.corriendo" ]; do
    c=$(df -k /mnt/c | tail -1 | awk '{print $4}')
    echo "$(date +%s),$c,$(df -k / | tail -1 | awk '{print $3}'),$(awk '/MemAvailable/{print $2}' /proc/meminfo),$(cut -d' ' -f1 /proc/loadavg),$(pgrep -x lean | wc -l),$(ps -C lean -o rss= | awk '{s+=$1} END{print s+0}')" >> "$OUT/recursos.csv"
    if [ "$c" -lt "$FRENO_KB" ] && [ ! -e "$OUT/freno.txt" ]; then
      echo "$(date -u +%FT%TZ) C: libre $c KB < 4 GB: SIGINT a lake, lean y cache" > "$OUT/freno.txt"
      pkill -INT -x lake; pkill -INT -x lean; pkill -INT -x cache
    fi
    sleep 15
  done ) &
V=$!
paso entorno bash -c "date -u; uname -a; head -2 /etc/os-release; lscpu | grep -E 'Model name|^CPU\(s\)|Architecture'; getconf PAGESIZE; ldd --version | head -1; free -k; df -k / /mnt/c; git rev-parse HEAD; git status --porcelain | head; cd lean-tc022a && lean --version && lake --version && elan --version"
paso preparar bash -c "test ! -e $W || { echo '$W ya existe: no es una corrida limpia'; exit 1; }; mkdir -p $W/xdg && python3 -I $E/preparar.py $REPO/lean-tc022a $P"
paso cache_get bash -c "cd $P && env -i $ENV lake exe cache get ${NOMBRES[*]}"
paso disco_cache bash -c "df -k / /mnt/c; du -sk $W/xdg $P/.lake/packages/*/.lake $P/.lake/packages/mathlib/.git 2>/dev/null; find $P/.lake/packages/mathlib/.lake/build -name '*.olean' | wc -l"
paso cierre python3 -I "$E/cierre.py" "$P/.lake/packages/mathlib" --json "$OUT/cierre.json" --distintos "$DIEZ" $DIST $CTRL
paso reelaborar python3 -I "$E/reelaborar_l.py" "$P" "$W/copias" --json "$OUT/reelaborar.json" --logs "$OUT/builds" --reps 2 "${MODS[@]}"
paso comparar python3 -I "$E/comparar_l.py" "$OUT/reelaborar.json" evidence/TC022a-x-b/distintos.json evidence/TC022a-x-b/controles.json --control "$CTRL" --json "$OUT/veredictos.json" --tsv "$OUT/tabla.tsv"
paso hashes bash -c "cd $W/copias && find . -type f | LC_ALL=C sort | xargs sha256sum > $OUT/hashes_copias.sha256; wc -l < $OUT/hashes_copias.sha256; du -sk $W/copias"
paso disco bash -c "df -k / /mnt/c; for d in $W $W/xdg $W/copias $P/.lake/packages/mathlib/.lake $HOME/.elan; do du -sk \$d; done"
rm -f "$OUT/.corriendo"; wait $V
echo; echo "=== códigos"; cat "$OUT/codigos.txt"
echo "=== fin $(date -u +%T) UTC"
# 0 si todos los pasos dieron 0 (comparar da 0 con cualquier resultado; reelaborar da 1 si un build no fue válido)
exit $(( $(awk '$2!="0"{n++} END{print n+0}' "$OUT/codigos.txt") > 0 ))
