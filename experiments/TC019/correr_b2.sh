#!/bin/bash
# TC019-b2 en war (copia de correr_b.sh con un solo cambio, el PATH; registro: prereg/TC019-b2-war-path-de-systemd-run.md): el desafío contra Main (base), los mutantes M1 a M5 y los controles C1 y C2. Registro previo: prereg/TC019-alpoge-comparator.md
# Uso, desde la raíz del repo:  bash experiments/TC019/correr_b.sh <lean/ de B1> <carpeta de evidencia> <herramientas>
# Usa landrun (binario en <herramientas>/landrun-bin o landrun-linux-amd64) y systemd-run --user si existe.
set -u
L=$(cd "$1" && pwd); mkdir -p "$2"; OUT=$(cd "$2" && pwd); H=$(cd "$3" && pwd); REPO=$(pwd); E=$REPO/experiments/TC019
# TC019-b2: PATH solo con directorios de Linux. El de WSL trae los de Windows («Program Files (x86)»), y al pasarlo
# sin comillas en -E PATH=… dentro de bash -c, el paréntesis rompía la sintaxis (TC019-b, FINDINGS F25).
export PATH="$HOME/.elan/bin:/usr/local/sbin:/usr/local/bin:/usr/sbin:/usr/bin:/sbin:/bin" LEAN_NUM_THREADS=${LEAN_NUM_THREADS:-4}
LR=$H/landrun-bin; [ -x "$LR" ] || LR=$H/landrun-linux-amd64
export COMPARATOR_LANDRUN=$LR COMPARATOR_LEAN4EXPORT=$H/comparator/.lake/packages/lean4export/.lake/build/bin/lean4export COMPARATOR_NANODA=$H/nanoda_lib/target/release/nanoda_bin
CMP=$H/comparator/.lake/build/bin/comparator
SD=""; systemd-run --user --quiet true 2>/dev/null && SD="systemd-run --user --wait --collect --pipe --property=RestrictAddressFamilies=~AF_UNIX -E PATH=$PATH -E COMPARATOR_LANDRUN=$LR -E COMPARATOR_LEAN4EXPORT=$COMPARATOR_LEAN4EXPORT -E COMPARATOR_NANODA=$COMPARATOR_NANODA -E LEAN_NUM_THREADS=$LEAN_NUM_THREADS --working-directory=$L --"
: > "$OUT/codigos.txt"
paso() { local n=$1; shift; echo; echo "=== $n: $* ($(date -u +%T) UTC, RAM libre $(awk '/MemAvailable/{printf "%.1f GB", $2/1048576}' /proc/meminfo))"
  /usr/bin/time -v -o "$OUT/$n.time" python3 -u "$REPO/experiments/B0/sellar.py" "$OUT/$n.tsv" -- "$@"; local c=$?
  echo "=== $n: código $c"; echo "$n $c" >> "$OUT/codigos.txt"; }
esperar_ram() { while [ "$(awk '/MemAvailable/{print int($2/1048576)}' /proc/meminfo)" -lt 3 ]; do echo "RAM < 3 GB: espero"; sleep 60; done; }
paso entorno bash -c "date -u; uname -a; nproc; head -3 /proc/meminfo; df -h $L; echo systemd-run: '${SD:-no disponible}'; $LR --version; cd $L && lean --version && sha256sum src/Statements.lean src/Main.lean; cat $H/herramientas.txt; sha256sum $CMP $LR $E/generar.py"
paso generar bash -c "cd $L && python3 -I $E/generar.py --statements src/Statements.lean --src src --configs $OUT/configs"
paso al_dia_con_QA bash -c "cd $L && lake build --no-build Main"
for c in base M1 M2 M3 M4 M5 C1 C2; do
  esperar_ram
  paso "$c" bash -c "cd $L && $SD lake env $CMP $OUT/configs/$c.json"
done
paso limpiar bash -c "cd $L && rm -rf src/Supplements/QA .lake/build/lib/lean/Supplements/QA .lake/build/ir/Supplements/QA && lake build --no-build Main"
paso resumen python3 -I "$E/resumen.py" "$OUT" b
