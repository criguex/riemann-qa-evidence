#!/bin/bash
# TC021-c2 y TC019-c en war: con-leche contra la prueba de Alpöge. Registro previo: prereg/TC021-c2-con-leche-un-proceso.md (y TC021-c-con-leche.md).
# Copia de correr.sh con un solo cambio: el paso X (--schedule) pasa a X2 (--constant de los 5 teoremas, un proceso).
# Uso, desde la raíz del repo:  bash experiments/TC021-c/correr_b.sh <lean/ de B1> <carpeta de evidencia> <herramientas> <carpeta de trabajo>
# Cada paso se sella con experiments/B0/sellar.py. Ningún paso se salta porque otro falle.
set -u
L=$(cd "$1" && pwd); mkdir -p "$2" "$4"; OUT=$(cd "$2" && pwd); H=$(cd "$3" && pwd); W=$(cd "$4" && pwd); REPO=$(pwd); E=$REPO/experiments/TC021-c
export PATH="$HOME/.elan/bin:/usr/local/sbin:/usr/local/bin:/usr/sbin:/usr/bin:/sbin:/bin" LEAN_NUM_THREADS=${LEAN_NUM_THREADS:-4}
CL=$H/con-leche/.lake/build/bin/con-leche
FR="python3 -I $E/freno_c.py --sin-avance-min 60 --cada 5 --disco /mnt/c --disco-libre-gb 8"
: > "$OUT/codigos.txt"
paso() { local n=$1; shift; echo; echo "=== $n: $* ($(date -u +%T) UTC, RAM libre $(awk '/MemAvailable/{printf "%.1f GB", $2/1048576}' /proc/meminfo))"
  while [ "$(awk '/MemAvailable/{print int($2/1048576)}' /proc/meminfo)" -lt 3 ]; do echo "RAM < 3 GB: espero"; sleep 60; done
  /usr/bin/time -v -o "$OUT/$n.time" python3 -u "$REPO/experiments/B0/sellar.py" "$OUT/$n.tsv" -- "$@"; local c=$?
  echo "=== $n: código $c"; echo "$n $c" >> "$OUT/codigos.txt"; }
LP=$(cd $L && lake env printenv LEAN_PATH)
paso entorno bash -c "date -u; uname -a; nproc; head -3 /proc/meminfo; df -h $L $W; for d in /sys/block/sd*; do echo read_ahead_kb \$d \$(cat \$d/queue/read_ahead_kb); done; cd $L && lean --version && sha256sum src/Main.lean src/Statements.lean; cd $H/con-leche && git rev-parse HEAD && cat lean-toolchain && sha256sum $CL && $CL --help | head -4; sha256sum $E/correr_b.sh $E/freno_c.py $E/resumen_b.py $REPO/experiments/TC019/generar.py; echo LEAN_PATH=$LP"
paso al_dia bash -c "cd $L && lake build --no-build Main"
# C0: ¿lee .olean de v4.33.1? (Statements: Mathlib y las 4 definiciones)
paso c0_statements bash -c "cd $L && $FR --vigilar $OUT/c0_statements.tsv -- $CL --olean --progress --search-path=$LP -- Statements"
# K0: el export JSON del fixture de TC021 (lean4export, formato 3.1.0)
paso k0_base $CL $W/fixture.base.ndjson
paso k0_mut $CL $W/fixture.mut.ndjson
# K1: .olean de v4.33.1 con un módulo bueno y otro con una declaración que se saltó el kernel (línea de T3 de TC020-c)
rm -rf $W/k1 && mkdir -p $W/k1 && cp $L/lean-toolchain $W/k1/ && cp $E/k1/*.lean $W/k1/ && printf 'name = "k1"\n[[lean_lib]]\nname = "K1Bueno"\n[[lean_lib]]\nname = "K1Trampa"\n' > $W/k1/lakefile.toml
paso k1_build bash -c "cd $W/k1 && lake build K1Bueno K1Trampa && sha256sum *.lean"
paso k1_bueno bash -c "cd $W/k1 && $CL --olean --search-path=\$(lake env printenv LEAN_PATH) -- K1Bueno"
paso k1_trampa bash -c "cd $W/k1 && $CL --olean --search-path=\$(lake env printenv LEAN_PATH) -- K1Trampa"
# X2 (TC021-c2): los 5 teoremas de Main y todo lo que mencionan, en un solo proceso (prereg/TC021-c2-con-leche-un-proceso.md)
CONST="--constant=riemannHypothesis --constant=riemannZeta_eq_zero_re --constant=LFunction_ne_zero_of_half_lt_re --constant=LFunction_eq_zero_re --constant=LFunction_eq_zero_re_of_isPrimitive"
paso x2_cinco bash -c "cd $L && $FR --vigilar $OUT/x2_cinco.tsv -- $CL --olean --progress $CONST --search-path=$LP -- Main"
# CMP / CM1 (TC019-c): el desafío de TC019 y su mutante M1 contra Main
paso generar bash -c "cd $L && python3 -I $REPO/experiments/TC019/generar.py --statements src/Statements.lean --src src --configs $W/tc019c_configs && lake build Supplements.QA.Desafio Supplements.QA.DesafioM1"
paso cmp_desafio bash -c "cd $L && $FR --vigilar $OUT/cmp_desafio.tsv -- $CL --olean --progress --trusted-search-path=$LP --search-path=$LP --compare -- Supplements.QA.Desafio Main"
paso cm1_mutante bash -c "cd $L && $FR --vigilar $OUT/cm1_mutante.tsv -- $CL --olean --progress --trusted-search-path=$LP --search-path=$LP --compare -- Supplements.QA.DesafioM1 Main"
paso limpiar bash -c "cd $L && rm -rf src/Supplements/QA .lake/build/lib/lean/Supplements/QA .lake/build/ir/Supplements/QA && lake build --no-build Main"
paso resumen python3 -I "$E/resumen_b.py" "$OUT"
