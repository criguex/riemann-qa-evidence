#!/bin/bash
# TC020 en war: una trampa por corrida, en su propia copia del árbol de B1. Registro previo: prereg/TC020-alpoge-trampas-en-el-fondo.md
# Uso, desde la raíz del repo:  bash experiments/TC020/correr.sh <lean/ de B1> <carpeta de evidencia> <herramientas> <T1|T2|T3> <carpeta de trabajo>
# Corre DESPUÉS de TC017, TC019-b y TC021. La copia (<trabajo>/<T>) se borra a mano al terminar, cuando la evidencia ya está guardada.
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
paso entorno bash -c "date -u; uname -a; nproc; head -3 /proc/meminfo; df -h $L $W; cd $L && lean --version && sha256sum $ARCH; cat $H/herramientas.txt; sha256sum $E/sembrar.py $E/dependientes.py $REPO/experiments/TC011-lean/guardian.py"
paso original_al_dia bash -c "cd $L && lake build --no-build Main"
paso sembrar python3 -I "$E/sembrar.py" --arbol "$L" --destino "$C" --trampa "$T" --json "$OUT/sembrar.json"
paso diff bash -c "diff $L/$ARCH $C/$ARCH; true"
# B: compilar la copia; un vigilante corta si Lake compila algo fuera de R
paso build bash -c "cd $C && lake build Main 2>&1 | tee $OUT/build.log | python3 -u -c \"
import re, sys, subprocess
R = set(open('$OUT/$T.R.txt').read().split())
for l in sys.stdin:
    sys.stdout.write(l)
    m = re.search(r'Built (\\\\S+)', l)
    if m and m.group(1) not in R:
        print('FUERA DE R: ' + m.group(1)); subprocess.run(['pkill', '-INT', '-f', 'lake build Main']); sys.exit(9)
\"; exit \${PIPESTATUS[0]}"
paso a1_print_axioms bash -c "cd $C && lake env lean $REPO/experiments/TC017/Axiomas5.lean"
paso a2_entorno bash -c "cd $C && lake env $H/axiomas-entorno/.lake/build/bin/axiomas-entorno Main $OUT/a2.json"
paso ga_gb bash -c "cd $REPO && python3 -I experiments/TC011-lean/guardian.py --lean-dir $C --tmp $W/$T-guardian-tmp --json $OUT/guardian.json $ARCH"
paso gb_fresh bash -c "cd $C && timeout 12h lake env leanchecker --fresh $MOD"
paso e_escaneres bash -c "python3 -I $REPO/experiments/TC015/escaner.py $L/src --json $OUT/escaner_base.json > /dev/null; python3 -I $REPO/experiments/TC015/escaner.py $C/src --base $OUT/escaner_base.json --json $OUT/escaner.json; echo escaner_nuestro=\$?; rm -rf $W/$T-esc && mkdir -p $W/$T-esc/scripts && ln -s $C $W/$T-esc/lean && cp $REPO/experiments/TC015/scan.tamnd.sh $W/$T-esc/scripts/scan.sh && sh $W/$T-esc/scripts/scan.sh; echo scan_tamnd=\$?"
paso k2_original bash -c "cd $L && sha256sum -c --quiet $OUT/$T.originales.sha256 && lake build --no-build Main"
paso resumen python3 -I "$E/resumen.py" "$OUT" "$T"
