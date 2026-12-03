#!/bin/bash
# TC017-b en la Mac mini: copia de correr_macmini.sh con los nombres de archivo corregidos (registro previo: prereg/TC017-b-macmini-nombres-de-archivo.md).
# Único cambio: los volcados van a h6_cache_volcado.tsv y h6_fuente_volcado.tsv, y el paso que compara se llama h6_comm,
# para que ningún comando escriba en el mismo archivo que el log sellado de su paso (en correr_macmini.sh chocaban, como F15).
# Hipótesis: las de prereg/TC017-alpoge-axiomas.md (H6, K1 y K2), sin cambios.
# Uso, desde la raíz del repo:  bash experiments/TC017/correr_macmini_b.sh <carpeta de evidencia> <herramientas>
# Lee (no modifica) ~/Projects/riemann-qa-evidence-tc018/lean-alpoge (caché) y ~/Projects/tc022a-lean/B (fuente).
# Los controles corren en ~/Projects/tc017-control, un clon APFS nuevo de la copia de TC018.
set -u
mkdir -p "$1"; OUT=$(cd "$1" && pwd); H=$(cd "$2" && pwd); REPO=$(pwd); E=$REPO/experiments/TC017
export PATH="$HOME/.elan/bin:$PATH" LEAN_NUM_THREADS=4
CACHE=$HOME/Projects/riemann-qa-evidence-tc018/lean-alpoge; FUENTE=$HOME/Projects/tc022a-lean/B; K=$HOME/Projects/tc017-control
AX=$H/axiomas-entorno/.lake/build/bin/axiomas-entorno
EXTRAS="--extra HomologicalComplex.mapBifunctorMapHomotopy.comm₁ --extra MvPolynomial.coeff_killCompl --extra Nat.Partrec.Code.evaln_mono._f --extra MonomialOrder.sPolynomial_decomposition"
: > "$OUT/codigos.txt"
paso() { local n=$1; shift; echo; echo "=== $n: $* ($(date -u +%T) UTC, RAM libre $($H/ram_libre.sh) GB)"
  python3 -u "$REPO/experiments/B0/sellar.py" "$OUT/$n.tsv" -- /usr/bin/time -l "$@"; local c=$?
  echo "=== $n: código $c"; echo "$n $c" >> "$OUT/codigos.txt"; }
esperar_ram() { while [ "$($H/ram_libre.sh | cut -d. -f1)" -lt 3 ]; do echo "RAM < 3 GB: espero"; sleep 60; done; }
paso entorno bash -c "date -u; uname -a; sysctl -n hw.ncpu hw.memsize; df -h ~; cd $CACHE && lean --version; shasum -a 256 $AX $CACHE/Statements.lean $FUENTE/Statements.lean"
esperar_ram
paso h6_cache bash -c "cd $CACHE && lake env $AX Statements $OUT/h6_cache.json $EXTRAS --volcar $OUT/h6_cache_volcado.tsv"
esperar_ram
paso h6_fuente bash -c "cd $FUENTE && lake env $AX Statements $OUT/h6_fuente.json $EXTRAS --volcar $OUT/h6_fuente_volcado.tsv"
paso h6_comm bash -c "LC_ALL=C comm -3 <(cut -f1,2 $OUT/h6_cache_volcado.tsv | LC_ALL=C sort) <(cut -f1,2 $OUT/h6_fuente_volcado.tsv | LC_ALL=C sort) > $OUT/h6_diferencias.tsv; wc -l < $OUT/h6_diferencias.tsv"
gzip -9f "$OUT/h6_cache_volcado.tsv" "$OUT/h6_fuente_volcado.tsv"
# Controles K1 y K2: juguete en un clon nuevo de la copia de TC018
paso control_preparar bash -c "[ ! -e $K ] && cp -cR $CACHE $K && cp $E/control/*.lean $K/ && printf '\n[[lean_lib]]\nname = \"TC017Control\"\nroots = [\"TrampaAxioma\", \"TrampaInstancia\", \"TrampaRunCmd\", \"TrampaUsa\"]\n' >> $K/lakefile.toml && cd $K && lake build TrampaUsa"
paso control_k1k2 bash -c "cd $K && lake env $AX TrampaUsa $OUT/control.json --teorema usaTransitivo --teorema trampaTC --extra trampaInst"
paso resumen python3 -I "$E/resumen.py" "$OUT" --macmini
