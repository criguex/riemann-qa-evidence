#!/bin/bash
# TC017-b en war. Registro previo: prereg/TC017-b-war-axiomas-entorno-lineal.md (y prereg/TC017-alpoge-axiomas.md).
# Copia de correr.sh con dos cambios: el paso a2 usa axiomas-entorno-b (la herramienta con el arreglo de una línea)
# y el paso entorno guarda además el SHA-256 de su fuente y de su binario. Nada más.
# Uso, desde la raíz del repo:  bash experiments/TC017/correr_b.sh <lean/ de B1> <carpeta de evidencia> <herramientas> <log de B1 (build.tsv.gz)>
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
paso entorno bash -c "date -u; uname -a; nproc; head -3 /proc/meminfo; df -h $L; sysctl vm.max_map_count; cd $L && lean --version && lake --version && sha256sum lean-toolchain lakefile.toml lake-manifest.json src/Main.lean src/Statements.lean; cat $H/herramientas.txt; sha256sum $REPO/experiments/TC011-lean/guardian.py $E/Axiomas5.lean $E/axiomas-entorno/AxiomasEntorno.lean $E/axiomas-entorno-b/AxiomasEntorno.lean $H/axiomas-entorno-b/AxiomasEntorno.lean $H/axiomas-entorno-b/.lake/build/bin/axiomas-entorno"
paso b1_al_dia bash -c "cd $L && lake build --no-build Main"
esperar_ram
paso a1_print_axioms bash -c "cd $L && lake env lean $E/Axiomas5.lean"
esperar_ram
A=""; for t in $TEOS; do A="$A --teorema $t"; done; for x in $EXTRAS; do A="$A --extra $x"; done
paso a2_entorno bash -c "cd $L && lake env $H/axiomas-entorno-b/.lake/build/bin/axiomas-entorno Main $OUT/a2.json $A --modulo-generado $CUT --volcar $OUT/a2_volcado.tsv"
gzip -9f "$OUT/a2_volcado.tsv"
esperar_ram
paso a3_guardian bash -c "cd $REPO && python3 -I experiments/TC011-lean/guardian.py --lean-dir $L --tmp $HOME/tc017-guardian-tmp --json $OUT/a3_guardian.json src/Main.lean src/Supplements/Kernels/MainTheorems.lean src/Formalism/HermitianCurvature/HermitianCurvatureProofs/CutMainCpt.lean"
paso copiadas bash -c "zgrep -a 'copied [0-9]* declarations' $B1LOG | tail -3; grep -cE '^(theorem|lemma|def|noncomputable def|abbrev) [^ (:]*Cpt([ (:]|$)' $L/src/Formalism/HermitianCurvature/HermitianCurvatureProofs/CutMainCpt.lean"
paso resumen python3 -I "$E/resumen.py" "$OUT"
