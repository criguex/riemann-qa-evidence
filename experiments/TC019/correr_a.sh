#!/bin/bash
# TC019-a en la Mac mini: las trampas S1 a S9 contra el desafío (solo Mathlib y Statements). Registro previo: prereg/TC019-alpoge-comparator.md
# Uso, desde la raíz del repo:  bash experiments/TC019/correr_a.sh <carpeta de evidencia> <herramientas>
# Proyecto: ~/Projects/tc019-trampas, clon APFS nuevo de ~/Projects/riemann-qa-evidence-tc018/lean-alpoge (caché de Mathlib, como B1).
# SIN sandbox: landrun es de Linux; se usa scripts/fake-landrun.sh de Comparator (se declara en el registro previo).
set -u
mkdir -p "$1"; OUT=$(cd "$1" && pwd); H=$(cd "$2" && pwd); REPO=$(pwd); E=$REPO/experiments/TC019
export PATH="$HOME/.elan/bin:$PATH" LEAN_NUM_THREADS=4
P=$HOME/Projects/tc019-trampas; CACHE=$HOME/Projects/riemann-qa-evidence-tc018/lean-alpoge
export COMPARATOR_LANDRUN=$H/comparator/scripts/fake-landrun.sh COMPARATOR_LEAN4EXPORT=$H/comparator/.lake/packages/lean4export/.lake/build/bin/lean4export COMPARATOR_NANODA=$H/nanoda_lib/target/release/nanoda_bin
: > "$OUT/codigos.txt"
paso() { local n=$1; shift; echo; echo "=== $n: $* ($(date -u +%T) UTC, RAM libre $($H/ram_libre.sh) GB)"
  python3 -u "$REPO/experiments/B0/sellar.py" "$OUT/$n.tsv" -- /usr/bin/time -l "$@"; local c=$?
  echo "=== $n: código $c"; echo "$n $c" >> "$OUT/codigos.txt"; }
esperar_ram() { while [ "$($H/ram_libre.sh | cut -d. -f1)" -lt 3 ]; do echo "RAM < 3 GB: espero"; sleep 60; done; }
paso entorno bash -c "date -u; uname -a; df -h ~; cd $CACHE && lean --version; cat $H/comparator/scripts/fake-landrun.sh | head -5; for r in comparator lean4export nanoda_lib; do echo \$r \$(git -C $H/\$r rev-parse HEAD); done; shasum -a 256 $H/comparator/.lake/build/bin/comparator \$COMPARATOR_LEAN4EXPORT \$COMPARATOR_NANODA $E/generar.py"
paso preparar bash -c "[ ! -e $P ] && cp -cR $CACHE $P && cd $P && python3 -I $E/generar.py --statements Statements.lean --src . --configs $OUT/configs && printf '\n[[lean_lib]]\nname = \"QA\"\nglobs = [\"Supplements.QA.+\"]\n' >> lakefile.toml"
for s in S1 S2 S3 S4 S5 S6 S7 S8 S9; do
  esperar_ram
  paso "$s" bash -c "cd $P && lake env $H/comparator/.lake/build/bin/comparator $OUT/configs/$s.json"
done
paso resumen python3 -I "$E/resumen.py" "$OUT" a
