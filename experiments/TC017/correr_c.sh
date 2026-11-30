#!/bin/bash
# TC017-c en war. Registro previo: prereg/TC017-c-war-nombres-de-modulo.md (y TC017-b-war-axiomas-entorno-lineal.md y TC017-alpoge-axiomas.md).
# Copia de correr_b.sh con tres cambios: el paso a2 usa axiomas-entorno-c; el paso entorno guarda el SHA-256 de su
# fuente y su binario y el de guardian_b.py; y un paso nuevo, a3b_guardian_opciones, corre guardian_b.py con las
# leanOptions y moreLeanArgs del lakefile de Alpöge. Los pasos de correr.sh siguen iguales y en el mismo orden.
# Uso, desde la raíz del repo:  bash experiments/TC017/correr_c.sh <lean/ de B1> <carpeta de evidencia> <herramientas> <log de B1 (build.tsv.gz)>
# Cada paso se sella con experiments/B0/sellar.py. Ningún paso se salta porque otro falle.
set -u
L=$(cd "$1" && pwd); mkdir -p "$2"; OUT=$(cd "$2" && pwd); H=$(cd "$3" && pwd); B1LOG=$4
REPO=$(pwd); E=$REPO/experiments/TC017
export PATH="$HOME/.elan/bin:$PATH" LEAN_NUM_THREADS=${LEAN_NUM_THREADS:-4}
CUT=Formalism.HermitianCurvature.HermitianCurvatureProofs.CutMainCpt
TEOS="riemannHypothesis riemannZeta_eq_zero_re LFunction_ne_zero_of_half_lt_re LFunction_eq_zero_re LFunction_eq_zero_re_of_isPrimitive"
EXTRAS="HomologicalComplex.mapBifunctorMapHomotopy.comm₁ MvPolynomial.coeff_killCompl Nat.Partrec.Code.evaln_mono._f MonomialOrder.sPolynomial_decomposition"
: > "$OUT/codigos.txt"
paso() { local n=$1; shift; echo; echo "=== $n: $* ($(date -u +%T) UTC, RAM libre $(awk '/MemAvailable/{printf "%.1f GB", $2/1048576}' /proc/meminfo))"
  /usr/bin/time -v -o "$OUT/$n.time" python3 -u "$REPO/experiments/B0/sellar.py" "$OUT/$n.tsv" -- "$@"; local c=$?
  echo "=== $n: código $c"; echo "$n $c" >> "$OUT/codigos.txt"; }
esperar_ram() { while [ "$(awk '/MemAvailable/{print int($2/1048576)}' /proc/meminfo)" -lt 3 ]; do echo "RAM < 3 GB: espero"; sleep 60; done; }
paso entorno bash -c "date -u; uname -a; nproc; head -3 /proc/meminfo; df -h $L; sysctl vm.max_map_count; cd $L && lean --version && lake --version && sha256sum lean-toolchain lakefile.toml lake-manifest.json src/Main.lean src/Statements.lean; cat $H/herramientas.txt; sha256sum $REPO/experiments/TC011-lean/guardian.py $E/Axiomas5.lean $E/axiomas-entorno/AxiomasEntorno.lean $E/axiomas-entorno-c/AxiomasEntorno.lean $H/axiomas-entorno-c/AxiomasEntorno.lean $H/axiomas-entorno-c/.lake/build/bin/axiomas-entorno $E/guardian_b.py"
paso b1_al_dia bash -c "cd $L && lake build --no-build Main"
esperar_ram
paso a1_print_axioms bash -c "cd $L && lake env lean $E/Axiomas5.lean"
esperar_ram
A=""; for t in $TEOS; do A="$A --teorema $t"; done; for x in $EXTRAS; do A="$A --extra $x"; done
paso a2_entorno bash -c "cd $L && lake env $H/axiomas-entorno-c/.lake/build/bin/axiomas-entorno Main $OUT/a2.json $A --modulo-generado $CUT --volcar $OUT/a2_volcado.tsv"
gzip -9f "$OUT/a2_volcado.tsv"
esperar_ram
paso a3_guardian bash -c "cd $REPO && python3 -I experiments/TC011-lean/guardian.py --lean-dir $L --tmp $HOME/tc017-guardian-tmp --json $OUT/a3_guardian.json src/Main.lean src/Supplements/Kernels/MainTheorems.lean src/Formalism/HermitianCurvature/HermitianCurvatureProofs/CutMainCpt.lean"
# TC017-c: A3 otra vez con las opciones del lakefile de Alpöge (leanOptions de la raíz y moreLeanArgs), como las aplica lake build.
OPC="--opcion=-DautoImplicit=false --opcion=-DrelaxedAutoImplicit=false --opcion=-DmaxSynthPendingDepth=3 --opcion=-Dpp.unicode.fun=true --opcion=-DmaxHeartbeats=4000000 --opcion=--tstack=400000"
paso a3b_guardian_opciones bash -c "cd $REPO && python3 -I experiments/TC017/guardian_b.py --lean-dir $L --tmp $HOME/tc017-guardian-tmp-b --json $OUT/a3b_guardian.json $OPC src/Main.lean src/Supplements/Kernels/MainTheorems.lean src/Formalism/HermitianCurvature/HermitianCurvatureProofs/CutMainCpt.lean"
paso copiadas bash -c "zgrep -a 'copied [0-9]* declarations' $B1LOG | tail -3; grep -cE '^(theorem|lemma|def|noncomputable def|abbrev) [^ (:]*Cpt([ (:]|$)' $L/src/Formalism/HermitianCurvature/HermitianCurvatureProofs/CutMainCpt.lean"
paso resumen python3 -I "$E/resumen.py" "$OUT"
