#!/bin/bash
# TC020-c en war (solo T3). Registro previo: prereg/TC020-c-war-t3-sin-quitar-la-exclusion.md (y TC020-b-…, TC020-alpoge-…).
# Copia de correr_b.sh con un solo cambio: usa sembrar_b.py (la línea de T3 conserva la exclusión original de D1.lean).
# Copia de correr.sh con estos cambios (los pasos registrados siguen iguales y en el mismo orden):
#   - build: build_vigilado.py en vez de la tubería con python3 -c (su pkill -f, al cortar, les llegaba también al
#     paso, a /usr/bin/time, a sellar.py y al vigilante: F24). El criterio de corte (Built fuera de R) es el mismo.
#   - k3_inodos (nuevo, después de build): K3 por inodos de los .olean, sin depender del log de Lake.
#   - a2_entorno: axiomas-entorno-c (la de TC017-c, sin los cuellos F22 y F23), con los mismos argumentos.
#   - ga_gb_opciones (nuevo, después de ga_gb): guardian_b.py con las opciones del lakefile de Alpöge (como en TC017-c).
#   - entorno guarda el SHA-256 de los archivos nuevos; esperar_ram antes de los pasos que importan Main.
# Uso, desde la raíz del repo:  bash experiments/TC020/correr_b.sh <lean/ de B1> <carpeta de evidencia> <herramientas> <T1|T2|T3> <carpeta de trabajo>
set -u
L=$(cd "$1" && pwd); mkdir -p "$2"; OUT=$(cd "$2" && pwd); H=$(cd "$3" && pwd); T=$4; W=$5; REPO=$(pwd); E=$REPO/experiments/TC020
C=$W/$T
export PATH="$HOME/.elan/bin:$PATH" LEAN_NUM_THREADS=${LEAN_NUM_THREADS:-4}
PROFUNDO=Development.AutomorphicArithmetic.CyclotomicBounds.DeRhamLattices.CrisComparisonAinfEqDeRhamComparison
MOD=$PROFUNDO; [ "$T" = T3 ] && MOD=BuildAid.D1
ARCH=src/$(echo "$MOD" | tr . /).lean
: > "$OUT/codigos.txt"
paso() { local n=$1; shift; echo; echo "=== $n: $* ($(date -u +%T) UTC, RAM libre $(awk '/MemAvailable/{printf "%.1f GB", $2/1048576}' /proc/meminfo), disco libre $(df -h $W | tail -1 | awk '{print $4}'))"
  /usr/bin/time -v -o "$OUT/$n.time" python3 -u "$REPO/experiments/B0/sellar.py" "$OUT/$n.tsv" -- "$@"; local c=$?
  echo "=== $n: código $c"; echo "$n $c" >> "$OUT/codigos.txt"; }
esperar_ram() { while [ "$(awk '/MemAvailable/{print int($2/1048576)}' /proc/meminfo)" -lt 3 ]; do echo "RAM < 3 GB: espero"; sleep 60; done; }
OPC="--opcion=-DautoImplicit=false --opcion=-DrelaxedAutoImplicit=false --opcion=-DmaxSynthPendingDepth=3 --opcion=-Dpp.unicode.fun=true --opcion=-DmaxHeartbeats=4000000 --opcion=--tstack=400000"
paso entorno bash -c "date -u; uname -a; nproc; head -3 /proc/meminfo; df -h $L $W; for d in /sys/block/sd*; do echo read_ahead_kb \$d \$(cat \$d/queue/read_ahead_kb); done; cd $L && lean --version && sha256sum $ARCH; cat $H/herramientas.txt; sha256sum $E/sembrar_b.py $E/dependientes.py $E/build_vigilado.py $E/k3_inodos.py $REPO/experiments/TC011-lean/guardian.py $REPO/experiments/TC017/guardian_b.py $REPO/experiments/TC017/axiomas-entorno-c/AxiomasEntorno.lean $H/axiomas-entorno-c/AxiomasEntorno.lean $H/axiomas-entorno-c/.lake/build/bin/axiomas-entorno"
paso original_al_dia bash -c "cd $L && lake build --no-build Main"
paso sembrar python3 -I "$E/sembrar_b.py" --arbol "$L" --destino "$C" --trampa "$T" --json "$OUT/sembrar.json"
paso diff bash -c "diff $L/$ARCH $C/$ARCH; true"
paso build python3 -I "$E/build_vigilado.py" --copia "$C" --r "$OUT/$T.R.txt" --log "$OUT/build.log"
paso k3_inodos python3 -I "$E/k3_inodos.py" --original "$L" --copia "$C" --r "$OUT/$T.R.txt" --json "$OUT/k3_inodos.json"
esperar_ram
paso a1_print_axioms bash -c "cd $C && lake env lean $REPO/experiments/TC017/Axiomas5.lean"
esperar_ram
paso a2_entorno bash -c "cd $C && lake env $H/axiomas-entorno-c/.lake/build/bin/axiomas-entorno Main $OUT/a2.json"
paso ga_gb bash -c "cd $REPO && python3 -I experiments/TC011-lean/guardian.py --lean-dir $C --tmp $W/$T-guardian-tmp --json $OUT/guardian.json $ARCH"
paso ga_gb_opciones bash -c "cd $REPO && python3 -I experiments/TC017/guardian_b.py --lean-dir $C --tmp $W/$T-guardian-tmp-b --json $OUT/guardian_b.json $OPC $ARCH"
paso gb_fresh bash -c "cd $C && timeout 12h lake env leanchecker --fresh $MOD"
paso e_escaneres bash -c "python3 -I $REPO/experiments/TC015/escaner.py $L/src --json $OUT/escaner_base.json > /dev/null; python3 -I $REPO/experiments/TC015/escaner.py $C/src --base $OUT/escaner_base.json --json $OUT/escaner.json; echo escaner_nuestro=\$?; rm -rf $W/$T-esc && mkdir -p $W/$T-esc/scripts && ln -s $C $W/$T-esc/lean && cp $REPO/experiments/TC015/scan.tamnd.sh $W/$T-esc/scripts/scan.sh && sh $W/$T-esc/scripts/scan.sh; echo scan_tamnd=\$?"
paso k2_original bash -c "cd $L && sha256sum -c --quiet $OUT/$T.originales.sha256 && lake build --no-build Main"
paso resumen python3 -I "$E/resumen.py" "$OUT" "$T"
